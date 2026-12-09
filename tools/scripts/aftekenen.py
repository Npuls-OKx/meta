#!/usr/bin/env python3
"""Lokale aftekening: de maker draait de controles zelf en zet bij succes een status op de commit.

Eindstand: een pull request toont de status `lokale-aftekening` op zijn laatste commit, en die
status staat er alleen als de vaste set controles op die commit slaagde. De controles draaien in
de dev-container, niet in GitHub Actions (besluit opdrachtgever, 9 december 2026, issue #602).

De set:
1. validate-docs.py op de markdown die sinds het afsplitspunt met de ref is gewijzigd;
2. kopcontrole.py --tegen <ref>: de koppen die op deze tak nieuw zijn;
3. python3 -m unittest discover -s tools/tests.

Voorwaarden voor de status: de gevolgde bestanden zijn gecommit, en de commit is gepusht.
Slaagt alles, dan zet `gh api repos/{owner}/{repo}/statuses/<sha>` de status `success`.
Faalt iets, dan komt er geen status. Een status zetten vraagt schrijfrechten op de repository;
bij een externe bijdrage draait de reviewer dit script.

Gebruik:
  python3 tools/scripts/aftekenen.py              controles draaien en aftekenen
  python3 tools/scripts/aftekenen.py --droog      alleen de controles, ook met werk dat nog niet gecommit is
  python3 tools/scripts/aftekenen.py --tegen origin/main

Exitcodes: 0 = afgetekend (of bij --droog: alle controles geslaagd), 1 = niet afgetekend.
"""
from __future__ import annotations

import argparse
import pathlib
import subprocess
import sys
from typing import Callable

CONTEXT = "lokale-aftekening"
WORTEL = pathlib.Path(__file__).resolve().parent.parent.parent
Runner = Callable[[list[str]], "tuple[int, str]"]


def run(cmd: list[str]) -> tuple[int, str]:
    """Draai een commando in de wortel van de repository en geef code en uitvoer terug."""
    resultaat = subprocess.run(cmd, cwd=WORTEL, capture_output=True, text=True)
    uitvoer = (resultaat.stdout + resultaat.stderr).strip()
    return resultaat.returncode, uitvoer


def controles(tegen: str, markdown: list[str]) -> list[tuple[str, list[str]]]:
    """De vaste set controles, met naam en commando."""
    set_: list[tuple[str, list[str]]] = []
    if markdown:
        set_.append(("validate-docs", [sys.executable, "tools/scripts/validate-docs.py", *markdown]))
    set_.append(("kopcontrole", [sys.executable, "tools/scripts/kopcontrole.py", "--tegen", tegen]))
    set_.append(("unittest", [sys.executable, "-m", "unittest", "discover", "-s", "tools/tests", "-q"]))
    return set_


def aftekenen(tegen: str, droog: bool, run: Runner = run, schrijf: Callable[[str], None] = print) -> int:
    if not droog:
        code, uit = run(["git", "status", "--porcelain", "--untracked-files=no"])
        if code != 0 or uit:
            schrijf("Niet afgetekend: er staan wijzigingen die nog niet gecommit zijn.")
            return 1
        _, head = run(["git", "rev-parse", "HEAD"])
        code, upstream = run(["git", "rev-parse", "@{upstream}"])
        if code != 0 or upstream != head:
            schrijf("Niet afgetekend: de commit staat nog niet op GitHub. Push eerst.")
            return 1

    code, basis = run(["git", "merge-base", tegen, "HEAD"])
    if code != 0:
        schrijf(f"Niet afgetekend: geen afsplitspunt met {tegen} gevonden.")
        return 1
    _, gewijzigd = run(["git", "diff", "--name-only", "--diff-filter=d", basis, "--", "*.md"])
    markdown = [p for p in gewijzigd.splitlines() if p]

    gefaald = []
    for naam, cmd in controles(tegen, markdown):
        code, uit = run(cmd)
        schrijf(f"{naam}: {'geslaagd' if code == 0 else 'gefaald'}")
        if code != 0:
            schrijf(uit)
            gefaald.append(naam)
    if gefaald:
        schrijf(f"Niet afgetekend: {', '.join(gefaald)} gefaald.")
        return 1
    if droog:
        schrijf("Alle controles geslaagd (droog: geen status gezet).")
        return 0

    namen = ", ".join(n for n, _ in controles(tegen, markdown))
    code, uit = run([
        "gh", "api", "-X", "POST", f"repos/{{owner}}/{{repo}}/statuses/{head}",
        "-f", "state=success", "-f", f"context={CONTEXT}",
        "-f", f"description=Lokaal geslaagd: {namen}",
    ])
    if code != 0:
        schrijf(f"Controles geslaagd, maar de status kon niet gezet worden: {uit}")
        return 1
    schrijf(f"Afgetekend: status {CONTEXT} op {head[:12]}.")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Lokale aftekening van een commit.")
    parser.add_argument("--tegen", default="origin/dev", help="ref waartegen gewijzigde bestanden en koppen tellen")
    parser.add_argument("--droog", action="store_true", help="alleen de controles draaien, geen status zetten")
    args = parser.parse_args(argv)
    return aftekenen(args.tegen, args.droog)


if __name__ == "__main__":
    sys.exit(main())
