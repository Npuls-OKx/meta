#!/usr/bin/env python3
"""Lokale aftekening: de maker draait de controles zelf en zet bij succes een status op de commit.

Eindstand: een pull request toont de status `lokale-aftekening` op zijn laatste commit, en die
status staat er alleen als de vaste set controles op die commit slaagde. De controles draaien in
de dev-container (besluit opdrachtgever, 9 december 2026, issue #602).

De set:
1. validate-docs.py op de markdown die sinds het afsplitspunt (merge-base) met de ref is gewijzigd;
2. kopcontrole.py --tegen <ref>: de koppen die op deze branch nieuw zijn;
3. python3 -m unittest discover -s tools/tests.

Voorwaarden voor de status: de gevolgde bestanden zijn gecommit, en de commit staat op GitHub.
De set draait dan in een tijdelijke kopie van de commit (git worktree), zodat een bestand dat
niet gecommit is de uitkomst niet kan kleuren. Slaagt alles, dan zet `gh api repos/{owner}/{repo}/statuses/<sha>` de status `success`.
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
import tempfile
from typing import Callable

CONTEXT = "lokale-aftekening"
WORTEL = pathlib.Path(__file__).resolve().parent.parent.parent
Runner = Callable[..., "tuple[int, str]"]


def run(cmd: list[str], cwd: pathlib.Path | str | None = None) -> tuple[int, str]:
    """Draai een commando (standaard in de wortel van de repository) en geef code en uitvoer terug."""
    try:
        resultaat = subprocess.run(cmd, cwd=cwd or WORTEL, capture_output=True, text=True)
    except FileNotFoundError:
        return 127, f"commando niet gevonden: {cmd[0]}"
    return resultaat.returncode, (resultaat.stdout + resultaat.stderr).strip()


def controles(tegen: str, markdown: list[str]) -> list[tuple[str, list[str]]]:
    """De vaste set controles, met naam en commando, te draaien vanuit de wortel van de kopie."""
    set_: list[tuple[str, list[str]]] = []
    if markdown:
        set_.append(("validate-docs", [sys.executable, "tools/scripts/validate-docs.py", *markdown]))
    set_.append(("kopcontrole", [sys.executable, "tools/scripts/kopcontrole.py", "--tegen", tegen]))
    set_.append(("unittest", [sys.executable, "-m", "unittest", "discover", "-s", "tools/tests", "-q"]))
    return set_


def draai_set(tegen: str, map_: pathlib.Path | str, run: Runner, schrijf: Callable[[str], None]) -> list[str] | None:
    """Draai de set in map_; geef de namen van gefaalde controles, of None als de set niet kon starten."""
    code, basis = run(["git", "merge-base", tegen, "HEAD"], cwd=map_)
    if code != 0:
        schrijf(f"Niet afgetekend: geen afsplitspunt met {tegen} gevonden. {basis}")
        return None
    code, gewijzigd = run(["git", "diff", "--name-only", "-z", "--diff-filter=d", basis, "--", "*.md"], cwd=map_)
    if code != 0:
        schrijf(f"Niet afgetekend: de lijst gewijzigde markdown is niet op te halen. {gewijzigd}")
        return None
    markdown = [p for p in gewijzigd.split("\0") if p]
    gefaald = []
    for naam, cmd in controles(tegen, markdown):
        code, uit = run(cmd, cwd=map_)
        schrijf(f"{naam}: {'geslaagd' if code == 0 else 'gefaald'}")
        if code != 0:
            schrijf(uit)
            gefaald.append(naam)
    return gefaald


def aftekenen(tegen: str, droog: bool, run: Runner = run, schrijf: Callable[[str], None] = print) -> int:
    if droog:
        gefaald = draai_set(tegen, WORTEL, run, schrijf)
        if gefaald is None or gefaald:
            schrijf(f"Niet geslaagd: {', '.join(gefaald or ['voorbereiding'])}.")
            return 1
        schrijf("Alle controles geslaagd (droog: geen status gezet).")
        return 0

    code, uit = run(["git", "status", "--porcelain", "--untracked-files=no"])
    if code != 0 or uit:
        schrijf("Niet afgetekend: er staan wijzigingen die nog niet gecommit zijn.")
        return 1
    code, head = run(["git", "rev-parse", "HEAD"])
    if code != 0:
        schrijf(f"Niet afgetekend: de commit is niet te bepalen. {head}")
        return 1
    code, op_github = run(["git", "branch", "-r", "--contains", head])
    if code != 0 or not op_github.strip():
        schrijf("Niet afgetekend: de commit staat nog niet op GitHub. Push eerst.")
        return 1

    kopie = tempfile.mkdtemp(prefix="aftekenen-")
    code, uit = run(["git", "worktree", "add", "--detach", kopie, head])
    if code != 0:
        schrijf(f"Niet afgetekend: de kopie van de commit is niet te maken. {uit}")
        return 1
    try:
        gefaald = draai_set(tegen, kopie, run, schrijf)
    finally:
        run(["git", "worktree", "remove", "--force", kopie])
    if gefaald is None:
        return 1
    if gefaald:
        schrijf(f"Niet afgetekend: {', '.join(gefaald)} gefaald.")
        return 1

    code, uit = run([
        "gh", "api", "-X", "POST", f"repos/{{owner}}/{{repo}}/statuses/{head}",
        "-f", "state=success", "-f", f"context={CONTEXT}",
        "-f", "description=Lokaal geslaagd: validate-docs, kopcontrole, unittest",
    ])
    if code != 0:
        schrijf(f"Controles geslaagd, maar de status kon niet gezet worden: {uit}")
        return 1
    schrijf(f"Afgetekend: status {CONTEXT} op {head[:12]}.")
    return 0


def vingerafdruk(run: Runner = run, schrijf: Callable[[str], None] = print) -> int:
    """Toont per issue de vingerafdruk van de testgevallen, de regel om te plakken en de uitslag (#613)."""
    _, branch = run(["git", "rev-parse", "--abbrev-ref", "HEAD"])
    code, uit = run([sys.executable, str(WORTEL / "tools" / "scripts" / "testgevallen.py"),
                     "--vingerafdruk", "--branch", branch])
    schrijf(uit)
    return code


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Lokale aftekening van een commit.")
    parser.add_argument("--tegen", default="origin/dev", help="ref waartegen gewijzigde bestanden en koppen tellen")
    parser.add_argument("--droog", action="store_true", help="alleen de controles draaien in de werkmap, geen status zetten")
    parser.add_argument("--vingerafdruk", action="store_true",
                        help="vingerafdruk van de testgevallen van het issue tonen, met de regel om te plakken")
    args = parser.parse_args(argv)
    if args.vingerafdruk:
        return vingerafdruk()
    return aftekenen(args.tegen, args.droog)


if __name__ == "__main__":
    sys.exit(main())
