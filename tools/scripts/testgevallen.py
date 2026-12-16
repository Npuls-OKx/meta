#!/usr/bin/env python3
"""Poort op vergrendelde testgevallen (issue #613), met een lichte en een zware route (issue #614).

Een issue zonder regel `Eisen:` volgt de lichte route: de poort meldt `#<nr>: lichte route` en
slaat het issue over. Twee gevallen falen in stap 1, zodat de zware route niet stil wegvalt: een
regel die met `Eisen:` begint maar niet in het patroon past, en een eisenmap `eisen/<nr>-*/` in de
commit bij een issue zonder regel. Een vingerafdruk, tegenlezing of goedkeuring hoort bij de zware
route en vraagt de regel.

Per issue op de zware route toetst dit script vijf onderdelen, in deze volgorde:
1. de koppeling: de regel `Eisen: eisen/<nr>-<naam>/` in de issuetekst, de eisenmap met
   `bron/eisen.json` in de commit-kopie, en elk testbestand dat het eisenbestand noemt;
2. de criteria: de genummerde punten onder `## Acceptatiecriteria` zijn dezelfde als de criteria
   in het eisenbestand;
3. de keten: criterium, business, functioneel, technisch, testgeval, zonder gat;
4. het akkoord: twee tegenlezingen en een goedkeuring op de huidige vingerafdruk, in de comments
   van het issue, van logins met schrijfrechten;
5. de testuitslag: elk genoemd testbestand draait in een eigen proces en slaagt volledig.

Elke foutregel noemt het issue en de stap uit `okx-product-flow`: `stap 1` voor koppeling,
criteria, keten, akkoord en een GitHub die niet antwoordt, `stap 5` voor een testbestand dat niet
slaagt.

Gebruik:
  python3 tools/scripts/testgevallen.py --issue 613 --map <kopie>         de poort
  python3 tools/scripts/testgevallen.py --vingerafdruk --issue 613        hash en leesoverzicht
  python3 tools/scripts/testgevallen.py --tegenlezing <rol> --oordeel akkoord --issue 613
  python3 tools/scripts/testgevallen.py --akkoord --issue 613
  python3 -I tools/scripts/testgevallen.py --draai-testbestand tools/tests/test_x.py

Exitcodes: 0 = geslaagd, 1 = niet geslaagd.
"""
from __future__ import annotations

import argparse
import ast
import hashlib
import json
import pathlib
import re
import subprocess
import sys
from typing import Callable, Iterable

WORTEL = pathlib.Path(__file__).resolve().parent.parent.parent
SCRIPT = pathlib.Path(__file__).resolve()
Runner = Callable[..., "tuple[int, str]"]

EISENMAP_REGEL = re.compile(r"^Eisen: (eisen/\d+-[A-Za-z0-9-]+/)$")
# Een regel die op een koppeling lijkt: hoofdletters, markdown en onzichtbare tekens vooraan tellen mee.
EISEN_BEGIN = re.compile(r"^[\s>*_\-\u200b\u200c\u200d\ufeff]*eisen[\s*_]*[:\uff1a]", re.IGNORECASE)
HTML_COMMENTAAR = re.compile(r"<!--.*?-->", re.DOTALL)
CODEBLOK = re.compile(r"^ {0,3}(```|~~~).*?^ {0,3}\1[^\n]*$", re.DOTALL | re.MULTILINE)
LICHTE_ROUTE = "lichte route, geen eisenmap"
TESTBESTAND = re.compile(r"^tools/tests/test_\w+\.py$")
SLUITWOORD = re.compile(r"(?<![\w-])(?:close[sd]?|fix(?:e[sd])?|resolve[sd]?):?\s+#(\d+)(?!\w)", re.IGNORECASE)
BRANCHNUMMER = re.compile(r"^(\d+)-")
HASH = r"[0-9a-f]{64}"
TEGENLEZING = re.compile(rf"^Tegenlezing eisen, (?P<rol>[^:\n]+): (?P<oordeel>akkoord|afgekeurd) (?P<hash>{HASH})$")
GOEDKEURING = re.compile(rf"^Testgevallen goedgekeurd: (?P<hash>{HASH})$")
IDS_IN_DOCSTRING = re.compile(r"^\s*([A-Z]+-\d+(?:\s*,\s*[A-Z]+-\d+)*)\s*:")
LOGIN = re.compile(r"^[A-Za-z0-9](?:[A-Za-z0-9-]*[A-Za-z0-9])?$")
UITSLAG_MARKERING = "TESTGEVALLEN-UITSLAG "

LAGEN = {"criterium": 0, "business": 1, "functioneel": 2, "technisch": 3, "testgeval": 4}
WONT = "won't"
STAP_KOPPELING = 1
STAP_TESTUITSLAG = 5


def run(cmd: list[str], cwd: pathlib.Path | str | None = None) -> tuple[int, str]:
    """Draai een commando (standaard in de wortel van de repository) en geef code en uitvoer terug."""
    try:
        resultaat = subprocess.run([str(c) for c in cmd], cwd=cwd or WORTEL, capture_output=True, text=True)
    except FileNotFoundError:
        return 127, f"commando niet gevonden: {cmd[0]}"
    return resultaat.returncode, (resultaat.stdout + resultaat.stderr).strip()

def json_vooraan(uit: str):
    """Lees het JSON-deel aan het begin van de uitvoer; gh zet soms een tip (hint) op stderr erachter."""
    data, _ = json.JSONDecoder().raw_decode(uit.lstrip())
    return data



# ---------------------------------------------------------------- issue en eisenmap


def issues_uit(branch: str | None, pr_beschrijving: str | None) -> list[int]:
    """De issues van het werk: het nummer vooraan de branchnaam en elk issue achter een sluitwoord."""
    nummers = set()
    m = BRANCHNUMMER.match(branch or "")
    if m:
        nummers.add(int(m.group(1)))
    if pr_beschrijving:
        nummers.update(int(n) for n in SLUITWOORD.findall(pr_beschrijving))
    return sorted(nummers)


def zichtbare_tekst(issuetekst: str | None) -> str:
    """De issuetekst zonder HTML-commentaar en codeblokken: wat een lezer als tekst ziet."""
    return CODEBLOK.sub("", HTML_COMMENTAAR.sub("", issuetekst or ""))


def eisenmap_uit(issuetekst: str | None) -> str | None:
    """Het pad uit de eerste zichtbare regel die in haar geheel `Eisen: eisen/<nr>-<naam>/` is, anders None."""
    for regel in zichtbare_tekst(issuetekst).splitlines():
        m = EISENMAP_REGEL.match(regel.rstrip())
        if m:
            return m.group(1)
    return None


def eisenregels_buiten_patroon(issuetekst: str | None) -> list[str]:
    """Regels die met `Eisen:` beginnen en niet in het patroon passen."""
    return [r.strip() for r in zichtbare_tekst(issuetekst).splitlines()
            if EISEN_BEGIN.match(r) and not EISENMAP_REGEL.match(r.rstrip())]


def eisenmappen_van(map_: pathlib.Path, nummer: int) -> list[str]:
    """De mappen `eisen/<nr>-*/` van dit issue in de commit."""
    wortel = map_ / "eisen"
    if not wortel.is_dir():
        return []
    return sorted(f"eisen/{p.name}/" for p in wortel.glob(f"{nummer}-*") if p.is_dir())


def _schoon(tekst: str) -> str:
    """Zonder `**`, `*` en backticks, met de witruimte samengevoegd."""
    return " ".join(tekst.replace("**", "").replace("*", "").replace("`", "").split())


def criteria_uit(issuetekst: str | None) -> list[str]:
    """Per genummerd punt onder `## Acceptatiecriteria` de eerste regel, zonder markdown."""
    criteria: list[str] = []
    binnen = False
    for regel in (issuetekst or "").splitlines():
        if re.match(r"^#{1,6}\s", regel):
            binnen = re.match(r"^##\s+Acceptatiecriteria\s*$", regel.rstrip()) is not None
            continue
        if binnen:
            m = re.match(r"^ {0,3}\d+[.)]\s+(.*)$", regel)
            if m:
                criteria.append(_schoon(m.group(1)))
    return criteria


# ---------------------------------------------------------------- vingerafdruk


def genoemde_testbestanden(eisen: dict) -> list[str]:
    items = eisen.get("testgevallen") if isinstance(eisen, dict) else None
    return [i["bestand"] for i in items or [] if isinstance(i, dict) and isinstance(i.get("bestand"), str)]


def vingerafdruk(map_: pathlib.Path | str, eisenmap: str) -> str:
    """Sha256 over het eisenbestand en elk testbestand dat het noemt, op pad en inhoud, CRLF als LF.

    Elk bestand telt als pad en inhoud, elk met zijn lengte ervoor, zodat een verwisseling van
    inhoud of een verschoven grens tussen twee bestanden een andere waarde geeft.
    """
    map_ = pathlib.Path(map_)
    if not EISENMAP_REGEL.match(f"Eisen: {eisenmap}"):
        raise ValueError(f"eisenmap buiten het patroon: {eisenmap}")
    eisenbestand = f"{eisenmap}bron/eisen.json"
    eisen = json.loads((map_ / eisenbestand).read_text(encoding="utf-8"))
    paden = [eisenbestand]
    for pad in sorted(set(genoemde_testbestanden(eisen))):
        if not TESTBESTAND.match(pad):
            raise ValueError(f"testbestand buiten het patroon: {pad}")
        paden.append(pad)
    h = hashlib.sha256()
    for pad in paden:
        inhoud = (map_ / pad).read_bytes().replace(b"\r\n", b"\n")
        naam = pad.encode("utf-8")
        h.update(len(naam).to_bytes(8, "big") + naam + len(inhoud).to_bytes(8, "big") + inhoud)
    return h.hexdigest()


# ---------------------------------------------------------------- testgevallen in een bestand


def testgevallen_in(bron: str) -> dict[str, list[str]]:
    """Per testmethode `test_*` in een klasse de ids vooraan de docstring, voor de eerste dubbele punt."""
    gevonden: dict[str, list[str]] = {}
    for klasse in ast.parse(bron).body:
        if not isinstance(klasse, ast.ClassDef):
            continue
        for methode in klasse.body:
            if not isinstance(methode, (ast.FunctionDef, ast.AsyncFunctionDef)) or not methode.name.startswith("test"):
                continue
            m = IDS_IN_DOCSTRING.match(ast.get_docstring(methode) or "")
            if m:
                gevonden[f"{klasse.name}.{methode.name}"] = [i.strip() for i in m.group(1).split(",")]
    return gevonden


# ---------------------------------------------------------------- ketencontrole


def _is_wont(eis: dict) -> bool:
    return str(eis.get("moscow") or "").strip().lower().replace("’", "'") == WONT


def _moscow(eis: dict) -> str:
    return str(eis.get("moscow") or "").strip()


def controleer_keten(eisen: dict, testgevallen: dict[str, list[str]]) -> list[str]:
    """Alle gaten in de keten criterium, business, functioneel, technisch, testgeval; een melding per gat."""
    meldingen: list[str] = []
    criteria = [c.get("id") for c in eisen.get("criteria") or [] if isinstance(c, dict)]
    lijst = [e for e in eisen.get("eisen") or [] if isinstance(e, dict)]
    laag_van: dict[str, int] = {c: LAGEN["criterium"] for c in criteria if c}
    per_id: dict[str, dict] = {}
    for eis in lijst:
        id_ = eis.get("id")
        if not id_:
            meldingen.append(f"eis zonder id: {eis.get('tekst', '')[:40]}")
            continue
        if id_ in per_id or id_ in laag_van:
            meldingen.append(f"{id_}: id staat dubbel in het eisenbestand")
        laag = LAGEN.get(str(eis.get("laag")))
        if laag not in (1, 2, 3):
            meldingen.append(f"{id_}: onbekende laag {eis.get('laag')!r}; verwacht business, functioneel of technisch")
        per_id[id_] = eis
        laag_van[id_] = laag if laag is not None else -1

    # makers
    for eis in lijst:
        if not str(eis.get("maker") or "").strip():
            meldingen.append(f"{eis.get('id')}: veld maker ontbreekt of is leeg")
    for item in eisen.get("testgevallen") or []:
        if isinstance(item, dict) and not str(item.get("maker") or "").strip():
            meldingen.append(f"{item.get('bestand')}: veld maker ontbreekt of is leeg")

    # herleidingen: bestaande id en precies de laag erboven
    geldige_ouders: dict[str, list[str]] = {}

    def toets(van: str, laag: int, refs: Iterable[str]) -> list[str]:
        ouders = []
        for ref in refs:
            if ref not in laag_van:
                meldingen.append(f"{van}: herleiding naar onbekende id {ref}")
            elif laag_van[ref] != laag - 1:
                meldingen.append(f"{van}: herleiding naar {ref} slaat een laag over of wijst niet naar de laag erboven")
            else:
                ouders.append(ref)
        return ouders

    for id_, eis in per_id.items():
        refs = eis.get("herleid") or []
        if not isinstance(refs, list):
            refs = [refs]
        geldige_ouders[id_] = toets(id_, laag_van[id_], [str(r) for r in refs])
    test_ouders = {naam: toets(naam, LAGEN["testgeval"], ids) for naam, ids in testgevallen.items()}

    # actief: geen Won't, en niet alleen naar Won't-eisen herleid
    actief: dict[str, bool] = {}
    for laag in (1, 2, 3):
        for id_, eis in per_id.items():
            if laag_van[id_] != laag:
                continue
            ouders = geldige_ouders[id_]
            if _is_wont(eis):
                actief[id_] = False
            elif laag > 1 and ouders:
                actief[id_] = any(actief.get(o, False) for o in ouders)
            else:
                actief[id_] = True

    def kinderen(ouder: str, laag: int) -> list[str]:
        return [i for i in per_id if laag_van[i] == laag and actief.get(i) and ouder in geldige_ouders[i]]

    for c in criteria:
        if c and not kinderen(c, LAGEN["business"]):
            meldingen.append(f"{c}: geen business-eis herleidt naar dit criterium (laag business ontbreekt)")
    for id_ in per_id:
        if not actief.get(id_):
            continue
        laag = laag_van[id_]
        if laag == LAGEN["business"] and _moscow(per_id[id_]) in ("Must", "Should"):
            if not kinderen(id_, LAGEN["functioneel"]):
                meldingen.append(f"{id_}: geen functionele eis herleidt naar deze eis (laag functioneel ontbreekt)")
        elif laag == LAGEN["functioneel"]:
            onder_must_should = any(actief.get(o) and _moscow(per_id[o]) in ("Must", "Should")
                                    for o in geldige_ouders[id_])
            if onder_must_should and not kinderen(id_, LAGEN["technisch"]):
                meldingen.append(f"{id_}: geen technische eis herleidt naar deze eis (laag technisch ontbreekt)")
        elif laag == LAGEN["technisch"]:
            if not any(id_ in ouders for ouders in test_ouders.values()):
                meldingen.append(f"{id_}: geen testgeval noemt deze eis (laag testgeval ontbreekt)")
    return meldingen


def bereikte_testgevallen(eisen: dict, testgevallen: dict[str, list[str]], criterium: str) -> set[str]:
    """De testgevallen die de keten vanaf een criterium bereikt, via niet-Won't-eisen."""
    per_id = {e.get("id"): e for e in eisen.get("eisen") or [] if isinstance(e, dict)}
    huidig = {criterium}
    for laag in ("business", "functioneel", "technisch"):
        huidig = {i for i, e in per_id.items()
                  if e.get("laag") == laag and not _is_wont(e) and huidig & set(e.get("herleid") or [])}
    return {naam for naam, ids in testgevallen.items() if huidig & set(ids)}


# ---------------------------------------------------------------- akkoord


def normaliseer_rol(rol: str) -> str:
    return " ".join(rol.lower().replace("-", " ").replace("_", " ").split())


def _onbewerkt(c: dict) -> bool:
    return c.get("updated_at") in (None, c.get("created_at"))


def _login(c: dict) -> str:
    user = c.get("user") or {}
    return str(user.get("login") or "") if isinstance(user, dict) else ""


def _regels(c: dict) -> list[str]:
    return [r.strip() for r in str(c.get("body") or "").splitlines()]


def geldige_tegenlezingen(comments: list[dict], hash_: str, makers: Iterable[str], schrijvers: Iterable[str],
                          tot: int | None = None) -> set[str]:
    """De genormaliseerde rollen met een geldige tegenlezing akkoord op hash_, in comments[:tot]."""
    makers_n = {normaliseer_rol(m) for m in makers}
    schrijvers = set(schrijvers)
    rollen = set()
    for c in comments[:tot]:
        if not _onbewerkt(c) or _login(c) not in schrijvers:
            continue
        for regel in _regels(c):
            m = TEGENLEZING.match(regel)
            if m and m["oordeel"] == "akkoord" and m["hash"] == hash_:
                rol = normaliseer_rol(m["rol"])
                if rol and rol not in makers_n:
                    rollen.add(rol)
    return rollen


def beoordeel_akkoord(comments: list[dict], vingerafdruk: str, makers: Iterable[str],
                      schrijvers: Iterable[str]) -> list[str]:
    """Meldingen over het akkoord; leeg als twee tegenlezingen en de goedkeuring op de huidige hash staan."""
    schrijvers = set(schrijvers)
    goedkeuring = None
    for index, c in enumerate(comments):
        if not _onbewerkt(c) or _login(c) not in schrijvers:
            continue
        for regel in _regels(c):
            m = GOEDKEURING.match(regel)
            if m:
                goedkeuring = (index, m["hash"])
    if goedkeuring is None:
        return ["geen goedkeuring: geen geldige regel `Testgevallen goedgekeurd: <hash>` in de comments. "
                "Plaats die met --akkoord, na twee tegenlezingen."]
    index, goedgekeurd = goedkeuring
    meldingen = []
    rollen = geldige_tegenlezingen(comments, goedgekeurd, makers, schrijvers, tot=index)
    if len(rollen) < 2:
        meldingen.append(f"te weinig geldige tegenlezingen voor de goedkeuring: {len(rollen)} van 2 rollen "
                         f"({', '.join(sorted(rollen)) or 'geen'}). Laat een tweede rol tegenlezen met --tegenlezing <rol>.")
    if goedgekeurd != vingerafdruk:
        meldingen.append(f"testgevallen gewijzigd na akkoord: goedgekeurd {goedgekeurd[:12]}, nu {vingerafdruk[:12]}. "
                         f"Vraag twee nieuwe tegenlezingen en plaats daarna een nieuw akkoord met --akkoord.")
    return meldingen


# ---------------------------------------------------------------- testbestand draaien


def draai_testbestand(map_: pathlib.Path | str, pad: str, run: Runner = run) -> list[str]:
    """Draai een testbestand in een eigen, geisoleerd proces en geef een melding per afwijking.

    De uitslag staat op de regel `TESTGEVALLEN-UITSLAG` in de stdout van de runner. De runner
    vangt de stderr van het testbestand op en geeft die terug als regels met `stderr: ` ervoor, zodat
    een markering op stderr nooit aan het begin van een regel staat en niet telt.
    """
    code, uit = run([sys.executable, "-I", str(SCRIPT), "--draai-testbestand", pad], cwd=str(map_))
    uitslag = None
    for regel in uit.splitlines():
        if regel.startswith(UITSLAG_MARKERING):
            try:
                uitslag = json.loads(regel[len(UITSLAG_MARKERING):])
            except ValueError:
                uitslag = None
    if not isinstance(uitslag, dict):
        laatste = " ".join(uit.splitlines()[-3:])
        return [f"{pad}: geen uitslag, het bestand laadt niet of stopt voortijdig (code {code}). {laatste}".strip()]
    meldingen = []
    if uitslag.get("fout_bij_laden"):
        meldingen.append(f"{pad}: laadt niet: {uitslag['fout_bij_laden']}")
    if not uitslag.get("gedraaid"):
        meldingen.append(f"{pad}: geen test gedraaid")
    for soort, woord in (("mislukt", "mislukt"), ("fout", "fout"), ("overgeslagen", "overgeslagen"),
                         ("verwacht_mislukt", "als verwachte mislukking gedraaid"),
                         ("onverwacht_geslaagd", "onverwacht geslaagd")):
        namen = uitslag.get(soort) or []
        if namen:
            meldingen.append(f"{pad}: {len(namen)} {woord}: {', '.join(namen)}")
    geslaagd = set(uitslag.get("geslaagd") or [])
    try:
        genoemd = testgevallen_in((pathlib.Path(map_) / pad).read_text(encoding="utf-8"))
    except (OSError, SyntaxError, ValueError) as fout:
        meldingen.append(f"{pad}: testgevallen niet te lezen: {fout}")
        genoemd = {}
    for naam in genoemd:
        if naam not in geslaagd:
            meldingen.append(f"{pad}: testgeval {naam} uit het eisenbestand staat niet tussen de geslaagde tests. "
                             f"Controleer de naam in het eisenbestand of laat de test slagen.")
    if code != 0 and not meldingen:
        meldingen.append(f"{pad}: proces eindigde met code {code}")
    return meldingen


def draai_als_runner(pad: str) -> int:
    """Runner in het eigen proces: unittest uit de standaardbibliotheek, dan het testbestand via zijn pad."""
    import importlib.util
    import sysconfig
    import unittest

    stdlib = pathlib.Path(sysconfig.get_paths()["stdlib"]).resolve()
    if stdlib not in pathlib.Path(unittest.__file__).resolve().parents:
        print(f"unittest komt niet uit de standaardbibliotheek: {unittest.__file__}")
        return 1

    import os
    import tempfile

    bestand = pathlib.Path(pad).resolve()
    # De stderr van het testbestand gaat naar een eigen bestand; alleen stdout draagt de uitslag.
    sys.stdout.flush()
    sys.stderr.flush()
    opgevangen = tempfile.TemporaryFile()
    os.dup2(opgevangen.fileno(), 2)
    uitslag: dict = {"gedraaid": 0, "geslaagd": [], "mislukt": [], "fout": [], "overgeslagen": [],
                     "verwacht_mislukt": [], "onverwacht_geslaagd": [], "fout_bij_laden": ""}

    def naam(test) -> str:
        methode = getattr(test, "_testMethodName", None)
        return f"{type(test).__name__}.{methode}" if methode else str(test)

    class Uitslag(unittest.TextTestResult):
        def addSuccess(self, test):
            super().addSuccess(test)
            uitslag["geslaagd"].append(naam(test))

        def addFailure(self, test, err):
            super().addFailure(test, err)
            uitslag["mislukt"].append(naam(test))

        def addError(self, test, err):
            super().addError(test, err)
            uitslag["fout"].append(naam(test))

        def addSkip(self, test, reason):
            super().addSkip(test, reason)
            uitslag["overgeslagen"].append(naam(test))

        def addExpectedFailure(self, test, err):
            super().addExpectedFailure(test, err)
            uitslag["verwacht_mislukt"].append(naam(test))

        def addUnexpectedSuccess(self, test):
            super().addUnexpectedSuccess(test)
            uitslag["onverwacht_geslaagd"].append(naam(test))

        def addSubTest(self, test, subtest, err):
            super().addSubTest(test, subtest, err)
            if err is not None:
                soort = "mislukt" if issubclass(err[0], test.failureException) else "fout"
                if naam(test) not in uitslag[soort]:
                    uitslag[soort].append(naam(test))

    geslaagd_proces = False
    try:
        sys.path.insert(0, str(bestand.parent))
        modulenaam = re.sub(r"\W", "_", bestand.stem)
        spec = importlib.util.spec_from_file_location(modulenaam, bestand)
        if spec is None or spec.loader is None:
            raise ImportError(f"geen module te laden uit {pad}")
        module = importlib.util.module_from_spec(spec)
        sys.modules[modulenaam] = module
        spec.loader.exec_module(module)
        suite = unittest.TestLoader().loadTestsFromModule(module)
        resultaat = unittest.TextTestRunner(stream=sys.stdout, verbosity=2, resultclass=Uitslag).run(suite)
        uitslag["gedraaid"] = resultaat.testsRun
        # een subtest die faalde, telt niet ook als geslaagd
        uitslag["geslaagd"] = [n for n in uitslag["geslaagd"] if n not in uitslag["mislukt"] + uitslag["fout"]]
        geslaagd_proces = (resultaat.wasSuccessful() and resultaat.testsRun > 0 and not resultaat.skipped
                           and not resultaat.expectedFailures)
    except BaseException as fout:  # noqa: BLE001  ook SystemExit bij het laden telt als niet geladen
        uitslag["fout_bij_laden"] = f"{type(fout).__name__}: {fout}"
    try:
        sys.stderr.flush()
    except Exception:  # noqa: BLE001  een kapotte stderr van het testbestand telt niet mee
        pass
    opgevangen.seek(0)
    for regel in opgevangen.read().decode("utf-8", "replace").splitlines():
        print(f"stderr: {regel}")
    sys.stdout.flush()
    print("\n" + UITSLAG_MARKERING + json.dumps(uitslag), flush=True)
    return 0 if geslaagd_proces else 1


# ---------------------------------------------------------------- GitHub


def _eenregelig(tekst: str) -> str:
    return " ".join(tekst.split())


def haal_issuetekst(nummer: int, run: Runner) -> tuple[bool, str]:
    code, uit = run(["gh", "issue", "view", str(nummer), "--json", "body", "-q", ".body"], cwd=WORTEL)
    return code == 0, uit


def haal_comments(nummer: int, run: Runner) -> tuple[list[dict] | None, str]:
    code, uit = run(["gh", "api", f"repos/{{owner}}/{{repo}}/issues/{nummer}/comments", "--paginate", "--slurp"],
                    cwd=WORTEL)
    if code != 0:
        return None, uit
    try:
        data = json_vooraan(uit or "[]")
    except ValueError:
        return None, f"onleesbaar antwoord van gh: {uit[:200]}"
    if not isinstance(data, list):
        return None, f"onverwacht antwoord van gh: {uit[:200]}"
    comments: list[dict] = []
    for item in data:
        if isinstance(item, list):
            comments.extend(c for c in item if isinstance(c, dict))
        elif isinstance(item, dict):
            comments.append(item)
    return comments, ""


def heeft_schrijfrechten(login: str, run: Runner, cache: dict[str, bool]) -> bool:
    if login in cache:
        return cache[login]
    recht = False
    if LOGIN.match(login):
        code, uit = run(["gh", "api", f"repos/{{owner}}/{{repo}}/collaborators/{login}/permission"], cwd=WORTEL)
        if code == 0:
            try:
                data = json_vooraan(uit)
            except ValueError:
                data = {}
            if isinstance(data, dict):
                recht = data.get("permission") in ("admin", "write") or \
                    data.get("role_name") in ("admin", "maintain", "write")
    cache[login] = recht
    return recht


def schrijvers_van(comments: list[dict], run: Runner, cache: dict[str, bool]) -> set[str]:
    """De logins met schrijfrechten, gevraagd voor elke comment die een poortregel draagt."""
    logins = {_login(c) for c in comments
              if any(TEGENLEZING.match(r) or GOEDKEURING.match(r) for r in _regels(c))}
    return {login for login in logins if login and heeft_schrijfrechten(login, run, cache)}


def plaats_comment(nummer: int, tekst: str, run: Runner) -> tuple[bool, str]:
    code, uit = run(["gh", "issue", "comment", str(nummer), "--body", tekst], cwd=WORTEL)
    return code == 0, uit


# ---------------------------------------------------------------- de poort per issue


class Koppeling:
    """De koppeling van een issue: issuetekst, eisenmap, eisenbestand en testbestanden."""

    def __init__(self, nummer: int, map_: pathlib.Path):
        self.nummer, self.map = nummer, map_
        self.issuetekst = ""
        self.eisenmap: str | None = None
        self.eisen: dict = {}
        self.bestanden: list[str] = []
        self.meldingen: list[str] = []
        self.licht = False

    def fout(self, tekst: str, stap: int = STAP_KOPPELING) -> None:
        self.meldingen.append(melding(self.nummer, stap, tekst))

    def toets(self, run: Runner, licht_toegestaan: bool = False) -> bool:
        """De koppeling toetsen; met licht_toegestaan geldt een issue zonder regel als lichte route."""
        ok, uit = haal_issuetekst(self.nummer, run)
        if not ok:
            self.fout(f"issuetekst niet op te halen via gh: {_eenregelig(uit)}")
            return False
        self.issuetekst = uit
        self.eisenmap = eisenmap_uit(uit)
        if self.eisenmap is None:
            afwijkend = eisenregels_buiten_patroon(uit)
            mappen = eisenmappen_van(self.map, self.nummer)
            if afwijkend:
                self.fout(f"regel {afwijkend[0]!r} past niet op `Eisen: eisen/<nr>-<naam>/`; verbeter de regel "
                          f"voor de zware route, of haal haar weg voor de lichte route")
            elif mappen:
                self.fout(f"eisenmap {mappen[0]} staat in de commit, maar het issue heeft geen regel `Eisen:`; "
                          f"zet de regel terug voor de zware route")
            elif licht_toegestaan:
                spoor = self.spoor_van_zware_route(run)
                if spoor is None:
                    self.licht = True
                    return True
                self.fout(spoor)
            else:
                self.fout("geen regel `Eisen: eisen/<nr>-<naam>/` in de issuetekst; een vingerafdruk, "
                          "tegenlezing of goedkeuring hoort bij de zware route")
            return False
        if not (self.map / self.eisenmap).is_dir():
            self.fout(f"eisenmap {self.eisenmap} staat niet in de commit")
            return False
        eisenbestand = f"{self.eisenmap}bron/eisen.json"
        if not (self.map / eisenbestand).is_file():
            self.fout(f"eisenbestand {eisenbestand} staat niet in de commit")
            return False
        try:
            self.eisen = json.loads((self.map / eisenbestand).read_text(encoding="utf-8"))
        except (OSError, ValueError) as fout:
            self.fout(f"eisenbestand {eisenbestand} is geen leesbare JSON: {fout}")
            return False
        if not isinstance(self.eisen, dict):
            self.fout(f"eisenbestand {eisenbestand} is geen JSON-object")
            return False
        items = self.eisen.get("testgevallen")
        self.bestanden = genoemde_testbestanden(self.eisen)
        if not isinstance(items, list) or not self.bestanden:
            self.fout(f"eisenbestand {eisenbestand} noemt geen testbestand; ten minste een testbestand is nodig")
            return False
        if len(self.bestanden) != len(items):
            self.fout(f"eisenbestand {eisenbestand}: elk item in testgevallen draagt een veld bestand")
        for pad in self.bestanden:
            if not TESTBESTAND.match(pad):
                self.fout(f"testbestand {pad} past niet op tools/tests/test_<naam>.py")
            elif not (self.map / pad).is_file():
                self.fout(f"testbestand {pad} staat niet in de commit")
        return not self.meldingen

    def spoor_van_zware_route(self, run: Runner) -> str | None:
        """Een melding als een comment een tegenlezing, goedkeuring of verloopregel draagt, anders None."""
        comments, fout = haal_comments(self.nummer, run)
        if comments is None:
            return f"comments niet op te halen via gh: {_eenregelig(fout)}"
        for c in comments:
            for r in _regels(c):
                if TEGENLEZING.match(r) or GOEDKEURING.match(r) or r.strip() == "## Aftekening":
                    return (f"het issue heeft geen regel `Eisen:`, maar een comment draagt een spoor van de zware "
                            f"route ({r.strip()[:40]}); zet de regel terug voor de zware route")
        return None

    def testgevallen(self) -> dict[str, list[str]]:
        gevonden: dict[str, list[str]] = {}
        for pad in self.bestanden:
            try:
                gevonden.update(testgevallen_in((self.map / pad).read_text(encoding="utf-8")))
            except (OSError, SyntaxError, ValueError) as fout:
                self.fout(f"testbestand {pad} is niet te ontleden: {fout}")
        return gevonden

    def makers(self) -> set[str]:
        items = list(self.eisen.get("eisen") or []) + list(self.eisen.get("testgevallen") or [])
        return {str(i.get("maker")) for i in items if isinstance(i, dict) and str(i.get("maker") or "").strip()}


def melding(nummer: int, stap: int, tekst: str) -> str:
    return f"#{nummer} (stap {stap}): {tekst}"


def poort_issue(nummer: int, map_: pathlib.Path, run: Runner, cache: dict[str, bool],
                k: Koppeling | None = None) -> list[str]:
    k = k or Koppeling(nummer, map_)
    if not k.toets(run, licht_toegestaan=True):
        return k.meldingen
    if k.licht:
        return []

    # criteria
    uit_issue = criteria_uit(k.issuetekst)
    uit_bestand = [_schoon(str(c.get("tekst") or "")) for c in k.eisen.get("criteria") or [] if isinstance(c, dict)]
    if len(uit_issue) != len(uit_bestand):
        k.fout(f"het issue noemt {len(uit_issue)} criteria onder ## Acceptatiecriteria, het eisenbestand "
               f"{len(uit_bestand)}")
    else:
        for i, (a, b) in enumerate(zip(uit_issue, uit_bestand), 1):
            if a != b:
                k.fout(f"criterium {i} in het issue wijkt af van het eisenbestand: {a!r} tegenover {b!r}")

    # keten
    testgevallen = k.testgevallen()
    for gat in controleer_keten(k.eisen, testgevallen):
        k.fout(f"keten: {gat}")

    # akkoord
    huidig = vingerafdruk(map_, k.eisenmap)
    comments, fout = haal_comments(nummer, run)
    if comments is None:
        k.fout(f"comments niet op te halen via gh: {_eenregelig(fout)}")
    else:
        for m in beoordeel_akkoord(comments, huidig, k.makers(), schrijvers_van(comments, run, cache)):
            k.fout(m)

    # testuitslag
    for pad in k.bestanden:
        for m in draai_testbestand(map_, pad, run=run):
            k.fout(m, stap=STAP_TESTUITSLAG)
    return k.meldingen


def overzicht(nummer: int, map_: pathlib.Path, run: Runner, schrijf: Callable[[str], None]) -> list[str]:
    """Hash en leesoverzicht voor de opdrachtgever; geeft de meldingen als de koppeling ontbreekt."""
    k = Koppeling(nummer, map_)
    if not k.toets(run):
        return k.meldingen
    testgevallen = k.testgevallen()
    schrijf(f"#{nummer}: eisenmap {k.eisenmap}")
    schrijf(f"Testgevallen goedgekeurd: {vingerafdruk(map_, k.eisenmap)}")
    per_id = {e.get("id"): e for e in k.eisen.get("eisen") or [] if isinstance(e, dict)}
    for c in k.eisen.get("criteria") or []:
        ac = c.get("id")
        business = [f"{i} ({e.get('moscow') or '?'})" for i, e in per_id.items()
                    if e.get("laag") == "business" and ac in (e.get("herleid") or [])]
        aantal = len(bereikte_testgevallen(k.eisen, testgevallen, ac))
        schrijf(f"{ac}: {', '.join(business) or 'geen business-eis'}: {aantal} testgevallen")
    for gat in controleer_keten(k.eisen, testgevallen):
        schrijf(f"keten: {gat}")
    for pad in k.bestanden:
        afwijkingen = draai_testbestand(map_, pad, run=run)
        schrijf(f"{pad}: {'gefaald' if afwijkingen else 'geslaagd'}")
        for a in afwijkingen:
            schrijf(f"  {a}")
    return []


# ---------------------------------------------------------------- main


def main(argv: list[str] | None = None, run: Runner = run, schrijf: Callable[[str], None] = print) -> int:
    parser = argparse.ArgumentParser(description="Poort op vergrendelde testgevallen (issue #613).", allow_abbrev=False)
    parser.add_argument("--issue", type=int, action="append", default=[], help="issuenummer, herhaalbaar")
    parser.add_argument("--map", default=".", help="de kopie van de commit (standaard de werkmap)")
    parser.add_argument("--vingerafdruk", action="store_true", help="hash en leesoverzicht tonen")
    parser.add_argument("--tegenlezing", metavar="ROL", help="een tegenlezing plaatsen met deze rol")
    parser.add_argument("--oordeel", help="akkoord of afgekeurd, bij --tegenlezing")
    parser.add_argument("--akkoord", action="store_true", help="de goedkeuring plaatsen")
    parser.add_argument("--draai-testbestand", metavar="PAD", help="runner: een testbestand draaien")
    args = parser.parse_args(argv)

    if args.draai_testbestand:
        return draai_als_runner(args.draai_testbestand)

    issues = sorted(set(args.issue))
    if not issues:
        schrijf("Niet geslaagd: geen issue opgegeven; geef ten minste een --issue <N>.")
        return 1
    map_ = pathlib.Path(args.map).resolve()

    if args.tegenlezing is not None:
        rol = args.tegenlezing.strip()
        if args.oordeel not in ("akkoord", "afgekeurd"):
            schrijf(f"Niets geplaatst: kies als oordeel akkoord of afgekeurd. Gegeven was {args.oordeel!r}.")
            return 1
        if not rol or ":" in rol or "\n" in rol:
            schrijf("Niets geplaatst: de rol is een niet-lege naam zonder dubbele punt.")
            return 1
        return plaats_per_issue(issues, map_, run, schrijf,
                                lambda k, h: f"Tegenlezing eisen, {rol}: {args.oordeel} {h}")

    if args.akkoord:
        cache: dict[str, bool] = {}

        def goedkeuring(k: Koppeling, h: str) -> str | None:
            comments, fout = haal_comments(k.nummer, run)
            if comments is None:
                k.fout(f"comments niet op te halen via gh: {_eenregelig(fout)}")
                return None
            rollen = geldige_tegenlezingen(comments, h, k.makers(), schrijvers_van(comments, run, cache))
            if len(rollen) < 2:
                k.fout(f"geen akkoord geplaatst: {len(rollen)} geldige tegenlezingen op de huidige hash, "
                       f"twee van verschillende rollen nodig")
                return None
            return f"Testgevallen goedgekeurd: {h}"
        return plaats_per_issue(issues, map_, run, schrijf, goedkeuring)

    if args.vingerafdruk:
        meldingen = [m for n in issues for m in overzicht(n, map_, run, schrijf)]
        for m in meldingen:
            schrijf(m)
        return 1 if meldingen else 0

    cache = {}
    meldingen = []
    for nummer in issues:
        k = Koppeling(nummer, map_)
        per_issue = poort_issue(nummer, map_, run, cache, k)
        meldingen.extend(per_issue)
        if not per_issue:
            schrijf(f"#{nummer}: {LICHTE_ROUTE}" if k.licht else f"#{nummer}: testgevallen geslaagd")
    for m in meldingen:
        schrijf(m)
    if meldingen:
        schrijf("Testgevallen niet geslaagd.")
        return 1
    return 0


def plaats_per_issue(issues: list[int], map_: pathlib.Path, run: Runner, schrijf: Callable[[str], None],
                     regel: Callable[[Koppeling, str], str | None]) -> int:
    """Per issue de koppeling toetsen, de hash berekenen en de vaste regel als comment plaatsen."""
    gefaald = False
    for nummer in issues:
        k = Koppeling(nummer, map_)
        tekst = regel(k, vingerafdruk(map_, k.eisenmap)) if k.toets(run) else None
        if tekst is not None:
            ok, uit = plaats_comment(nummer, tekst, run)
            if ok:
                schrijf(f"#{nummer}: geplaatst: {tekst}")
                continue
            k.fout(f"comment niet geplaatst via gh: {_eenregelig(uit)}")
        for m in k.meldingen:
            schrijf(m)
        gefaald = True
    return 1 if gefaald else 0


if __name__ == "__main__":
    sys.exit(main())
