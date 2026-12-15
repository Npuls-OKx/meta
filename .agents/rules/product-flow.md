---
description: Product-flow verplicht voor deliverables (story, acceptatiecriteria, plan met tegenlezing, uitwerking met onafhankelijke review, waardevalidatie)
alwaysApply: true
---

Elk nieuw of substantieel gewijzigd deliverable (requirements-document, payload-specificatie, koppelingspecificatie, ADR, scenario, script) volgt de product-flow uit `.agents/skills/okx-product-flow/SKILL.md`. Elke iteratie begint bij waarde voor een benoemde gebruiker en eindigt met de controle of die waarde geleverd is. Het doel is een eerste iteratie die waarde levert, niet een volmaakt resultaat.

- **Story eerst.** Elk issue opent met: als `<gebruiker>` wil ik `<X>` met als doel dat `<waarde>`. Zonder benoemde gebruiker en benoemde waarde begint het werk niet. Een werkwijze-issue krijgt wel een story en geen plek in de requirementsboom.
- **Acceptatiecriteria in het issue**, niet in een los document, en tot stand gekomen in gesprek met de opdrachtgever: vragen met opties en een aanbeveling. Toetsbaar betekent dat twee mensen er los van elkaar hetzelfde oordeel over geven. Per criterium ten minste een testgeval in de drieslag gegeven, wanneer, dan. **Stopmoment: zonder akkoord op de criteria geen plan en geen uitwerking.**
- **Implementatieplan** daarna, autonoom, met per stap de bestanden, de volgorde en hoe elk criterium wordt nagerekend, en een wargame: perspectief van de ontvanger, frictie, aard van de informatie, ten minste een alternatieve route en een terugvaloptie.
- **Tegenlezing van het plan** door een onafhankelijke agent in een verse context, op het sterkste beschikbare model met hoge inspanning, die alleen het issue en het plan krijgt. Afkeuren mag op vijf gronden: een criterium dat niet toetsbaar is of geen waarde beschrijft, een plan dat de waarde niet levert, een richting die de waarde ondergraaft of de volgende iteratie blokkeert, een increment dat te groot is, en een plan dat geen alternatieve route of terugvaloptie heeft gewogen. Afkeuren mag niet op volledigheid buiten de criteria, op smaak in de vorm, of op het ontbreken van volmaaktheid.
- **Stopmoment: groen licht van de opdrachtgever** na een geslaagde tegenlezing. Zonder dat akkoord begint de uitvoering niet. Onomkeerbare stappen en stappen buiten de eigen repository worden daarbij apart benoemd.
- **Uitwerking** met de passende specialist-skill, daarna verplicht onafhankelijke review in verse subagent-contexten: tester (`okx-requirements-tester`), specialist (`okx-semantiek-review`) en schrijfstijl (`okx-schrijfstijl-review`). De maker reviewt niet zijn eigen werk.
- **Lokale aftekening voor de pull request**: de maker draait `python3 tools/scripts/aftekenen.py` op de gepushte commit. Eindstand: de status `lokale-aftekening` op de laatste commit. Controle: het script zelf; de set staat in `.agents/README.md`, sectie Controles.
- **Waardevalidatie na oplevering**: levert het geleverde de waarde uit de story, zoals begroot. De uitkomst is geleverd zoals begroot, of een lijst vervolgpunten die kleine iteraties worden.
- **De lus is begrensd**: ten hoogste drie ronden met de tegenlezer en ten hoogste drie iteraties in de review van het resultaat, daarna escaleren met de openstaande bevindingen en per bevinding of die een eerste waardevolle iteratie blokkeert. Deugen de criteria niet, dan terug naar de criteria.
- **Het verloop staat in het issue of de pull request**: akkoord op de criteria, planversies, oordelen van de tegenlezer, menselijk akkoord, en de uitkomst van de waardevalidatie. Het agent-rapport in de PR-beschrijving draagt die regels.
- Testgevallen zijn expliciet en naloopbaar (afspraak 26 augustus, issue #172): een script of
  valideerbare definitie krijgt tests in de map `tools/tests/` (`tools/tests/test_<naam>.py`, stdlib
  `unittest`, draaibaar met `python3 -m unittest discover -s tools/tests`). Elk testgeval volgt de
  given-when-then-conventie: in de methodenaam (`test_given_X_when_Y_then_Z`) en als de drie
  stappen in de testcode. Identifiers in code zijn Engels; gebruikersuitvoer is Nederlands.
  De PR-beschrijving rapporteert per testgeval wat gedraaid is en wat de uitkomst was;
  beweringen als "getest" zonder naloopbare gevallen tellen niet als verificatie. Testgevallen
  worden opgesteld en beoordeeld met de persona `.agents/skills/okx-test-persona/SKILL.md`.

**Twee routes.** Bij het akkoord op de criteria kiest de opdrachtgever de route; wanneer de agent welke voorstelt, staat in `.agents/skills/okx-eisenketen/SKILL.md`.

- Licht, de standaard: story, criteria met akkoord, business-eisen `BE-n` met een prioriteit volgens MoSCoW (Must, Should, Could, Won't) in het issue, en tests per business-eis bij een script, met de BE-id in de testnaam.
- Zwaar, op keuze: de eisenketen uit `okx-eisenketen`, met de regel `Eisen: eisen/<nr>-<naam>/` in het issue.

Een document of deck toetst de reviewer rechtstreeks aan de criteria. In de review toetst de tester ook de gewijzigde tests. Een correctie zonder keuze in de oplossingsrichting, hoogstens een enkel bestand, volstaat met een criterium en een business-eis.
