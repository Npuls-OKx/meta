#!/usr/bin/env python3
"""Het document van de voorbeelduitwerking bouwen uit de regeltabel.

Waarom dit script bestaat: het document dat de opleiding van Jochem stap voor stap
in het informatiemodel toont moet bij elke modelronde opnieuw te maken zijn, met zo
weinig mogelijk tekst. Alles komt uit de regeltabel, informatiemodel.json en
begrippen.json; de regels zelf zijn de SVG's van teken-leerroute-uitwerking-model.py.

    python3 tools/scripts/genereer-leerroute-uitwerking-model-lr1.py [--regels PAD] [--uit PAD] [--invulblad PAD]

Opbouw: leeswijzer (vier termen, legenda, koppeling-ID's, aannames), per fase de
inleiding als de fase er een draagt, de chips en de regels, een stub voor fasen zonder regels, een tabel per begrippenfamilie
met twee lege kolommen voor de lezer, en de vragenpagina. Het invulblad, waarop een
lezer per regel zijn eigen term invult, komt als eigen bestand naast het document:
het hoort bij een mappingronde met leveranciers en niet in de leesroute zelf.

Staat er een planningsvorm naast de regeltabel (leerroute-uitwerking-model-lr1-<vorm>.json), dan krijgt elke fase
die zij raakt onder de basis een deel "Variant <vorm>", met de beelden die eraan voorafgaan als link. Het
register, de bijlage en het invulblad blijven over de basis gaan.
"""

import argparse
import collections
import importlib.util
import json
import pathlib
import re
import sys

_spec = importlib.util.spec_from_file_location("teken_leerroute_uitwerking_model", pathlib.Path(__file__).resolve().parent / "teken-leerroute-uitwerking-model.py")
teken = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(teken)
_spec = importlib.util.spec_from_file_location("leerroute_uitwerking_model_varianten", pathlib.Path(__file__).resolve().parent / "leerroute-uitwerking-model-varianten.py")
varianten = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(varianten)

REGELS = pathlib.Path("architecture/model/informatiemodel/leerroute-uitwerking-model-lr1.json")
MODEL = pathlib.Path("architecture/model/informatiemodel/informatiemodel.json")
COMPONENTEN = pathlib.Path("architecture/model/informatiemodel/componenten.json")
BEGRIPPEN = pathlib.Path("architecture/docs/specificatie/begrippen/begrippen.json")
UIT = pathlib.Path("architecture/model/informatiemodel/leerroute-uitwerking-model-lr1-jochem.md")
INVULBLAD = pathlib.Path("architecture/model/informatiemodel/leerroute-uitwerking-model-lr1-jochem-invulblad.md")
PLATEN = pathlib.Path("architecture/model/informatiemodel/img/hoofdplaat")
REGELMAP = "img/regels"
PLAATMAP = "img/hoofdplaat"
HOOFDPLAAT = f"{PLAATMAP}/hoofdplaat.svg"
GEEN_PIJL = "geen pijl op de hoofdplaat"
# het informatiemodel noemt de eerste kolom sinds de toevoeging van het hbo-kader `Kwalificatiekader`
# en niet langer `Kwalificatiekader MBO`; de oude naam laat de hele familietabel wegvallen
KOLOMVOLGORDE = ["Kwalificatiekader", "Onderwijskundigkader instelling", "Onderwijsspecificatie", "Onderwijsaanbod",
                 "Onderwijsverbintenis", "Onderwijsresultaat", "Resultaatstructuur", None]
KOLOMNAAM = {None: "Buiten de kolommen (persoon, groep, cohort, verzoek)",
             "Onderwijskundigkader instelling": "Onderwijskundig kader instelling"}
STUBZIN = "Regels volgen na 30 september."
# Zeven vragen is wat een kerngroepsessie in een ronde kan wegen; dat getal komt uit de agenda van
# 30 september 2026. Wat daarna komt staat op een volgende pagina, want een vraag die iemand bewust
# heeft opgeschreven mag niet uit het product verdwijnen (#294).
VRAGEN_PER_PAGINA = 7
PUBLIC = "https://github.com/Npuls-OKx/Public/blob/dev/"
BRONNEN = {
    "leerroute-1-regulier.md": PUBLIC + "Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md",
    "voorbeeldpayloads.md": PUBLIC + "Koppelvlakspecificaties/Datamodelschema's/voorbeeldpayloads.md",
    "scenario-1.1-regulier-happyflow.md": "../../docs/specificatie/leerroute-uitwerking/doc/scenario-uitwerkingen/scenario-1.1-regulier-happyflow.md",
    "informatiemodel.md": "informatiemodel.md",
}


def bronlinks(bron, faselinks=None):
    """De bron als tekst met links: het bestand naar zijn plek, elk regelnummer (r1046) naar die regel,
    en 'Fase n' in het kaderscenario naar de fasekop. Onbekende bronnen blijven tekst."""
    m = re.match(r"([\w\-.']+\.md)(.*)", bron)
    if not m or m.group(1) not in BRONNEN:
        return bron
    bestand, rest = m.group(1), m.group(2)
    url = BRONNEN[bestand]
    rest = re.sub(r"\br(\d+)\b", lambda x: f"[r{x.group(1)}]({url}?plain=1#L{x.group(1)})", rest)
    rest = re.sub(r"\btot (\d+)\b", lambda x: f"tot [{x.group(1)}]({url}?plain=1#L{x.group(1)})", rest)
    if bestand == "leerroute-1-regulier.md" and faselinks:
        rest = re.sub(r"\bFase (\d)\b", lambda x: f"[Fase {x.group(1)}]({faselinks[int(x.group(1))]})" if int(x.group(1)) in faselinks else x.group(0), rest)
    return f"[{bestand}]({url}){rest}"


def norm(s):
    return " ".join(str(s).split())


def lees(pad, wat):
    try:
        return json.loads(pathlib.Path(pad).read_text(encoding="utf-8"))
    except FileNotFoundError:
        sys.exit(f"{wat} niet gevonden: {pad}")


def blokken_per_fase(regels):
    """De groepering en bestandsnamen van de renderer, zodat verwijzingen en bestanden gelijk lopen."""
    uit = collections.defaultdict(list)
    for n, blok in enumerate(teken.groepeer(regels), 1):
        uit[blok["fase"]].append({"naam": teken.bestandsnaam(blok, n), "stap": blok["stap"], "soort": blok["soort"], "verdieping": blok.get("verdieping"),
                                  "beeld": blok.get("beeld"), "beeld_id": blok.get("beeld_id"),
                                  "van": blok.get("van"), "naar": blok.get("naar"),
                                  "koppeling": blok.get("koppeling"), "pijl": blok.get("pijl"),
                                  "herkomst": _herkomst(blok.get("bestaand") or [])})
    return uit


def _herkomst(items):
    """De bestaande objecten van een beeld, met hun beeld van herkomst, in de volgorde van de kolom."""
    uit = []
    for it in items:
        uit.append((it["herkomst"], norm(it["type"]), it["instantie"]))
        uit += _herkomst(it.get("kinderen", []))
    return uit


def leeswijzer(regels, model):
    k = regels["koppelingen"]
    mapping = "; ".join(f"{v} is {kk.replace(' > ', ' naar ')}" for kk, v in k.items())
    return f"""# De opleiding van Jochem in het informatiemodel

Relateert aan: het [kaderscenario leerroute 1](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md) (persona Jochem, Apothekersassistent, cohort 2026), het architectuurkader van OKx, en het [informatiemodel OKx](informatiemodel.md). Gegenereerd uit `leerroute-uitwerking-model-lr1.json`; gecontroleerd tegen `informatiemodel.json` op commit {regels['model']['informatiemodel_commit']} en `begrippen.json` op commit {regels['model']['begrippen_commit']}.

## Leeswijzer

Dit document loopt stap voor stap door de instellingsreis van het kaderscenario en toont per stap wat er in het informatiemodel ontstaat en wat er tussen systemen beweegt, met de waarde voor Jochem erin. Het is een leeshulp op conceptueel niveau (MIM 1 en 2): geen payloads, geen endpoints, geen diensten. Eén instantie per objecttype toont het type, niet het aantal.

Elk beeld heeft een ID en een titel die zegt wat het toont: F1-02 is het tweede beeld van fase 1. Beide staan in het beeld zelf, als kop erboven (met een eigen anker in dit document) en in het regelregister achterin; de bijlage noemt het ID. Verwijs naar een beeld met zijn ID, en naar een regel met dat ID en het objecttype.

Vier termen, overal gelijk:

| Term | Betekenis |
|---|---|
| Objecttype | Element van de informatiemodelplaat (ArchiMate business object), met de plaatnaam letterlijk |
| Instantie | De waarde voor Jochem: een leesbare naam |
| Applicatiedienst | De ArchiMate-applicatiedienst op de hoofdplaat en in MORA; alleen context |
| Koppeling | Een pijl op de hoofdplaat tussen twee componenten; met de koppeling-ID uit Public waar die er is |

Vier lagen waarin hetzelfde onderwijs steeds concreter wordt. Dit onderscheid draagt het hele document, en
elk beeld staat in een van deze lagen:

| Laag | Wat het is | In dit voorbeeld |
|---|---|---|
| Specificatie | Wat de instelling aanbiedt, los van tijd, plaats en student: de opleiding zoals ontworpen | `Apothekersassistent, versie 2026.1` |
| Aanbod | Diezelfde specificatie in de tijd gezet, met een plaats en een capaciteit | `Apothekersassistent 2026` met perioden en plaatsen |
| Verbintenis | De band tussen een student en een aanbod: waarop hij staat ingeschreven | `Jochem op Regulier BOL 2026` |
| Resultaat | Wat de student op die verbintenis heeft laten zien | het cijfer op de praktijktoets baliegesprek |

Een specificatie bestaat dus zonder dat er iemand voor kiest, een aanbod zonder dat er iemand op zit, en een
verbintenis zonder dat er al een resultaat is. Dezelfde naam komt in meer lagen voor: `Opleidingaanbod` is het
aanbod, `Opleiding aanbod verbintenis` de inschrijving daarop.

Een specialisatie op de plaat (open pijlpunt) zegt dat het ene objecttype de structuur van het andere overneemt
en er eigen eigenschappen bij krijgt. Het keuzedeel is daarvan het duidelijkste voorbeeld, en het loopt door
alle vier de lagen heen:

| Laag | Algemeen | Specialisatie |
|---|---|---|
| Specificatie | `Opleidingsprogramma specificatie` | `Keuzedeel specificatie`, `Keuzedeelruimte` |
| Aanbod | `Opleidingsprogramma aanbod` | `Keuzedeel aanbod` |
| Verbintenis | `Opleidingsprogramma aanbod verbintenis` | `Keuzedeel aanbod verbintenis` |
| Resultaat | `Opleidingsprogramma resultaat` | `Keuzedeel resultaat` |

Een keuzedeel is daarmee in opbouw bijna hetzelfde als een programma: het erft die opbouw en vult hem aan. Wat
het eigen heeft komt in het logisch gegevensmodel erbij. Het algemene begrip staat dus al op de plaat, en het
keuzedeel is de invulling die het mbo eraan geeft.

Soorten regels, in de vormtaal van de plaat:

- **Ontstaat**: een rol (geel, rolicoon) voert een processtap uit (geel, procesicoon) en daaruit ontstaan objecttypen (geel, objecticoon) met Jochems waarde. "Bestaat uit" is nesting; een relatielabel van de plaat staat tussen twee objecten of als verwijzing op een object dat aan een eerdere stap hangt. Een gestippelde rand is een aanname; grijs is een objecttype dat de plaat buiten de uitwisseling zet en dit voorbeeld toch meeneemt. Een object dat al bestond en verandert, staat er op dezelfde manier, met zijn nieuwe toestand eronder.
- **Bestaat** (grijs vlak "Eerder ontstaan", links): een object uit een eerder beeld, onder de rol en de processtap van dat beeld. Die processtap zet de huidige in gang (trigger). Rechts, in het witte vlak met oranje rand ("Ontstaat hier"), staat wat in dit beeld ontstaat. Een lijn tussen de vlakken is een relatie van de plaat, in haar leesrichting: het nieuwe object verwijst naar het object dat eenmaal gemaakt is. Onder het beeld staat de herkomst als link.
- **Stroomt** (blauwe rand): van welk systeem naar welk systeem gaat welk object, met de koppeling-ID of "zonder koppelingspecificatie", en de processtap waarna het gebeurt.

Waar de herkomst loopt: het kwalificatiedossier, de kwalificatie, de kerntaken en de werkprocessen staan in het eerste beeld van fase 1, en het derde beeld vertaalt ze naar leeruitkomsten. Daarna verwijzen specificaties, toets- en examenonderdelen, aanbod, verbintenissen en resultaten naar de leeruitkomst; de plaat kent buiten die route alleen een directe verwijzing vanuit het examenplan en de OER. Een dossiercode in een instantienaam (B1-K1, B1-K1-W1) is daarom een leeshulp die zegt over welk deel van het dossier het gaat, en geen relatie. Op de conceptplaat loopt daarnaast een eigen pad binnen de instelling: de kerntaak wordt daar onderwijskundig vertaald tot een leerdoel.

Een **verdieping** (zelfde rol en stap, met "verdieping" op de processtap) zoomt in op een regel erboven. Een paars objecttype komt van de conceptplaat "Informatiemodel Onderwijsontwerp" in het ArchiMate-model (een verdieping daaruit heeft ook een gestippelde rand en een chip): het laat zien waar de informatiemodelplaat kan groeien en telt niet mee in de bijlage.

Koppeling-ID's op hoofdplaat 1.7.2: {mapping}. Een pijl die op de hoofdplaat staat maar geen koppelingspecificatie heeft, staat als "zonder koppelingspecificatie"; een stroom uit het kaderscenario zonder pijl op de hoofdplaat staat als "geen pijl op de hoofdplaat".

De fasenamen zijn de sectiekoppen "Fase 1" tot "Fase 8" van het kaderscenario. Fase 4 volgt de treden uit de sessies van november en december 2026; haar inleiding noemt de naam in het kaderscenario. Het kaderscenario noemt fase 3 in de fasenlijst "Instroom, afstemming en plaatsing" en in de sectiekop "Instroom, intake en plaatsing"; hier geldt de sectiekop.

Wat hier staat is feedback, geen commitment: het voorbeeld beslist niets over het model. Per objecttype staan in de bijlage twee lege kolommen, "heet bij u" en "hangt bij u onder", voor wie het naast het eigen model legt.
"""


def fase_sectie(f, blokken, regels_in_fase):
    kop = f"## Fase {f['nummer']}: {f['naam']}\n\n"
    if f.get("link"):
        kop += f"De fase in detail: [kaderscenario leerroute 1, fase {f['nummer']}]({f['link']}).\n\n"
    if f.get("inleiding"):
        # de inleiding staat voor de beelden: wat de fase doet, de stappen en wat zich herhaalt
        kop += f["inleiding"].strip() + "\n\n"
    mora = f.get("mora_hoofdproces")
    # wat ontstaat en wat alleen verandert apart: een object dat in een eerdere fase ontstond, hoort niet bij Ontstaat
    model = [r for r in regels_in_fase if r.get("plaat", "informatiemodel") == "informatiemodel"]
    chips_obj = list(dict.fromkeys(norm(r["objecttype"]) for r in model if r["soort"] == "ontstaat"))
    chips_ver = [c for c in dict.fromkeys(norm(r["objecttype"]) for r in model if r["soort"] == "verandert") if c not in chips_obj]
    chips_str = list(dict.fromkeys(f"{r['van']} naar {r['naar']}" for r in regels_in_fase if r["soort"] == "stroomt"))
    if not regels_in_fase:
        chips_obj = [norm(v) for v in f["verwacht"]]
    regel = "**Ontstaat:** " + (", ".join(f"`{c}`" for c in chips_obj) or "geen nieuwe objecttypen; deze fase raakt bestaande objecttypen")
    if regels_in_fase and chips_ver:
        regel += ". **Verandert:** " + ", ".join(f"`{c}`" for c in chips_ver)
    if chips_str:
        regel += ". **Stroomt:** " + "; ".join(chips_str)
    if mora:
        regel += f". **MORA-hoofdproces:** {mora}"
    uit = kop + regel + ".\n\n"
    if any(r["soort"] == "stroomt" for r in regels_in_fase) and (PLATEN / f"f{f['nummer']}.svg").exists():
        uit += (f"![De hoofdplaat met de stromen van fase {f['nummer']} gemarkeerd]({PLAATMAP}/f{f['nummer']}.svg)\n\n"
                "De gemarkeerde lijnen zijn de stromen die deze fase raakt, met het beeld waarin ze staan; een "
                "gestippelde lijn is een stroom die de plaat nog niet kent.\n\n")
    if not regels_in_fase:
        return uit + STUBZIN + "\n\n"
    for b in blokken:
        uit += beeldblok(b)
    return uit


def beeldblok(b, kop="###"):
    """Een beeld met zijn kop, de SVG en bij een stroom de interactie; in een variant een niveau dieper."""
    uit = ""
    alt = f"{b['soort']}: {b['stap']}" + (f", verdieping: {b['verdieping']}" if b.get("verdieping") else "")
    if b.get("beeld"):
        uit += f"{kop} {teken.beeldtitel(b)}\n\n"
    uit += f"![{alt}]({REGELMAP}/{b['naam']})\n\n"
    if b.get("herkomst"):
        # een link in een SVG werkt op GitHub niet; daarom staat de herkomst als tekst onder het beeld
        per_beeld = collections.OrderedDict()
        for bid, naam, inst in b["herkomst"]:
            per_beeld.setdefault(bid, []).append(f"`{naam}` {inst}")
        delen = [f"uit [{bid}](#{b.get('ankers', {}).get(bid, '')}): " + "; ".join(objs) if b.get("ankers", {}).get(bid)
                 else f"uit {bid}: " + "; ".join(objs) for bid, objs in per_beeld.items()]
        # een volgend beeld van herkomst begint een nieuwe zin, dus met een hoofdletter
        delen = [d if i == 0 else d[0].upper() + d[1:] for i, d in enumerate(delen)]
        uit += "**Herkomst:** " + ". ".join(delen) + ".\n\n"
    if b["soort"] == "stroomt" and b.get("van"):
        pijl = b.get("koppeling") or ("geen pijl op de hoofdplaat" if b.get("pijl") == GEEN_PIJL else "zonder koppelingspecificatie")
        if b.get("pijl") == GEEN_PIJL:
            # de plaat kent de lijn niet: dan staat zij alleen gestippeld in de faseplaat
            uit += (f"**Interactie:** {b['van']} naar {b['naar']}, {pijl}. In de faseplaat hierboven staat deze "
                    f"lijn gestippeld met {b['beeld_id']}.\n\n")
        else:
            uit += (f"**Interactie:** {b['van']} naar {b['naar']}, {pijl}. Op de "
                    f"[hoofdplaat](#de-hoofdplaat-als-kaart) en in de faseplaat hierboven staat deze lijn gemarkeerd "
                    f"met {b['beeld_id']}.\n\n")
    return uit


def anker(kop):
    """Het anker dat GitHub van een kop maakt: kleine letters, leestekens weg, spaties als streepje."""
    return re.sub(r"[^\w\- ]", "", kop.lower()).replace(" ", "-")


def variantdeel(v, nummer, blokken, ankers):
    """Het deel van een planningsvorm onder de basis van een fase: de toelichting, de beelden die eraan
    voorafgaan (in de basis of in een andere variant), de hoofdplaat van de variant als die er is, en
    de beelden van de variant. Een fase die de variant niet raakt, krijgt geen deel."""
    fase = next((f for f in v["tabel"]["fasen"] if f["nummer"] == nummer), None)
    if fase is None and not blokken:
        return ""
    uit = f"### Variant {v['vorm']}\n\n"
    if fase and fase.get("toelichting"):
        uit += fase["toelichting"] + "\n\n"
    def links(ids):
        return ", ".join(f"[{bid}](#{ankers[bid]})" if bid in ankers else bid for bid in ids)
    if (fase or {}).get("voorafgegaan_door"):
        uit += f"Hieraan gaan vooraf: {links(fase['voorafgegaan_door'])}.\n\n"
    if (fase or {}).get("vervangt"):
        uit += f"Vervalt in deze vorm of schuift hierheen: {links(fase['vervangt'])}.\n\n"
    plaat = varianten.plaatnaam(nummer, v["vorm"])
    if any(b["soort"] == "stroomt" for b in blokken) and (PLATEN / plaat).exists():
        uit += f"![Hoofdplaat met de stromen van fase {nummer} in de variant {v['vorm']} gemarkeerd]({PLAATMAP}/{plaat})\n\n"
    for b in blokken:
        uit += beeldblok(b, "####")
    return uit


def familietabellen(regels, model, begrippen):
    typen = {norm(o["naam"]): o for o in model["objecttypen"]}
    uitz = {norm(u["objecttype"]) for u in regels["scope_uitzonderingen"]}
    oeapi = collections.defaultdict(list)
    for m in model.get("oeapi_mapping", []):
        oeapi[norm(m["okx"])].append(m["oeapi"])
    definitie = {}
    for b in begrippen.get("begrippen", []):
        for naam in [b["naam"]] + b.get("varianten", []):
            definitie[norm(naam)] = b.get("status", "")
    eerste = {}
    for r in regels["regels"]:
        n = norm(r["objecttype"])
        if r["soort"] in ("ontstaat", "verandert") and n not in eerste and r.get("plaat", "informatiemodel") == "informatiemodel":
            eerste[n] = r
    verwachting = {norm(v): f["nummer"] for f in regels["fasen"] for v in f["verwacht"]}
    uit = "## Bijlage: alle objecttypen per begrippenfamilie\n\nPer objecttype het beeld waarin hij verschijnt (het ID uit de kop), de instantie voor Jochem, de fase, de status van de definitie in de begrippenlijst en het OEAPI-object uit de mapping. De laatste twee kolommen zijn voor de lezer.\n\n"
    for kolom in KOLOMVOLGORDE:
        rijen = [n for n, o in typen.items() if o.get("kolom") == kolom and (o.get("scope") == "binnen" or n in uitz)]
        if not rijen:
            continue
        uit += f"### {KOLOMNAAM.get(kolom, kolom)}\n\n| Objecttype | Beeld | Jochem | Fase | Aanname | Definitie | OEAPI | Heet bij u | Hangt bij u onder |\n|---|---|---|---|---|---|---|---|---|\n"
        for n in sorted(rijen):
            r = eerste.get(n)
            inst = r["instantie"] if r else STUBZIN.lower().rstrip(".")
            fase = r["fase"] if r else verwachting.get(n, "")
            aanname = "ja" if r and r.get("aanname") else ""
            defin = definitie.get(n, "")
            defin = {"gedefinieerd": "ja", "open": "nog niet"}.get(defin, defin or "nog niet")
            beeld = r.get("beeld_id", "") if r else ""
            uit += f"| {n} | {beeld} | {inst} | {fase} | {aanname} | {defin} | {', '.join(oeapi.get(n, [])) or 'geen equivalent'} | | |\n"
        uit += "\n"
    return uit


def alle_vragen(regels):
    """Elke vraag uit de regeltabel, in de volgorde van de tabel: eerst de vragen die een regel oproept,
    daarna die van een geparkeerde bevinding uit het register. Een vraag die twee keer staat telt een keer,
    en houdt de plek van haar eerste verschijning."""
    vragen, gezien = [], set()
    for r in regels["regels"]:
        v = r.get("vraag")
        if v and v not in gezien:
            gezien.add(v)
            vragen.append((v, f"{r.get('beeld_id', '')}, `{norm(r['objecttype'])}`"))
    for b in regels.get("bevindingen") or []:
        v = b.get("vraag")
        if v and v not in gezien:
            gezien.add(v)
            vragen.append((v, f"{b.get('beeld_id', '')}, bevinding {b.get('nummer', '')}"))
    return vragen


def vragenpagina(regels):
    """Alle vragen in het document, in pagina's van VRAGEN_PER_PAGINA.

    Eerder stopte deze pagina na zeven en ging de rest als waarschuwing naar stderr. Wie de generator in
    een pijplijn draait ziet die waarschuwing niet, en dan is een vraag die iemand bewust heeft
    opgeschreven weg uit het product. De nummering loopt door over de pagina's, zodat een verwijzing naar
    "vraag 9" blijft kloppen.
    """
    vragen = alle_vragen(regels)
    uit = "## Vragen aan de kerngroep\n\nDe vragen die de regels zelf oproepen, met de regel waar de vraag zichtbaar wordt. Feedback, geen commitment.\n\n"
    if not vragen:
        return uit + "Er staan nu geen vragen in de regeltabel.\n\n"
    pagina = 0
    for begin in range(0, len(vragen), VRAGEN_PER_PAGINA):
        pagina += 1
        if pagina > 1:
            uit += f"\n### Vragen, vervolg ({pagina} van {(len(vragen) - 1) // VRAGEN_PER_PAGINA + 1})\n\n"
        for i, (v, plek) in enumerate(vragen[begin:begin + VRAGEN_PER_PAGINA], begin + 1):
            uit += f"{i}. {v} ({plek})\n"
    rest = len(vragen) - VRAGEN_PER_PAGINA
    if rest > 0:
        staart = ("De overige vraag staat hierboven en wacht op een volgende ronde."
                  if rest == 1 else f"De overige {rest} staan hierboven en wachten op een volgende ronde.")
        uit += (f"\nDe eerste {VRAGEN_PER_PAGINA} vragen gaan als ronde mee naar de kerngroep; dat is wat een "
                f"sessie kan wegen. {staart}\n")
    uit += "\nVragen over patronen, schema's, de toetslijst en endpoints horen bij de koppelvlakspecificatie en staan hier niet.\n"
    return uit + "\n"


def invulblad(regels):
    """Het invulblad als eigen bestand: een regel per objecttype dat ontstaat of verandert,
    om naast het eigen model van een leverancier te leggen. Staat los van het leesdocument."""
    uit = ("# Invulblad bij de voorbeelduitwerking van leerroute 1\n\n"
           "Hoort bij [de opleiding van Jochem in het informatiemodel](leerroute-uitwerking-model-lr1-jochem.md) en is bedoeld voor een mappingronde: "
           "wie het voorbeeld naast het eigen model legt, noteert hier per regel de eigen term en de eigen plek. Per regel één van vier antwoorden: "
           "herken ik dit; heet bij ons anders (welke term); hangt bij ons anders (waaronder); ontbreekt. "
           "De kolom Beeld draagt het beeld-ID uit de kop in het document.\n\n"
           "| Fase | Beeld | Objecttype | Herken | Heet anders | Hangt anders | Ontbreekt |\n|---|---|---|---|---|---|---|\n")
    for r in regels["regels"]:
        if r["soort"] in ("ontstaat", "verandert") and r.get("plaat", "informatiemodel") == "informatiemodel":
            uit += f"| {r['fase']} | {r.get('beeld_id', '')} | {norm(r['objecttype'])} | | | | |\n"
    return uit


def regelregister(regels, per_fase):
    """Elke regel onder de titel van haar beeld, met bestand en bron als links, om naar te verwijzen."""
    faselinks = {f["nummer"]: f["link"] for f in regels["fasen"] if f.get("link")}
    bestand = {b["beeld"]: b["naam"] for blokken in per_fase.values() for b in blokken if b.get("beeld")}
    uit = "## Regelregister\n\nElke regel onder het ID en de titel van haar beeld (fase, stap, bestand) met de bron. Verwijs naar een beeld met zijn ID en naar een regel met dat ID en het objecttype.\n\n"
    vorige = None
    for r in regels["regels"]:
        beeld = r.get("beeld", "")
        if beeld != vorige:
            b = bestand.get(beeld)
            kop = " - ".join(x for x in (r.get("beeld_id"), beeld) if x)
            uit += (("\n" if vorige else "") + f"**{kop}** (fase {r['fase']}, {r['stap']}" + (f"; [{b}]({REGELMAP}/{b})" if b else "") + ")\n\n"
                    "| Soort | Objecttype | Instantie | Bron |\n|---|---|---|---|\n")
            vorige = beeld
        soort = r["soort"] + (" (conceptplaat)" if r.get("plaat") == "onderwijsontwerp" else "") + (f", uit {r['herkomst']}" if r.get("herkomst") else "")
        uit += f"| {soort} | {norm(r['objecttype'])} | {r['instantie']} | {bronlinks(r['bron'], faselinks)} |\n"
    return uit + "\n"


def hoofdplaatsectie(regels, per_fase):
    """De hoofdplaat als kaart bij het voorbeeld: welke stroom in welk beeld, en welke pijl daarbij hoort."""
    beeld_van = {}
    for blokken in per_fase.values():
        for b in blokken:
            if b.get("beeld"):
                beeld_van[b["beeld"]] = b.get("beeld_id")
    stromen = collections.OrderedDict()
    for r in regels["regels"]:
        if r["soort"] != "stroomt":
            continue
        sleutel = (norm(r["van"]), norm(r["naar"]))
        rij = stromen.setdefault(sleutel, {"koppeling": r.get("koppeling"), "pijl": r.get("pijl"), "beelden": []})
        bid = r.get("beeld_id")
        if bid and bid not in rij["beelden"]:
            rij["beelden"].append(bid)
    uit = ("## De hoofdplaat als kaart\n\n"
           "De beelden met een blauwe rand tonen een stroom tussen twee componenten. Die componenten en pijlen komen van "
           "de hoofdplaat informatiestromen; de plaat hieronder is de kaart waarop die lijnen te vinden zijn, "
           "getekend uit het model.\n\n"
           f"![De hoofdplaat informatiestromen van OKx, getekend uit het model]({HOOFDPLAAT})\n\n"
           "Alle stromen die dit voorbeeld gebruikt, met de beelden waarin ze voorkomen:\n\n"
           "| Van | Naar | Op de hoofdplaat | Beelden |\n|---|---|---|---|\n")
    for (van, naar), rij in stromen.items():
        pijl = rij["koppeling"] or ("geen pijl op de hoofdplaat" if rij["pijl"] == GEEN_PIJL else "zonder koppelingspecificatie")
        uit += f"| {van} | {naar} | {pijl} | {', '.join(rij['beelden'])} |\n"
    uit += ("\nEen stroom die het kaderscenario noemt en die de plaat nog niet kent, staat als \"geen pijl op de "
            "hoofdplaat\": dat is een signalering voor de plaat, geen omweg in het voorbeeld.\n\n")
    return uit


def systemensectie(componenten, regels):
    """Wat elk systeem doet, uit MORA via het ArchiMate-model, beperkt tot de systemen die het voorbeeld raakt."""
    if not componenten:
        return ""
    gebruikt = collections.Counter()
    for r in regels["regels"]:
        if r["soort"] == "stroomt":
            gebruikt[norm(r["van"])] += 1
            gebruikt[norm(r["naar"])] += 1
    rijen = [c for c in componenten["componenten"] if gebruikt.get(norm(c["naam"]))]
    if not rijen:
        return ""
    uit = ("## De systemen en wat zij doen\n\n"
           "De componenten in de stroombeelden komen uit het ArchiMate-model, dat de beschrijvingen van MORA draagt. "
           "Per systeem staat hieronder wat het doet en welke applicatiediensten het levert; zo is te zien waarom een "
           "stroom loopt zoals zij loopt.\n\n"
           "| Systeem | Wat het doet | Applicatiediensten |\n|---|---|---|\n")
    for c in sorted(rijen, key=lambda c: c["naam"]):
        definitie = c["definitie"] or "nog geen beschrijving in het model"
        diensten = ", ".join(d["naam"] for d in c["diensten"]) or "nog geen diensten in het model"
        uit += f"| {c['naam']} | {definitie} | {diensten} |\n"
    zonder = [c["naam"] for c in rijen if not c["definitie"]]
    if zonder:
        uit += ("\nZonder beschrijving in het model: " + ", ".join(sorted(zonder)) +
                ". Dat is een signalering voor het model, geen keuze van dit voorbeeld.\n")
    return uit + "\n"


def bouw(regels, model, begrippen, componenten=None, varianten=()):
    per_fase = blokken_per_fase(regels)
    per_variant = [(v, blokken_per_fase(v["tabel"])) for v in varianten]
    ankers = {b["beeld_id"]: anker(teken.beeldtitel(b)) for blokken in [per_fase] + [p for _, p in per_variant]
              for lijst in blokken.values() for b in lijst if b.get("beeld")}
    for blokken in [per_fase] + [p for _, p in per_variant]:
        for lijst in blokken.values():
            for b in lijst:
                b["ankers"] = ankers
    uit = leeswijzer(regels, model)
    uit += hoofdplaatsectie(regels, per_fase)
    uit += systemensectie(componenten, regels)
    for f in regels["fasen"]:
        regels_in_fase = [r for r in regels["regels"] if r["fase"] == f["nummer"]]
        uit += fase_sectie(f, per_fase.get(f["nummer"], []), regels_in_fase)
        for v, blokken in per_variant:
            uit += variantdeel(v, f["nummer"], blokken.get(f["nummer"], []), ankers)
    uit += familietabellen(regels, model, begrippen)
    uit += vragenpagina(regels)
    uit += regelregister(regels, per_fase)
    return uit


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--regels", type=pathlib.Path, default=REGELS)
    parser.add_argument("--model", type=pathlib.Path, default=MODEL)
    parser.add_argument("--begrippen", type=pathlib.Path, default=BEGRIPPEN)
    parser.add_argument("--uit", type=pathlib.Path, default=UIT)
    parser.add_argument("--invulblad", type=pathlib.Path, help=f"standaard {INVULBLAD.name} naast het document")
    args = parser.parse_args(argv)
    for pad, wat in ((args.regels, "regeltabel"), (args.model, "informatiemodel"), (args.begrippen, "begrippen")):
        if not pathlib.Path(pad).exists():
            print(f"{wat} niet gevonden: {pad}", file=sys.stderr)
            return 2
    regelmap = args.uit.parent / REGELMAP
    if not regelmap.is_dir():
        print(f"regelmap ontbreekt: {regelmap}; draai eerst teken-leerroute-uitwerking-model.py", file=sys.stderr)
        return 2
    componenten = json.loads(COMPONENTEN.read_text(encoding="utf-8")) if COMPONENTEN.exists() else None
    regels = lees(args.regels, "regeltabel")
    geladen, onbekend = varianten.laad(args.regels, regels)
    for pad in onbekend:
        print(f"waarschuwing: {pad.name} is geen bekende planningsvorm en staat niet in het document", file=sys.stderr)
    tekst = bouw(regels, lees(args.model, "informatiemodel"), lees(args.begrippen, "begrippen"), componenten, geladen)
    ontbrekend = [m.group(1) for m in re.finditer(r"\]\((img/regels/[^)]+)\)", tekst) if not (args.uit.parent / m.group(1)).exists()]
    if ontbrekend:
        print("regels zonder SVG: " + ", ".join(ontbrekend), file=sys.stderr)
        return 1
    args.uit.write_text(tekst, encoding="utf-8")
    print(f"document geschreven: {args.uit}")
    blad = args.invulblad or args.uit.parent / INVULBLAD.name
    bron = lees(args.regels, "regeltabel")
    blad.write_text(invulblad(bron), encoding="utf-8")
    print(f"invulblad geschreven: {blad}")
    # de aantallen aan het eind, zodat verlies opvalt zonder dat iemand het bestand hoeft te vergelijken
    beelden = len({r.get("beeld_id") for r in bron.get("regels", []) if r.get("beeld_id")})
    vragen = len(alle_vragen(bron))
    print(f"verwerkt: {beelden} beelden, {len(bron.get('regels', []))} regels, {vragen} vragen")
    return 0


if __name__ == "__main__":
    sys.exit(main())
