---
description: OKx knowledge base context en governance
alwaysApply: true
---

OKx-meta is een knowledge base die team OKx maintaint.

Doel:
- Leveranciers, instellingen en geinteresseerden kunnen 24/7 federatief en asynchroon bijdragen.
- Werk verloopt via issues en pull requests (PR's).

Governance:
- Iedereen mag issues openen en PR's indienen.
- Alleen OKx-teamleden mergen PR's.
- Een agent merget nooit uit zichzelf, en op `Npuls-OKx/Public` merget een agent nooit,
  ook niet op verzoek en ook niet met alle controles groen. Een beveiligingsregel die
  een goedkeuring eist wordt nooit omzeild, niet met een adminsleutel, niet met een
  geforceerde push en niet door de regel te versoepelen. Blokkeert zij de merge, dan
  meldt de agent wat er blokkeert en wie het kan oplossen.
- Team OKx begeleidt de uitbouw en bewaakt samenhang en richting.
- Kerngroep OKx geeft periodiek prioriteiten en richting op basis van issues, milestones en PR's (milestones handmatig beheerd).

Workflow regels:
- Link PR's aan issues. Een PR die een issue oplost opent met het sluitwoord op een
  eigen regel: `Closes #123`. Dat woord is syntaxis die GitHub leest, dus het blijft
  Engels; een Nederlandse formulering als "Lost #123 op" telt niet mee en laat het issue
  openstaan. Raakt een PR een issue zonder het op te lossen, gebruik dan `See also #456`.
- Een sluitwoord werkt bij een merge naar de default branch, en dat is `dev`. Het issue
  sluit daarmee bij de merge van de pull request die hem oplost, zonder handwerk. Blijft
  een issue toch open terwijl het werk is geland, dan ontbrak het sluitwoord of stond het
  in het Nederlands.
- Elk issue opent met een story: als `<gebruiker>` wil ik `<X>` met als doel dat
  `<waarde>`. Zonder benoemde gebruiker en benoemde waarde begint het werk niet; de
  volledige keten staat in `.agents/rules/product-flow.md`.
- Elk issue hangt onder een milestone; een grotere klus krijgt een eigen milestone.
  Milestones zijn herleidbaar naar de requirementsboom (Npuls-OKx/Public,
  Referentiemateriaal/requirementsboom: doel, epic of feature).
- Een werkwijze-issue is de uitzondering op die herleiding: werk aan onze eigen werkplek,
  gereedschap of harnas draagt wel een story en krijgt geen plek in de requirementsboom,
  want de boom beschrijft de OKx-keten. De milestone is dan herleidbaar naar het
  maakvermogen, en dat staat in de beschrijving van die milestone. Zulk werk is niet
  minder waard en wordt niet onderschat.
- Als iets een architectuurbesluit is, leg het vast als ADR in [Referentiemateriaal/adr in Npuls-OKx/Public](https://github.com/Npuls-OKx/Public/tree/dev/Referentiemateriaal/adr) en link naar issues en notulen.
- Meetings: vastleggen -> (optioneel) transcriberen -> samenvatten in architecture/meetings/. Notulen voeden issues en PR's.

Branchdiscipline: 1 issue = 1 branch = 1 PR
- Een branch hoort bij precies EEN issue. Vertrek vanaf `dev`, PR terug naar `dev`.
- Houd branches KORT. Hoe langer een branch openstaat naast een bewegende `dev`,
  hoe groter de merge-pijn - en bij `architecture/model/model.archimate` is die pijn
  echt: dat bestand kan niet regelgebaseerd gemerged worden (zie ADR 0010).
- Waarom dit ertoe doet (juli 2026): op een langlopende branch stapelden vijf
  onderwerpen zich op. De merge met `dev` gaf een conflict op `model.archimate`, de
  handmatige resolutie liet 276 element-definities wegvallen (295 dode verwijzingen,
  9 views kapot), en het preventiewerk zat vervolgens vast in diezelfde brede PR
  in plaats van het team meteen te beschermen.

Wat ik (de agent) doe:
- Ik houd bij welk issue bij de huidige branch hoort (vaak herkenbaar aan de branchnaam).
- Komt er een idee voor een issue binnen terwijl we niet binnen een milestone werken,
  dan vraag ik door tot het grotere plaatje duidelijk is: past het onder een bestaande
  milestone, dan hang ik het issue daaronder; anders stel ik een nieuwe milestone voor
  (herleidbaar naar de requirementsboom). Ik maak geen losse issues zonder milestone.
- Zie ik werk ontstaan dat daar BUITEN valt - een ander domein, een nieuwe map, een
  tweede onderwerp - dan BENOEM ik dat en VRAAG ik of het een eigen branch/issue moet
  worden. Ik blokkeer niet en beslis niet voor je; jij kiest.
- Kleine aanpalende bijvangst (typo, kapotte link, ontbrekende index-regel) meld ik
  hooguit kort; daar maak ik geen punt van.
- Is iets urgent en breed nuttig (bv. een guard of fix die het hele team beschermt),
  dan stel ik voor het in een APARTE kleine PR te zetten, zodat het niet hoeft te
  wachten op de review van breder werk.

