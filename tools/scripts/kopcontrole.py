#!/usr/bin/env python3
"""Kopcontrole: een kop is een label en geen zin (.agents/rules/schrijfstijl.md).

Eindstand: elke kop die een agent of een mens toevoegt, is een label van een tot vier woorden, hooguit zes,
zonder vraagwoord, persoonsvorm of andere zinsopening. De woordkeus is vrij; deze controle
toetst alleen de eindstand (issue #602).

Gebruik:
  python3 tools/scripts/kopcontrole.py --tegen origin/dev   koppen die op deze branch nieuw zijn
  python3 tools/scripts/kopcontrole.py --tekst body.md      alle koppen in een losse tekst
  python3 tools/scripts/kopcontrole.py --tekst -            idem, van stdin

Met --tegen telt alleen een kop die er op het afsplitspunt (merge-base) met de ref nog niet was, in elk
gewijzigd .md-bestand, ook een gegenereerd document. Een verplaatst bestand wordt vergeleken
met zijn oude pad. Een bestaande zinkop blokkeert zo niemand; hij gaat mee zodra iemand hem
wijzigt.

Exitcodes: 0 = schoon, 1 = meldingen, 2 = gebruiksfout.
"""
from __future__ import annotations

import argparse
import collections
import json
import pathlib
import re
import subprocess
import sys

MAX_WOORDEN = 6

KOP = re.compile(r"^(#{1,6})\s+(.+?)\s*#*\s*$")
FENCE = re.compile(r"^\s*(```|~~~)")
NUMMERING = re.compile(r"^\s*\d+(\.\d+)*\.?\s+")
# Een beeldkop opent met de code van een beeld, zoals F4-07 of LR1-03, gevolgd door de naam van de
# processtap uit de regeltabel. Die naam is een gegeven en wordt getoetst bij de review van de
# regeltabel; de kopcontrole slaat een beeldkop daarom over (#607). Een beeld van een variant draagt de
# letter van zijn vorm voor het volgnummer, zoals F6-C02 of F4-D01 (#610).
BEELDCODE = re.compile(r"^[A-Z]{1,3}\d*-[A-Z]?\d+[a-z]?\b")
LINK = re.compile(r"\[([^\]]*)\]\([^)]*\)")
OPMAAK = re.compile(r"[`*_\[\]]")

# (?![\w-]): "Wanneer-regel" en "Wat-als-scenario" zijn samenstellingen en blijven labels.
VRAAGWOORD = re.compile(r"^(wat|hoe|hoeveel|waarom|wanneer|waar|wie|welke|welk)(?![\w-])", re.I)
PERSOONSVORM = re.compile(
    r"^(dit|dat|deze|die|er|het|zo)\s+(is|zijn|was|waren|staat|staan|hoort|horen|werkt|werken|gaat|gaan|"
    r"komt|komen|doet|doen|heeft|hebben|kan|kunnen|moet|moeten|wordt|worden)\b",
    re.I,
)
# "Zo lees je een beeld", "Zo werkt het": zo met een werkwoord erachter opent een zin.
ZO = re.compile(r"^zo\s+[a-z]+", re.I)
# "Lees je dit eerst": een werkwoord met het onderwerp erachter is een vraag of een zin.
# Een voorzetsel met een voornaamwoord ("Met je eigen data", "Voor u") is wel een label.
VOORZETSEL = r"(?!(?:met|voor|van|aan|bij|naar|over|door|om|op|uit|zonder|tot|in|na|onder|tegen|tussen|vanaf)\s)"
INVERSIE = re.compile(r"^" + VOORZETSEL + r"[a-z]+\s+(je|jij|we|wij|u|ze|zij)\b", re.I)

# "De systemen en wat zij doen": een vraagwoord met een onderwerp erachter is een bijzin.
BIJZIN = re.compile(r"\b(wat|hoe|waarom|wanneer|waar)\s+(ik|je|jij|we|wij|ze|zij|hij|u|het|er|dit|dat)\b", re.I)

# Een kop die langer is omdat het label anders niet dekt, staat hier met de reden erbij.
UITZONDERINGEN: dict[str, str] = {}


def kaal(tekst: str) -> str:
    """De kop zonder nummering en opmaak."""
    t = OPMAAK.sub("", LINK.sub(r"\1", NUMMERING.sub("", tekst))).strip()
    return t


def kopprobleem(tekst: str) -> str | None:
    """De reden waarom een kop een zin is, of None als hij een label is."""
    if BEELDCODE.match(OPMAAK.sub("", NUMMERING.sub("", tekst)).strip()):
        return None
    k = kaal(tekst)
    if k in UITZONDERINGEN:
        return None
    if k.endswith("?"):
        return "is een vraag"
    if VRAAGWOORD.match(k):
        return "opent met een vraagwoord"
    if PERSOONSVORM.match(k):
        return "opent met een persoonsvorm"
    if ZO.match(k):
        return "opent met 'zo' en een werkwoord"
    if INVERSIE.match(k):
        return "opent met een werkwoord en het onderwerp erachter"
    if BIJZIN.search(k):
        return "bevat een bijzin"
    woorden = [w for w in k.split() if re.search(r"\w", w)]
    if len(woorden) > MAX_WOORDEN:
        return f"telt {len(woorden)} woorden; de maat is een tot vier, hooguit {MAX_WOORDEN}"
    return None


def koppen(tekst: str) -> list[tuple[int, str]]:
    """De koppen in een markdowntekst met hun regelnummer; codeblokken tellen niet."""
    uit, in_blok = [], False
    for nr, regel in enumerate(tekst.splitlines(), 1):
        if FENCE.match(regel):
            in_blok = not in_blok
            continue
        if in_blok:
            continue
        m = KOP.match(regel)
        if m:
            uit.append((nr, m.group(2)))
    return uit


def meldingen_in_tekst(tekst: str, naam: str = "tekst") -> list[str]:
    """Een melding per kop die een zin is."""
    return [f"{naam}:{nr}: kop {kop!r} {reden}; een kop is een label"
            for nr, kop in koppen(tekst) if (reden := kopprobleem(kop))]


def git(cwd: pathlib.Path, *args: str) -> str:
    return subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True, check=True).stdout


def externe_skills(wortel: pathlib.Path) -> tuple[str, ...]:
    """Gevendorde skills worden niet bewerkt en niet getoetst (zie .agents/README.md)."""
    try:
        manifest = json.loads((wortel / ".agents" / "skills.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return ()
    skills = manifest.get("skills", [])
    items = skills if isinstance(skills, list) else [dict(naam=k, **v) for k, v in skills.items()]
    return tuple(f".agents/skills/{i.get('naam') or i.get('name')}/" for i in items if i.get("type") == "extern")


def gewijzigde_markdown(cwd: pathlib.Path, basis: str) -> list[tuple[str | None, str]]:
    """Paren (oud pad op de basis, huidig pad) voor elk gewijzigd of nieuw .md-bestand."""
    paren: list[tuple[str | None, str]] = []
    # -z: paden met tekens buiten ASCII komen letterlijk terug, zonder aanhalingstekens en octale codes.
    velden = git(cwd, "diff", "--name-status", "-z", "-M", basis).split("\0")
    i = 0
    while i < len(velden) and velden[i]:
        status = velden[i]
        if status.startswith(("R", "C")):
            paren.append((velden[i + 1], velden[i + 2]))
            i += 3
            continue
        if status.startswith("A"):
            paren.append((None, velden[i + 1]))
        elif not status.startswith("D"):
            paren.append((velden[i + 1], velden[i + 1]))
        i += 2
    for pad in git(cwd, "ls-files", "-z", "--others", "--exclude-standard").split("\0"):
        if pad and not pad.startswith(".claude/worktrees/"):
            paren.append((None, pad))
    extern = externe_skills(cwd)
    return [(o, n) for o, n in paren if n.endswith(".md") and not n.startswith(extern)]


def meldingen_tegen(ref: str, cwd: pathlib.Path) -> list[str]:
    """Meldingen voor de koppen die sinds het afsplitspunt met ref zijn toegevoegd of gewijzigd."""
    basis = git(cwd, "merge-base", ref, "HEAD").strip()
    uit = []
    for oud, nieuw in gewijzigde_markdown(cwd, basis):
        pad = cwd / nieuw
        if not pad.is_file():
            continue
        oude_tekst = ""
        if oud:
            try:
                oude_tekst = git(cwd, "show", f"{basis}:{oud}")
            except subprocess.CalledProcessError:
                oude_tekst = ""
        bestaand = collections.Counter(k for _, k in koppen(oude_tekst))
        for nr, kop in koppen(pad.read_text(encoding="utf-8")):
            if bestaand[kop] > 0:
                bestaand[kop] -= 1
                continue
            reden = kopprobleem(kop)
            if reden:
                uit.append(f"{nieuw}:{nr}: kop {kop!r} {reden}; een kop is een label")
    return uit


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Kopcontrole: een kop is een label en geen zin.")
    groep = parser.add_mutually_exclusive_group(required=True)
    groep.add_argument("--tegen", metavar="REF", help="toets de koppen die sinds het afsplitspunt met REF nieuw zijn")
    groep.add_argument("--tekst", metavar="BESTAND", help="toets alle koppen in een bestand, of - voor stdin")
    args = parser.parse_args(argv)
    if args.tekst:
        if args.tekst == "-":
            meldingen = meldingen_in_tekst(sys.stdin.read(), "stdin")
        else:
            pad = pathlib.Path(args.tekst)
            if not pad.is_file():
                print(f"bestand niet gevonden: {pad}", file=sys.stderr)
                return 2
            meldingen = meldingen_in_tekst(pad.read_text(encoding="utf-8"), str(pad))
    else:
        try:
            wortel = pathlib.Path(git(pathlib.Path.cwd(), "rev-parse", "--show-toplevel").strip())
            meldingen = meldingen_tegen(args.tegen, wortel)
        except subprocess.CalledProcessError as fout:
            print(f"git faalde: {fout.stderr.strip()}", file=sys.stderr)
            return 2
    for m in meldingen:
        print(m)
    print(f"kopcontrole: {len(meldingen)} meldingen.")
    return 1 if meldingen else 0


if __name__ == "__main__":
    sys.exit(main())
