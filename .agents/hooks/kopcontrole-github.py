#!/usr/bin/env python3
"""Kopcontrole op GitHub-teksten: een issue, comment of PR-beschrijving gaat alleen met labelkoppen naar GitHub.

Eindstand: elke tekst die een agent naar GitHub stuurt, draagt alleen labelkoppen
(.agents/rules/schrijfstijl.md). De toets zelf staat in tools/scripts/kopcontrole.py;
de tekst uit het commando of de tool-aanroep komt uit githubtekst.py, gedeeld met
aftekening-poort.py (issue #602, #613).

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
import sys

HIER = pathlib.Path(__file__).resolve().parent
WORTEL = HIER.parent.parent
sys.path.insert(0, str(HIER))
sys.path.insert(0, str(WORTEL / "tools" / "scripts"))
try:
    from commandopositie import onvolledig, op_commandopositie
    from githubtekst import GH_GLOBAAL, GH_RUW, Onleesbaar, teksten_uit_commando, teksten_uit_mcp
    from kopcontrole import meldingen_in_tekst
    IMPORTFOUT: Exception | None = None
except Exception as fout:  # noqa: BLE001  een kapotte module mag de poort niet openzetten; zie main
    IMPORTFOUT = fout
    GH_GLOBAAL = r"(?:(?:-R|--repo)(?:\s+|=)\S+\s+)?"
    GH_RUW = re.compile(r"\bgh\s+" + GH_GLOBAAL + r"(?:issue|pr|release|api)\b")

GH_SCHRIJF = re.compile(
    r"(?:\S*/)?gh\s+" + GH_GLOBAAL + r"(?:issue\s+(?:create|comment|edit|close)|pr\s+(?:create|edit|comment|review|close|merge)"
    r"|release\s+(?:create|edit)|api)\b"
)
# Elke GitHub-tool via MCP die een tekst in `body` meestuurt, ongeacht de server en zijn versie.
MCP_GITHUB = re.compile(r"^mcp__.*github.*__")

ADVIES = (
    "Schrijf de tekst eerst naar een bestand en geef dat mee, bijvoorbeeld "
    "`gh issue comment <nr> --body-file <pad>`. Toets vooraf met "
    "`python3 tools/scripts/kopcontrole.py --tekst <pad>`."
)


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
        meldingen = []
        for naam, tekst in teksten_uit_commando(command, cwd):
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
        meldingen = [m for naam, tekst in teksten_uit_mcp(invoer) for m in meldingen_in_tekst(tekst, naam)]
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
