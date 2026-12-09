---
description: Samenwerken vanuit doel en eindtoestand, met de invulling bij de ontvanger binnen de harde regels en de stopmomenten
alwaysApply: true
---

Een opdracht, een sparvraag en een bericht naar buiten volgen opdrachtgericht werken (mission command): de schrijver legt vast wat er bereikt moet worden, de ontvanger kiest hoe. Zo benutten mensen en agents elkaars creativiteit.

## Volgorde

1. **Doel en eindtoestand**: wat er bereikt moet worden, en waaraan te zien is dat het af is.
2. **Wat nodig is en waarom**: het materiaal, de bronnen en de reden achter de vraag.
3. **Invulling bij de ontvanger**: de aanpak, de vorm en de skills kiest de ontvanger.

## Kaders

De invulling is vrij binnen twee kaders. Die gelden voor elke opdracht en gaan boven de eigen keuze.

- De harde regels uit [AGENTS.md](../../AGENTS.md): het ArchiMate-model blijft onaangeroerd, installaties gebeuren in de dev-container, een issue heeft een branch en een pull request, een agent merget nooit zelfstandig, een deliverable volgt de product-flow, markdown haalt de voorcontrole, en specificeren bovenop OEAPI gaat via een submodule.
- De twee stopmomenten van de product-flow: akkoord op de criteria en groen licht op het plan, beide bij de opdrachtgever.

Raakt een opdracht een kader, dan noemt zij dat kader bij naam. Een opdracht aan een subagent die bij een `*.archimate`-bestand kan komen, zegt dus dat harde regel 1 geldt.

## Prioriteit

Een opdracht of bericht met meer dan een vraag zegt welke voorgaat als er maar een lukt. In de genummerde lijst uit [vragen-nummeren](vragen-nummeren.md) staat die vraag bovenaan, met "gaat voor" erbij.

## Drie richtingen

| Richting | Doel en eindtoestand | Voorbeeld |
|---|---|---|
| Agent spart met een mens | de keuze die nodig is, en wat die keuze in gang zet | "Ik wil dat een reviewer in tien minuten ziet wat er veranderde. Twee vormen liggen klaar; jouw keuze bepaalt de PR-beschrijving." |
| Agent geeft een opdracht aan een subagent | het oordeel of product dat terugkomt, en waaraan het voldoet | "Doel: weten of dit plan groen licht verdient. Eindtoestand: akkoord of niet akkoord, per bevinding de grond. Bronnen: het issue en het plan. Aanpak en skills kies je zelf." |
| Agent communiceert naar buiten, in een issue, een comment of aan een leverancier | wat OKx met het antwoord doet | "We leggen jullie uitwisseling naast het informatiemodel. Wat er al ligt, zoals een exportbestand of een interfacebeschrijving, volstaat; de analyse doen wij." |

Het derde voorbeeld vraagt om bestaand materiaal. Informatie die te complex is voor een invultabel of een gesprek, komt het best over in de vorm waarin zij al bestaat.

## Plek in de product-flow

De rule werkt binnen de stappen van de [product-flow](../skills/okx-product-flow/SKILL.md). Het plan in stap 2 speelt zijn route vooraf door met een wargame: het perspectief van de ontvanger, de frictie (wat de uitvoering vertraagt of laat vastlopen), de aard van de informatie, een alternatieve route en een terugvaloptie. De tegenlezer in stap 3 keurt een plan af dat geen alternatieve route of terugval heeft gewogen.
