#!/usr/bin/env python3
"""Uitsneden uit de product breakdown maken, voor een slide per product.

Waarom dit script bestaat: een deck loopt de product breakdown product voor product af. De zaal
moet per slide zien waar het verhaal staat en welk product aan de beurt is. Met de hand bijsnijden
levert per slide een andere maat en een andere markering op, en klopt niet meer zodra de plaat
verandert. Dit script zoekt de vakken op naam in de plaat zelf en tekent er een markering overheen,
zonder de bron te wijzigen.

Een groep is een of meer productnamen met een plus ertussen, zoals "Leerroutes+Persona's". De naam
mag het begin van de titel in het vak zijn; hoofdletters tellen niet.

Uitsnede, twee bestanden per groep:

    python3 tools/scripts/snijd-product-breakdown.py --naam leerroutes "Leerroutes+Persona's"

    <uit>/product-breakdown-leerroutes.svg            het product met zijn buren, groot
    <uit>/product-breakdown-leerroutes-overzicht.svg  de hele plaat klein, met product en venster

Route, een bestand met de hele plaat:

    python3 tools/scripts/snijd-product-breakdown.py --route --naam route --vanaf 5 \\
        "Leerroutes+Persona's" "Leerroute scenario" ...

    <uit>/product-breakdown-route.svg  elke groep omlijnd, met een volgnummer vanaf --vanaf

Wat buiten de markering valt wordt lichter getekend, zodat het product eruit springt en de
samenhang zichtbaar blijft. De bron is presentaties/src/public/platen/product-breakdown.svg; de
uitvoer komt standaard in dezelfde map.
"""

import argparse
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

WORTEL = Path(__file__).resolve().parent.parent.parent
BRON = WORTEL / "presentaties/src/public/platen/product-breakdown.svg"
UIT = WORTEL / "presentaties/src/public/platen"

NS = "{http://www.w3.org/2000/svg}"
ORANJE = "#DD784B"
INKT = "#1A1A2E"
VAKHOOGTE = 84          # elk productvak in de plaat is zo hoog; kaders en legenda niet
RAND = (90, 70)         # wat er links en rechts, boven en onder het product mee komt
VERHOUDING = 2.0        # breedte gedeeld door hoogte van een uitsnede
LICHT = 0.62            # dekking van de witte laag over wat buiten de markering valt


def doek(svg):
    """De viewBox van de plaat als [x, y, breedte, hoogte]."""
    m = re.search(r'<svg[^>]*\bviewBox="([^"]+)"', svg)
    if not m:
        raise ValueError("De plaat heeft geen viewBox.")
    return [float(v) for v in m.group(1).replace(",", " ").split()]


def vakken(svg):
    """Elk productvak met zijn titel: [{'naam', 'x', 'y', 'b', 'h'}].

    Een vak is een rechthoek van VAKHOOGTE hoog. De titel is de vette tekst van 13px erin; een
    titel over meer regels wordt aan elkaar gezet.
    """
    wortel = ET.fromstring(svg)
    rechthoeken, titels = [], []
    for el in wortel.iter():
        stijl = el.get("style", "")
        if el.tag == NS + "rect" and float(el.get("height", 0)) == VAKHOOGTE:
            rechthoeken.append([float(el.get(k, 0)) for k in ("x", "y", "width", "height")])
        elif el.tag == NS + "text" and "font-weight:700" in stijl and "font-size:13px" in stijl:
            titels.append((el.text or "", float(el.get("x", 0)), float(el.get("y", 0))))
    gevonden = []
    for x, y, b, h in rechthoeken:
        regels = [t for t, tx, ty in titels if x <= tx <= x + b and y <= ty <= y + h]
        if regels:
            gevonden.append({"naam": " ".join(regels), "x": x, "y": y, "b": b, "h": h})
    return gevonden


def zoek(alle, naam):
    """Het vak waarvan de titel gelijk is aan of begint met naam; anders een ValueError."""
    sleutel = naam.strip().lower()
    gelijk = [v for v in alle if v["naam"].lower() == sleutel]
    if gelijk:
        return gelijk[0]
    begin = [v for v in alle if v["naam"].lower().startswith(sleutel)]
    if len(begin) == 1:
        return begin[0]
    bekend = ", ".join(sorted(v["naam"] for v in alle))
    if begin:
        raise ValueError(f"'{naam}' past op meer vakken: {', '.join(v['naam'] for v in begin)}.")
    raise ValueError(f"Geen vak met de naam '{naam}'. Bekend: {bekend}.")


def omhulling(groep):
    """De kleinste rechthoek om een lijst vakken, als (x, y, b, h)."""
    x0 = min(v["x"] for v in groep)
    y0 = min(v["y"] for v in groep)
    x1 = max(v["x"] + v["b"] for v in groep)
    y1 = max(v["y"] + v["h"] for v in groep)
    return x0, y0, x1 - x0, y1 - y0


def venster(groep, plaat, rand=RAND, verhouding=VERHOUDING):
    """Het uitsnedevenster: de groep met rand, op de gevraagde verhouding, binnen de plaat."""
    x, y, b, h = omhulling(groep)
    x, y, b, h = x - rand[0], y - rand[1], b + 2 * rand[0], h + 2 * rand[1]
    if b / h < verhouding:
        nieuw = h * verhouding
        x, b = x - (nieuw - b) / 2, nieuw
    else:
        nieuw = b / verhouding
        y, h = y - (nieuw - h) / 2, nieuw
    px, py, pb, ph = plaat
    b, h = min(b, pb), min(h, ph)
    x = min(max(x, px), px + pb - b)
    y = min(max(y, py), py + ph - h)
    return [round(v, 1) for v in (x, y, b, h)]


def laag(plaat, groepen, lijn, nummers=None, kader=None, straal=26, vol=False):
    """De markering als SVG-fragment: lichte laag met gaten, oranje omlijning, nummers en venster.

    Met vol=True krijgt het vak een oranje vulling; dat blijft zichtbaar in een klein overzicht.
    """
    px, py, pb, ph = plaat
    gaten, lijnen, labels = [], [], []
    vulling = ORANJE if vol else "none"
    for i, groep in enumerate(groepen):
        for v in groep:
            gaten.append(f'<rect x="{v["x"]}" y="{v["y"]}" width="{v["b"]}" height="{v["h"]}" '
                         f'rx="6" style="fill:#000;stroke:none"/>')
            lijnen.append(f'<rect x="{v["x"]}" y="{v["y"]}" width="{v["b"]}" height="{v["h"]}" '
                          f'rx="6" style="fill:{vulling};stroke:{ORANJE};'
                          f'stroke-width:{lijn}px"/>')
        if nummers is not None:
            x, y, _, _ = omhulling(groep)
            cx, cy = x - straal * 0.35, y - straal * 0.35
            labels.append(f'<circle cx="{cx}" cy="{cy}" r="{straal}" '
                          f'style="fill:{ORANJE};stroke:#fff;stroke-width:3px"/>'
                          f'<text x="{cx}" y="{cy + straal * 0.38}" style="fill:#fff;stroke:none;'
                          f'font-size:{straal * 1.1}px;font-weight:700;text-anchor:middle;'
                          f'font-family:Segoe UI, Arial, sans-serif">{nummers + i}</text>')
    venster_lijn = ""
    if kader:
        kx, ky, kb, kh = kader
        venster_lijn = (f'<rect x="{kx}" y="{ky}" width="{kb}" height="{kh}" style="fill:none;'
                        f'stroke:{INKT};stroke-width:{lijn * 0.75}px"/>')
    return ("<g id=\"okx-markering\">"
            f'<defs><mask id="okx-gaten" maskUnits="userSpaceOnUse" x="{px}" y="{py}" '
            f'width="{pb}" height="{ph}"><rect x="{px}" y="{py}" width="{pb}" height="{ph}" '
            f'style="fill:#fff;stroke:none"/>{"".join(gaten)}</mask></defs>'
            f'<rect x="{px}" y="{py}" width="{pb}" height="{ph}" mask="url(#okx-gaten)" '
            f'style="fill:#fff;fill-opacity:{LICHT};stroke:none"/>'
            f'{"".join(lijnen)}{venster_lijn}{"".join(labels)}</g>')


def bouw(svg, viewbox, fragment, titel):
    """De bron met een nieuwe viewBox, maat en titel, en het fragment als bovenste laag."""
    x, y, b, h = viewbox
    kop = re.search(r"<svg[^>]*>", svg).group(0)
    nieuwe_kop = re.sub(r'\bviewBox="[^"]*"', f'viewBox="{x} {y} {b} {h}"', kop)
    nieuwe_kop = re.sub(r'\bwidth="[^"]*"', f'width="{b}"', nieuwe_kop, count=1)
    nieuwe_kop = re.sub(r'\bheight="[^"]*"', f'height="{h}"', nieuwe_kop, count=1)
    nieuwe_kop = re.sub(r'\baria-label="[^"]*"', f'aria-label="{titel}"', nieuwe_kop)
    uit = svg.replace(kop, nieuwe_kop, 1)
    uit = re.sub(r"<title>.*?</title>", f"<title>{titel}</title>", uit, count=1, flags=re.S)
    einde = uit.rfind("</svg>")
    return uit[:einde] + fragment + uit[einde:]


def groepen_uit(alle, teksten):
    return [[zoek(alle, naam) for naam in tekst.split("+")] for tekst in teksten]


def maak_uitsnede(svg, teksten, rand=RAND, verhouding=VERHOUDING):
    """Geeft (uitsnede, overzicht) als SVG-tekst voor de groepen in teksten."""
    plaat = doek(svg)
    groepen = groepen_uit(vakken(svg), teksten)
    alle_vakken = [v for g in groepen for v in g]
    vb = venster(alle_vakken, plaat, rand, verhouding)
    namen = " en ".join(v["naam"] for v in alle_vakken)
    groot = bouw(svg, vb, laag(plaat, groepen, lijn=4), f"Product breakdown, uitsnede: {namen}")
    klein = bouw(svg, plaat, laag(plaat, groepen, lijn=16, kader=vb, vol=True),
                 f"Product breakdown, overzicht met {namen} gemarkeerd")
    return groot, klein


def maak_route(svg, teksten, vanaf=1):
    """De hele plaat met elke groep omlijnd en genummerd vanaf vanaf."""
    plaat = doek(svg)
    groepen = groepen_uit(vakken(svg), teksten)
    namen = ", ".join("+".join(v["naam"] for v in g) for g in groepen)
    return bouw(svg, plaat, laag(plaat, groepen, lijn=6, nummers=vanaf),
                f"Product breakdown, route: {namen}")


def main(argv=None):
    p = argparse.ArgumentParser(description="Uitsneden uit de product breakdown maken.")
    p.add_argument("groepen", nargs="+", help='productnamen, een groep met plus: "A+B"')
    p.add_argument("--naam", required=True, help="achtervoegsel van de bestandsnaam")
    p.add_argument("--route", action="store_true", help="hele plaat met genummerde groepen")
    p.add_argument("--vanaf", type=int, default=1, help="eerste volgnummer bij --route")
    p.add_argument("--verhouding", type=float, default=VERHOUDING, help="breedte/hoogte uitsnede")
    p.add_argument("--rand", type=float, nargs=2, default=RAND, metavar=("X", "Y"))
    p.add_argument("--bron", type=Path, default=BRON)
    p.add_argument("--uit", type=Path, default=UIT)
    a = p.parse_args(argv)
    svg = a.bron.read_text(encoding="utf-8")
    try:
        if a.route:
            bestanden = {f"product-breakdown-{a.naam}.svg": maak_route(svg, a.groepen, a.vanaf)}
        else:
            groot, klein = maak_uitsnede(svg, a.groepen, tuple(a.rand), a.verhouding)
            bestanden = {f"product-breakdown-{a.naam}.svg": groot,
                         f"product-breakdown-{a.naam}-overzicht.svg": klein}
    except ValueError as fout:
        print(f"Fout: {fout}", file=sys.stderr)
        return 1
    a.uit.mkdir(parents=True, exist_ok=True)
    for naam, inhoud in bestanden.items():
        (a.uit / naam).write_text(inhoud, encoding="utf-8")
        print(f"Geschreven: {a.uit / naam}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
