---
name: okx-eisenketen
description: >-
  De zware route van de OKx product-flow: acceptatiecriteria uitgesplitst in
  business-eisen, functionele eisen en technische eisen, met testgevallen die
  vergrendeld worden met een vingerafdruk, twee tegenlezers en een akkoord.
  Gebruik wanneer de opdrachtgever bij het akkoord op de criteria de zware
  route kiest; stel haar voor bij een wijziging aan de poort, aan beveiliging
  of aan een specificatie die buiten OKx wordt gebruikt.
---

# Eisenketen (zware route)

De lichte route is de standaard van de [product-flow](../okx-product-flow/SKILL.md): story, criteria, business-eisen in het issue en tests bij scripts. Deze skill is de zware route. Zij legt elke eis vast van criterium tot testgeval en vergrendelt de testgevallen met een vingerafdruk (hash) over eisen en testgevallen, zodat ze na het akkoord vastliggen.

## Keuze

De agent stelt de route voor bij het akkoord op de criteria (stopmoment 1); de opdrachtgever kiest.

| Voorstel | Wanneer |
|---|---|
| Zwaar | een wijziging aan een poortbestand, aan beveiliging of rechten, of aan een specificatie die een leverancier of instelling gebruikt |
| Licht | al het andere |

## Keten

```mermaid
flowchart LR
  AC[Criteria<br/>akkoord opdrachtgever] --> BE[Business-eisen BE-n<br/>business-analyse-okx]
  BE --> FE[Functionele eisen FE-n]
  FE --> TE[Technische eisen TE-n<br/>okx-test-persona]
  TE --> T[Testgevallen<br/>eerst rood]
  T --> V[Vingerafdruk]
  V --> L[Twee tegenlezingen<br/>verse context]
  L --> A[Akkoord]
  A --> B[Bouwen tot groen]
```

| Laag | Maker | Herleid naar |
|---|---|---|
| Business-eis `BE-n`, met MoSCoW | [`business-analyse-okx`](../business-analyse-okx/SKILL.md) | criterium `AC-n` |
| Functionele eis `FE-n`: welk deel wat doet, welke informatie van waar naar waar | de maker, in de rol van architect | business-eis |
| Technische eis `TE-n` | [`okx-test-persona`](../okx-test-persona/SKILL.md) | functionele eis |
| Testgeval in given-when-then; de docstring begint met de TE-id's | [`okx-test-persona`](../okx-test-persona/SKILL.md) | technische eis |

## Eisenmap

| Plek | Wat er staat |
|---|---|
| issue | de regel `Eisen: eisen/<nr>-<naam>/` op een eigen regel |
| `eisen/<nr>-<naam>/README.md` | het bouwpakket: eisen, dekking, werking, bouwplan |
| `eisen/<nr>-<naam>/bron/eisen.json` | `issue`, `criteria`, `eisen` (met `laag`, `herleid`, `maker`, bij business `moscow`) en `testgevallen` (de testbestanden) |

Sjabloon: [eisen/613-vergrendelde-testgevallen/](../../../eisen/613-vergrendelde-testgevallen/README.md).

## Akkoord

Alleen de commando's van de poort plaatsen een tegenlezing en een akkoord. Het controlescript (hook) `aftekening-poort.py` weigert zulke regels in een gewone comment.

```text
python3 tools/scripts/testgevallen.py --vingerafdruk --issue <nr>
python3 tools/scripts/testgevallen.py --tegenlezing <rol> --oordeel akkoord --issue <nr>
python3 tools/scripts/testgevallen.py --akkoord --issue <nr>
```

Twee tegenlezers in een verse context, los van de makers van eisen en testgevallen, lezen op dezelfde vingerafdruk. Wijzigen eisen of testgevallen na het akkoord, dan faalt de aftekening tot twee nieuwe tegenlezingen en een nieuw akkoord er zijn.

## Aftekening

`tools/scripts/aftekenen.py` herkent de zware route aan de regel `Eisen:`. Het toetst de koppeling, de criteria, de keten, het akkoord en de testuitslag. Een eisenmap van het issue in de commit zonder de regel laat de aftekening falen; zo blijft de zware route zichtbaar in de aftekening.
