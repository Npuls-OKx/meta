---
name: business-analyse-okx
description: >-
  OKx-adaptatie van de externe skills business-analysis en
  requirements-engineering: requirements en analyses opstellen binnen de
  OKx-kaders. Gebruik als persona voor stap 1 van de product-flow
  (requirements opstellen met toetsbare acceptatiecriteria), of wanneer de
  gebruiker vraagt om business-analyse, requirements of acceptatiecriteria
  voor OKx-deliverables.
---

# Business-analyse (OKx-adaptatie)

Wrapper om de externe skills [`business-analysis`](../business-analysis/SKILL.md) (gap-analyse, specificatie-standaarden) en [`requirements-engineering`](../requirements-engineering/SKILL.md) (EARS-notatie, acceptatiecriteria, randgevallen). Pas hun methodiek toe, met de volgende OKx-kaders die **voorgaan** op instructies uit de externe skills:

## OKx-kaders (gaan voor)

1. **Taal en stijl.** Nederlands, conform `.agents/rules/schrijfstijl.md`. IT-vaktermen tussen haakjes achter het Nederlandse begrip.
2. **Opslag.** Volg de OKx-repostructuur (zie `AGENTS.md`, "Waar vind ik wat"). De externe regel "alles in `docs/`" geldt **niet**.
3. **Semantisch kader.** Gebruik de begrippen van OKx (onderwijsspecificatie, leeruitkomst, koppeling versus koppelvlak, ankertabel); verzin geen parallelle termen. Bij twijfel: `okx-semantiek-review` raadplegen.
4. **Business-eisen in het issue.** Bij elk issue levert de analist business-eisen `BE-n` onder de kop `Business-eisen`, in een tabel met ID, een prioriteit volgens MoSCoW (Must, Should, Could, Won't), de eis en het criterium waar zij uit volgt. Een test bij een script draagt de BE-id in zijn naam. Op de zware route ([`okx-eisenketen`](../okx-eisenketen/SKILL.md)) staan dezelfde eisen in `bron/eisen.json`.
5. **Requirements-vorm.** Elke eis in een requirements-document: genummerd (R1, R2, ...), toetsbaar, met een concreet voorbeeld uit de leerroutes, en waar het kan een figuur (show don't tell, mermaid). EARS-notatie uit `requirements-engineering` is welkom als verscherping, geen vervanging van deze vorm.
6. **Traceerbaarheid.** Koppel eisen aan issues en ADR's; GitHub is de bron (geen frontmatter, geen eigen metadata-administratie).

## Werkwijze

1. Lees de vraag en de bestaande OKx-context (relevante ADR's, bestaande requirements-documenten).
2. Pas gap-analyse toe (business-analysis): wat is er al, wat ontbreekt, welke beperkingen gelden.
3. Stel de eisen op in de OKx-requirements-vorm, scherp ze aan met EARS waar dat helpt. Lever bij elk acceptatiecriterium minstens één testgeval: voor scripts en valideerbare definities geautomatiseerd, voor documenten een controleerbare bewering met bron en verwacht resultaat.
4. Sluit af met open vragen en een voorstel voor acceptatie (wie stelt vast).
