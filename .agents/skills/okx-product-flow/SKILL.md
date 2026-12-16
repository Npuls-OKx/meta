---
name: okx-product-flow
description: >-
  De standaard productketen voor elk OKx-deliverable: een story met een benoemde
  gebruiker en benoemde waarde, acceptatiecriteria in het issue, een
  implementatieplan dat een onafhankelijke tegenlezer passeert, groen licht van
  de opdrachtgever, uitwerken met onafhankelijke review door tester, specialist
  en schrijfstijl in verse subagent-contexten, en een waardevalidatie na
  oplevering. Gebruik bij elk nieuw of substantieel gewijzigd deliverable
  (requirements, payload, koppelingspecificatie, ADR, scenario, script), of
  wanneer de gebruiker /product-flow start.
---

# OKx product-flow

Geketende stappen; geen stap overslaan. Elke iteratie begint bij waarde voor een benoemde gebruiker en eindigt met de controle of die waarde geleverd is. De reviews draaien in **verse subagent-contexten**, onafhankelijk van de uitwerkende context.

Het doel is een eerste iteratie die waarde levert, niet een volmaakt resultaat.

## De keten

```mermaid
flowchart TD
    S["0 Story<br/>gebruiker en waarde"] --> A["1 Acceptatiecriteria<br/>in gesprek, in het issue"]
    A --> G1{"stopmoment 1<br/>mens akkoord<br/>op de criteria"}
    G1 -- "nee" --> A
    G1 -- "ja" --> RT{"route"}
    RT -- "licht" --> P["2 Implementatieplan<br/>autonoom"]
    RT -- "zwaar" --> E["eisenketen<br/>BE, FE, TE, vergrendeld"]
    E --> P
    P --> T["3 Tegenlezing van het plan<br/>onafhankelijk, verse context"]
    T -- "niet akkoord" --> P
    T -- "akkoord" --> G2{"stopmoment 2<br/>mens groen licht"}
    G2 -- "nee" --> P
    G2 -- "ja" --> U["4 Uitwerken<br/>specialist-skill"]
    U --> R["5 Review van het resultaat<br/>tester, specialist, schrijfstijl"]
    R -- "bevindingen" --> U
    R -- "geslaagd" --> W["6 Waardevalidatie<br/>levert het de waarde uit de story"]
    W -- "vervolgpunten" --> S
```

### 0. Story: gebruiker en waarde

Elk issue opent met een story in de vorm: **als `<gebruiker>` wil ik `<X>` met als doel dat `<waarde>`**. Zonder benoemde gebruiker en benoemde waarde begint het werk niet, want dan is er bij de oplevering niets om aan af te meten.

De gebruiker is een echte rol, geen systeem en geen "wij". Kies hem uit de [lezerspersona's](../../personas/README.md) waar dat past, en toets of die rol dit werkelijk leest of gebruikt: een document in meta kan niet de programmamanager als gebruiker hebben, want die leest geen repository.

Een werkwijze-issue krijgt wel een story en **geen** plek in de requirementsboom: de boom beschrijft de OKx-keten en niet onze eigen werkplek. De milestone is dan herleidbaar naar het maakvermogen in plaats van naar een doel of epic.

Een wijziging aan het agent-harnas (rules, commands, hooks, skills) draagt altijd een vast acceptatiecriterium: het werkt in VS Code en is tool-onafhankelijk waar dat kan. Het harnas staat canoniek onder `.agents/`, een tool sluit aan met een dunne adapter, en `tools/tests/test_harnas_tool_onafhankelijk.py` slaagt.

### 1. Acceptatiecriteria, in gesprek en in het issue

De criteria komen tot stand in gesprek met de opdrachtgever: gerichte vragen met opties en een aanbeveling per optie, niet een document ter goedkeuring. Ze landen in het **issue**, niet in een los bestand, want het issue is de werkbrief.

Een criterium is toetsbaar: twee mensen komen er los van elkaar tot hetzelfde oordeel over. Per criterium ten minste een testgeval in de drieslag gegeven, wanneer, dan.

**Stopmoment 1.** Zonder akkoord op de criteria geen plan en geen uitwerking.

Bij de criteria levert [`business-analyse-okx`](../business-analyse-okx/SKILL.md) de business-eisen `BE-n` met een prioriteit volgens MoSCoW (Must, Should, Could, Won't), elk herleid naar een criterium, in het issue onder de kop `Business-eisen`.

**Route.** Bij het akkoord op de criteria stelt de agent de route voor en kiest de opdrachtgever. Wanneer de agent zwaar voorstelt, staat in [`okx-eisenketen`](../okx-eisenketen/SKILL.md#keuze).

| | Licht, de standaard | Zwaar, op keuze |
|---|---|---|
| Eisen | business-eisen in het issue | business-, functionele en technische eisen in een eisenmap, via [`okx-eisenketen`](../okx-eisenketen/SKILL.md) |
| Testgevallen | bij een script, per business-eis, met de BE-id in de testnaam; een document of deck toetst de reviewer aan de criteria | per technische eis, vergrendeld met een vingerafdruk en twee tegenlezingen |
| Koppeling | geen | de regel `Eisen: eisen/<nr>-<naam>/` in het issue |

Een correctie zonder keuze in de oplossingsrichting, hoogstens een enkel bestand, volstaat met een criterium en een business-eis zonder gespreksronde: een typefout, een dode verwijzing, een losse naamswijziging.

### 2. Implementatieplan

Autonoom opgesteld, zodra de criteria vaststaan. Het plan noemt per stap wat er gebeurt, welke bestanden het raakt, in welke volgorde, en hoe elk criterium wordt nagerekend. Botst het met openstaand werk, dan staat die afhankelijkheid erin.

Het plan draagt een eigen kop `Wargame`: de maker speelt de route vooraf door vanuit de ontvanger, en weegt zo ook een route buiten de eigen redenering voordat iemand iets uitvoert. Vijf regels:

| Regel | Vraag |
|---|---|
| Perspectief ontvanger | Wie ontvangt het resultaat of de vraag, en wat kost het hem? |
| Frictie | Wat vertraagt de uitvoering of laat haar vastlopen: open werk, toegang, tijd, een tool? |
| Aard van de informatie | Is de informatie in de gevraagde vorm over te dragen, en volstaat materiaal dat er al ligt? |
| Alternatieve route | Welke andere route lag open, en waarom werd het die niet? |
| Terugvaloptie | Wat gebeurt er als de gekozen route vastloopt? |

### 3. Tegenlezing van het plan

Een onafhankelijke tegenlezer beoordeelt het plan in een **verse context**, op het sterkste beschikbare model met hoge inspanning, en krijgt alleen het issue met de criteria en het plan. Niet de makende conversatie. De opdracht volgt [`samenwerken`](../../rules/samenwerken.md): doel en eindtoestand voorop, aanpak en skills bij de tegenlezer.

**Afkeuren mag op precies vijf gronden:**

1. Een criterium dat niet toetsbaar is, of dat geen waarde voor de benoemde gebruiker beschrijft.
2. Een plan dat de waarde uit de story niet levert.
3. Een oplossingsrichting die de waarde ondergraaft of de volgende iteratie blokkeert.
4. Een increment dat te groot is om in een keer waarde te leveren.
5. Een plan dat geen alternatieve route of terugvaloptie heeft gewogen. De grond toetst of er gewogen is; de keuze zelf blijft bij de maker.

**Afkeuren mag niet op:**

- Volledigheid buiten de criteria, of extra's die de criteria niet vragen.
- Smaakverschil in vorm, waar de schrijfstijl-rule al over gaat.
- Het ontbreken van volmaaktheid. Goed genoeg voor een waardevolle eerste iteratie volstaat.

De tegenlezer geeft een expliciet oordeel, akkoord of niet akkoord, met per bevinding de grond, de plek in het plan en wat er concreet aan moet veranderen.

### 4. Stopmoment 2: groen licht

Na een geslaagde tegenlezing vraagt de agent de opdrachtgever om groen licht. Zonder dat akkoord begint de uitvoering niet. Raakt het plan iets onomkeerbaars of iets buiten de eigen repository, dan wordt dat op dit moment apart benoemd.

### 5. Uitwerken en de review van het resultaat

De maker kiest vooraf de lezerspersona bij het deliverable; afleiden uit de context mag, de keuze wordt ter controle benoemd in de PR-beschrijving of op een stopmoment. De stap begint met de skill-check uit [`skill-first`](../../../.agents/rules/skill-first.md): eerst het manifest ([.agents/skills.json](../../skills.json)) controleren op een passende skill; ontbreekt die, dan staat dat expliciet in de PR-beschrijving en wordt het gat als issue overwogen. Daarna wordt het deliverable uitgewerkt met de passende specialist-skill: [`mbo-informatie-modelleur`](../mbo-informatie-modelleur/SKILL.md) voor informatiemodellen en payloads, [`okx-oeapi-scenario-uitwerking`](../okx-oeapi-scenario-uitwerking/SKILL.md) voor scenario's, het command `ontwerp-document` voor ontwerpen, `adr-opstellen` voor ADR's. Voor scripts en valideerbare definities stelt [`okx-test-persona`](../okx-test-persona/SKILL.md) eerst de testgevallen op en implementeert ze vóór de productiecode.

Daarna de **onafhankelijke review, eigen sporen, verse contexten**. Geef elke reviewer alleen het issue met de criteria, het deliverable en zijn skill; niet de makende conversatie. De opdracht volgt [`samenwerken`](../../rules/samenwerken.md).

- **Tester**: [`okx-requirements-tester`](../okx-requirements-tester/SKILL.md) loopt de testgevallen geval-voor-geval af; bij scripts en valideerbare definities zijn dat de gevallen van [`okx-test-persona`](../okx-test-persona/SKILL.md). Hij toetst ook de gewijzigde tests in `tools/tests/` en keurt een afgezwakte of verwijderde test zonder reden af, net als een implementatie die alleen de testinvoer bedient.
- **Specialist**: [`okx-semantiek-review`](../okx-semantiek-review/SKILL.md) voor de vakinhoudelijke en semantische toets; bij tooling- of structuurwerk kan [`architecture-review`](../architecture-review/SKILL.md) de specialist zijn.
- **Schrijfstijl**: [`okx-schrijfstijl-review`](../okx-schrijfstijl-review/SKILL.md) toetst elk tekstueel deliverable op de schrijfstijl-rule en de stijl-lessen; blokkerend op leestekens, kern en aard-niet-stand.

Voor de pull request opent, tekent de maker de gepushte commit lokaal af met `python3 tools/scripts/aftekenen.py`; zie [Controles](../../README.md#controles).

De agent tekent alleen af via die route. Het controlescript (hook) `.agents/hooks/aftekening-poort.py` weigert de omwegen: `--no-verify`, een eigen status of controleresultaat (check run), een ander `core.hooksPath` en `aftekenen.py --poortwijziging`. Blokkeert de poort onterecht, of wijzigt het werk een poortbestand, dan draait een teamlid in zijn eigen terminal `python3 tools/scripts/aftekenen.py --poortwijziging` en meldt hij dat met de reden in het issue.

### 6. Waardevalidatie na oplevering

Na de uitwerking volgt de toets of het geleverde de waarde uit de story werkelijk levert, zoals begroot. In een verse context, met de story en de criteria als maat. De uitkomst is waarneembaar: geleverd zoals begroot, of een lijst vervolgpunten. Die vervolgpunten worden kleine iteraties, elk opnieuw met een story en criteria; dat is geen terugval maar de normale gang.

## Een workflow is uitwerking, geen verkenning

Een ultracode-sessie of een workflow zet tientallen agents aan het werk. Dat is de uitwerking uit stap 5, en
daarvoor geldt **stopmoment 1 onverkort**: eerst sparren over de stories en de acceptatiecriteria, en pas
beginnen na akkoord. Een fan-out voelt als verkennen omdat er nog niets ligt, maar hij verbruikt wel de inzet van
een volle uitwerking.

Vier regels, elk uit een misser van 13 oktober 2026:

**Leg ook de vraag van een verkennende workflow voor.** Een workflow die alleen onderzoekt vraagt geen
acceptatiecriteria, maar wel instemming met de vraag. Een sweep die doorliep op een onderwerp dat de
opdrachtgever net had afgeschaald, kostte zes agents en leverde niets dat nog gewenst was.

**Start geen tweede workflow op hetzelfde onderwerp voordat de eerste binnen en gelezen is.** Advies bestellen en
handelen voordat het gelezen is, is geen volgorde die uit te leggen valt. Wat wel mag: een fan-out die alleen
bronmateriaal leest, want dat materiaal is hetzelfde bij elke uitkomst. Zeg dan vooraf waarom dat zo is.

**Stel voor de fan-out vast welke branch of structuur normatief is.** Vijf agents lazen de mappenindeling op
`dev`, terwijl de laag die de opdrachtgever als ontbrekend bouwblok aanwees al bestond op een goedgekeurde
pull request die een maand als concept openstond. Het werk landde op paden die in zijn eigen pull request
verdwijnen. Een enkele vraag vooraf, welke pull requests open staan op dit gebied, had dat voorkomen.

**Kies een schaal die bij de vraag past.** Vijfentwintig agents op een plan dat in een gesprek van tien minuten
was te maken, is geen grondigheid maar uitstel van het gesprek.

## De lus is begrensd

Ten hoogste **drie ronden** tussen agent en tegenlezer, en ten hoogste drie iteraties in de review van het resultaat. Daarna escaleren naar de opdrachtgever met de openstaande bevindingen, met per bevinding of het een blokkade is voor een eerste iteratie die waarde levert, of een punt voor de volgende. Deugen de criteria zelf niet, dan terug naar stap 1 in plaats van door te bouwen op een slecht criterium.

## Opleveren: maak het leesbaar voor de reviewer

Een review die niet gelezen wordt telt niet. Twee regels, allebei uit de praktijk.

**Zet de leesbare uitgave bovenaan in de PR-beschrijving.** Bij een visueel deliverable, zoals een deck of een plaat, is de eerste regel een directe link naar de PDF of de afbeelding, niet naar de bron. De lead architect opende de pull request, kwam in de diffweergave terecht en vroeg letterlijk: geef mij gewoon even die PDF. Een PDF in een GitHub-repository opent in de browser; een `.md` of een `.pptx` doet dat niet.

**Een reviewvraag benoemt waar de twijfel zit.** "Willen jullie meelezen" levert instemming op. Stel drie tot vijf genummerde vragen die elk een concreet punt raken, en zeg welke vraag de belangrijkste is. Zet er bij dat er al eerder onjuistheden uit een reviewronde kwamen, met hoeveel: dat nodigt uit om te zoeken in plaats van goed te keuren.

## De titel opent met het gebied

Een titel wordt gelezen in een lijst van tientallen, naast werk van anderen en naast werk van maanden terug. Dus staat het gebied vooraan, dan het onderdeel, dan het object dat verandert met de bewerking erbij:

```text
<gebied>[, <onderdeel>]: <object> <bewerking>

Informatiemodel voorbeeld, fase 3: onderwijslocatie object met aanbodgedreven onderwijsmodel voorbeeldvariant toegevoegd
^^^^^^^^^^^^^^^^^^^^^^^^^  ^^^^^^  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
waar het over gaat         welk deel  welk object, in welke context, wat ermee gebeurde
```

Het gebied is een naam die een lezer in de repository terugvindt: `Informatiemodel voorbeeld`, `Sectorketen`, `Begrippenlijst`, `Agent-harnas`, `Presentaties`. Het is geen afkorting en geen scriptnaam.

Het derde deel noemt in domeintaal wat er verandert en wat dat oplevert. Een veldnaam (`beeld_in_fase`), een kaal getal ("vragenpagina's van zeven") en een scriptdetail dragen die betekenis niet: wie het werk niet maakte kan ze niet plaatsen. Dezelfde vorm in andere gebieden:

- `Hoofdplaat, model: stroom SVS naar SKS toegevoegd en views naar 1.7a`
- `Sectorketen, IS-SI-02: periode en locatie op het keuzedeelaanbod toegevoegd`
- `Begrippenlijst: definitie leeruitkomst vervangen door de MIM-formulering`

Een titel die het gevolg noemt in plaats van het object, "de keuze rijpt", laat de lezer raden wat er is geraakt en of hij de juiste lezer is. Daar gaat de tijd van een reviewer op: aan het vinden van de plek waar hij moet kijken. Drie vragen toetsen een titel, alle drie uit een afgekeurde ronde:

1. Is elk woord op te lossen zonder deze repository te kennen? "Zeven wat", "vraag 9 van wat", "wat is de regeltabel".
2. Staat er wat het oplevert, en niet alleen welke bewerking is uitgevoerd?
3. Verandert het gebied dat vooraan staat werkelijk? Werk aan de generator hoort onder de generator, ook wanneer het voorbeeld het resultaat is.

Zelfde vorm voor een issue en voor een pull request, zodat de twee naast elkaar te lezen zijn. Korter is beter. Tachtig tekens is de richting en niet de grens, want GitHub kapt een lijst daar af; blijven het object en zijn context overeind, dan mag een titel daarboven uitkomen.

## De pull request-beschrijving (vorm)

Elke pull request opent met een samenvatting van **hoogstens vijftien zinnen**, leesbaar voor iemand die het werk niet heeft gevolgd. Daarin staan drie dingen:

| | |
|---|---|
| Context | Het sluitwoord met het issuenummer: `Closes #123` op een eigen regel, of `See also #456` als de pull request het issue alleen raakt. Dat woord is syntaxis die GitHub leest, dus zonder faalt de controle en blijft het issue openstaan |
| Opgeleverd | Een **genummerde lijst of bullets**, kort, met per regel een link naar het document of de plaat zelf. Geen proza |
| Tegenlezing | Of de product-flow is doorlopen, en waar hij is afgeweken |

**Wat is opgeleverd, is een lijst en geen verhaal.** Een reviewer telt af wat er ligt; daar helpt een alinea niet bij. Heeft de oplevering structuur, bijvoorbeeld meer dan een handvol onderdelen, lagen die op elkaar steunen of onderdelen die naar elkaar verwijzen, dan **hoort er een visuele uitsplitsing bij**: een mermaid-diagram, een ascii-boom of een tabel. Dat is werkafspraak 3 uit `AGENTS.md`, show don't tell, en voor de vorm van zo'n beeld gelden de UX-skills (`ui-ux-pro-max`, en `okx-presentatie-visueel` als adaptatie daarvan). GitHub rendert mermaid rechtstreeks in een pull request.

Daaronder een eigen kopje **Review-instructie**, genummerd, zoals de leeswijzer voor leveranciers in [Npuls-OKx/Public#104](https://github.com/Npuls-OKx/Public/pull/104). Die vertelt **wat van het opgeleverde werk een mens moet beoordelen**: per regel een link naar wat hij opent, met een zin over wat hij daar weegt, in de volgorde waarin hij het leest. Sluit af met wat hij kan overslaan.

Dat laatste is de regel die het vaakst wordt vergeten. Bij een gegenereerd deliverable zijn de bron en het product twee verschillende dingen: een regeltabel, een JSON-bron en de scripts eromheen zijn het materiaal waarmee het eindproduct is gemaakt, en de reviewer hoort het eindproduct te beoordelen.

```markdown
## Samenvatting

Closes #123

<een of twee zinnen: waarom dit er is>

**Opgeleverd**

1. [<het product>](link) <een halve regel>
2. [<het tweede stuk>](link) <idem>

<bij een oplevering met structuur: een mermaid-diagram of ascii-boom>

Product-flow: <doorlopen, of waar afgeweken en waarom>.

## Review-instructie

Wat hiervan een mens moet beoordelen, in leesvolgorde:

1. [<het eindproduct>](link) <wat de reviewer daar weegt>
2. [<het tweede stuk>](link) <idem>

Bronmateriaal dat geen review vraagt: <de bestanden waarmee het product is gemaakt>.

## Acceptatiecriteria

| Criterium | Stand | Hoe te zien |
|---|---|---|
| 1 <kort> | Gehaald | `test_given_X_when_Y_then_Z` |

## Openstaande punten

<vragen, gevonden fouten, impediments; per punt of er een issue van is gemaakt>

## Nieuwe issues

<wat hiervan een eigen issue is geworden, met nummer>

### Agent-rapport

<zie hieronder>
```

De acceptatiecriteria met hun testuitkomst staan er altijd, maar tellen niet mee in de vijftien zinnen; anders verdringt de verantwoording de samenvatting.

## Een reviewronde afhandelen: elke opmerking wordt een issue

Een reviewronde met leveranciers of instellingen levert opmerkingen die niet in de pull request thuishoren. Inhoudelijk antwoorden houdt de pull request open, en mergen zonder antwoord laat de inbrenger in het ongewisse. Dus: **elke opmerking wordt een issue, en daarna kan de pull request sluiten.**

Elke opmerking krijgt er twee, in twee repositories:

| | Waar | Wat erin staat |
|---|---|---|
| **De interactie** | Het repository waar de reviewer meeleest | De opmerking letterlijk, de observaties erbij, en de inbrenger getagd met een vraag |
| **De werkbrief** | `Npuls-OKx/meta` | Story, context met de vindplaats, wat er moet gebeuren, en acceptatiecriteria |

De opmerking staat **letterlijk** in het interactie-issue, als blokcitaat. Een verwijzing naar een comment is over twee weken niet meer te lezen zonder doorklikken, en de inbrenger moet kunnen zien dat hij goed begrepen is.

De reactie in de pull request zelf blijft kort: wat de opmerking was, dat zij is overgenomen, het issuenummer, en dat de inhoud daar landt. Drie tot vijf regels. Een opmerking die vijf punten draagt wordt vijf issues, en de reactie noemt ze alle vijf.

**Kijk eerst of het issue al bestaat.** Twee inbrengers raken vaak dezelfde ontwerpkeuze. Dan komt er een tweede interactie-issue voor de tweede inbrenger, maar geen tweede werkbrief: de inbreng gaat als meetpunt onder de bestaande.

### De vorm van een interactie-issue

```text
## Aanleiding      een zin: welk besluit dit moet opleveren
## Inbreng         letterlijk, met naam, datum en permalink
## Observaties     bullets; waarneming gescheiden van duiding
## Actiepunten     bullets; een punt per regel, zonder toezegging
## Vervolg         een regel met de werkbrief, daarna een vraag
```

| Regel | Waarom |
|---|---|
| **Ik-vorm, nooit wij** | De inbrenger praat met een persoon, niet met een instituut |
| **Geen blok dat in elk issue terugkeert** | Vijftien issues met dezelfde alinea over hoe het verdergaat leest niemand; de werkbrief-link zegt hetzelfde |
| **Story alleen bij een concrete wijziging** | Vraagt de inbrenger iets te veranderen, dan hoort er een story. Beschrijft hij hoe zijn product werkt, dan is `Waarom dit issue` genoeg |
| **Nooit een rol verzinnen** | Een story met "als examenbureaumedewerker" verzint een gebruiker om de zin kloppend te krijgen. Gebruik de persona's uit de leerroute-uitwerking of laat de story weg |
| **Een vraag tot slot, geen bevestiging** | "Dekt dit je opmerking" levert een ja op. Een inhoudelijke vraag levert informatie op |
| **Elke kop is een label van een woord** | `Aanleiding`, `Inbreng`, `Observaties`, `Actiepunten`, `Vervolg`. Geen kop die vertelt wat er komt (`Waarom dit issue`, `Wat er is ingebracht`) en geen kop die vertelt wat de schrijver doet (`Wat ik ermee doe`) |
| **Een punt is een regel** | Onder `Observaties` en `Actiepunten` staan bullets van hoogstens twee regels. Loopt een punt uit tot een alinea, dan is het een eigen issue of hoort het in de werkbrief |

### De vorm van een comment onder een issue

Een comment volgt dezelfde regels als het issue zelf, met drie verschillen.

| | |
|---|---|
| De openingskop | Een label met het gebied en het gremium erin: `Observaties werkgroep techniek Leeruitkomsten`. Nooit een verhalende zin |
| De omvang | Een comment draagt hoogstens drie koppen. Wie meer nodig heeft, schrijft een eigen issue |
| Het slot | `Actiepunten` als bullets, daarna hoogstens een vraag. Geen alinea die vertelt hoe het verdergaat |

### Een opmerking wegen voor je haar opschrijft

Een leverancier spreekt voor zijn product, niet voor de sector. Er zijn meerdere leveranciers van een onderwijscatalogus en meerdere van een studentinformatiesysteem, elk met hun eigen inrichting en hun eigen belang. OKx zoekt de grootst gemene deler; een opmerking is daarvoor een meetpunt en geen eis.

Houd daarom drie dingen uit elkaar:

| | |
|---|---|
| Wat de leverancier zegt | Een product, vandaag, met zijn belang erin |
| Wat een component moet kunnen | Wat instellingen nodig hebben om hun onderwijs te organiseren |
| Wat OKx vastlegt | De grootst gemene deler over meerdere partijen |

Vier valkuilen die in de reviewronde van oktober 2026 alle vier zijn gemaakt:

**Een applicatie is geen applicatiecomponent.** Een product kan tegelijk planning, catalogus en studentadministratie dragen. Elke leverancier heeft er belang bij zoveel mogelijk functionaliteit en data in het eigen systeem te houden. Schrijf dus nooit dat een genoemd product "het planningssysteem" is.

**Een implementatiefeit is geen ontwerpargument.** Dat toets en examen in een product in dezelfde tabellen zitten, zegt iets over dat product. Het is geen reden om het onderscheid in het model te laten vallen; juist daar kan het nodig zijn.

**Vandaag is niet straks.** Dat een verbintenis nu via een groep loopt is een waarneming over de huidige inrichting. Een meerjarenplanning of een individuele leerroute kan er meer van vragen. Toets een ontwerpkeuze aan de leerroutes, niet aan de bestaande uitwisseling.

**Niet elke inbrenger is een leverancier.** AII, over aanmelden, inschrijven en intekenen, is een zusterproject binnen dezelfde Npuls-pijler Leren Zonder Drempels. Afstemming daarmee weegt anders dan een productopmerking, en de termen horen daar op elkaar aan te sluiten.

### Reageren in een thread met externen

**Draai nooit een reactie terug in een thread.** Een inbrenger ziet de interne afweging niet en heeft niets aan de wending. Verwijder de onjuiste reactie en zet de kloppende eronder.

**Herhaal niet wat al in de pull request staat.** Drie eerdere antwoorden onder elkaar plakken levert dezelfde tabel drie keer op. Een link naar de pull request met de kern eronder doet hetzelfde werk in een kwart van de ruimte.

### Drie uitgangen per issue

Een issue uit een reviewronde eindigt op een van drie manieren, en de inbrenger hoort te weten welke.

| Uitgang | Wanneer | Wat er gebeurt |
|---|---|---|
| **De inbrenger sluit** | Het antwoord beantwoordt de vraag | Het antwoord komt onder het issue te staan, het issue gaat op naam van de inbrenger, en hij wordt gevraagd het te sluiten of te zeggen wat er nog mist |
| **Op de agenda** | Het vraagt een keuze, of het raakt meer partijen dan de inbrenger | Het issue krijgt het label `agenda kerngroep techniek` en gaat op naam van de inbrenger, en komt terug in het deck van de eerstvolgende sessie |
| **OKx sluit met een reden** | OKx ziet het anders | De reden staat in het issue, met de bron erbij, en het issue sluit |

**Het antwoord komt altijd onder het issue.** Is een punt al in de pull request beantwoord, dan wordt dat antwoord naar het issue gekopieerd met de datum en een verwijzing naar de plek waar het stond. Anders staat het antwoord in een pull request die straks gemerged en vergeten is, en het issue leeg.

**Zet het issue op naam van de inbrenger.** Dat is geen werkopdracht maar eigenaarschap over de afhandeling: hij bepaalt of het antwoord volstaat, en hij kan het volgen.

### Een agenda bijhouden zonder labels te laten woekeren

Een label per sessie, zoals `bespreken kg techniek 28 oktober`, woekert uit: labels kennen geen levenscyclus, dus na twee jaar staan er vijftig dode in de keuzelijst. Daarom:

- **Een label, stabiel**: `agenda kerngroep techniek` zegt alleen dat het punt een bespreking vraagt.
- **De datum staat in de comment** die het punt op de agenda zet, en in het deck van die sessie.
- **Na de sessie gaat het label eraf**, als onderdeel van het afronden van het deck. Een punt dat opnieuw terug moet, krijgt het label opnieuw met een nieuwe comment.

Wie de agenda per sessie wil zien, filtert op het label en leest de laatste comment. Is meer nodig, dan is een projectbord met een weergave per sessie de volgende stap, en nog steeds zonder nieuwe labels.

## Een issue dat de agent zelf aanmaakt

Een agent mag een issue aanmaken voor wat hij onderweg vindt: een openstaande vraag, een fout, een belemmering. Drie regels daarbij.

1. **Alleen in `Npuls-OKx/meta`.** Public draagt releaseartefacten en krijgt geen issues uit een agentloop.
2. **Altijd het label `gevondenDoorAI`.** Daarmee is in een oogopslag te zien wat uit het werk zelf komt en wat een mens heeft ingebracht.
3. **Dezelfde leesbare vorm als elk ander issue**: een user story met gebruiker en waarde, context met de vindplaats (welk bestand, welke pull request, welke regel), een kort en waar mogelijk visueel doel, en acceptatiecriteria met testgevallen.

De vindplaats is wat zo'n issue bruikbaar maakt. "Gevonden bij het herschrijven van de leeruitkomsten in fase 1, beeld F1-08" laat een lezer het nalopen; "kwam ik tegen" niet.

## Agent-rapport (format)

Kort, in de PR-beschrijving. GitHub is de bron; geen extra bestanden.

```markdown
### Agent-rapport
- Lezerspersona: <rol, en waarom die>.
- Skill-check: <gekozen skill, of het gat met de reden>.
- Criteria: akkoord op <datum of verwijzing naar het issue>.
- Plan: <aantal versies>; tegenlezing <aantal ronden>, uitkomst <akkoord>.
- Review van het resultaat: tester, specialist, schrijfstijl; <N> iteraties.
- Bevindingen en afhandeling: <per bevinding een regel: bevinding -> opgelost hoe / bewust open>.
- Waardevalidatie: <geleverd zoals begroot, of de vervolgpunten>.
- Restpunten: <open vragen voor de reviewer>.
```

## De vorm van een issue

`.github/ISSUE_TEMPLATE/okx-issue.md` is de enige vorm; daarnaast staat een blanco issue open.
Elke kop is een label; een kop die niet van toepassing is vervalt.

| Kop | Wanneer hij vervalt |
|---|---|
| `Aanleiding` | nooit |
| `Inbreng` | wanneer het issue uit eigen werk komt en niet van een gremium, een reviewronde of een leverancier |
| `Observaties` | nooit |
| `Story` | bij een correctie zonder keuze in de oplossingsrichting, hoogstens een enkel bestand |
| `Acceptatiecriteria` | nooit; bij een correctie volstaat een regel |
| `Business-eisen` | nooit; bij een correctie volstaat een regel |
| `Testgevallen` | bij werk zonder script; een document of deck toetst de reviewer aan de criteria |
| `Vragen` | wanneer er geen zijn |

## Kaders

- Governance: `.agents/rules/okx-governance.md` (issues, PR's, alleen OKx-team merget;
  een agent merget nooit uit zichzelf en op Public nooit).
- Stijl: `.agents/rules/schrijfstijl.md`.
- Reviews niet door de maker: de reviewende subagent krijgt een schone opdracht zonder de maak-context.
