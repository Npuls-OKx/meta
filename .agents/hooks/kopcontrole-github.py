#!/usr/bin/env python3
"""Kopcontrole op GitHub-teksten: een issue, comment of PR-beschrijving met een zinkop gaat niet de deur uit.

Eindstand: elke tekst die een agent naar GitHub stuurt, draagt alleen labelkoppen
(.agents/rules/schrijfstijl.md). De toets zelf staat in tools/scripts/kopcontrole.py;
dit script haalt de tekst uit het commando of de tool-aanroep (issue #602).

Twee ingangen, beide tool-onafhankelijk:
  python3 .agents/hooks/kopcontrole-github.py --commando "<shellcommando>" [--cwd <map>]
  python3 .agents/hooks/kopcontrole-github.py < hook-invoer.json

De hook-invoer is het PreToolUse-formaat van Claude Code, gekoppeld in .claude/settings.json:
{"tool_name": "Bash", "tool_input": {"command": "..."}, "cwd": "..."}, of een GitHub-schrijftool
via MCP met de tekst in tool_input.body. Een andere tool sluit aan met hetzelfde formaat of met
--commando.

Beslissing:
- Een commando dat niet naar GitHub schrijft, gaat altijd door (code 0), ook als het niet te
  ontleden is. Herkenning gebeurt op een commandopositie (commandopositie.py, gedeeld met de
  installatie-guard), zodat `grep "gh pr create"` niet meetelt.
- Een gh-schrijfcommando met een zinkop houdt de hook tegen: code 2, de reden op stderr.
- Kan de hook de tekst van een gh-schrijfcommando niet lezen (een heredoc op --body-file -,
  een $VAR, een $(...), een bestand dat nog niet bestaat), of loopt hij op een fout, dan houdt
  hij het ook tegen en vraagt hij om --body-file <pad>. Zo blijft de controle deterministisch.

Bron hookformaat: https://code.claude.com/docs/en/hooks (PreToolUse, exitcode 2 blokkeert).
"""
from __future__ import annotations

import argparse
import json
import pathlib
import re
import shlex
import sys

HIER = pathlib.Path(__file__).resolve().parent
WORTEL = HIER.parent.parent
sys.path.insert(0, str(HIER))
sys.path.insert(0, str(WORTEL / "tools" / "scripts"))
from commandopositie import op_commandopositie  # noqa: E402
from kopcontrole import meldingen_in_tekst  # noqa: E402

GH_SCHRIJF = re.compile(r"(?:\S*/)?gh\s+(?:issue\s+(?:create|comment|edit)|pr\s+(?:create|edit|comment|review)|api)\b")
SCHRIJFACTIES = {"issue": {"create", "comment", "edit"}, "pr": {"create", "edit", "comment", "review"}}
MCP_SCHRIJF = re.compile(
    r"^mcp__.*github.*__(add_issue_comment|issue_write|create_pull_request|update_pull_request|"
    r"update_issue_comment|add_reply_to_pull_request_comment|pull_request_review_write|"
    r"add_comment_to_pending_review)$"
)
OPERATOREN = {"&&", "||", ";", "|", "&", "(", ")", ";;", "|&"}
HEREDOC = re.compile(r"<<-?\s*(['\"]?)(\w+)\1([^\n]*)\n(.*?)\n[ \t]*\2[ \t]*(?=\n|$)", re.S)
DOEL = re.compile(r">\s*(\S+)")

ADVIES = (
    "Schrijf de tekst eerst naar een bestand en geef dat mee, bijvoorbeeld "
    "`gh issue comment <nr> --body-file <pad>`. Toets vooraf met "
    "`python3 tools/scripts/kopcontrole.py --tekst <pad>`."
)


class Onleesbaar(Exception):
    """Het commando schrijft naar GitHub, maar de tekst is niet te lezen."""


def heredoc_bestanden(command: str) -> tuple[str, dict[str, str]]:
    """Het commando zonder heredoc-inhoud, en per doelbestand de tekst die een heredoc erin schrijft."""
    bestanden: dict[str, str] = {}

    def vervang(m: re.Match[str]) -> str:
        begin = command.rfind("\n", 0, m.start()) + 1
        regel = command[begin:m.start()] + m.group(3)
        doel = DOEL.search(regel)
        if doel:
            bestanden[doel.group(1).strip("'\"")] = m.group(4) + "\n"
        return "<<" + m.group(2) + m.group(3)

    return HEREDOC.sub(vervang, command), bestanden


def lees_bestand(pad: str, cwd: pathlib.Path, heredocs: dict[str, str]) -> str:
    if pad in ("-", "/dev/stdin"):
        raise Onleesbaar("de tekst komt van stdin")
    if pad in heredocs:
        return heredocs[pad]
    bestand = pathlib.Path(pad) if pathlib.Path(pad).is_absolute() else cwd / pad
    if not bestand.is_file():
        raise Onleesbaar(f"het bestand {pad} bestaat nog niet")
    return bestand.read_text(encoding="utf-8")


def letterlijk(waarde: str) -> str:
    if "$" in waarde or "`" in waarde:
        raise Onleesbaar("de tekst wordt in de shell opgebouwd ($ of backtick)")
    return waarde


def aanroepen(tokens: list[str], cwd: pathlib.Path) -> list[tuple[list[str], pathlib.Path]]:
    """De gh-aanroepen in een tokenlijst, elk van `gh` tot de volgende operator of gh-aanroep,
    met de map waarin hij draait: een `cd <map>` eerder in de regel verzet die map."""
    uit: list[tuple[list[str], pathlib.Path]] = []
    huidig: list[str] | None = None
    begin = True
    for i, tok in enumerate(tokens):
        if tok in OPERATOREN:
            huidig, begin = None, True
            continue
        if begin and tok == "cd" and i + 1 < len(tokens) and tokens[i + 1] not in OPERATOREN:
            doel = pathlib.Path(tokens[i + 1]).expanduser()
            cwd = doel if doel.is_absolute() else cwd / doel
        begin = False
        if (tok == "gh" or tok.endswith("/gh")) and i + 1 < len(tokens) and tokens[i + 1] in ("issue", "pr", "api"):
            huidig = []
            uit.append((huidig, cwd))
        if huidig is not None:
            huidig.append(tok)
    return uit


def waarde_van(args: list[str], i: int, namen: tuple[str, ...]) -> tuple[str | None, int]:
    """De waarde van een vlag op positie i (`--vlag x`, `--vlag=x`, `-bx`), of None."""
    tok = args[i]
    for naam in namen:
        if tok == naam:
            if i + 1 >= len(args):
                raise Onleesbaar(f"{naam} zonder waarde")
            return args[i + 1], i + 2
        if naam.startswith("--") and tok.startswith(naam + "="):
            return tok[len(naam) + 1:], i + 1
        if not naam.startswith("--") and tok.startswith(naam) and len(tok) > len(naam):
            return tok[len(naam):], i + 1
    return None, i


def teksten_van(aanroep: list[str], cwd: pathlib.Path, heredocs: dict[str, str]) -> list[tuple[str, str]]:
    """De teksten (naam, inhoud) die een gh-aanroep naar GitHub stuurt."""
    sub = aanroep[1]
    actie = aanroep[2] if len(aanroep) > 2 else ""
    args = aanroep[2:] if sub == "api" else aanroep[3:]
    if sub != "api" and actie not in SCHRIJFACTIES[sub]:
        return []
    uit, i = [], 0
    while i < len(args):
        if sub == "api":
            w, j = waarde_van(args, i, ("--raw-field", "-f"))
            if w is not None:
                if w.startswith("body="):
                    uit.append(("body", letterlijk(w[5:])))
                i = j
                continue
            w, j = waarde_van(args, i, ("--field", "-F"))
            if w is not None:
                if w.startswith("body="):
                    v = w[5:]
                    uit.append((v[1:], lees_bestand(v[1:], cwd, heredocs)) if v.startswith("@") else ("body", letterlijk(v)))
                i = j
                continue
            w, j = waarde_van(args, i, ("--input",))
            if w is not None:
                try:
                    data = json.loads(lees_bestand(w, cwd, heredocs))
                except ValueError as fout:
                    raise Onleesbaar(f"--input {w} is geen JSON") from fout
                if isinstance(data, dict) and isinstance(data.get("body"), str):
                    uit.append((w, data["body"]))
                i = j
                continue
        else:
            w, j = waarde_van(args, i, ("--body-file", "-F"))
            if w is not None:
                uit.append((w, lees_bestand(w, cwd, heredocs)))
                i = j
                continue
            w, j = waarde_van(args, i, ("--body", "-b"))
            if w is not None:
                uit.append(("--body", letterlijk(w)))
                i = j
                continue
        i += 1
    return uit


def schrijft_naar_github(command: str) -> bool:
    try:
        return op_commandopositie(command, GH_SCHRIJF)
    except Exception:  # herkenning faalt: dit is geen gh-schrijfcommando dat we kunnen zien
        return False


def beoordeel_commando(command: str, cwd: pathlib.Path) -> tuple[int, str]:
    """(0, "") om door te laten, (2, reden) om tegen te houden."""
    if not schrijft_naar_github(command):
        return 0, ""
    try:
        zonder, heredocs = heredoc_bestanden(command)
        lexer = shlex.shlex(zonder, posix=True, punctuation_chars=True)
        lexer.whitespace_split = True
        tokens = list(lexer)
        meldingen = []
        for aanroep, map_ in aanroepen(tokens, cwd):
            for naam, tekst in teksten_van(aanroep, map_, heredocs):
                meldingen += meldingen_in_tekst(tekst, naam)
    except Onleesbaar as fout:
        return 2, f"Kopcontrole (#602): de hook kan de tekst van dit gh-commando niet lezen: {fout}. {ADVIES}"
    except Exception as fout:  # noqa: BLE001  een fout na herkenning laat niets ongetoetst door
        return 2, f"Kopcontrole (#602): de hook liep op een fout ({type(fout).__name__}: {fout}). {ADVIES}"
    if meldingen:
        return 2, "Kopcontrole (#602): deze tekst draagt een zinkop.\n" + "\n".join(meldingen)
    return 0, ""


def beoordeel_hook(raw: str) -> tuple[int, str]:
    """De beslissing voor PreToolUse-invoer; onleesbare invoer gaat door."""
    try:
        data = json.loads(raw) if raw.strip() else {}
    except ValueError:
        return 0, ""
    if not isinstance(data, dict) or not isinstance(data.get("tool_input"), dict):
        return 0, ""
    tool, invoer = str(data.get("tool_name") or ""), data["tool_input"]
    if MCP_SCHRIJF.match(tool):
        body = invoer.get("body")
        meldingen = meldingen_in_tekst(body, "body") if isinstance(body, str) else []
        if meldingen:
            return 2, "Kopcontrole (#602): deze tekst draagt een zinkop.\n" + "\n".join(meldingen)
        return 0, ""
    command = invoer.get("command")
    if not isinstance(command, str):
        return 0, ""
    cwd = pathlib.Path(str(data.get("cwd") or pathlib.Path.cwd()))
    return beoordeel_commando(command, cwd)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Kopcontrole op GitHub-teksten.")
    parser.add_argument("--commando", help="toets dit shellcommando in plaats van hook-invoer op stdin")
    parser.add_argument("--cwd", default=".", help="map waartegen een relatief --body-file wordt gelezen")
    args = parser.parse_args(argv)
    if args.commando is not None:
        code, reden = beoordeel_commando(args.commando, pathlib.Path(args.cwd).resolve())
    else:
        code, reden = beoordeel_hook(sys.stdin.read())
    if reden:
        print(reden, file=sys.stderr)
    return code


if __name__ == "__main__":
    sys.exit(main())
