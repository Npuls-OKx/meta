#!/usr/bin/env python3
"""Kopcontrole op GitHub-teksten: een issue, comment of PR-beschrijving gaat alleen met labelkoppen naar GitHub.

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
import dataclasses
import json
import pathlib
import re
import shlex
import sys

HIER = pathlib.Path(__file__).resolve().parent
WORTEL = HIER.parent.parent
sys.path.insert(0, str(HIER))
sys.path.insert(0, str(WORTEL / "tools" / "scripts"))
try:
    from commandopositie import onvolledig, op_commandopositie
    from kopcontrole import meldingen_in_tekst
    IMPORTFOUT: Exception | None = None
except Exception as fout:  # noqa: BLE001  een kapotte module mag de poort niet openzetten; zie main
    IMPORTFOUT = fout

# Een globale vlag voor het subcommando: gh -R <repo> issue comment ...
GH_GLOBAAL = r"(?:(?:-R|--repo)(?:\s+|=)\S+\s+)?"
GH_SCHRIJF = re.compile(
    r"(?:\S*/)?gh\s+" + GH_GLOBAAL + r"(?:issue\s+(?:create|comment|edit|close)|pr\s+(?:create|edit|comment|review|close|merge)"
    r"|release\s+(?:create|edit)|api)\b"
)
# Ruwe herkenning voor een commando dat niet betrouwbaar te ontleden is (een aanhalingsteken dat niet sluit).
GH_RUW = re.compile(r"\bgh\s+" + GH_GLOBAAL + r"(?:issue|pr|release|api)\b")
# Per subcommando en actie: de vlaggen met letterlijke tekst en de vlaggen met een bestand.
VLAGGEN = {
    ("issue", "create"): (("--body", "-b"), ("--body-file", "-F")),
    ("issue", "comment"): (("--body", "-b"), ("--body-file", "-F")),
    ("issue", "edit"): (("--body", "-b"), ("--body-file", "-F")),
    ("issue", "close"): (("--comment", "-c"), ()),
    ("pr", "create"): (("--body", "-b"), ("--body-file", "-F")),
    ("pr", "edit"): (("--body", "-b"), ("--body-file", "-F")),
    ("pr", "comment"): (("--body", "-b"), ("--body-file", "-F")),
    ("pr", "review"): (("--body", "-b"), ("--body-file", "-F")),
    ("pr", "merge"): (("--body", "-b"), ("--body-file", "-F")),
    ("pr", "close"): (("--comment", "-c"), ()),
    ("release", "create"): (("--notes", "-n"), ("--notes-file", "-F")),
    ("release", "edit"): (("--notes", "-n"), ("--notes-file", "-F")),
}
# Elke GitHub-tool via MCP die een tekst in `body` meestuurt, ongeacht de server en zijn versie.
MCP_GITHUB = re.compile(r"^mcp__.*github.*__")
OPERATOREN = {"&&", "||", ";", "|", "&", "(", ")", ";;", "|&"}
HEREDOC = re.compile(r"<<-?\s*(['\"]?)(\w+)\1([^\n]*)\n(.*?)\n[ \t]*\2[ \t]*(?=\n|$)", re.S)
DOEL = re.compile(r"(>>|>|\btee\s+-a\s+|\btee\s+)\s*(\S+)")
# Een bestand dat in hetzelfde commando wordt geschreven, bestaat bij het toetsen nog in zijn oude vorm.
SCHRIJFDOEL = re.compile(r"(?:>>?|\btee\s+(?:-a\s+)?)\s*['\"]?([^\s'\";&|<>]+)")

ADVIES = (
    "Schrijf de tekst eerst naar een bestand en geef dat mee, bijvoorbeeld "
    "`gh issue comment <nr> --body-file <pad>`. Toets vooraf met "
    "`python3 tools/scripts/kopcontrole.py --tekst <pad>`."
)


class Onleesbaar(Exception):
    """Het commando schrijft naar GitHub, maar de tekst is niet te lezen."""


@dataclasses.dataclass
class Bronnen:
    """Wat het commando zelf aan bestanden schrijft: via een heredoc (leesbaar) of anders (onleesbaar)."""
    heredocs: dict[str, str]
    geschreven: set[str]


def heredoc_bestanden(command: str) -> tuple[str, dict[str, str]]:
    """Het commando zonder heredoc-inhoud, en per doelbestand de tekst die een heredoc erin schrijft."""
    bestanden: dict[str, str] = {}

    def vervang(m: re.Match[str]) -> str:
        begin = command.rfind("\n", 0, m.start()) + 1
        regel = command[begin:m.start()] + m.group(3)
        doel = DOEL.search(regel)
        if doel and doel.group(1).strip() in (">", "tee"):
            bestanden[doel.group(2).strip("'\"")] = m.group(4) + "\n"
        return "<<" + m.group(2) + m.group(3)

    return HEREDOC.sub(vervang, command), bestanden


def lees_bestand(pad: str, cwd: pathlib.Path, bronnen: Bronnen) -> str:
    if pad in ("-", "/dev/stdin"):
        raise Onleesbaar("de tekst komt van stdin")
    if pad in bronnen.heredocs:
        return bronnen.heredocs[pad]
    if pad in bronnen.geschreven:
        raise Onleesbaar(f"het bestand {pad} wordt in hetzelfde commando geschreven")
    bestand = pathlib.Path(pad).expanduser()
    bestand = bestand if bestand.is_absolute() else cwd / bestand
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
    begin, overslaan = True, 0
    for i, tok in enumerate(tokens):
        if tok in OPERATOREN:
            huidig, begin = None, True
            continue
        if begin and tok == "cd" and i + 1 < len(tokens) and tokens[i + 1] not in OPERATOREN:
            doel = pathlib.Path(tokens[i + 1]).expanduser()
            cwd = doel if doel.is_absolute() else cwd / doel
        begin = False
        if tok == "gh" or tok.endswith("/gh"):
            j = i + 1
            while j < len(tokens) and (tokens[j] in ("-R", "--repo") or tokens[j].startswith("--repo=")):
                j += 1 if "=" in tokens[j] else 2
            if j < len(tokens) and tokens[j] in ("issue", "pr", "api", "release"):
                huidig = ["gh"]
                uit.append((huidig, cwd))
                overslaan = j
                continue
        if huidig is not None and i >= overslaan:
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


def teksten_van(aanroep: list[str], cwd: pathlib.Path, bronnen: Bronnen) -> list[tuple[str, str]]:
    """De teksten (naam, inhoud) die een gh-aanroep naar GitHub stuurt."""
    sub = aanroep[1]
    actie = aanroep[2] if len(aanroep) > 2 else ""
    args = aanroep[2:] if sub == "api" else aanroep[3:]
    if sub != "api" and (sub, actie) not in VLAGGEN:
        return []
    tekstvlaggen, bestandvlaggen = VLAGGEN.get((sub, actie), ((), ()))
    uit, i = [], 0
    while i < len(args):
        if sub == "api":
            w, j = waarde_van(args, i, ("--raw-field", "-f"))
            if w is not None:
                if w.startswith("body="):
                    uit.append(("body", letterlijk(w[5:])))
                elif w.startswith("query=") and "mutation" in w:
                    raise Onleesbaar("een GraphQL-mutatie; gebruik gh issue of gh pr met --body-file")
                i = j
                continue
            w, j = waarde_van(args, i, ("--field", "-F"))
            if w is not None:
                if w.startswith("query=") and "mutation" in w:
                    raise Onleesbaar("een GraphQL-mutatie; gebruik gh issue of gh pr met --body-file")
                if w.startswith("body="):
                    v = w[5:]
                    uit.append((v[1:], lees_bestand(v[1:], cwd, bronnen)) if v.startswith("@") else ("body", letterlijk(v)))
                i = j
                continue
            w, j = waarde_van(args, i, ("--input",))
            if w is not None:
                try:
                    data = json.loads(lees_bestand(w, cwd, bronnen))
                except ValueError as fout:
                    raise Onleesbaar(f"--input {w} is geen JSON") from fout
                if isinstance(data, dict) and isinstance(data.get("body"), str):
                    uit.append((w, data["body"]))
                i = j
                continue
        else:
            w, j = waarde_van(args, i, bestandvlaggen) if bestandvlaggen else (None, i)
            if w is not None:
                uit.append((w, lees_bestand(w, cwd, bronnen)))
                i = j
                continue
            w, j = waarde_van(args, i, tekstvlaggen)
            if w is not None:
                uit.append((tekstvlaggen[0], letterlijk(w)))
                i = j
                continue
        i += 1
    return uit


def schrijft_naar_github(command: str) -> bool:
    """Waar bij een gh-schrijfcommando op een commandopositie, of bij een onleesbare regel met gh erin."""
    try:
        if op_commandopositie(command, GH_SCHRIJF):
            return True
        return onvolledig(command) and bool(GH_RUW.search(command))
    except Exception:  # noqa: BLE001  herkenning faalt: alleen tegenhouden als er gh in staat
        return bool(GH_RUW.search(command))


def beoordeel_commando(command: str, cwd: pathlib.Path) -> tuple[int, str]:
    """(0, "") om door te laten, (2, reden) om tegen te houden."""
    if not schrijft_naar_github(command):
        return 0, ""
    try:
        zonder, heredocs = heredoc_bestanden(command)
        bronnen = Bronnen(heredocs, {m.group(1) for m in SCHRIJFDOEL.finditer(zonder)} - set(heredocs))
        lexer = shlex.shlex(zonder, posix=True, punctuation_chars=True)
        lexer.whitespace_split = True
        tokens = list(lexer)
        meldingen = []
        for aanroep, map_ in aanroepen(tokens, cwd):
            for naam, tekst in teksten_van(aanroep, map_, bronnen):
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
    if MCP_GITHUB.match(tool):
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
    invoer = args.commando if args.commando is not None else sys.stdin.read()
    try:
        if IMPORTFOUT is not None:
            raise IMPORTFOUT
        if args.commando is not None:
            code, reden = beoordeel_commando(invoer, pathlib.Path(args.cwd).resolve())
        else:
            code, reden = beoordeel_hook(invoer)
    except Exception as fout:  # noqa: BLE001  een fout opent de poort alleen voor wat niet naar GitHub gaat
        naar_github = GH_RUW.search(invoer) or re.search(r"mcp__[^\"]*github", invoer)
        code = 2 if naar_github else 0
        reden = f"Kopcontrole (#602): de hook liep op een fout ({type(fout).__name__}: {fout}). {ADVIES}" if code else ""
    if reden:
        print(reden, file=sys.stderr)
    return code


if __name__ == "__main__":
    sys.exit(main())
