#!/usr/bin/env python3
"""De regels van de voorbeelduitwerking tekenen als SVG in ArchiMate-vormtaal.

Waarom dit script bestaat: het voorbeeld (de opleiding van Jochem, stap voor stap in
het informatiemodel) moet leesbaar zijn als een reeks korte, visuele regels, niet als
tekst. Elke regel uit de regeltabel wordt een zelfdragende SVG (geen externe fonts,
geen scripts), zodat hij op GitHub in markdown rendert en na een modelronde opnieuw
te maken is.

    python3 tools/scripts/teken-leerroute-uitwerking-model.py [--regels PAD] [--uit MAP]

Een planningsvorm naast de regeltabel (leerroute-uitwerking-model-lr1-<vorm>.json) wordt daarna getekend,
naar dezelfde map.

Drie soorten regels, in de kleuren en iconen van ArchiMate:
- ontstaat: rol (geel, rolicoon), processtap (geel, procesicoon), de objecttypen van
  de plaat (geel, business-objecticoon) met de instantie voor Jochem; "bestaat uit"
  als nesting; een aanname gestippeld; een scope-uitzondering grijs, en een
  object van de conceptplaat dat daar onderdeel van is ook (erf_grijs);
- verandert: als ontstaat, met de nieuwe toestand op het object;
- stroomt: van (blauw, componenticoon), het object op een gestippelde pijl, naar, met
  de koppeling-ID en de processtap als klein label.
"""

import argparse
import importlib.util
import html
import importlib.util
import json
import pathlib
import re
import sys

_spec = importlib.util.spec_from_file_location("leerroute_uitwerking_model_varianten", pathlib.Path(__file__).resolve().parent / "leerroute-uitwerking-model-varianten.py")
varianten = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(varianten)

REGELS = pathlib.Path("architecture/model/informatiemodel/leerroute-uitwerking-model-lr1.json")
UIT = pathlib.Path("architecture/model/informatiemodel/img/regels")
BUS, BUS_L, BUS_T = "#ffffb5", "#a8a85a", "#5a5a2a"
APP, APP_L, APP_T = "#b5ffff", "#5aa8a8", "#2a5a5a"
GRIJS, GRIJS_L, GRIJS_T = "#e8e8e8", "#9a9a9a", "#666666"
CONCEPT, CONCEPT_L, CONCEPT_T = "#efe6ff", "#9b86c9", "#4a3a78"  # objecttype van de conceptplaat
INK, MUTED, LIJN = "#1c1c1c", "#5b6663", "#d8ddda"
FONT = "Arial, Helvetica, sans-serif"
ICONS = {
    "object": '<rect x="2" y="3" width="12" height="10"/><path d="M2 6.5h12"/>',
    "proces": '<path d="M2 5h8V2l5 6-5 6v-3H2z"/>',
    "rol": '<rect x="2" y="5" width="10" height="6" rx="3"/><ellipse cx="12" cy="8" rx="2" ry="3"/>',
    "component": '<rect x="4" y="2" width="10" height="12"/><rect x="2" y="4" width="4" height="2.5"/><rect x="2" y="8.5" width="4" height="2.5"/>',
}
SOORTEN = {"ontstaat", "verandert", "stroomt", "bestaat"}
# een beeld met wat eerder ontstond staat in twee vlakken, zoals een ArchiMate-groepering met een tab: links
# grijs voor het verleden, rechts wit met de markeerkleur van de fasenplaten voor wat hier ontstaat. De
# objecten zelf houden hun ArchiMate-geel, zodat het herkenbaar business objects blijven.
VLAK_EERDER, VLAK_EERDER_L, VLAK_EERDER_T = "#f0f1ef", "#b4b9b3", "#6b726c"
VLAK_HIER, VLAK_HIER_L = "#ffffff", "#d9531e"
LEGENDA_HERKOMST = ("relatie van de plaat: het nieuwe object verwijst naar het eerder gemaakte", "processtap volgt op", "rol voert uit")
# waar elk object in het laatst getekende beeld staat: (type, instantie) -> (x, y, breedte); de
# herkomstlijnen lopen daartussen. De laatste tekenronde van een indeling wint, en dat is de getoonde.
POSITIES = {}


def tw(s, size=13, bold=False):
    """Geschatte tekstbreedte in px voor Arial; ruim genoeg zodat tekst niet in het icoon loopt."""
    return len(s) * size * (0.66 if bold else 0.6)


def icon(kind, x, y, kleur="#444"):
    return f'<g transform="translate({x:.0f},{y:.0f})" fill="none" stroke="{kleur}" stroke-width="1.3">{ICONS[kind]}</g>'


def box(x, y, w, h, fill, line, rx=0, dashed=False, patroon="5 3"):
    """dashed met patroon "5 3" markeert een aanname; relatielabels gebruiken "2 2"."""
    d = f' stroke-dasharray="{patroon}"' if dashed else ""
    return f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{rx}" fill="{fill}" stroke="{line}"{d}/>'


def text(x, y, s, size=13, bold=False, fill=INK, anchor="start"):
    fw = ' font-weight="bold"' if bold else ""
    return f'<text x="{x:.0f}" y="{y:.0f}" font-family="{FONT}" font-size="{size}"{fw} fill="{fill}" text-anchor="{anchor}">{html.escape(s)}</text>'


INSTANTIE_MAX_BREEDTE = 430  # een instantie breekt af in plaats van het vak op te rekken; twee vakken van
                             # deze maat passen naast elkaar binnen MAX_BREEDTE, dus de rij blijft leesbaar


def afbreken(tekst, maxw, size=14, bold=True):
    """Een tekst in regels die binnen maxw passen. Een woord dat zelf te breed is krijgt een eigen regel."""
    woorden, regels, huidige = str(tekst).split(), [], ""
    for w in woorden:
        proef = (huidige + " " + w).strip()
        if huidige and tw(proef, size, bold) > maxw:
            regels.append(huidige)
            huidige = w
        else:
            huidige = proef
    if huidige:
        regels.append(huidige)
    return regels or [""]


def element(x, y, kind, label, inst, fill=BUS, line=BUS_L, labelkleur=BUS_T, rx=0, dashed=False, toestand=None, verwijzing=None, verwijzingen=(), breedte=None):
    """Eén element: typelabel klein, instantie vet over zo veel regels als nodig, en eronder de toestand
    en de verwijzingen naar objecten buiten het blok. Geeft (svg, w, h).

    De instantie breekt af op INSTANTIE_MAX_BREEDTE. Zonder dat afbreken rekt een zin het vak op tot
    ver voorbij de breedte die een document aankan: een leeruitkomst die volgens het tuning model is
    geformuleerd is een volledige zin, en die maakte een beeld bijna twee keer zo breed.
    """
    extra = _extra(toestand, verwijzing, verwijzingen)
    regels = afbreken(inst, INSTANTIE_MAX_BREEDTE)
    w = max(120, max([tw(label, 12)] + [tw(r, 14, True) for r in regels] + [tw(e, 12) for e in extra]) + 42)
    if breedte:
        # een kolom van gelijke vakken (de groepen naast het aanbod) geeft een vaste breedte mee
        w = max(w, breedte)
    h = 48 + 18 * (len(regels) - 1) + 17 * len(extra)
    s = box(x, y, w, h, fill, line, rx, dashed) + icon(kind, x + w - 22, y + 5)
    s += text(x + 10, y + 18, label, 12, fill=labelkleur)
    for i, r in enumerate(regels):
        s += text(x + 10, y + 36 + 18 * i, r, 14, True)
    voet = y + 36 + 18 * (len(regels) - 1)
    for i, e in enumerate(extra):
        s += text(x + 10, voet + 17 + 17 * i, e, 12, fill=MUTED)
    return s, w, h


VOORSTEL_MERK = "toe te voegen aan het informatiemodel"
GEEN_PIJL = "geen pijl op de hoofdplaat"


def _merk_voorstel(item, r):
    """Een objecttype dat het informatiemodel nog niet draagt staat als voorstel op de plaat: gestippeld,
    met het merk in het vak. Zonder dat merk leest een voorstel als een feit, en daar bouwt een lezer op."""
    if r.get("voorstel"):
        item["aanname"] = True
        item["verwijzingen"] = [VOORSTEL_MERK] + [v for v in (item.get("verwijzingen") or []) if v]
    return item


def _extra(toestand, verwijzing, verwijzingen):
    uit = [f"toestand: {toestand}"] if toestand else []
    if verwijzing:
        uit.append(verwijzing)
    uit += [v for v in verwijzingen if v]
    return uit


RELATIE_AFSTAND = 56  # ruimte tussen twee objecten waar een relatielijn loopt
CONCEPTPLAAT = "Informatiemodel Onderwijsontwerp"


def relatielijn(x1, y, x2, soort, label, naar_rechts=True):
    """Een ArchiMate-relatie tussen twee objecten op dezelfde hoogte. naar_rechts: de relatie loopt van het
    linker object (van) naar het rechter (naar). Aggregatie: open ruit aan de kant van het geheel (van);
    compositie: gevulde ruit; specialisatie: open pijlpunt aan de kant van het algemene (naar);
    associatie: lijn, met een kleine pijlpunt als de plaat een richting geeft."""
    s = f'<path d="M{x1:.0f} {y:.0f}H{x2:.0f}" stroke="#444" stroke-width="1.3" fill="none"/>'
    geheel, deel = (x1, x2) if naar_rechts else (x2, x1)
    if soort in ("Aggregation", "Composition"):
        vulling = "#444" if soort == "Composition" else "#ffffff"
        r = 1 if geheel < deel else -1
        s += f'<path d="M{geheel:.0f} {y:.0f}l{7*r} -5l{7*r} 5l{-7*r} 5z" fill="{vulling}" stroke="#444" stroke-width="1.3"/>'
    elif soort == "Specialization":
        r = 1 if geheel < deel else -1
        s += f'<path d="M{deel:.0f} {y:.0f}l{-10*r} -6v12z" fill="#ffffff" stroke="#444" stroke-width="1.3"/>'
    elif label:
        r = 1 if geheel < deel else -1
        s += f'<path d="M{deel:.0f} {y:.0f}l{-8*r} -4v8z" fill="#444"/>'
    if label:
        s += text((x1 + x2) / 2, y - 5, label, 10, fill=MUTED, anchor="middle")
    return s


MAX_BREEDTE = 1000  # daarboven gaat een keten van relaties onder elkaar in plaats van naast elkaar


def relatielijn_v(x, y1, y2, soort, label, omlaag=True):
    """Verticale variant van relatielijn: van het object erboven (y1) naar het object eronder (y2)."""
    s = f'<path d="M{x:.0f} {y1:.0f}V{y2:.0f}" stroke="#444" stroke-width="1.3" fill="none"/>'
    geheel, deel = (y1, y2) if omlaag else (y2, y1)
    r = 1 if geheel < deel else -1
    if soort in ("Aggregation", "Composition"):
        vulling = "#444" if soort == "Composition" else "#ffffff"
        s += f'<path d="M{x:.0f} {geheel:.0f}l-5 {7*r}l5 {7*r}l5 {-7*r}z" fill="{vulling}" stroke="#444" stroke-width="1.3"/>'
    elif soort == "Specialization":
        s += f'<path d="M{x:.0f} {deel:.0f}l-6 {-10*r}h12z" fill="#ffffff" stroke="#444" stroke-width="1.3"/>'
    elif label:
        s += f'<path d="M{x:.0f} {deel:.0f}l-4 {-8*r}h8z" fill="#444"/>'
    if label:
        s += text(x + 8, (y1 + y2) / 2 + 4, label, 10, fill=MUTED)
    return s


OMWEG_MARGE = 22  # ruimte rechts van het breedste vak waar een omweglijn omhoog loopt
OMWEG_BAAN = 14   # afstand tussen twee omwegbanen, zodat verticale stukken niet samenvallen
OMWEG_REGEL = 14  # hoogte van een labelregel, voor twee omwegen die bij hetzelfde doel uitkomen
# een omweg loopt ver van zijn label af, dus kleur bindt de twee aan elkaar. De uitlijning op de hoogte
# van de pijlpunt blijft ernaast staan, zodat kleur niet het enige onderscheid is. De tinten zijn donker
# en onderling verschillend in helderheid, zodat ze ook op het gele vlak en in grijstint uit elkaar vallen
OMWEG_KLEUREN = ["#1f6fb2", "#b5651d", "#11776b", "#7a3b9e", "#a33a3a", "#4a4a4a"]
# boven de drie omwegen wordt een blok een rangeerterrein: de banen lopen om het hele beeld heen en
# winnen het niet meer van de verwijzing die er anders staat. Daarboven valt de tekenaar dus terug
OMWEG_MAX = 3
# verder terug dan drie objecten is een lijn niet meer te volgen; dan zegt de verwijzing onder het
# object meer, want die noemt de instantie. Draagt de relatie een label, dan is de lijn het wel waard
OMWEG_BEREIK = 3


def _de_moeite(objecten_in_blok, ander, label):
    """Of een relatie over afstand als lijn te tekenen is in plaats van als verwijzing."""
    if _omwegen_in_blok(objecten_in_blok) >= OMWEG_MAX:
        return False
    types = [it["type"] for it in objecten_in_blok if "type" in it]
    if ander not in types:
        return bool(label)
    return bool(label) or len(types) - types.index(ander) <= OMWEG_BEREIK


def _horizontaal_met_bruggen(x1, x2, y, banen, eigen):
    """Een horizontaal stuk dat met een boogje over elke andere baan heen gaat die het kruist.

    Het stuk stopt vlak voor de baan, maakt een boogje eroverheen en loopt verder. Daardoor raken de
    twee lijnen elkaar niet: wat overblijft is een brug, en geen kruising."""
    heen = x2 > x1
    kruist = sorted((bx for bx, y0, y1 in banen
                     if bx != eigen and min(x1, x2) < bx < max(x1, x2) and y0 <= y <= y1),
                    reverse=not heen)
    d = ""
    for bx in kruist:
        voor, na = (bx - 4, bx + 4) if heen else (bx + 4, bx - 4)
        d += f"H{voor:.0f}A4 4 0 0 {1 if heen else 0} {na:.0f} {y:.0f}"
    return d + f"H{x2:.0f}"


def relatielijn_omweg(x_bron, y_bron, x_doel, y_doel, baan, soort, label, naar_bron=True, banen=(), kleur="#444"):
    """Een relatie naar een object dat niet de buur is: haaks om de blokken heen, langs een goot rechts
    ervan. De baan ligt voorbij de rechterrand van alles ertussen, dus de lijn kruist geen vak.
    naar_bron: de relatie wijst naar het object dat hier wordt getekend (de bron van de lijn); anders
    wijst zij naar het object verder terug (het doel)."""
    heen = _horizontaal_met_bruggen(x_bron, baan, y_bron, banen, baan)
    terug = _horizontaal_met_bruggen(baan, x_doel, y_doel, banen, baan)
    s = (f'<path d="M{x_bron:.0f} {y_bron:.0f}{heen}V{y_doel:.0f}{terug}" '
         f'stroke="{kleur}" stroke-width="1.3" fill="none"/>')
    # het geheel draagt de ruit, het doel van de relatie draagt de punt
    punt_x, punt_y = (x_bron, y_bron) if naar_bron else (x_doel, y_doel)
    heel_x, heel_y = (x_doel, y_doel) if naar_bron else (x_bron, y_bron)
    if soort in ("Aggregation", "Composition"):
        vulling = kleur if soort == "Composition" else "#ffffff"
        s += (f'<path d="M{heel_x:.0f} {heel_y:.0f}l7 -5l7 5l-7 5z" '
              f'fill="{vulling}" stroke="{kleur}" stroke-width="1.3"/>')
    elif soort == "Specialization":
        s += f'<path d="M{punt_x:.0f} {punt_y:.0f}l10 -6v12z" fill="#ffffff" stroke="{kleur}" stroke-width="1.3"/>'
    elif label:
        s += f'<path d="M{punt_x:.0f} {punt_y:.0f}l8 -4v8z" fill="{kleur}"/>'
    return s


def objecten(x, y, items, uitzonderingen):
    """Rij van objecten met de relaties van de plaat als lijnen ertussen; nesting bij kinderen.
    Wordt de rij breder dan MAX_BREEDTE, dan gaat de keten na het eerste object onder elkaar.
    Geeft (svg, w, h)."""
    if any(it.get("over_afstand") for it in items):
        # een omweg vraagt verticale ruimte: dit blok gaat altijd als kolom
        return _objecten_kolom(x, y, items, uitzonderingen, alles_onder=True)
    svg, w, h = _objecten_rij(x, y, items, uitzonderingen)
    objs = [it for it in items if "type" in it]
    if w <= MAX_BREEDTE or len(objs) < 2:
        return svg, w, h
    svg, w, h = _objecten_kolom(x, y, items, uitzonderingen)
    if w <= MAX_BREEDTE:
        return svg, w, h
    # ook eerste object plus kolom te breed: alles onder elkaar
    return _objecten_kolom(x, y, items, uitzonderingen, alles_onder=True)


def _plekken_van_kinderen(plekken, kinderen):
    """Ook een genest object kan het doel van een omweg zijn (de planningsgroep die op de onderwijseenheid
    in het opleidingsprogramma gepland is); zijn plek komt uit POSITIES. Zonder plek viel de lijn weg."""
    for k in kinderen:
        if "type" not in k:
            continue
        plek = POSITIES.get((k["type"], k["instantie"]))
        if plek:
            kx, ky, kw = plek
            plekken[k["type"]] = (kx + kw, ky + 24)
        _plekken_van_kinderen(plekken, k.get("kinderen", []))


def _objecten_kolom(x, y, items, uitzonderingen, alles_onder=False):
    """Eerste object links; de rest als kolom rechts ervan, met verticale relatielijnen.
    alles_onder: ook het eerste object staat in de kolom."""
    eerste = items[0]
    svg1, w1, h1 = _objecten_rij(x, y, [eerste], uitzonderingen)
    kx = x if alles_onder else x + w1 + RELATIE_AFSTAND
    ky = y + h1 + 28 if alles_onder else y
    out = svg1
    lijnen = ""
    vorige_onder = None
    vorige_mid_x = None
    wachtende_relaties = []
    maxw = w1 if alles_onder else w1 + RELATIE_AFSTAND
    if alles_onder:
        vorige_onder = y + h1
    # waar elk getekend objecttype staat: (rechterrand, middenhoogte); voor een relatie over afstand
    plekken = {}
    _plekken_van_kinderen(plekken, eerste.get("kinderen", []))
    plekken[eerste["type"]] = (x + w1, y + 24)
    omwegen = []  # (bron_rechts, bron_mid, doel_type, soort, label) om na te tekenen als de goot bekend is
    for it in items[1:]:
        if "relatie" in it and "type" not in it:
            wachtende_relaties.append(it)
            continue
        svg_it, w_it, h_it = _objecten_rij(kx, ky, [it], uitzonderingen)
        out += svg_it
        # meerdere relaties op een object: een naar de buur als lijn, de rest met een omweg
        for i, wacht in enumerate(wachtende_relaties):
            soort = wacht.get("soort", "Association")
            label = wacht["relatie"]
            doel = wacht.get("ander")
            if wacht.get("over_afstand"):
                # het andere eind staat verder terug: haaks eromheen, langs een goot rechts van de blokken
                if doel in plekken:
                    omwegen.append((kx + w_it, ky + 24 + 14 * i, doel, soort, label, wacht.get("naar_rechts", True)))
            elif vorige_onder is None:
                # relatie tussen het eerste object (links) en dit object: horizontaal, op de hoogte van dit object
                lijnen += relatielijn(x + w1, ky + 24, kx, soort, label, wacht.get("naar_rechts", True))
            else:
                lijnen += relatielijn_v(kx + min(w_it, 120) / 2, vorige_onder, ky, soort, label, wacht.get("naar_rechts", True))
        wachtende_relaties = []
        _plekken_van_kinderen(plekken, it.get("kinderen", []))
        plekken.setdefault(it["type"], (kx + w_it, ky + 24))
        plekken[it["type"]] = (kx + w_it, ky + 24)
        vorige_onder = ky + h_it
        ky += h_it + 28
        maxw = max(maxw, w_it if alles_onder else w1 + RELATIE_AFSTAND + w_it)
    if omwegen:
        # elke omweg krijgt een eigen baan, de langste buitenom, zodat geen twee verticale stukken
        # samenvallen en elke lijn van begin tot eind te volgen is
        op_lengte = sorted(omwegen, key=lambda o: abs(plekken[o[2]][1] - o[1]))
        buitenste = x + maxw + OMWEG_MARGE + (len(op_lengte) - 1) * OMWEG_BAAN
        # elke baan met haar verticale bereik, zodat een lijn die eroverheen moet een brug krijgt
        banen = [(x + maxw + OMWEG_MARGE + i * OMWEG_BAAN,
                  min(o[1], plekken[o[2]][1]), max(o[1], plekken[o[2]][1]))
                 for i, o in enumerate(op_lengte)]
        bezet = {}
        for i, (bron_x, bron_y, doel, soort, label, naar_rechts) in enumerate(op_lengte):
            doel_x, doel_y = plekken[doel]
            # komen er twee omwegen bij hetzelfde doel uit, dan schuift de tweede aankomst een regel op;
            # anders vallen twee pijlpunten samen en is niet te zien welk label bij welke lijn hoort
            rij = bezet.get(doel, 0)
            bezet[doel] = rij + 1
            doel_y += rij * OMWEG_REGEL
            baan = banen[i][0]
            # kleur verschijnt waar zij iets onderscheidt; bij een enkele omweg valt er niets te
            # onderscheiden en blijft het beeld in de gewone lijnkleur
            kleur = OMWEG_KLEUREN[i % len(OMWEG_KLEUREN)] if len(op_lengte) > 1 else "#444"
            lijnen += relatielijn_omweg(bron_x, bron_y, doel_x, doel_y, baan, soort, label, naar_rechts, banen, kleur)
            if label:
                # het label staat op de hoogte van de pijlpunt, voorbij alle banen, in de kleur van de lijn.
                # welk eind de punt draagt hangt af van de richting van de relatie
                punt_y = bron_y if naar_rechts else doel_y
                lijnen += text(buitenste + 8, punt_y + 4, label, 10, fill=kleur)
        breedste = max((tw(lab, 10) for *_, lab, _ in omwegen), default=0)
        maxw = buitenste - x + 8 + (breedste + 10 if breedste else 0)
    return out + lijnen, maxw, max(h1, ky - 28 - y)


STROOMGAT = 24  # tussenruimte tussen objecten die samen over een pijl gaan en geen relatielijn delen


def _objecten_rij(x, y, items, uitzonderingen, verbind=False):
    """verbind: de objecten gaan samen over een pijl; waar geen relatielijn loopt, staan ze iets verder uit elkaar."""
    out, cx, maxh = "", x, 0
    lijnen = ""
    vorige_rand = None  # rechterrand en middenhoogte van het vorige object
    na_relatie = False
    for it in items:
        if "relatie" in it and "type" not in it:
            # een relatie tussen het vorige en het volgende object: lijn met ruit of pijl
            it_soort = it.get("soort", "Association")
            if vorige_rand:
                x1, ym = vorige_rand
                afstand = max(RELATIE_AFSTAND, tw(it["relatie"], 10) + 24)  # de lijn is minstens zo lang als het label
                lijnen += relatielijn(x1, ym, x1 + afstand, it_soort, it["relatie"], it.get("naar_rechts", True))
                cx = x1 + afstand
                na_relatie = True
            continue
        if verbind and vorige_rand and not na_relatie:
            cx = vorige_rand[0] + STROOMGAT
        na_relatie = False
        dashed = it.get("aanname", False)
        buiten = it["type"] in uitzonderingen
        fill, line, lk = (GRIJS, GRIJS_L, GRIJS_T) if buiten else (BUS, BUS_L, BUS_T)
        if it.get("plaat") == "onderwijsontwerp":
            fill, line, lk = CONCEPT, CONCEPT_L, CONCEPT_T
        if it.get("grijs"):
            fill, line, lk = GRIJS, GRIJS_L, GRIJS_T
        if it.get("kinderen"):
            # een container toont, net als een los element, de toestand en verwijzingen onder de instantie
            extra = _extra(it.get("toestand"), it.get("verwijzing"), it.get("verwijzingen", ()))
            kop = 42 + 17 * len(extra)
            inst_regels = afbreken(it["instantie"], INSTANTIE_MAX_BREEDTE)
            kop = 42 + 18 * (len(inst_regels) - 1) + 17 * len(extra)
            ksvg, kw, kh = _kinderen(cx + 14, y + kop, it["kinderen"], uitzonderingen)
            w = max([kw + 24, tw(it["type"], 12) + 42] + [tw(r, 14, True) + 42 for r in inst_regels]
                    + [tw(e, 12) + 42 for e in extra])
            h = kop + kh + 10
            out += box(cx, y, w, h, fill, line, 0, dashed) + icon("object", cx + w - 22, y + 5)
            out += text(cx + 10, y + 18, it["type"], 12, fill=lk) + ksvg
            for i, r in enumerate(inst_regels):
                out += text(cx + 10, y + 36 + 18 * i, r, 14, True)
            voet = y + 36 + 18 * (len(inst_regels) - 1)
            for i, e in enumerate(extra):
                out += text(cx + 10, voet + 17 + 17 * i, e, 12, fill=MUTED)
        else:
            s, w, h = element(cx, y, "object", it["type"], it["instantie"], fill, line, lk, 0, dashed, it.get("toestand"), it.get("verwijzing"), it.get("verwijzingen", ()))
            out += s
        POSITIES[(it["type"], it["instantie"])] = (cx, y, w)
        vorige_rand = (cx + w, y + 24)
        cx += w + 8
        maxh = max(maxh, h)
    return out + lijnen, cx - x - 8, maxh


STROOM_MAX_BREEDTE = 1000  # breder dan dit: de keten over een pijl loopt door op een volgende rij


def _objecten_rijen(x, y, items, uitzonderingen, maxbreedte=STROOM_MAX_BREEDTE):
    """De objecten over een pijl, naast elkaar; wordt de rij breder dan maxbreedte, dan gaat de keten
    verder op een volgende rij. Een relatie blijft bij het object dat volgt.
    Geeft (svg, w, h, rijen) met per rij (y, rechterrand)."""
    groepen, wacht = [], []
    for it in items:
        wacht.append(it)
        if "type" in it:
            groepen.append(wacht)
            wacht = []
    rijen, huidige = [], []
    for g in groepen:
        proef = huidige + g
        _, w, _ = _objecten_rij(x, y, proef, uitzonderingen, True)
        if huidige and w > maxbreedte:
            rijen.append(huidige)
            huidige = list(g)
        else:
            huidige = proef
    if huidige:
        rijen.append(huidige)
    out, ry, maxw, uit = "", y, 0, []
    for i, rij in enumerate(rijen):
        # een relatie aan het begin van een vervolgrij hoort bij het vorige object: als verwijzing tonen
        if rij and "type" not in rij[0]:
            rel = rij.pop(0)
            label = rel["relatie"] or STANDAARDLABEL.get(rel["soort"], "hangt aan")
            ander = rel.get("ander", "")
            tekst = f"{ander} {label}".strip() if rel.get("naar_rechts", True) else f"{label} {ander}".strip()
            # zoals elke verwijzing: met de waarde van het andere eind, anders blijft "hangt aan" in de lucht hangen
            if rel.get("ander_instantie"):
                tekst += f": {rel['ander_instantie']}"
            rij[0].setdefault("verwijzingen", []).append(tekst)
        svg, w, h = _objecten_rij(x, ry, rij, uitzonderingen, True)
        out += svg
        uit.append((ry, x + w))
        maxw = max(maxw, w)
        ry += h + 28
    return out, maxw, ry - 28 - y, uit


KINDEREN_MAX_BREEDTE = 700  # breder dan dit: de kinderen onder elkaar in plaats van naast elkaar


def _kinderen(x, y, items, uitzonderingen):
    """Kinderen van een container: naast elkaar, of onder elkaar als de rij te breed wordt."""
    svg, w, h = _objecten_rij(x, y, items, uitzonderingen)
    # bestaande objecten staan onder elkaar: elk krijgt een herkomstlijn naar rechts, en naast elkaar
    # liep de lijn van het linker kind dwars door zijn buur
    gestapeld = any(it.get("bestaat") for it in items)
    if (w <= KINDEREN_MAX_BREEDTE and not gestapeld) or len(items) < 2:
        return svg, w, h
    out, ky, maxw = "", y, 0
    for it in items:
        s, iw, ih = _objecten_rij(x, ky, [it], uitzonderingen)
        out += s
        ky += ih + 8
        maxw = max(maxw, iw)
    return out, maxw, ky - 8 - y


KOP = 30  # ruimte bovenin voor de beeldtitel
ZIN_MAX_BREEDTE = 1000  # de zin onder een beeld loopt door op een volgende regel


def alinea(x, y, tekst, size=14, maxw=ZIN_MAX_BREEDTE, fill=MUTED):
    """Een zin over meer regels als hij breder wordt dan maxw. Geeft (svg, breedte, hoogte)."""
    woorden, regels, huidige = tekst.split(), [], ""
    for w in woorden:
        proef = (huidige + " " + w).strip()
        if huidige and tw(proef, size) > maxw:
            regels.append(huidige); huidige = w
        else:
            huidige = proef
    if huidige:
        regels.append(huidige)
    svg = "".join(text(x, y + i * (size + 5), r, size, fill=fill) for i, r in enumerate(regels))
    return svg, max([tw(r, size) for r in regels] + [0]), (len(regels) - 1) * (size + 5) if regels else 0


def wrap(W, H, body, dashed=False, titel=None):
    rand = ' stroke-dasharray="6 4"' if dashed else ""
    kop = text(12, 22, titel, 15, True) if titel else ""
    W = max(W, tw(titel or "", 15, True) + 24)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.0f} {H:.0f}" width="{W:.0f}" height="{H:.0f}">'
            f'<rect x="0.5" y="0.5" width="{W-1:.0f}" height="{H-1:.0f}" rx="10" fill="#ffffff" stroke="{LIJN}"{rand}/>{kop}{body}</svg>')


HERKOMST_BAAN = 10  # afstand tussen de verticale stukken van twee herkomstlijnen
LINKS_BAAN = 10  # afstand tussen de verticale stukken van twee lijnen in de kolom links


def _herkomstlijnen(blok, rand):
    """Per relatie een haakse lijn van het bestaande object links naar het object dat hier ontstaat: eruit
    op de hoogte van de kop, een eigen verticale baan in de goot, en erin met het label van de plaat.
    Staan de lagen gelijk, dan is de lijn recht. De lijnen komen na de vakken, anders verdwijnt de
    pijlpunt naar een genest object onder zijn ouder."""
    uit, gelabeld, per_eind = "", set(), {}
    for i, l in enumerate(blok.get("herkomstlijnen") or []):
        if l["bron"] not in POSITIES or l["doel"] not in POSITIES:
            continue
        bx, by, bw = POSITIES[l["bron"]]
        dx, dy, _ = POSITIES[l["doel"]]
        # elke lijn een eigen ankerpunt: een tweede lijn uit of naar hetzelfde vak schuift een stap op
        kb = per_eind.get(("uit", l["bron"]), 0)
        kd = per_eind.get(("in", l["doel"]), 0)
        per_eind[("uit", l["bron"])], per_eind[("in", l["doel"])] = kb + 1, kd + 1
        x1, y1, x2, y2 = bx + bw, by + 24 + ANKER_STAP * kb, dx, dy + 24 + ANKER_STAP * kd
        baan = rand + 16 + i * HERKOMST_BAAN
        uit += (f'<path class="herkomstlijn" d="M{x1:.0f} {y1:.0f}H{baan:.0f}V{y2:.0f}H{x2:.0f}" '
                f'stroke="#444" stroke-width="1.3" fill="none"/>')
        # dezelfde notatie als relatielijn: ruit aan het geheel, open punt aan het algemene, en een pijlpunt
        # bij een associatie met een richting (label); beide einden lopen horizontaal het vak in
        (gx, gy, gr), (dx_, dy_, dr) = ((x1, y1, 1), (x2, y2, -1)) if l["naar_rechts"] else ((x2, y2, -1), (x1, y1, 1))
        if l["soort"] in ("Aggregation", "Composition"):
            vulling = "#444" if l["soort"] == "Composition" else "#ffffff"
            uit += f'<path d="M{gx:.0f} {gy:.0f}l{7*gr} -5l{7*gr} 5l{-7*gr} 5z" fill="{vulling}" stroke="#444" stroke-width="1.3"/>'
        elif l["soort"] == "Specialization":
            uit += f'<path d="M{dx_:.0f} {dy_:.0f}l{10*dr} -6v12z" fill="#ffffff" stroke="#444" stroke-width="1.3"/>'
        elif l["label"]:
            # gerichte associatie: open pijlpunt, zodat zij niet lijkt op de volle punt van een trigger
            uit += f'<path d="M{dx_ + 9*dr:.0f} {dy_ - 5:.0f}L{dx_:.0f} {dy_:.0f}L{dx_ + 9*dr:.0f} {dy_ + 5:.0f}" fill="none" stroke="#444" stroke-width="1.3"/>'
        if l["label"] and (l["doel"], l["label"]) not in gelabeld:
            # naast de eigen baan, in de goot: bij het doel valt het label achter de rand van zijn ouder.
            # komen meer lijnen met hetzelfde label bij een doel uit, dan staat het label er een keer
            gelabeld.add((l["doel"], l["label"]))
            uit += text(baan + 6, y2 - 5, l["label"], 10, fill=MUTED)
    return uit


def _kleur(it, uitzonderingen):
    """Vulling, rand en labelkleur van een object, zoals _objecten_rij die kiest."""
    fill, line, lk = (GRIJS, GRIJS_L, GRIJS_T) if it["type"] in uitzonderingen else (BUS, BUS_L, BUS_T)
    if it.get("plaat") == "onderwijsontwerp":
        fill, line, lk = CONCEPT, CONCEPT_L, CONCEPT_T
    if it.get("grijs"):
        fill, line, lk = GRIJS, GRIJS_L, GRIJS_T
    return fill, line, lk


def _maat(it):
    """(breedte, kophoogte, hoogte als blad) van een object, met dezelfde rekenregels als element() en de
    container in _objecten_rij; kinderen staan in deze vorm altijd onder elkaar."""
    extra = _extra(it.get("toestand"), it.get("verwijzing"), it.get("verwijzingen", ()))
    regels = afbreken(it["instantie"], INSTANTIE_MAX_BREEDTE)
    eigen = max(120, max([tw(it["type"], 12)] + [tw(r, 14, True) for r in regels] + [tw(e, 12) for e in extra]) + 42)
    kinderen = [k for k in it.get("kinderen", []) if "type" in k]
    w = max([eigen] + [_maat(k)[0] + 28 for k in kinderen])
    return w, 42 + 18 * (len(regels) - 1) + 17 * len(extra), 48 + 18 * (len(regels) - 1) + 17 * len(extra)


def _plat(items, diepte=0):
    """Pre-order: (object, diepte, relatie ervoor). Een relatie-item tussen twee objecten bovenaan hoort
    bij het object erna; een relatie over afstand past niet in deze vorm (None)."""
    uit, wacht = [], None
    for it in items:
        if "type" not in it:
            if it.get("over_afstand"):
                return None
            wacht = it
            continue
        uit.append((it, diepte, wacht))
        wacht = None
        sub = _plat(it.get("kinderen", []), diepte + 1)
        if sub is None:
            return None
        uit += sub
    return uit


class _Kant:
    """De verticale cursor van een kolom: waar het volgende object kan beginnen, met de open containers."""
    def __init__(self, y):
        self.cursor, self.open, self.laatste_bodem = y, [], y

    def sluit_tot(self, diepte):
        while self.open and self.open[-1][1] >= diepte:
            it, d = self.open.pop()
            it["_bodem"] = self.laatste_bodem + 10
            self.laatste_bodem = it["_bodem"]
            self.cursor = it["_bodem"] + (28 if d == 0 else 8)

    def plaats(self, it, diepte, y):
        it["_y"] = y
        _, kop, blad = _maat(it)
        if [k for k in it.get("kinderen", []) if "type" in k]:
            self.open.append((it, diepte))
            self.cursor = y + kop
        else:
            it["_bodem"] = y + blad
            self.laatste_bodem = it["_bodem"]
            self.cursor = it["_bodem"] + (28 if diepte == 0 else 8)


NAAST_BAAN = 8   # afstand tussen de geknikte lijnen naar groepen die onder hun anker schuiven


def _uitgelijnd(lx, rx, y, links, rechts, lijnen, uitzonderingen, naast=()):
    """Beide kolommen onder elkaar, met elk paar uit een herkomstlijn op dezelfde hoogte: de laag van de
    specificatie naast de laag van het aanbod. Geeft (svg links, svg rechts, hoogte), of None als de paren
    niet in dezelfde volgorde staan of een relatie over afstand loopt; dan valt het beeld terug op twee
    gewone kolommen."""
    pl, pr = _plat(links), _plat(rechts)
    if pl is None or pr is None:
        return None
    paar = {}
    for l in lijnen:
        # trekt een object twee lijnen (de toets en haar herkansing), dan lijnt het uit met de eerste
        paar.setdefault(l["bron"], l["doel"])
    sleutel = lambda it: (it["type"], it["instantie"])
    # groepen naast het aanbod: per anker de groepen die erop gepland zijn, in volgorde
    anker = {}
    for g in naast:
        anker.setdefault(g.get("anker"), []).append(g)
    kg, geplaatst = _Kant(y), []
    rechts_geplaatst = set()

    def groepen_bij(r_it, yy):
        gs = anker.pop(sleutel(r_it), [])
        return (max(yy, kg.cursor) if gs else yy), gs

    def plaats_groepen(gs, yy):
        for n, g in enumerate(gs):
            kg.plaats(g, 0, yy if n == 0 else kg.cursor)
            geplaatst.append(g)
    volgorde = [sleutel(it) for it, _, _ in pr]
    gepaard = [volgorde.index(paar[sleutel(it)]) for it, _, _ in pl if paar.get(sleutel(it)) in volgorde]
    if gepaard != sorted(gepaard):
        return None
    doelen = set(paar.values())
    kl, kr = _Kant(y), _Kant(y)
    i = j = 0
    while i < len(pl) or j < len(pr):
        l = pl[i] if i < len(pl) else None
        r = pr[j] if j < len(pr) else None
        if l and paar.get(sleutel(l[0])) is not None and r and paar[sleutel(l[0])] == sleutel(r[0]):
            kl.sluit_tot(l[1]); kr.sluit_tot(r[1])
            extra = 16 if r[2] is not None and r[1] == 0 else 0
            yy, gs = groepen_bij(r[0], max(kl.cursor, kr.cursor + extra))
            kl.plaats(l[0], l[1], yy); kr.plaats(r[0], r[1], yy)
            rechts_geplaatst.add(sleutel(r[0]))
            plaats_groepen(gs, yy)
            i += 1; j += 1
        elif l and (paar.get(sleutel(l[0])) is None or paar[sleutel(l[0])] in rechts_geplaatst):
            # geen paar, of het doel staat al naast een eerder object (twee bronnen naar een doel): links verder
            kl.sluit_tot(l[1]); kl.plaats(l[0], l[1], kl.cursor); i += 1
        elif r and sleutel(r[0]) not in doelen or (r and l is None):
            kr.sluit_tot(r[1])
            yy, gs = groepen_bij(r[0], kr.cursor + (16 if r[2] is not None and r[1] == 0 else 0))
            kr.plaats(r[0], r[1], yy); j += 1
            rechts_geplaatst.add(sleutel(r[0]))
            plaats_groepen(gs, yy)
        else:
            return None
    kl.sluit_tot(0); kr.sluit_tot(0)
    # een groep zonder anker in deze kolom komt onderaan
    plaats_groepen([g for gs in anker.values() for g in gs], kg.cursor)

    def teken_kolom(plat, x0, breedte=None):
        out, lijnen_svg, vorige = "", "", None
        for it, diepte, rel in plat:
            x = x0 + 14 * diepte
            w, kop, _ = _maat(it)
            fill, line, lk = _kleur(it, uitzonderingen)
            if [k for k in it.get("kinderen", []) if "type" in k]:
                extra = _extra(it.get("toestand"), it.get("verwijzing"), it.get("verwijzingen", ()))
                regels = afbreken(it["instantie"], INSTANTIE_MAX_BREEDTE)
                out += box(x, it["_y"], w, it["_bodem"] - it["_y"], fill, line, 0, it.get("aanname", False))
                out += icon("object", x + w - 22, it["_y"] + 5) + text(x + 10, it["_y"] + 18, it["type"], 12, fill=lk)
                for k, regel in enumerate(regels):
                    out += text(x + 10, it["_y"] + 36 + 18 * k, regel, 14, True)
                voet = it["_y"] + 36 + 18 * (len(regels) - 1)
                for k, e in enumerate(extra):
                    out += text(x + 10, voet + 17 + 17 * k, e, 12, fill=MUTED)
            else:
                svg, w, _ = element(x, it["_y"], "object", it["type"], it["instantie"], fill, line, lk, 0, it.get("aanname", False),
                                    it.get("toestand"), it.get("verwijzing"), it.get("verwijzingen", ()), breedte)
                out += svg
            POSITIES[(it["type"], it["instantie"])] = (x, it["_y"], w)
            if diepte == 0:
                if rel is not None and vorige is not None:
                    lijnen_svg += relatielijn_v(x0 + 60, vorige, it["_y"], rel.get("soort", "Association"), rel["relatie"], rel.get("naar_rechts", True))
                vorige = it["_bodem"]
        return out + lijnen_svg

    hoogte = max([it["_bodem"] for it, _, _ in pl + pr] + [it["_bodem"] for it in geplaatst] + [y]) - y
    rsvg = teken_kolom(pr, rx)
    if geplaatst:
        rsvg += _teken_naast(rx, rechts, geplaatst, list(naast), teken_kolom)
    return teken_kolom(pl, lx), rsvg, hoogte


def _naast_x(rx, rechts, naast):
    """De linkerrand van de kolom met groepen: voorbij het breedste aanbod en de labels van de relaties."""
    mid_w = max([_maat(it)[0] for it in rechts if "type" in it] + [0])
    labelw = max([tw(g["anker_rel"]["label"], 10) for g in naast if g.get("anker_rel")] + [0])
    knikken = sum(1 for g in naast if g.get("_y") is not None and g.get("anker") in POSITIES
                  and POSITIES[g["anker"]][1] != g["_y"])
    return rx + mid_w + labelw + 40 + NAAST_BAAN * knikken


def _teken_naast(rx, rechts, geplaatst, volgorde, teken_kolom):
    """De groepen in hun kolom, met een lijn naar het aanbod waarop ze gepland zijn. Staat een groep op
    de hoogte van haar anker, dan is de lijn recht; anders knikt zij in een eigen baan vlak voor de kolom."""
    gx = _naast_x(rx, rechts, volgorde)
    plat = []
    for i, g in enumerate(geplaatst):
        rel = g.get("groep_rel")
        voorganger = volgorde[volgorde.index(g) - 1] if volgorde.index(g) > 0 else None
        if rel and not (i > 0 and geplaatst[i - 1] is voorganger):
            # de groep erboven in de kolom is niet de groep van de relatie: verwijzing in plaats van lijn
            g["verwijzingen"].insert(0, g.get("_groep_ref"))
            rel = None
        plat.append((g, 0, rel))
    # Niels van Duin, 25 november 2026: de vakken in de groepenkolom even breed
    out = teken_kolom(plat, gx, max(_maat(g)[0] for g in geplaatst))
    lijnen, gelabeld, knik = "", set(), 0
    for g in geplaatst:
        if not g.get("anker") or g["anker"] not in POSITIES:
            continue
        ax, ay, aw = POSITIES[g["anker"]]
        x1, y1, y2 = ax + aw, ay + 24, g["_y"] + 24
        if y1 == y2:
            d = f"M{x1:.0f} {y1:.0f}H{gx:.0f}"
        else:
            mx = gx - 14 - NAAST_BAAN * knik
            knik += 1
            d = f"M{x1:.0f} {y1:.0f}H{mx:.0f}V{y2:.0f}H{gx:.0f}"
        lijnen += f'<path class="naastlijn" d="{d}" stroke="#444" stroke-width="1.3" fill="none"/>'
        rel = g["anker_rel"]
        if rel["label"] and rel["soort"] == "Association":
            # gerichte associatie: open punt aan het eind waar de relatie naartoe wijst
            if rel["naar_rechts"]:
                lijnen += f'<path d="M{gx - 9:.0f} {y2 - 5:.0f}L{gx:.0f} {y2:.0f}L{gx - 9:.0f} {y2 + 5:.0f}" fill="none" stroke="#444" stroke-width="1.3"/>'
            else:
                lijnen += f'<path d="M{x1 + 9:.0f} {y1 - 5:.0f}L{x1:.0f} {y1:.0f}L{x1 + 9:.0f} {y1 + 5:.0f}" fill="none" stroke="#444" stroke-width="1.3"/>'
        if rel["label"] and (g["anker"], rel["label"]) not in gelabeld:
            gelabeld.add((g["anker"], rel["label"]))
            lijnen += text(x1 + 12, y1 - 5, rel["label"], 10, fill=MUTED)
    return out + lijnen + _naast_groeplijnen(geplaatst)


def _naast_extra(naast):
    """De breedte die de banen rechts van de kolom vragen, voor relaties naar een groep verder terug."""
    lijnen = [g for g in naast if g.get("groep_doel")]
    if not lijnen:
        return 0
    return 16 + NAAST_BAAN * len(lijnen) + max(tw(g["groep_doel_rel"]["label"], 10) for g in lijnen) + 10


def _naast_groeplijnen(geplaatst):
    """Elk object met een relatie naar een groep verder terug in de kolom krijgt een lijn langs een eigen
    baan rechts van de kolom. Het label staat een keer per groep, en niet als de lijn naar het object
    direct onder de groep het al draagt."""
    lijnen = [g for g in geplaatst if g.get("groep_doel") in POSITIES and (g["type"], g["instantie"]) in POSITIES]
    if not lijnen:
        return ""
    rand = max(POSITIES[(g["type"], g["instantie"])][0] + POSITIES[(g["type"], g["instantie"])][2] for g in geplaatst
               if (g["type"], g["instantie"]) in POSITIES)
    gelabeld = {(geplaatst[i - 1]["type"], geplaatst[i - 1]["instantie"], g["groep_rel"]["relatie"])
                for i, g in enumerate(geplaatst) if i > 0 and g.get("groep_rel")}
    uit, per_doel = "", {}
    totaal = {}
    for g in lijnen:
        totaal[g["groep_doel"]] = totaal.get(g["groep_doel"], 0) + 1
    for k, g in enumerate(lijnen):
        bx, by, bw = POSITIES[(g["type"], g["instantie"])]
        dx, dy, dw = POSITIES[g["groep_doel"]]
        baan = rand + 16 + NAAST_BAAN * k
        # elke lijn een eigen ankerpunt aan de groep: de lijn in de buitenste baan komt het hoogst binnen,
        # zodat zij de banen binnen haar niet kruist
        n = per_doel.get(g["groep_doel"], 0)
        per_doel[g["groep_doel"]] = n + 1
        x1, y1, x2, y2 = bx + bw, by + 24, dx + dw, dy + 24 + 6 + 8 * (totaal[g["groep_doel"]] - 1 - n)
        uit += (f'<path class="naastlijn-groep" d="M{x1:.0f} {y1:.0f}H{baan:.0f}V{y2:.0f}H{x2:.0f}" '
                f'stroke="#444" stroke-width="1.3" fill="none"/>')
        rel = g["groep_doel_rel"]
        if rel["soort"] in ("Aggregation", "Composition") and rel["naar_rechts"]:
            # de groep verder terug is het geheel: de ruit aan haar kant
            vulling = "#444" if rel["soort"] == "Composition" else "#ffffff"
            uit += f'<path d="M{x2 + 14:.0f} {y2:.0f}l-7 -5l-7 5l7 5z" fill="{vulling}" stroke="#444" stroke-width="1.3"/>'
        elif rel["label"] and rel["soort"] == "Association" and not rel["naar_rechts"]:
            uit += f'<path d="M{x2 + 9:.0f} {y2 - 5:.0f}L{x2:.0f} {y2:.0f}L{x2 + 9:.0f} {y2 + 5:.0f}" fill="none" stroke="#444" stroke-width="1.3"/>'
        sleutel = (*g["groep_doel"], rel["label"])
        if rel["label"] and sleutel not in gelabeld:
            gelabeld.add(sleutel)
            uit += text(rand + 16 + NAAST_BAAN * len(lijnen) + 6, y2 + 4, rel["label"], 10, fill=MUTED)
    return uit


VLAK_RAND = 14   # binnenmarge van een vlak
TAB_H = 22       # hoogte van de tab met de naam van het vlak


def _rol_en_stap(x, y, wie, stap, verwijzing=None):
    """De rol boven de processtap, met een toewijzing ertussen (ArchiMate: bolletje aan de rol, punt aan
    de stap). Geeft (svg, breedte, hoogte, stapvak (x, y, w, h))."""
    rol, rw, rh = element(x, y, "rol", "rol", wie or "", BUS, BUS_L, BUS_T, 8)
    sy = y + rh + 26
    st, sw, sh = element(x, sy, "proces", "processtap", stap, BUS, BUS_L, BUS_T, 8, verwijzing=verwijzing)
    mx = x + 30
    lijn = (f'<path class="toewijzing" d="M{mx} {y + rh}V{sy}" stroke="#444" stroke-width="1.3" fill="none"/>'
            f'<circle cx="{mx}" cy="{y + rh}" r="3" fill="#444"/>'
            f'<path d="M{mx} {sy}l-4 -8h8z" fill="#444"/>')
    return rol + st + lijn, max(rw, sw), sy + sh - y, (x, sy, sw, sh)


def _vlak(x, y, w, h, naam, fill, line, tekstkleur, klasse, dik=False):
    """Een vlak als ArchiMate-groepering: een tab met de naam linksboven en een rechthoek eronder."""
    breed = ' stroke-width="2"' if dik else ""
    tw_ = tw(naam, 12, True) + 20
    return (f'<rect x="{x:.0f}" y="{y:.0f}" width="{tw_:.0f}" height="{TAB_H}" fill="{fill}" stroke="{line}"{breed}/>'
            f'<rect class="{klasse}" x="{x:.0f}" y="{y + TAB_H:.0f}" width="{w:.0f}" height="{h - TAB_H:.0f}" fill="{fill}" stroke="{line}"{breed}/>'
            + text(x + 10, y + 15, naam, 12, True, fill=tekstkleur))


def _legenda_herkomst(x, y):
    """Een strook onderin het beeld met de drie relaties, voor wie de tekst niet leest. Geeft (svg, breedte)."""
    uit, cx = "", x
    tekens = (
        # de relatielijn zelf draagt de notatie van haar relatie (ruit, open punt of niets); de legenda toont de lijn
        lambda a: f'<path d="M{a} {y - 4}H{a + 30}" stroke="#444" stroke-width="1.3"/>',
        lambda a: f'<path d="M{a} {y - 4}H{a + 30}" stroke="#444" stroke-width="1.5"/><path d="M{a + 30} {y - 4}l-10 -5v10z" fill="#444"/>',
        lambda a: (f'<circle cx="{a}" cy="{y - 4}" r="3" fill="#444"/><path d="M{a} {y - 4}H{a + 30}" stroke="#444" stroke-width="1.3"/>'
                   f'<path d="M{a + 30} {y - 4}l-8 -4v8z" fill="#444"/>'),
    )
    for teken, uitleg in zip(tekens, LEGENDA_HERKOMST):
        uit += teken(cx) + text(cx + 38, y, uitleg, 11, fill=MUTED)
        cx += 38 + tw(uitleg, 11) + 28
    return uit, cx - x


def _regel_herkomst(blok, uitzonderingen):
    """Een beeld met wat eerder ontstond: twee vlakken naast elkaar. Links, grijs, de processtap waarin het
    object ontstond met zijn rol erboven en de objecten eronder; rechts, wit met een oranje rand, hetzelfde
    voor dit beeld. De eerdere processtap triggert de huidige, en per relatie loopt een lijn van het
    bestaande object naar wat hier ontstaat. Lagen die bij elkaar horen staan op dezelfde hoogte."""
    POSITIES.clear()
    y0 = 10 + KOP
    kop = blok.get("herkomst_kop")
    vy = y0 + 4                       # bovenkant van de vlakken (tab)
    iy = vy + TAB_H + VLAK_RAND       # bovenkant van de inhoud
    lx = 12 + VLAK_RAND
    lijnen = blok.get("herkomstlijnen") or []
    labelw = max((tw(l["label"], 10) for l in lijnen), default=0)
    goot = 16 + HERKOMST_BAAN * len(lijnen) + labelw + 24
    # links: rol en processtap van herkomst
    if kop:
        lkop, lkw, lkh, lstap = _rol_en_stap(lx, iy, kop["wie"], kop["stap"])
    else:
        lkop, lkw, lkh, lstap = "", 0, 0, None
    bw = max([_maat(it)[0] for it in blok["bestaand"]] + [0])
    n_links = len(blok.get("linkslijnen") or [])
    links_w = max(lkw, bw + (14 + n_links * LINKS_BAAN if n_links else 0))
    rx = lx + links_w + VLAK_RAND + goot + VLAK_RAND
    verdieping = f"verdieping: {blok['verdieping']}" if blok.get("verdieping") else None
    rkop, rkw, rkh, rstap = _rol_en_stap(rx, iy, blok["wie"], blok["stap"], verdieping)
    oy = iy + max(lkh, rkh) + 24
    naast = blok.get("naast") or []
    gelijk = _uitgelijnd(lx, rx, oy, blok["bestaand"], blok["objecten"], lijnen, uitzonderingen, naast)
    if gelijk:
        lsvg, rsvg, oh = gelijk
        rw = max([_maat(it)[0] for it in blok["objecten"] if "type" in it]
                 + [POSITIES[(g["type"], g["instantie"])][0] + POSITIES[(g["type"], g["instantie"])][2] - rx
                    + _naast_extra(naast) for g in naast if (g["type"], g["instantie"]) in POSITIES] + [0])
    else:
        POSITIES.clear()
        # de kolom links staat altijd onder elkaar: zo blijft zij binnen de breedte die het vlak al kreeg
        lsvg, bw, bh = _objecten_kolom(lx, oy, blok["bestaand"], uitzonderingen, alles_onder=True)
        # ook rechts onder elkaar: een herkomstlijn komt van links en hoort bij haar eigen vak aan te
        # komen, niet door het vak ernaast heen te lopen
        rsvg, rw, rh = (_objecten_kolom(rx, oy, blok["objecten"], uitzonderingen, alles_onder=True)
                        if lijnen and [it for it in blok["objecten"] if "type" in it]
                        else objecten(rx, oy, blok["objecten"], uitzonderingen))
        oh = max(bh, rh)
        if naast:
            # niet uit te lijnen: de groepen als kolom ernaast, met hun relaties als verwijzing
            gx = rx + rw + 40
            for g in naast:
                g["verwijzingen"][:0] = [v for v in (g.get("_anker_ref"), g.get("_groep_ref")) if v]
            gsvg, gw, gh = _objecten_kolom(gx, oy, naast, uitzonderingen, alles_onder=True)
            rsvg += gsvg
            rw, oh = gx + gw - rx, max(oh, gh)
    rechts_w = max(rkw, rw)
    # de ophanging van elke processtap naar het eerste object eronder
    eerste = lambda items: next((POSITIES.get((it["type"], it["instantie"])) for it in items if "type" in it), None)
    haken = ""
    for stapvak, items in ((lstap, blok["bestaand"]), (rstap, blok["objecten"])):
        if not stapvak:
            continue
        hx, top = stapvak[0] + 60, stapvak[1] + stapvak[3]
        doel = (eerste(items) or (0, oy, 0))[1]
        haken += (f'<path d="M{hx} {top} V{doel - 4}" stroke="{BUS_L}" stroke-width="1.5" stroke-dasharray="3 3"/>'
                  f'<path d="M{hx - 5} {doel - 10} l5 6 5 -6" fill="none" stroke="{BUS_L}" stroke-width="1.5"/>')
    # de eerdere processtap triggert de huidige: doorgetrokken lijn met een volle punt
    trigger = ""
    if lstap:
        ty = lstap[1] + lstap[3] / 2
        x1, x2 = lstap[0] + lstap[2], rstap[0]
        trigger = (f'<path class="trigger" d="M{x1:.0f} {ty:.0f}H{x2:.0f}" stroke="#444" stroke-width="1.5" fill="none"/>'
                   f'<path d="M{x2:.0f} {ty:.0f}l-10 -5v10z" fill="#444"/>')
    vlak_h = oy + oh + VLAK_RAND - vy
    links_naam = f"Eerder ontstaan · {kop['beeld_id']}" if kop else "Eerder ontstaan"
    vlakken = (_vlak(12, vy, links_w + 2 * VLAK_RAND, vlak_h, links_naam, VLAK_EERDER, VLAK_EERDER_L, VLAK_EERDER_T, "vlak-eerder")
               + _vlak(rx - VLAK_RAND, vy, rechts_w + 2 * VLAK_RAND, vlak_h, f"Ontstaat hier · {blok.get('beeld_id') or ''}".rstrip(" ·"),
                       VLAK_HIER, VLAK_HIER_L, VLAK_HIER_L, "vlak-hier", dik=True))
    herkomst = _linkslijnen(blok, lx, bw) + _herkomstlijnen(blok, lx + links_w)
    ly = vy + vlak_h + 24
    legenda, lw = _legenda_herkomst(12, ly)
    zin_y = ly + 26
    zin, zw, zh = alinea(12, zin_y, blok.get("zin", ""), 14, min(ZIN_MAX_BREEDTE, max(360, rx + rechts_w - 12)))
    W = max(rx + rechts_w + VLAK_RAND + 12, 12 + lw + 12, 12 + zw + 12)
    H = zin_y + zh + 12
    return wrap(W, H, vlakken + lkop + rkop + haken + trigger + lsvg + rsvg + herkomst + legenda + zin, titel=beeldtitel(blok))


def regel_ontstaat(blok, uitzonderingen):
    """Bovenaan de rol en de processtap; eronder, aan een stippellijn, de objecten die ontstaan of
    veranderen, met hun relaties; te brede ketens gaan in een kolom."""
    if blok.get("bestaand") and gelaagd(blok):
        return _regel_gelaagd(blok, uitzonderingen)
    if blok.get("bestaand") and blok.get("rijen"):
        # zonder lijnen tussen de eerder ontstane objecten: de kolommen alleen als ze minder kruisingen geven
        gewoon = _regel_herkomst(blok, uitzonderingen)
        posities = dict(POSITIES)
        gelaagd_svg = _regel_gelaagd(blok, uitzonderingen)
        if lijnmaat(gelaagd_svg)[0] < lijnmaat(gewoon)[0]:
            return gelaagd_svg
        POSITIES.clear(); POSITIES.update(posities)
        return gewoon
    if blok.get("bestaand"):
        return _regel_herkomst(blok, uitzonderingen)
    y0 = 10 + (KOP if blok.get("beeld") else 0)
    wie, ww, wh = element(12, y0, "rol", "rol", blok["wie"] or "", BUS, BUS_L, BUS_T, 8)
    x = 12 + ww + 10
    verdieping = f"verdieping: {blok['verdieping']}" if blok.get("verdieping") else None
    stap, sw, sh = element(x, y0, "proces", "processtap", blok["stap"], BUS, BUS_L, BUS_T, 8, verwijzing=verdieping)
    kop_h = max(wh, sh)
    ox, oy = 40, y0 + kop_h + 24
    objs, ow, oh = objecten(ox, oy, blok["objecten"], uitzonderingen)
    # de ophanging: van de processtap naar de objecten
    hx = ox + 24
    haak = (f'<path d="M{hx} {y0 + kop_h} V{oy - 4}" stroke="{BUS_L}" stroke-width="1.5" stroke-dasharray="3 3"/>'
            f'<path d="M{hx - 5} {oy - 10} l5 6 5 -6" fill="none" stroke="{BUS_L}" stroke-width="1.5"/>')
    zin_y = oy + oh + 22
    concept = blok.get("plaat") == "onderwijsontwerp"
    chip, zin_x = "", 12
    if concept:
        # een verdieping op de conceptplaat: gestippelde rand en een chip voor de zin
        tekst = f"conceptplaat: {CONCEPTPLAAT}"
        cw = tw(tekst, 12) + 16
        chip = box(12, zin_y - 14, cw, 19, "#ffffff", "#c8ccc9", 9, True, "2 2") + text(20, zin_y, tekst, 12, fill=MUTED)
        zin_x = 12 + cw + 10
    zin, zw, zh = alinea(zin_x, zin_y, blok.get("zin", ""), 14, min(ZIN_MAX_BREEDTE, max(360, ox + ow - zin_x)))
    W = max(x + sw + 12, ox + ow + 12, zin_x + zw + 12)
    H = zin_y + zh + 12
    return wrap(W, H, wie + stap + haak + objs + chip + zin, dashed=concept, titel=beeldtitel(blok))


def regel_stroomt(blok, uitzonderingen):
    """De stroom: bovenaan de pijl van component naar component als horizontale stippellijn, met de
    koppeling-ID en de processtap; eronder, aan de lijn gehangen, de objecten die samen overgaan."""
    y0 = 10 + (KOP if blok.get("beeld") else 0)
    lijn = 34
    idtekst = blok.get("koppeling") or (("voorstel: " if blok.get("voorstel") else "") + GEEN_PIJL
                                        if blok.get("pijl") == GEEN_PIJL else "zonder koppelingspecificatie")
    idw = tw(idtekst, 12) + 16
    s = box(12, y0 + 14, idw, 19, "#ffffff", "#c8ccc9", 4) + text(20, y0 + 27, idtekst, 12, fill=MUTED)
    x = 12 + idw + 12
    van, vw, vh = element(x, y0, "component", "van", blok["van"], APP, APP_L, APP_T)
    s += van
    x_lijn = x + vw + 6
    # de objecten onder de lijn, iets ingesprongen; ze hangen met een stippellijn aan de pijl
    ox, oy = 40, y0 + vh + 34
    osvg, ow, oh, rijen = _objecten_rijen(ox, oy, blok["objecten"], uitzonderingen)
    naar, nw, nh = element(0, 0, "component", "naar", blok["naar"], APP, APP_L, APP_T)
    stap_tekst = "na: " + blok["stap"]
    stapw = tw(stap_tekst, 12) + 16
    x_naar = max(x_lijn + 240, ox + ow - nw)
    s += f'<path d="M{x_lijn} {y0+24}H{x_naar - 10}" stroke="{APP_T}" stroke-width="2" stroke-dasharray="5 4"/>'
    s += f'<path d="M{x_naar - 12} {y0+18}l10 6-10 6z" fill="{APP_T}"/>'
    naar, nw, nh = element(x_naar, y0, "component", "naar", blok["naar"], APP, APP_L, APP_T)
    s += naar
    sx = 12
    s += box(sx, y0 + vh + 2, stapw, 19, "#ffffff", "#c8ccc9", 9, True, "2 2") + text(sx + 8, y0 + vh + 16, stap_tekst, 12, fill=MUTED)
    # de ophanging: van de pijl naar de bovenkant van de eerste rij, en langs de linkerkant van elke rij
    hx = x_lijn + 14
    s += f'<path d="M{hx} {y0+24}V{oy - 4}" stroke="{APP_T}" stroke-width="1.5" stroke-dasharray="3 3"/>'
    for ry, _ in rijen[1:]:
        s += f'<path d="M{ox + 24} {oy}V{ry - 4}" stroke="{APP_T}" stroke-width="1.5" stroke-dasharray="3 3"/>'
    s += osvg
    zin_y = oy + oh + 22
    zin, zw, zh = alinea(12, zin_y, blok.get("zin", ""), 14, min(ZIN_MAX_BREEDTE, max(360, ox + ow - 12)))
    W = max(x_naar + nw + 12, ox + ow + 12, zw + 24)
    H = zin_y + zh + 12
    body = f'<rect x="0" y="0" width="4" height="{H:.0f}" fill="{APP_L}"/>' + s + zin
    return wrap(W, H, body, titel=beeldtitel(blok))


STANDAARDLABEL = {"Specialization": "is een", "Aggregation": "bevat", "Composition": "bevat"}


def _lab(rel):
    """Het label van een relatie zoals het beeld het toont: met (voorstel) als alleen de relatie een voorstel is."""
    label = rel.get("label") or ""
    return f"{label} (voorstel)".strip() if rel.get("voorstel") else label


def _verwijzing(rel, objecttype):
    """De tekst van een verwijzing: het label van de plaat (of een standaardlabel) en het andere eind,
    in leesrichting; met de instantie aan het andere eind als de regel die geeft. Een relatie die zelf een
    voorstel is, draagt (voorstel) achter het andere eind."""
    ander = rel["naar"] if rel["van"] == objecttype else rel["van"]
    label = rel.get("label") or STANDAARDLABEL.get(rel["soort"], "hangt aan")
    tekst = f"{label} {ander}" if rel["van"] == objecttype else f"{ander} {label}"
    if rel.get("voorstel"):
        tekst += " (voorstel)"
    return f"{tekst}: {rel['instantie']}" if rel.get("instantie") else tekst


def _omwegen_in_blok(objecten_in_blok):
    """Hoeveel relaties over afstand dit blok al draagt."""
    return sum(1 for it in objecten_in_blok if it.get("over_afstand"))


def _types_in_blok(objecten_in_blok):
    """Alle objecttypen die al in dit blok staan, kinderen meegerekend. Een relatie naar zo'n type is
    met een omweg te tekenen; een relatie naar iets daarbuiten blijft een verwijzing."""
    uit = set()
    for it in objecten_in_blok:
        if "type" in it:
            uit.add(it["type"])
            uit |= _types_in_blok(it.get("kinderen", []))
    return uit


def _specialiseert(r):
    """De generalisatie van het object, uit relatie of relaties: een specialisatie erft de nesting van
    haar generalisatie, ook als zij met een andere relatie aan de buur hangt (F6-04)."""
    for x in [r.get("relatie") or {}] + list(r.get("relaties", [])):
        if x.get("soort") == "Specialization" and x.get("van") == r["objecttype"]:
            return x["naar"]
    return None


def _zoek_bestaand(items, objecttype, instantie=None):
    """Het bestaande object van dit type (of met dit type als generalisatie) in de kolom links, het
    laatst getoonde eerst; met instantie alleen dat ene object."""
    for it in reversed(items):
        gevonden = _zoek_bestaand(it.get("kinderen", []), objecttype, instantie)
        if gevonden is not None:
            return gevonden
        if objecttype in (it.get("type"), it.get("specialiseert")) and instantie in (None, it.get("instantie")):
            return it
    return None


def _linkslijn(blok, r, x):
    """Een relatie tussen twee eerder ontstane objecten wordt een lijn in de kolom links, zodat de lagen
    (specificatie, aanbod, groep) verbonden staan en geen los blok blijft. Het andere eind moet al in de
    kolom staan. Geeft True als dat zo is."""
    zelf = {r["objecttype"], _specialiseert(r)}
    ander = x["naar"] if x["van"] in zelf else x["van"]
    doel = _zoek_bestaand(blok.get("bestaand", []), ander, x.get("instantie"))
    if doel is None:
        return False
    blok.setdefault("linkslijnen", []).append({"bron": (r["objecttype"], r["instantie"]),
                                               "doel": (doel["type"], doel["instantie"]),
                                               "soort": x["soort"], "label": _lab(x),
                                               "naar_bron": x["naar"] in zelf})
    return True


def _linkslijnen(blok, lx, bw):
    """De lijnen tussen eerder ontstane objecten: uit de rechterrand van beide vakken, elk in een eigen
    verticale baan rechts van de kolom, binnen het vlak links."""
    uit, labels_per_bron = "", {}
    for k, l in enumerate(blok.get("linkslijnen") or []):
        if l["bron"] not in POSITIES or l["doel"] not in POSITIES:
            continue
        bx, by, bwi = POSITIES[l["bron"]]
        dx, dy, dwi = POSITIES[l["doel"]]
        baan = lx + bw + 14 + k * LINKS_BAAN
        uit += relatielijn_omweg(bx + bwi, by + 12, dx + dwi, dy + 12, baan, l["soort"], l["label"], l["naar_bron"])
        if l["label"]:
            # meer lijnen uit hetzelfde vak: de labels onder elkaar, zodat zij niet over elkaar vallen
            n = labels_per_bron.get(l["bron"], 0)
            labels_per_bron[l["bron"]] = n + 1
            uit += text(bx + bwi + 4, by + 9 + 11 * n, l["label"], 9, fill=MUTED)
    return uit


def _herkomstlijn(blok, r, x):
    """Een relatie van een nieuw object naar een object in de kolom links wordt een lijn tussen de twee,
    geen verwijzing onder het object. Geeft True als dat zo is."""
    ander = x["naar"] if x["van"] == r["objecttype"] else x["van"]
    bron = _zoek_bestaand(blok.get("bestaand", []), ander, x.get("instantie"))
    if bron is None:
        return False
    blok["herkomstlijnen"].append({"bron": (bron["type"], bron["instantie"]), "doel": (r["objecttype"], r["instantie"]),
                                   "soort": x["soort"], "label": _lab(x),
                                   "naar_rechts": x["naar"] == r["objecttype"]})
    return True


def groepeer(regels):
    """Regels met dezelfde fase, stap en soort worden één blok; ontstaat en verandert samen. Een regel met
    het veld verdieping vormt met zijn gelijken een eigen blok onder dezelfde stap."""
    blokken = []
    # een objecttype buiten scope kan op de conceptplaat een eigen naam dragen (Les specificatie heet daar
    # Les specificatie / toets specificatie); een onderdeel dat de conceptplaat onder die naam noemt, hangt
    # in het beeld onder het objecttype
    alias = {u["conceptplaat"]: u["objecttype"] for u in regels.get("scope_uitzonderingen", []) if u.get("conceptplaat")}
    ouder_naam = lambda rel: alias.get(rel["van"], rel["van"])
    for r in regels["regels"]:
        soort = r["soort"]
        if soort == "stroomt":
            laatste = blokken[-1] if blokken else None
            item = {"type": r["objecttype"], "instantie": r["instantie"], "aanname": r.get("aanname", False),
                    "plaat": r.get("plaat", "informatiemodel"), "verwijzingen": [_verwijzing(x, r["objecttype"]) for x in r.get("relaties", [])]}
            if r.get("pijl") != GEEN_PIJL:
                # een stroom zonder pijl op de hoofdplaat is als lijn het voorstel; het object zelf staat al
                # op de plaat, en dat zegt het merk "voorstel: geen pijl op de hoofdplaat" in de kop
                _merk_voorstel(item, r)
            if _specialiseert(r):
                item["specialiseert"] = _specialiseert(r)
            if r.get("toestand"):
                item["toestand"] = r["toestand"]
            rel = r.get("relatie")
            if laatste and laatste["soort"] == "stroomt" and (laatste["fase"], laatste["stap"], laatste["van"], laatste["naar"], laatste.get("beeld")) == (r["fase"], r["stap"], r["van"], r["naar"], r.get("beeld")):
                buur_s = next((it for it in reversed(laatste["objecten"]) if "type" in it), None)
                in_blok_s = ({buur_s["type"]} | {k.get("type") for k in buur_s.get("kinderen", [])}) if buur_s else set()
                if rel and not rel.get("nesting"):
                    ander = rel["naar"] if rel["van"] == r["objecttype"] else rel["van"]
                    if ander in in_blok_s:
                        laatste["objecten"].append({"relatie": _lab(rel), "soort": rel["soort"], "naar_rechts": rel["naar"] == r["objecttype"], "ander": ander,
                                                    "ander_instantie": rel.get("instantie")})
                    else:
                        item["verwijzing"] = _verwijzing(rel, r["objecttype"])
                if rel and rel.get("nesting"):
                    def zoek_s(items):
                        for it in reversed(items):
                            # zoals bij ontstaan: een specialisatie erft de nesting van haar generalisatie
                            if ouder_naam(rel) in (it.get("type"), it.get("specialiseert")):
                                return it
                            g = zoek_s(it.get("kinderen", []))
                            if g is not None:
                                return g
                        return None
                    ouder = zoek_s(laatste["objecten"])
                    if ouder is not None:
                        ouder.setdefault("kinderen", []).append(item)
                        continue
                laatste["objecten"].append(item)
                continue
            if rel and not rel.get("nesting"):
                # het eerste object van een stroom: zijn relatie wijst altijd buiten het blok
                item["verwijzing"] = _verwijzing(rel, r["objecttype"])
            blokken.append({"soort": "stroomt", "fase": r["fase"], "stap": r["stap"], "van": r["van"], "naar": r["naar"],
                            "beeld": r.get("beeld"), "beeld_id": r.get("beeld_id"),
                            "koppeling": r.get("koppeling"), "pijl": r.get("pijl"), "voorstel": bool(r.get("voorstel")), "objecten": [item], "zin": r.get("zin", "")})
            continue
        laatste = blokken[-1] if blokken else None
        # een beeld is een blok en dus een bestand. Draagt een regel een beeld, dan telt de rol niet mee
        # in de sleutel: anders vallen de regels van hetzelfde beeld in twee blokken met dezelfde
        # bestandsnaam, en overschrijft het tweede het eerste. Zonder beeld blijft de rol de grens.
        if r.get("beeld"):
            zelfde = (laatste and laatste["soort"] == "ontstaat"
                      and (laatste["fase"], laatste["stap"], laatste.get("verdieping"), laatste.get("beeld"))
                      == (r["fase"], r["stap"], r.get("verdieping"), r["beeld"]))
        else:
            zelfde = (laatste and laatste["soort"] == "ontstaat" and not laatste.get("beeld")
                      and (laatste["fase"], laatste["stap"], laatste.get("rollen"), laatste.get("verdieping"))
                      == (r["fase"], r["stap"], [r.get("wie")], r.get("verdieping")))
        if not zelfde:
            laatste = {"soort": "ontstaat", "fase": r["fase"], "stap": r["stap"], "wie": r.get("wie"),
                       "rollen": [], "verdieping": r.get("verdieping"),
                       "beeld": r.get("beeld"), "beeld_id": r.get("beeld_id"),
                       "plaat": r.get("plaat", "informatiemodel"), "objecten": [], "zin": r.get("zin", ""),
                       "bestaand": [], "herkomstlijnen": []}
            blokken.append(laatste)
        # de regels zelf, voor het gelaagde beeld (_regel_gelaagd)
        laatste.setdefault("rijen", []).append(r)
        laatste["_alias"] = alias
        if r.get("wie") and r["wie"] not in laatste["rollen"]:
            laatste["rollen"].append(r["wie"])
            laatste["wie"] = ", ".join(laatste["rollen"])
        if soort == "bestaat" and r.get("naast"):
            # eerder ontstaan, maar het hoort bij een groep in de kolom ernaast (de verbintenis die in
            # de planningsgroep geplaatst wordt): daar, met zijn herkomst als verwijzing
            _naast_item(laatste, r)
            continue
        if soort == "bestaat":
            # eerder ontstaan: een eigen kolom links, wit, met het beeld van herkomst; de structuur
            # (nesting) komt terug zoals zij ontstond
            item = {"type": r["objecttype"], "instantie": r["instantie"], "bestaat": True, "herkomst": r["herkomst"],
                    "aanname": r.get("aanname", False), "plaat": r.get("plaat", "informatiemodel"), "verwijzingen": []}
            if r.get("toestand"):
                item["toestand"] = r["toestand"]
            if _specialiseert(r):
                item["specialiseert"] = _specialiseert(r)
            rel = r.get("relatie")
            for x in ([rel] if rel and not rel.get("nesting") else []) + list(r.get("relaties", [])):
                if not _linkslijn(laatste, r, x):
                    item["verwijzingen"].append(_verwijzing(x, r["objecttype"]))
            ouder = _zoek_bestaand(laatste["bestaand"], ouder_naam(rel)) if rel and rel.get("nesting") else None
            if ouder is not None:
                ouder.setdefault("kinderen", []).append(item)
            else:
                laatste["bestaand"].append(item)
            if r.get("zin") and not laatste["zin"]:
                laatste["zin"] = r["zin"]
            continue
        if r.get("naast"):
            _naast_item(laatste, r)
            continue
        # een extra relatie waarvan het andere eind al in dit blok staat wordt een lijn met een omweg;
        # de rest blijft een verwijzing onder het object
        _reeds = _types_in_blok(laatste["objecten"])
        _ver, _omweg = [], []
        for x in r.get("relaties", []):
            if _herkomstlijn(laatste, r, x):
                continue
            _ander = x["naar"] if x["van"] == r["objecttype"] else x["van"]
            if _ander in _reeds and _de_moeite(laatste["objecten"] + _omweg, _ander, x.get("label")):
                _omweg.append({"relatie": _lab(x), "soort": x["soort"],
                               "naar_rechts": x["naar"] == r["objecttype"], "ander": _ander, "over_afstand": True})
            else:
                _ver.append(_verwijzing(x, r["objecttype"]))
        laatste["objecten"] += _omweg
        item = {"type": r["objecttype"], "instantie": r["instantie"], "aanname": r.get("aanname", False),
                "plaat": r.get("plaat", "informatiemodel"), "verwijzingen": _ver}
        if r.get("buiten_scope"):
            # een object van het informatiemodel dat hier binnen een systeem buiten de uitwisseling blijft
            item["grijs"] = True
        _merk_voorstel(item, r)
        if _specialiseert(r):
            item["specialiseert"] = _specialiseert(r)
        if r.get("toestand"):
            # ook een object dat al in een bepaalde rijpheid ontstaat draagt zijn toestand
            item["toestand"] = r["toestand"]
        rel = r.get("relatie")
        if rel and not rel.get("nesting"):
            # voor het erven van grijs: het object aan het andere eind van de relatie
            item["_ander"] = (rel["naar"] if rel["van"] == r["objecttype"] else rel["van"], rel.get("instantie"))
        # een relatielijn loopt alleen naar het object ernaast (of een kind daarvan); een relatie naar een
        # object verder terug in het blok, of uit een eerdere stap, staat als verwijzing op het object
        buur = next((it for it in reversed(laatste["objecten"]) if "type" in it), None)
        in_blok = ({buur["type"]} | {k.get("type") for k in buur.get("kinderen", [])}) if buur else set()
        if rel and rel.get("nesting"):
            def zoek(items):
                # van achteren naar voren: een kind hangt onder het laatst getoonde object van dat type,
                # zodat een tweede eenheid haar eigen leeronderdelen krijgt
                for it in reversed(items):
                    # een specialisatie erft de nesting van haar generalisatie (Keuzedeel onder Opleidingsprogramma specificatie)
                    if ouder_naam(rel) in (it.get("type"), it.get("specialiseert")):
                        return it
                    gevonden = zoek(it.get("kinderen", []))
                    if gevonden is not None:
                        return gevonden
                return None
            ouder = zoek(laatste["objecten"])
            if ouder is not None:
                ouder.setdefault("kinderen", []).append(item)
                continue
        if rel and not rel.get("nesting") and _herkomstlijn(laatste, r, rel):
            pass
        elif rel and not rel.get("nesting"):
            ander = rel["naar"] if rel["van"] == r["objecttype"] else rel["van"]
            if ander in in_blok:
                # het andere eind staat ernaast in dit blok: relatielijn ertussen; naar_rechts als dit object het doel is
                laatste["objecten"].append({"relatie": _lab(rel), "soort": rel["soort"], "naar_rechts": rel["naar"] == r["objecttype"], "ander": ander})
            elif ander in _types_in_blok(laatste["objecten"]) and _de_moeite(laatste["objecten"], ander, rel.get("label")):
                # het andere eind staat verder terug in dit blok: een lijn met een omweg in plaats van een verwijzing
                laatste["objecten"].append({"relatie": _lab(rel), "soort": rel["soort"], "naar_rechts": rel["naar"] == r["objecttype"], "ander": ander, "over_afstand": True})
            else:
                item["verwijzing"] = _verwijzing(rel, r["objecttype"])
        laatste["objecten"].append(item)
        if r.get("zin") and not laatste["zin"]:
            laatste["zin"] = r["zin"]
    for blok in blokken:
        if blok.get("naast") and not blok.get("bestaand"):
            # zonder kolom links is er geen uitgelijnd beeld: de groepen gaan onder het aanbod, met hun
            # relaties als verwijzing, zodat er niets wegvalt
            for g in blok.pop("naast"):
                g["verwijzingen"][:0] = [v for v in (g.pop("_anker_ref", None), g.pop("_groep_ref", None)) if v]
                g.pop("anker", None), g.pop("anker_rel", None), g.pop("groep_rel", None), g.pop("groep_doel", None)
                blok["objecten"].append(g)
        if blok.get("bestaand"):
            _herkomst_afronden(blok, regels["regels"])
        erf_grijs(blok, {u["objecttype"] for u in regels.get("scope_uitzonderingen", [])})
    return blokken


def _alle_items(items):
    for it in items:
        if "type" not in it:
            continue
        yield it
        yield from _alle_items(it.get("kinderen", []))


def erf_grijs(blok, uitzonderingen):
    """Grijs door overerving (besluit opdrachtgever, 16 december 2026, #610). Een object van de conceptplaat
    dat onderdeel is van een objecttype buiten scope, valt zelf ook buiten scope en staat grijs. Onderdeel
    zijn betekent hier: het hangt genest onder een grijs object, of zijn relatie wijst naar een object van
    de conceptplaat dat al grijs is (de toets bij het toetsinstrument van een les). Een object van het
    informatiemodel houdt zijn eigen scope."""
    def grijs(it):
        return it["type"] in uitzonderingen or it.get("grijs", False)

    def nesting(items, ouder_grijs):
        for it in items:
            if "type" not in it:
                continue
            if ouder_grijs and it.get("plaat") == "onderwijsontwerp":
                it["grijs"] = True
            nesting(it.get("kinderen", []), grijs(it))

    for deel in ("objecten", "bestaand", "naast"):
        nesting(blok.get(deel) or [], False)
    alle = [it for deel in ("objecten", "bestaand", "naast") for it in _alle_items(blok.get(deel) or [])]
    veranderd = True
    while veranderd:
        veranderd = False
        for it in alle:
            if it.get("grijs") or it.get("plaat") != "onderwijsontwerp" or not it.get("_ander"):
                continue
            ander, inst = it["_ander"]
            if any(x is not it and x["type"] == ander and x.get("plaat") == "onderwijsontwerp" and x.get("grijs")
                   and inst in (None, x["instantie"]) for x in alle):
                it["grijs"] = True
                veranderd = True
        for it in alle:
            # een kind van een object dat nu grijs werd, erft mee
            if it.get("grijs"):
                for k in _alle_items(it.get("kinderen", [])):
                    if k.get("plaat") == "onderwijsontwerp" and not k.get("grijs"):
                        k["grijs"] = True
                        veranderd = True


def _zoek_object(items, objecttype, instantie=None):
    """Het eerste object van dit type (of met dit type als generalisatie) in het blok, kinderen meegerekend."""
    for it in items:
        if "type" not in it:
            continue
        if objecttype in (it["type"], it.get("specialiseert")) and instantie in (None, it["instantie"]):
            return it
        gevonden = _zoek_object(it.get("kinderen", []), objecttype, instantie)
        if gevonden is not None:
            return gevonden
    return None


def _naast_item(blok, r):
    """Een regel met naast: het object staat in een kolom naast het aanbod, op de hoogte van het object
    waaraan zijn eerste relatie het in dit blok vastmaakt (de planningsgroep naast de onderwijseenheid
    waarop zij gepland is). Een relatie naar de groep erboven in die kolom wordt een lijn ertussen; de
    rest blijft een verwijzing."""
    item = {"type": r["objecttype"], "instantie": r["instantie"], "aanname": r.get("aanname", False),
            "plaat": r.get("plaat", "informatiemodel"), "verwijzingen": []}
    _merk_voorstel(item, r)
    if r.get("toestand"):
        item["toestand"] = r["toestand"]
    if r.get("soort") == "bestaat":
        item["bestaat"] = True
        item["verwijzingen"].append(f"uit {r['herkomst']}")
    vorige = blok["naast"][-1] if blok.get("naast") else None
    for x in ([r["relatie"]] if r.get("relatie") else []) + list(r.get("relaties", [])):
        ander = x["naar"] if x["van"] == r["objecttype"] else x["van"]
        doel = _zoek_object(blok["objecten"], ander, x.get("instantie"))
        if doel is not None and "anker" not in item:
            item["anker"] = (doel["type"], doel["instantie"])
            item["anker_rel"] = {"label": _lab(x), "soort": x["soort"], "naar_rechts": x["naar"] == r["objecttype"]}
            item["_anker_ref"] = _verwijzing(x, r["objecttype"])
        elif (vorige is not None and "groep_rel" not in item and ander == vorige["type"]
              and x.get("instantie") in (None, vorige["instantie"])):
            item["groep_rel"] = {"relatie": _lab(x), "soort": x["soort"], "naar_rechts": x["naar"] == r["objecttype"]}
            item["_groep_ref"] = _verwijzing(x, r["objecttype"])
        elif "groep_doel" not in item and any(n["type"] == ander and x.get("instantie") in (None, n["instantie"])
                                              for n in blok.get("naast", [])):
            # een groep verder terug in de kolom: een lijn langs een baan rechts van de kolom
            n = next(n for n in reversed(blok["naast"]) if n["type"] == ander and x.get("instantie") in (None, n["instantie"]))
            item["groep_doel"] = (n["type"], n["instantie"])
            item["groep_doel_rel"] = {"label": _lab(x), "soort": x["soort"], "naar_rechts": x["naar"] == r["objecttype"]}
            item["_groep_ref"] = _verwijzing(x, r["objecttype"])
        else:
            item["verwijzingen"].append(_verwijzing(x, r["objecttype"]))
    blok.setdefault("naast", []).append(item)
    if r.get("zin") and not blok["zin"]:
        blok["zin"] = r["zin"]


def _herkomst_afronden(blok, regels):
    """Boven de kolom links staat de processtap waarin het bestaande object ontstond, als dat voor de hele
    kolom een beeld is; een object uit een ander beeld draagt dan zelf "uit Fx-yy"."""
    herkomsten = list(dict.fromkeys(it["herkomst"] for it in blok["bestaand"]))
    bron = [r for r in regels if r.get("beeld_id") == herkomsten[0]] if len(herkomsten) == 1 else []
    blok["herkomst_kop"] = ({"beeld_id": herkomsten[0], "stap": bron[0]["stap"],
                             "wie": ", ".join(dict.fromkeys(r["wie"] for r in bron if r.get("wie")))} if bron else None)
    kop = (blok["herkomst_kop"] or {}).get("beeld_id")
    def chips(items, ouder=None):
        for it in items:
            if it["herkomst"] != kop and it["herkomst"] != ouder:
                it["verwijzingen"].insert(0, f"uit {it['herkomst']}")
            chips(it.get("kinderen", []), it["herkomst"])
    chips(blok["bestaand"])


# --- Gelaagd beeld (#610, herstelronde 2 deel 2) ----------------------------------------------------------
# Een beeld met eerder ontstane objecten die onderling verbonden zijn, tekent elk vlak als kolommen naast
# elkaar in de volgorde van de keten: kader, specificatie, aanbod, groepen, verbintenissen, personen. Elke
# relatie tussen twee objecten in het beeld is een lijn; elke lijn heeft aan elk vak een eigen ankerpunt,
# en de volgorde in een kolom volgt de buren (barycentrisch), zodat zo weinig mogelijk lijnen kruisen.

IM_PAD = pathlib.Path("architecture/model/informatiemodel/informatiemodel.json")
GROEPEN = {"Lesgroep", "Plaatsingsgroep", "Planningsgroep"}
PERSONEN = {"Persoon", "Student", "Medewerker"}
FAMILIE_RANG = {"Kwalificatiekader": 0, "Onderwijskundig kader instelling": 0, "Onderwijsspecificatie": 1,
                "Resultaatstructuur": 1, "Onderwijsaanbod": 2, "Onderwijsverbintenis": 4, "Onderwijsresultaat": 6}
KOLOM_GAT = 28      # vaste ruimte in een goot naast de banen en de labels
LAAG_BAAN = 10      # afstand tussen twee verticale banen in een goot
ANKER_STAP = 12     # afstand tussen twee ankerpunten op dezelfde kant van een vak
VAKKEN = {}         # (type, instantie) -> (x, y, w, h, kop): de maat van elk getekend vak, voor de ankers
_FAMILIE = {}


def _familie(objecttype):
    if not _FAMILIE:
        pad = pathlib.Path(__file__).resolve().parents[2] / IM_PAD
        if pad.exists():
            _FAMILIE.update({o["naam"]: o.get("kolom") for o in json.loads(pad.read_text(encoding="utf-8"))["objecttypen"]})
        _FAMILIE.setdefault("", None)
    return _FAMILIE.get(objecttype)


def rang(it, wissel=False):
    """De plek van een object in de breedte: specificatie voor aanbod, aanbod voor groepen, groepen voor
    verbintenissen, verbintenissen voor personen. Een objecttype van de conceptplaat staat bij de
    specificatie, een generalisatie telt mee voor haar specialisatie."""
    for t in (it["type"], it.get("specialiseert")):
        if t in PERSONEN:
            return 5
        if t in GROEPEN:
            return 4.5 if wissel else 3
        if t and _familie(t) in FAMILIE_RANG:
            return FAMILIE_RANG[_familie(t)]
    return 1


def _hoogte(it):
    """De hoogte van een vak met zijn kinderen onder elkaar."""
    _, kop, blad = _maat(it)
    kin = [k for k in it.get("kinderen", []) if "type" in k]
    if not kin:
        return blad
    return kop + sum(_hoogte(k) for k in kin) + 8 * (len(kin) - 1) + 10


def _teken_vak(x, y, it, uitzonderingen, w):
    """Een object op een vaste breedte, met zijn kinderen onder elkaar; legt plek en maat vast."""
    fill, line, lk = _kleur(it, uitzonderingen)
    _, kop, _ = _maat(it)
    kin = [k for k in it.get("kinderen", []) if "type" in k]
    if kin:
        h = _hoogte(it)
        extra = _extra(it.get("toestand"), it.get("verwijzing"), it.get("verwijzingen", ()))
        regels = afbreken(it["instantie"], INSTANTIE_MAX_BREEDTE)
        out = box(x, y, w, h, fill, line, 0, it.get("aanname", False))
        out += icon("object", x + w - 22, y + 5) + text(x + 10, y + 18, it["type"], 12, fill=lk)
        for k, regel in enumerate(regels):
            out += text(x + 10, y + 36 + 18 * k, regel, 14, True)
        voet = y + 36 + 18 * (len(regels) - 1)
        for k, e in enumerate(extra):
            out += text(x + 10, voet + 17 + 17 * k, e, 12, fill=MUTED)
        cy = y + kop
        for k in kin:
            out += _teken_vak(x + 14, cy, k, uitzonderingen, w - 28)
            cy += _hoogte(k) + 8
    else:
        out, w, h = element(x, y, "object", it["type"], it["instantie"], fill, line, lk, 0, it.get("aanname", False),
                            it.get("toestand"), it.get("verwijzing"), it.get("verwijzingen", ()), w)
        kop = h
    POSITIES[(it["type"], it["instantie"])] = (x, y, w)
    VAKKEN[(it["type"], it["instantie"])] = (x, y, w, h, kop)
    return out


def _gelaagd_model(blok):
    """Knopen en lijnen uit de regels van het beeld. Links staat wat eerder ontstond (bestaat), rechts wat
    hier ontstaat of verandert. Een relatie met nesting hangt een object onder zijn ouder; elke andere
    relatie waarvan het andere eind in het beeld staat, wordt een lijn. Het andere eind wordt eerst in het
    eigen vlak gezocht en dan links. De rest blijft een verwijzing onder het object."""
    oud = list(_alle_items(blok.get("bestaand") or [])) + list(_alle_items(blok.get("objecten") or [])) \
        + list(_alle_items(blok.get("naast") or []))
    knopen, top, lijnen, wacht = [], {"links": [], "rechts": []}, [], []
    vast = lambda v: v == VOORSTEL_MERK or v.startswith("uit F")
    for r in blok["rijen"]:
        kant = "links" if r["soort"] == "bestaat" else "rechts"
        vorig = next((o for o in oud if (o["type"], o["instantie"]) == (r["objecttype"], r["instantie"])), {})
        it = {"type": r["objecttype"], "instantie": r["instantie"], "kant": kant, "kinderen": [],
              "verwijzingen": [v for v in vorig.get("verwijzingen", []) if vast(v)]}
        for k in ("aanname", "plaat", "toestand", "grijs", "specialiseert", "bestaat", "herkomst"):
            if vorig.get(k) is not None:
                it[k] = vorig[k]
        zelf = {r["objecttype"], _specialiseert(r)} - {None}
        rel = r.get("relatie")
        ouder = None
        if rel and rel.get("nesting"):
            ouder = _zoek_knoop(knopen, len(knopen), blok.get("_alias", {}).get(rel["van"], rel["van"]),
                                rel.get("instantie"), [kant], it)
        if ouder is not None:
            ouder["kinderen"].append(it)
            it["ouder"] = ouder
        else:
            top[kant].append(it)
        knopen.append(it)
        wacht.append((it, r, zelf, rel, ouder, kant))
    # de lijnen pas als alle objecten er staan: een les kan naar een verbintenis wijzen die later in de
    # tabel ontstaat
    gezien = set()
    for i, (it, r, zelf, rel, ouder, kant) in enumerate(wacht):
        kanten = ["links"] if kant == "links" else ["rechts", "links"]
        for x in ([rel] if rel and (not rel.get("nesting") or ouder is None) else []) + list(r.get("relaties", [])):
            ander = x["naar"] if x["van"] in zelf else x["van"]
            doel = _zoek_knoop(knopen, i, ander, x.get("instantie"), kanten, it)
            if doel is None:
                it["verwijzingen"].append(_verwijzing(x, r["objecttype"]))
                continue
            van, naar = (it, doel) if x["van"] in zelf else (doel, it)
            sleutel = (id(van), id(naar), _lab(x))
            if sleutel in gezien:
                continue
            gezien.add(sleutel)
            lijnen.append({"van": van, "naar": naar, "soort": x["soort"], "label": _lab(x)})
    return top, lijnen


def _zoek_knoop(knopen, tot, ander, inst, kanten, zelf):
    """Het andere eind van een relatie: per kant eerst het laatste object voor deze regel, dan een object
    erna; een object erna alleen als de relatie zijn instantie noemt."""
    for k in kanten:
        for n in list(reversed(knopen[:tot])) + (knopen[tot:] if inst else []):
            if n["kant"] == k and n is not zelf and ander in (n["type"], n.get("specialiseert")) \
                    and inst in (None, n["instantie"]):
                return n
    return None


def _wortel(n):
    while n.get("ouder") is not None:
        n = n["ouder"]
    return n


def _kruisingen_volgorde(kolommen, lijnen):
    """Hoeveel paren lijnen tussen dezelfde twee kolommen van volgorde wisselen."""
    plek = {id(n): (c, i) for c, kol in enumerate(kolommen) for i, n in enumerate(kol)}
    paren = []
    for l in lijnen:
        a, b = plek[id(_wortel(l["van"]))], plek[id(_wortel(l["naar"]))]
        if a[0] != b[0]:
            paren.append((a, b) if a[0] < b[0] else (b, a))
    k = 0
    for i in range(len(paren)):
        for j in range(i + 1, len(paren)):
            (a1, b1), (a2, b2) = paren[i], paren[j]
            if (a1[0], b1[0]) == (a2[0], b2[0]) and (a1[1] - a2[1]) * (b1[1] - b2[1]) < 0:
                k += 1
    return k


def _orden(kolommen, lijnen):
    """Barycentrisch ordenen: per kolom de objecten op het gemiddelde van de plekken van hun buren, heen
    en terug, en de volgorde met de minste kruisingen blijft."""
    beste, beste_k = [list(k) for k in kolommen], _kruisingen_volgorde(kolommen, lijnen)
    buren = {}
    for l in lijnen:
        a, b = _wortel(l["van"]), _wortel(l["naar"])
        if a is not b:
            buren.setdefault(id(a), []).append(b)
            buren.setdefault(id(b), []).append(a)
    kol_van = lambda kols: {id(n): c for c, kol in enumerate(kols) for n in kol}
    huidig = [list(k) for k in kolommen]
    for ronde in range(6):
        volgorde = range(1, len(huidig)) if ronde % 2 == 0 else range(len(huidig) - 2, -1, -1)
        for c in volgorde:
            kv = kol_van(huidig)
            pos = {id(n): i / max(1, len(huidig[kv[id(n)]]) - 1) for kol in huidig for i, n in enumerate(kol)}
            def bary(n, i):
                bs = [pos[id(b)] for b in buren.get(id(n), [])
                      if (kv[id(b)] < c if ronde % 2 == 0 else kv[id(b)] > c)]
                return (sum(bs) / len(bs) if bs else pos[id(n)], i)
            huidig[c] = [n for _, n in sorted(((bary(n, i), n) for i, n in enumerate(huidig[c])), key=lambda t: t[0])]
        k = _kruisingen_volgorde(huidig, lijnen)
        if k < beste_k:
            beste, beste_k = [list(kol) for kol in huidig], k
    return beste


def _baanvolgorde(verzoeken):
    """De volgorde van de banen in een goot, met de minste kruisingen tussen een aanloop en een baan.
    Een verzoek: (y_min, y_max, links: [y], rechts: [y]). Geeft de indexen van links naar rechts."""
    import itertools
    n = len(verzoeken)

    def kosten(volg):
        k = 0
        for p, i in enumerate(volg):
            lo, hi, ly, ry = verzoeken[i]
            for q, j in enumerate(volg):
                if i == j:
                    continue
                lo2, hi2 = verzoeken[j][:2]
                # een aanloop van links naar baan i kruist elke baan links ervan die hij passeert
                k += sum(1 for y in ly if q < p and lo2 < y < hi2)
                k += sum(1 for y in ry if q > p and lo2 < y < hi2)
        return k
    if n <= 6:
        return list(min(itertools.permutations(range(n)), key=kosten))
    volg = []
    for i in sorted(range(n), key=lambda i: verzoeken[i][1] - verzoeken[i][0]):
        volg = min((volg[:p] + [i] + volg[p:] for p in range(len(volg) + 1)), key=kosten)
    # daarna twee banen verwisselen of een baan verplaatsen zolang dat kruisingen scheelt
    beter = True
    while beter:
        beter = False
        huidig = kosten(volg)
        for p in range(n):
            for q in range(n):
                if p == q:
                    continue
                proef = volg[:p] + volg[p + 1:]
                proef.insert(q, volg[p])
                if kosten(proef) < huidig:
                    volg, huidig, beter = proef, kosten(proef), True
    return volg


def _eindteken(x, y, o, soort, rol, label):
    """Het teken aan een eind van een lijn; o is de richting naar buiten het vak (1 rechts, -1 links).
    rol: 'van' of 'naar'. Ruit aan het geheel (van), open punt aan het algemene en een open pijlpunt bij
    een gerichte associatie (naar)."""
    if soort in ("Aggregation", "Composition") and rol == "van":
        vulling = "#444" if soort == "Composition" else "#ffffff"
        return f'<path d="M{x:.1f} {y:.1f}l{7*o} -5l{7*o} 5l{-7*o} 5z" fill="{vulling}" stroke="#444" stroke-width="1.3"/>'
    if soort == "Specialization" and rol == "naar":
        return f'<path d="M{x:.1f} {y:.1f}l{10*o} -6v12z" fill="#ffffff" stroke="#444" stroke-width="1.3"/>'
    if soort not in ("Aggregation", "Composition", "Specialization") and label and rol == "naar":
        return (f'<path d="M{x + 9*o:.1f} {y - 5:.1f}L{x:.1f} {y:.1f}L{x + 9*o:.1f} {y + 5:.1f}" '
                f'fill="none" stroke="#444" stroke-width="1.3"/>')
    return ""


def _ankers(lijnen, kolom_van):
    """Elke lijn krijgt aan elk vak een eigen ankerpunt: per vak en kant op volgorde van de hoogte van het
    andere eind, verdeeld over de kop van het vak (een container) of het hele vak."""
    per_kant = {}
    for l in lijnen:
        for eind, ander in (("van", "naar"), ("naar", "van")):
            n, m = l[eind], l[ander]
            kant = l["kant_" + eind]
            ay = VAKKEN[(m["type"], m["instantie"])][1] + 24
            per_kant.setdefault((id(n), kant), []).append((ay, id(l), l, eind))
    for (nid, kant), lijst in per_kant.items():
        lijst.sort(key=lambda t: (t[0], t[1]))
        _, eind0 = lijst[0][2], lijst[0][3]
        n = lijst[0][2][eind0]
        x, y, w, h, kop = VAKKEN[(n["type"], n["instantie"])]
        boven, onder = y + 12, (y + kop - 4 if kop < h else y + h - 8)
        if len(lijst) > 1 and (onder - boven) / (len(lijst) - 1) < 7:
            onder = y + h - 8
        stap = min(ANKER_STAP, (onder - boven) / (len(lijst) - 1)) if len(lijst) > 1 else 0
        start = y + 24 if len(lijst) == 1 else boven
        for k, (_, _, l, eind) in enumerate(lijst):
            l["y_" + eind] = round(start + k * stap, 1)
            l["x_" + eind] = x + w if kant == 1 else x


def _vrije_hoogte(vakken_tussen, y_wens, bezet, ondergrens, bovengrens=None):
    """Een hoogte waarop een lijn dwars door de kolommen ertussen kan zonder een vak te raken, zo dicht
    mogelijk bij de wens en niet op een hoogte die een andere lijn al gebruikt."""
    bezet_vak = sorted((y - 8, y + h + 8) for (y, h) in vakken_tussen)
    kandidaten = [y_wens] + [a for a, _ in bezet_vak] + [b for _, b in bezet_vak] + [ondergrens]
    if bovengrens is not None:
        # boven alle vakken, onder de processtap: een paar banen voor lijnen die bovenlangs korter zijn
        kandidaten += [bovengrens - 12 - 8 * k for k in range(3)]
    kandidaten += [k + d for k in list(kandidaten) for d in (-6, 6, -12, 12)]
    vrij = lambda y: (all(not (a <= y <= b) for a, b in bezet_vak) and all(abs(y - u) >= 8 for u in bezet))
    goed = [k for k in kandidaten if vrij(k) and (bovengrens is None or k >= bovengrens - 30)]
    return min(goed, key=lambda k: abs(k - y_wens)) if goed else ondergrens + 8 * len(bezet)


def gelaagd(blok):
    """Een beeld met eerder ontstane objecten die onderling een relatie hebben, wordt gelaagd getekend."""
    return bool(blok.get("linkslijnen")) and bool(blok.get("rijen"))


def _regel_gelaagd(blok, uitzonderingen):
    """Een beeld met eerder ontstane objecten in kolommen naar hun plek in de keten; zie het kopje hierboven.
    De groepen staan voor de verbintenissen, of erna als dat minder kruisingen geeft; het aanbod staat
    altijd voor de groepen."""
    beste = None
    for wissel in (False, True):
        svg = _regel_gelaagd_met(blok, uitzonderingen, wissel)
        k = lijnmaat(svg)[0]
        if beste is None or k < beste[0]:
            beste = (k, svg, dict(POSITIES), dict(VAKKEN))
    POSITIES.clear(); POSITIES.update(beste[2])
    VAKKEN.clear(); VAKKEN.update(beste[3])
    return beste[1]


def _polylijnen(svg):
    """De haakse relatielijnen in een beeld: elk pad met alleen M, H, V en een boogje als brug."""
    uit = []
    for m in re.finditer(r'<path ([^>]*)/>', svg):
        a = m.group(1)
        if 'fill="none"' not in a or "stroke-dasharray" in a:
            continue
        d = re.search(r'd="([^"]*)"', a)
        toks = re.findall(r"[MHVA]|-?[\d.]+", d.group(1)) if d else []
        if not toks or toks[0] != "M" or re.search(r"[LlCcQqZz]", d.group(1)):
            continue
        pts, i, cmd = [], 0, None
        while i < len(toks):
            if toks[i] in "MHVA":
                cmd = toks[i]; i += 1; continue
            if cmd == "M":
                pts.append((float(toks[i]), float(toks[i + 1]))); i += 2
            elif cmd == "H":
                pts.append((float(toks[i]), pts[-1][1])); i += 1
            elif cmd == "V":
                pts.append((pts[-1][0], float(toks[i]))); i += 1
            else:
                pts.append((float(toks[i + 5]), float(toks[i + 6]))); i += 7
        lengte = sum(abs(p[0] - q[0]) + abs(p[1] - q[1]) for p, q in zip(pts, pts[1:]))
        if len(pts) >= 2 and lengte >= 20:
            uit.append(pts)
    return uit


def lijnmaat(svg):
    """(kruisingen, gedeelde ankerpunten) van de relatielijnen in een beeld. Een kruising is een
    horizontaal stuk dat een verticaal stuk van een andere lijn snijdt, een brug telt mee. Een gedeeld
    ankerpunt is een begin- of eindpunt dat twee lijnen delen."""
    lijnen = _polylijnen(svg)
    stukken = [list(zip(p, p[1:])) for p in lijnen]
    k = 0
    for a in range(len(stukken)):
        for b in range(a + 1, len(stukken)):
            for s in stukken[a]:
                for u in stukken[b]:
                    h, v = (s, u) if s[0][1] == s[1][1] else (u, s)
                    if h[0][1] != h[1][1] or v[0][0] != v[1][0]:
                        continue
                    if min(h[0][0], h[1][0]) < v[0][0] < max(h[0][0], h[1][0]) and min(v[0][1], v[1][1]) < h[0][1] < max(v[0][1], v[1][1]):
                        k += 1
    teller = {}
    for p in lijnen:
        for e in (p[0], p[-1]):
            sleutel = (round(e[0]), round(e[1]))
            teller[sleutel] = teller.get(sleutel, 0) + 1
    return k, sum(n for n in teller.values() if n > 1)


def _regel_gelaagd_met(blok, uitzonderingen, wissel):
    POSITIES.clear()
    VAKKEN.clear()
    top, lijnen = _gelaagd_model(blok)
    y0 = 10 + KOP
    kop = blok.get("herkomst_kop")
    vy = y0 + 4
    iy = vy + TAB_H + VLAK_RAND
    lx = 12 + VLAK_RAND
    # kolommen: links en rechts elk op rang
    kolommen, kant_van = [], []
    for kant in ("links", "rechts"):
        rangen = sorted({rang(n, wissel) for n in top[kant]})
        for rg in rangen:
            kolommen.append([n for n in top[kant] if rang(n, wissel) == rg])
            kant_van.append(kant)
    kolommen = _orden(kolommen, lijnen)
    kolom_van = {id(n): c for c, kol in enumerate(kolommen) for n in kol}
    breedte = [max(_maat(n)[0] for n in kol) for kol in kolommen]
    # koppen boven de vlakken
    if kop:
        lkop, lkw, lkh, lstap = _rol_en_stap(lx, iy, kop["wie"], kop["stap"])
    else:
        lkop, lkw, lkh, lstap = "", 0, 0, None
    verdieping = f"verdieping: {blok['verdieping']}" if blok.get("verdieping") else None
    # de goten: per lijn de kolommen die zij raakt, en de kant van elk eind
    for l in lijnen:
        ca, cb = kolom_van[id(_wortel(l["van"]))], kolom_van[id(_wortel(l["naar"]))]
        l["ca"], l["cb"] = ca, cb
        if ca == cb:
            l["kant_van"] = l["kant_naar"] = 1
        else:
            l["kant_van"], l["kant_naar"] = (1, -1) if ca < cb else (-1, 1)
    n_gat = len(kolommen)  # goot g ligt rechts van kolom g
    banen_per_gat = [0] * n_gat
    label_l, label_r = [0] * n_gat, [0] * n_gat
    for l in lijnen:
        lo, hi = sorted((l["ca"], l["cb"]))
        if lo == hi:
            banen_per_gat[lo] += 1
        else:
            banen_per_gat[lo] += 1
            if hi - lo > 1:
                banen_per_gat[hi - 1] += 1
        if l["label"]:
            # het label staat bij de pijlpunt (naar), op de aanloop in de goot naast dat vak
            c, k = l["cb"], l["kant_naar"]
            if k == 1:
                label_l[c] = max(label_l[c], tw(l["label"], 9) + 18)
            else:
                label_r[c - 1] = max(label_r[c - 1], tw(l["label"], 9) + 18)
    # x per kolom; de goot tussen de vlakken ligt tussen de twee randen in
    xs, x = [], lx
    eerste_rechts = kant_van.index("rechts") if "rechts" in kant_van else len(kolommen)
    gatbreedte = [KOLOM_GAT + label_l[c] + banen_per_gat[c] * LAAG_BAAN + label_r[c] for c in range(n_gat)]
    baan_start = []
    links_eind = lx + lkw
    for c in range(len(kolommen)):
        if c == eerste_rechts:
            # het vlak rechts begint voorbij het vlak links en de goot ertussen
            gat_x = links_eind + VLAK_RAND
            if c > 0:
                baan_start[c - 1] = gat_x + KOLOM_GAT / 2 + label_l[c - 1]
            x = gat_x + gatbreedte[c - 1] + VLAK_RAND if c > 0 else x
        xs.append(x)
        baan_start.append(x + breedte[c] + KOLOM_GAT / 2 + label_l[c])
        if c < eerste_rechts:
            links_eind = max(links_eind, x + breedte[c])
        x += breedte[c] + gatbreedte[c]
    rx = xs[eerste_rechts] if eerste_rechts < len(kolommen) else links_eind + 2 * VLAK_RAND + KOLOM_GAT
    rkop, rkw, rkh, rstap = _rol_en_stap(rx, iy, blok["wie"], blok["stap"], verdieping)
    oy = iy + max(lkh, rkh) + 24
    # hoogte per object: gestapeld, en uitgelijnd met de buren in de kolommen links ervan
    plek_y = {}
    buren_links = {}
    for l in lijnen:
        a, b = _wortel(l["van"]), _wortel(l["naar"])
        ca, cb = kolom_van[id(a)], kolom_van[id(b)]
        if ca < cb:
            buren_links.setdefault(id(b), []).append(a)
        elif cb < ca:
            buren_links.setdefault(id(a), []).append(b)
    svg_vakken = ""
    for c, kol in enumerate(kolommen):
        cursor = oy
        for n in kol:
            wens = [plek_y[id(b)] for b in buren_links.get(id(n), []) if id(b) in plek_y]
            y = max(cursor, min(wens)) if wens else cursor
            plek_y[id(n)] = y
            svg_vakken += _teken_vak(xs[c], y, n, uitzonderingen, breedte[c])
            cursor = y + _hoogte(n) + 24
    bodem = max([plek_y[id(n)] + _hoogte(n) for kol in kolommen for n in kol] + [oy])
    _ankers(lijnen, kolom_van)
    # banen per goot: elk verzoek is een verticaal stuk met zijn aanlopen
    verzoeken = {g: [] for g in range(n_gat)}
    bezet = []
    for l in lijnen:
        ca, cb = l["ca"], l["cb"]
        (ya, yb) = (l["y_van"], l["y_naar"])
        if ca == cb:
            verzoeken[ca].append((l, "enkel", min(ya, yb), max(ya, yb), [ya, yb], []))
            continue
        (cl, yl), (cr, yr) = ((ca, ya), (cb, yb)) if ca < cb else ((cb, yb), (ca, ya))
        if cr - cl == 1:
            verzoeken[cl].append((l, "enkel", min(yl, yr), max(yl, yr), [yl], [yr]))
        else:
            vakken_tussen = [(plek_y[id(n)], _hoogte(n)) for c in range(cl + 1, cr) for n in kolommen[c]]
            yc = _vrije_hoogte(vakken_tussen, (yl + yr) / 2, bezet, bodem + 16, oy)
            bezet.append(yc)
            l["yc"] = yc
            bodem = max(bodem, yc)
            verzoeken[cl].append((l, "heen", min(yl, yc), max(yl, yc), [yl], [yc]))
            verzoeken[cr - 1].append((l, "terug", min(yc, yr), max(yc, yr), [yc], [yr]))
    baan_x = {}
    for g, vs in verzoeken.items():
        if not vs:
            continue
        volg = _baanvolgorde([(v[2], v[3], v[4], v[5]) for v in vs])
        start = baan_start[g]
        for p, i in enumerate(volg):
            baan_x[(id(vs[i][0]), vs[i][1])] = start + p * LAAG_BAAN
    lijn_svg, labels = "", ""
    for l in lijnen:
        ca, cb = l["ca"], l["cb"]
        xa, ya, xb, yb = l["x_van"], l["y_van"], l["x_naar"], l["y_naar"]
        if ca == cb or abs(ca - cb) == 1:
            bx = baan_x[(id(l), "enkel")]
            d = f"M{xa:.1f} {ya:.1f}H{bx:.1f}V{yb:.1f}H{xb:.1f}"
        else:
            links_eerst = ca < cb
            (x1, y1, x2, y2) = (xa, ya, xb, yb) if links_eerst else (xb, yb, xa, ya)
            b1, b2 = baan_x[(id(l), "heen")], baan_x[(id(l), "terug")]
            d = f"M{x1:.1f} {y1:.1f}H{b1:.1f}V{l['yc']:.1f}H{b2:.1f}V{y2:.1f}H{x2:.1f}"
        klasse = "herkomstlijn" if kant_van[min(ca, cb)] != kant_van[max(ca, cb)] else "relatielijn-laag"
        lijn_svg += f'<path class="{klasse}" d="{d}" stroke="#444" stroke-width="1.3" fill="none"/>'
        lijn_svg += _eindteken(xa, ya, l["kant_van"], l["soort"], "van", l["label"])
        lijn_svg += _eindteken(xb, yb, l["kant_naar"], l["soort"], "naar", l["label"])
        if l["label"]:
            if l["kant_naar"] == 1:
                labels += text(xb + 14, yb - 3, l["label"], 9, fill=MUTED)
            else:
                labels += text(xb - 14, yb - 3, l["label"], 9, fill=MUTED, anchor="end")
    # vlakken
    links_kol = [c for c in range(len(kolommen)) if kant_van[c] == "links"]
    links_w = max(lkw, max([xs[c] + breedte[c] for c in links_kol] + [lx]) - lx)
    rechts_eind = max([xs[c] + breedte[c] for c in range(eerste_rechts, len(kolommen))] + [rx + rkw])
    if eerste_rechts < len(kolommen):
        laatste = len(kolommen) - 1
        if verzoeken[laatste]:
            rechts_eind = max(rechts_eind, xs[laatste] + breedte[laatste] + gatbreedte[laatste] - KOLOM_GAT / 2)
    rechts_w = rechts_eind - rx
    eerste = lambda items: min((plek_y[id(n)] for n in items), default=oy)
    haken = ""
    for stapvak, items in ((lstap, top["links"]), (rstap, top["rechts"])):
        if not stapvak:
            continue
        hx, boven = stapvak[0] + 60, stapvak[1] + stapvak[3]
        doel = eerste([n for n in items if xs[kolom_van[id(n)]] <= hx <= xs[kolom_van[id(n)]] + breedte[kolom_van[id(n)]]]) \
            if items else oy
        haken += (f'<path d="M{hx} {boven} V{doel - 4}" stroke="{BUS_L}" stroke-width="1.5" stroke-dasharray="3 3"/>'
                  f'<path d="M{hx - 5} {doel - 10} l5 6 5 -6" fill="none" stroke="{BUS_L}" stroke-width="1.5"/>')
    trigger = ""
    if lstap:
        ty = lstap[1] + lstap[3] / 2
        x1, x2 = lstap[0] + lstap[2], rstap[0]
        trigger = (f'<path class="trigger" d="M{x1:.0f} {ty:.0f}H{x2:.0f}" stroke="#444" stroke-width="1.5" fill="none"/>'
                   f'<path d="M{x2:.0f} {ty:.0f}l-10 -5v10z" fill="#444"/>')
    vlak_h = bodem + VLAK_RAND + 6 - vy
    links_naam = f"Eerder ontstaan · {kop['beeld_id']}" if kop else "Eerder ontstaan"
    vlakken = (_vlak(12, vy, links_w + 2 * VLAK_RAND, vlak_h, links_naam, VLAK_EERDER, VLAK_EERDER_L, VLAK_EERDER_T, "vlak-eerder")
               + _vlak(rx - VLAK_RAND, vy, rechts_w + 2 * VLAK_RAND, vlak_h, f"Ontstaat hier · {blok.get('beeld_id') or ''}".rstrip(" ·"),
                       VLAK_HIER, VLAK_HIER_L, VLAK_HIER_L, "vlak-hier", dik=True))
    ly = vy + vlak_h + 24
    legenda, lw = _legenda_herkomst(12, ly)
    zin_y = ly + 26
    zin, zw, zh = alinea(12, zin_y, blok.get("zin", ""), 14, min(ZIN_MAX_BREEDTE, max(360, rx + rechts_w - 12)))
    W = max(rx + rechts_w + VLAK_RAND + 12, 12 + lw + 12, 12 + zw + 12)
    H = zin_y + zh + 12
    return wrap(W, H, vlakken + lkop + rkop + haken + trigger + svg_vakken + lijn_svg + labels + legenda + zin,
                titel=beeldtitel(blok))


def beeldtitel(blok):
    """Het ID voor de titel, zodat een beeld kort aan te halen is: "F1-02 - Het kwalificatiedossier ontleed"."""
    return " - ".join(x for x in (blok.get("beeld_id"), blok.get("beeld")) if x) or None


def slug(tekst):
    tekst = tekst.lower().replace("ë", "e").replace("é", "e").replace("ï", "i").replace("ö", "o").replace("ü", "u")
    return re.sub(r"[^a-z0-9]+", "-", tekst).strip("-")


def bestandsnaam(blok, volgnummer=None):
    """De bestandsnaam is het beeld-ID met de titel (stabiel, leesbaar, op leesvolgorde gesorteerd);
    zonder titel de stap met een volgnummer."""
    if blok.get("beeld"):
        kop = slug(blok.get("beeld_id") or f"f{blok['fase']}")
        return f"{kop}-{slug(blok['beeld'])}.svg"
    s = slug(blok["stap"]) + ("-verdieping" if blok.get("verdieping") else "")
    return f"f{blok['fase']}-{volgnummer or 0:02d}-{s}.svg"


def _snijd():
    """tools/scripts/snijd-beeld.py als module, zodat de renderer de banen per beeld kan noemen."""
    pad = pathlib.Path(__file__).resolve().parent / "snijd-beeld.py"
    spec = importlib.util.spec_from_file_location("snijd_beeld", pad)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def teken(regels, uitmap, opruimen=False):
    """Schrijft per blok een SVG; geeft de lijst (bestandsnaam, blok).

    Een beeld is een bestand. Leveren twee blokken dezelfde naam, dan stopt dit met de namen erbij in
    plaats van het eerste bestand te overschrijven: dan verdwijnt een deel van het beeld zonder dat
    iemand het ziet. Met opruimen verdwijnt een SVG die geen blok meer draagt, zodat een beeld dat van
    naam verandert geen tweeling achterlaat.
    """
    uitzonderingen = {u["objecttype"] for u in regels.get("scope_uitzonderingen", [])}
    uitmap = pathlib.Path(uitmap)
    uitmap.mkdir(parents=True, exist_ok=True)
    uit, gezien = [], {}
    for n, blok in enumerate(groepeer(regels), 1):
        if blok["soort"] == "stroomt":
            svg = regel_stroomt(blok, uitzonderingen)
        else:
            svg = regel_ontstaat(blok, uitzonderingen)
        naam = bestandsnaam(blok, n)
        if naam in gezien:
            sys.exit(f"twee blokken leveren hetzelfde bestand {naam}: "
                     f"{gezien[naam]} en {beeldtitel(blok) or blok['stap']}; een beeld is een bestand")
        gezien[naam] = beeldtitel(blok) or blok["stap"]
        (uitmap / naam).write_text(svg, encoding="utf-8")
        uit.append((naam, blok))
    if opruimen:
        for pad in sorted(uitmap.glob("*.svg")):
            if pad.name not in gezien:
                pad.unlink()
                print(f"opgeruimd: {pad.name} draagt geen regel meer")
    return uit


def maten(uitmap, namen):
    """Per beeld de breedte, de hoogte, de hoogte van elke baan en de reden als het niet te snijden is.

    De baanhoogtes staan erbij omdat ze niet gelijk kunnen uitvallen: een snede ligt altijd in
    witruimte, dus waar een beeld dicht getekend staat liggen de grenzen vast. Ongelijke banen zijn
    daarmee een teken dat het beeld zelf te dicht is, en dat is werk aan het beeld.
    """
    snijd = _snijd()
    uit = []
    for naam in namen:
        svg = (pathlib.Path(uitmap) / naam).read_text(encoding="utf-8")
        _, _, breedte, hoogte = snijd.doek(svg)
        hoogtes = [snijd.doek(deel)[3] for deel in snijd.banen(svg, marge=0)]
        uit.append((naam, breedte, hoogte, hoogtes, snijd.knelpunt(svg)))
    return uit


def valideer(regels):
    """Wat de renderer zelf nodig heeft; de inhoudelijke controle doet controleer-leerroute-uitwerking-model.py."""
    for i, r in enumerate(regels.get("regels", []), 1):
        if r.get("soort") not in SOORTEN:
            sys.exit(f"regel {i}: soort {r.get('soort')!r} is niet ontstaat, verandert, stroomt of bestaat")
        if not r.get("instantie"):
            sys.exit(f"regel {i}: objecttype {r.get('objecttype')!r} heeft geen instantie")
        rel = r.get("relatie")
        if rel and "label" in rel and rel["label"] == "":
            sys.exit(f"regel {i}: relatielabel is leeg")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--regels", type=pathlib.Path, default=REGELS)
    parser.add_argument("--uit", type=pathlib.Path, default=UIT)
    parser.add_argument("--houd-verweesde-beelden", action="store_true",
                        help="een SVG die geen regel meer draagt laten staan; standaard verdwijnt hij")
    parser.add_argument("--stil", action="store_true", help="alleen de slotregel, zonder de maat per beeld")
    parser.add_argument("--streng", action="store_true",
                        help="eindigen met een foutcode zodra een beeld niet te snijden is; standaard is "
                             "het een melding, zodat een bestaande plaat de keten niet stillegt")
    args = parser.parse_args(argv)
    if not args.regels.exists():
        print(f"regeltabel niet gevonden: {args.regels}", file=sys.stderr)
        return 2
    regels = json.loads(args.regels.read_text(encoding="utf-8"))
    valideer(regels)
    uit = teken(regels, args.uit, opruimen=not args.houd_verweesde_beelden)
    knel = []
    for naam, breedte, hoogte, hoogtes, reden in maten(args.uit, [n for n, _ in uit]):
        if not args.stil:
            banen = f"{len(hoogtes)} {'baan' if len(hoogtes) == 1 else 'banen'}"
            verdeling = f" ({', '.join(f'{h:g}' for h in hoogtes)})" if len(hoogtes) > 1 else ""
            print(f"  {naam}: {breedte:g} bij {hoogte:g}, {banen}{verdeling}"
                  + (f", niet te snijden: {reden}" if reden else ""))
        if reden:
            knel.append(naam)
    print(f"{len(uit)} beelden getekend naar {args.uit}")
    # een planningsvorm naast de basis tekent naar dezelfde map; het beeld-ID met de letter van de vorm
    # (f6-c01-...) houdt de bestandsnamen uit elkaar. Dit gaat na de basisronde, want die ruimt een SVG
    # op die geen regel meer draagt, en de beelden van een vorm staan niet in de basistabel.
    geladen, onbekend = varianten.laad(args.regels, regels)
    for pad in onbekend:
        print(f"waarschuwing: {pad.name} is geen bekende planningsvorm en wordt niet getekend", file=sys.stderr)
    for v in geladen:
        valideer(v["tabel"])
        print(f"{len(teken(v['tabel'], args.uit))} beelden van variant {v['vorm']} getekend naar {args.uit}")
    if knel:
        print(f"{len(knel)} beelden passen niet in banen en worden op een slide te klein; voor het "
              f"document is dat geen gebrek: {', '.join(knel)}", file=sys.stderr)
        return 1 if args.streng else 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
