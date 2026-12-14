#!/usr/bin/env python3
"""Vergrendelde testgevallen: de koppeling tussen een issue en de testgevallen die zijn criteria toetsen.

Eindstand (issue #613): de lokale aftekening slaagt alleen als precies de testgevallen slagen die
een teamlid met schrijfrechten heeft goedgekeurd. Een issue noemt zijn testbestanden op een vaste
regel, `Testgevallen: tools/tests/test_<naam>.py, ...`. Het akkoord is een comment
`Testgevallen goedgekeurd: <hash>`, met de vingerafdruk van die regel en de bestanden.

Gebruik:
  python3 tools/scripts/testgevallen.py --vingerafdruk [--branch <naam>]
      toont de vingerafdruk, de regel om te plakken en de uitslag van de set
"""
from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import re
import subprocess
import sys
from typing import Callable

WORTEL = pathlib.Path(__file__).resolve().parent.parent.parent
TESTPAD = re.compile(r"^tools/tests/test_\w+\.py$")
REGEL = re.compile(r"^[ \t]*Testgevallen:[ \t]*(.*)$", re.M)
BRANCHNUMMER = re.compile(r"^(\d+)-")
SLUITWOORD = re.compile(r"\b(?:close[sd]?|fix(?:e[sd])?|resolve[sd]?)\s+#(\d+)\b", re.I)
Runner = Callable[..., "tuple[int, str]"]


def run(cmd: list[str], cwd: pathlib.Path | str | None = None) -> tuple[int, str]:
    try:
        uit = subprocess.run(cmd, cwd=cwd or WORTEL, capture_output=True, text=True)
    except FileNotFoundError:
        return 127, f"commando niet gevonden: {cmd[0]}"
    return uit.returncode, (uit.stdout + uit.stderr).strip()


def issues_uit(branch: str, pr_body: str | None) -> list[int]:
    """De vereniging van het branchnummer en alle sluitwoorden in de pull request."""
    nummers = {int(n) for n in SLUITWOORD.findall(pr_body or "")}
    m = BRANCHNUMMER.match(branch or "")
    if m:
        nummers.add(int(m.group(1)))
    return sorted(nummers)


def regel_uit(issuetekst: str) -> tuple[str, list[str]] | None:
    """De regel `Testgevallen:` en de paden erop, of None als die regel ontbreekt."""
    m = REGEL.search(issuetekst or "")
    if not m:
        return None
    paden = [p.strip("`'\" ") for p in re.split(r"[,\s]+", m.group(1)) if p.strip("`'\" ")]
    return m.group(0).strip(), paden


def vingerafdruk(regel: str, inhoud: dict[str, bytes]) -> str:
    """sha256 over de regel, de gesorteerde paden en hun inhoud, met LF-regeleinden."""
    h = hashlib.sha256()
    h.update(regel.strip().encode("utf-8") + b"\0")
    for pad in sorted(inhoud):
        h.update(pad.encode("utf-8") + b"\0" + inhoud[pad].replace(b"\r\n", b"\n") + b"\0")
    return h.hexdigest()


def draai_commando(pad: str) -> list[str]:
    """Elk vergrendeld bestand draait in een eigen proces."""
    return [sys.executable, "-m", "unittest", "-v", pad]


def lees_bestanden(map_: pathlib.Path, paden: list[str]) -> dict[str, bytes]:
    return {p: (map_ / p).read_bytes() for p in paden if (map_ / p).is_file()}


def haal_issuetekst(nummer: int, run: Runner) -> str | None:
    code, uit = run(["gh", "issue", "view", str(nummer), "--json", "body"])
    return json.loads(uit)["body"] if code == 0 else None


def toon_vingerafdruk(branch: str, map_: pathlib.Path, run: Runner, schrijf: Callable[[str], None]) -> int:
    """Toont per issue de hash, de regel om te plakken en de uitslag van elk bestand."""
    code, pr = run(["gh", "pr", "view", branch, "--json", "body"])
    pr_body = json.loads(pr)["body"] if code == 0 else None
    issues = issues_uit(branch, pr_body)
    if not issues:
        schrijf(f"Geen issue af te leiden uit branch {branch!r} of een pull request.")
        return 1
    for nummer in issues:
        tekst = haal_issuetekst(nummer, run)
        gevonden = regel_uit(tekst) if tekst is not None else None
        if not gevonden or not gevonden[1]:
            schrijf(f"#{nummer}: geen regel 'Testgevallen:' met een testbestand.")
            continue
        regel, paden = gevonden
        inhoud = lees_bestanden(map_, paden)
        schrijf(f"#{nummer}: {regel}")
        for pad in paden:
            if pad not in inhoud:
                schrijf(f"  {pad}: ontbreekt")
                continue
            c, _ = run(draai_commando(pad), cwd=map_)
            schrijf(f"  {pad}: {'groen' if c == 0 else 'rood'}")
        schrijf(f"Plak door een teamlid als comment in #{nummer}:")
        schrijf(f"Testgevallen goedgekeurd: {vingerafdruk(regel, inhoud)}")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Vergrendelde testgevallen van een issue.")
    parser.add_argument("--vingerafdruk", action="store_true", help="hash, regel en uitslag tonen")
    parser.add_argument("--branch", help="branchnaam; standaard de huidige branch")
    parser.add_argument("--map", default=str(WORTEL), help="map met de bestanden, bijvoorbeeld een kopie van de commit")
    args = parser.parse_args(argv)
    map_ = pathlib.Path(args.map)
    branch = args.branch or run(["git", "rev-parse", "--abbrev-ref", "HEAD"], cwd=map_)[1]
    if args.vingerafdruk:
        return toon_vingerafdruk(branch, map_, run, print)
    parser.error("nog niet beschikbaar: de controle volgt in stap 2 van issue #613")
    return 2


if __name__ == "__main__":
    sys.exit(main())
