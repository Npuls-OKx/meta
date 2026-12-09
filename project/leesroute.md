# Leesroute OKx

| Deel | De vraag | Kern | Verdieping |
|---|---|---|---|
| [1 Context](#deel-1-context) | Waarvoor bestaat OKx | 12 min | optioneel, 12 min |
| [2 Historisch overzicht](#deel-2-historisch-overzicht) | Hoe is het zo gelopen | 1 min | optioneel, 10 min |
| [3 Scope](#deel-3-scope) | Waar houdt het op | 4 min | optioneel, 50 min |
| [4 De gedeelde taal](#deel-4-de-gedeelde-taal) | Hoe bouwen we dat op | 5 min | optioneel, 33 min |
| [5 Producten](#deel-5-producten) | Wat komt eruit | 4 min | optioneel, 70 min |
| [6 Architectuurbesluiten](#deel-6-architectuurbesluiten) | Waarop steunt dat | 1 min | optioneel, 23 min |
| [7 Release en beheer](#deel-7-release-en-beheer) | Hoe blijft het in leven | 1 min | optioneel, 9 min |
| [8 Vervolg](#deel-8-vervolg) | Waar stap ik in | 6 min | |

Kern: 34 minuten, met de managementsamenvatting in deel 1. Alles: ongeveer drie uur.


Leestijd is de woordtelling gedeeld door honderdtwintig woorden per minuut, naar boven afgerond, het tempo waarop architectuurmateriaal leest dat een lezer moet kunnen navertellen. De kern telt de tekst van elk deel zonder de verdiepingen; de beelden en diagrammen tellen niet mee. Per stap staat de status van het materiaal met de lopende pull request erbij; de route schrijft geen statuswaarde over.

## Deel 1, context

**Waarvoor bestaat OKx, en waarom lost het bestaande dat niet op?**

In Nederland kun je op verschillende manieren studeren. Npuls onderscheidt negen leerroutes in drie groepen: de standaardroute (regulier, temporiseren, versnellen), het personaliseren van de diplomaroute (binnen de instelling, buiten de instelling binnen de sector, over sectoren heen) en modulair studeren (vrije keuze, bundelen, stapelen). Alle negen staan met een persona in [Leerroutes wendbaar georganiseerd onderwijs](https://npuls.nl/kennisbank/leerroutes-wendbaar-georganiseerd-onderwijs).

Het meeste onderwijs volgt leerroute 1: je schrijft je in voor een opleiding en volgt de reguliere route. Die route is aanbodgestuurd. De instelling ontwerpt, plant en roostert het onderwijs vooraf, en de student volgt wat er wordt aangeboden; alleen de keuzedelen kiest hij zelf. Het ontwerp loopt van boven naar beneden: van het landelijke kwalificatiedossier via de opleiding en haar onderdelen naar het rooster.

In [Npuls](https://npuls.nl/) werken alle mbo-scholen, hogescholen en universiteiten samen aan de kwaliteit, toegankelijkheid en doelmatigheid van het vervolgonderwijs. Npuls doet de lerende [drie beloften](https://npuls.nl/beloften):

| Belofte | In de woorden van Npuls |
|---|---|
| Leren zonder drempels | "De lerende heeft regie op de eigen leer- en ontwikkelroute met keuzemogelijkheden." |
| Doorlopend het beste onderwijs | "De lerende krijgt doorlopend het beste onderwijs." |
| AI en data waarde(n)vol inzetten | "De lerende en onderwijsprofessional gebruiken AI goed en veilig." |

OKx hoort bij de eerste belofte. Daarvoor beweegt het onderwijs naar een wendbaar georganiseerd systeem: naast het bestaande pad meer keuze, op eigen tempo, gepersonaliseerd en modulair. Npuls helpt instellingen die verschuiving te maken met pilots en adoptieprojecten, en [de instelling bepaalt het tempo](https://npuls.nl/veranderstrategie).

Om dat te realiseren vraagt het iets van de gegevensuitwisseling van instellingen: intern, tussen hun eigen systemen, en extern, met andere instellingen en landelijke voorzieningen. Daar ligt de doelstelling van OKx. Volgens het [projectplan](projectdocumentatie/projectplan-okx.md#6-projectdoelstelling) levert het project een gemeenschappelijke taal en een set flexibele richtlijnen en functionele standaarden op, verankerd in een gestandaardiseerde architectuurmethode, ten behoeve van studentmobiliteit. Wat betekent dat voor een instelling, en voor de leveranciers van de software die het onderwijs ondersteunt? Drie studenten maken het concreet.

Jochem volgt een reguliere opleiding (leerroute 1). Een school regelt voor hem vier dingen: wat hij leert, wanneer, dat hij erbij hoort, en wat hij behaalt. Dat doet elke instelling al, en het gaat redelijk goed.

![Jochem, een opleiding: de stappen van instelling en student, met wat, wanneer, wie en behaald als specificatie, aanbod, verbintenis en resultaat](img/studentreis-jochem-20261113.png)

Toch blijft er veel onzichtbaar. In het voorbeeld hieronder delen twee technische opleidingen 70 procent van hun inhoud.

![Het wat is voor 70 procent hetzelfde: twee opleidingen met overlappende inhoud, momenten en schaarse docenten en lokalen](img/wat-voor-70-procent-hetzelfde-20261113.png)

Die overlap ziet niemand, want elk team beschrijft en verantwoordt zijn opleiding in een eigen vorm. Het systeem herkent niet dat het om dezelfde inhoud gaat. De instelling zoekt daarom per student met de hand uit of een resultaat van de ene opleiding past in de andere.

![Elk team verantwoordt zijn eigen opleiding: twee opleidingen vertalen en ontwerpen hetzelfde kwalificatiekader elk in een eigen vorm, en het systeem ziet niet of een resultaat van de een past in de ander](img/elk-team-eigen-opleiding-20261113.png)

Met meer keuze komen er vragen bij. Kyra combineert twee opleidingen binnen haar instelling (leerroute 4). Sinead volgt een module zonder opleiding (leerroute 7). Beide zijn voorbeelden van Npuls uit het hbo; de leerroutes gelden voor elke sector.

| Jochem, een opleiding | Kyra, twee opleidingen | Sinead, geen opleiding |
|---|---|---|
| Waarom zo weinig keuze? | Welke inhoud overlapt? | Mag zij instromen? |
| Welke opleidingen overlappen? | Telt dit resultaat mee? | Wat bewijst het, en wie leest dat bewijs? |
| Aanbod houden bij krimp? | Passen de roosters? | Past het naast werk? |
| Wanneer een keuzedeel kiezen? | Samen les, apart toetsen? | Telt het later mee? |

![Keuzemogelijkheden ontleed: vier niveaus van binnen de eigen opleiding tot over sectoren heen, met de leerroutetekeningen van Npuls erbij](img/visueel/keuzeniveaus.svg)

*De negen leerroutetekeningen van Npuls, voluit en op formaat: [de leerroutes met hun keten](../architecture/docs/specificatie/leerroute-uitwerking/img/README.md).*

Elk niveau hoger brengt partijen buiten de eigen muren in beeld, en vraagt daarmee meer afspraken, meer uitwisseling en meer beschrijflast. Vandaag maakt elke school, en vaak elk team, die afspraken zelf, tussen dezelfde systemen. Een instelling kiest zelf welk niveau bij haar past.

![Systemen in een school wisselen de hele dag gegevens uit: vandaag negentien eigen afspraken tussen twee teams en zes gedeelde systemen, met het OKx-profiel op elke lijn dezelfde afspraak](img/visueel/wat-okx-doet.svg)

Daar zit de oplossing: een afspraak die op elke lijn dezelfde is. Beschrijven alle systemen wat, wanneer, wie en behaald op dezelfde manier, dan begrijpen zij elkaar, binnen een school en tussen scholen. Dan wordt overlap zichtbaar, stelt het systeem voor waar nu handwerk zit, is een bewijs leesbaar voor een andere aanbieder, en is aanbod te delen tussen teams en scholen.

![Van een afspraak naar een ecosysteem: dezelfde beschrijving, systemen die elkaar begrijpen, en vraag en aanbod die meebewegen](img/van-een-afspraak-naar-een-ecosysteem-20261113.png)

*De beelden van Jochem, de overlap, de twee teams en het ecosysteem komen uit het deck van de meekijksessie van 13 november 2026. De opleidingen, de aantallen en de 70 procent zijn een voorbeeld van de spreker en geen meting.*

OKx legt die afspraak vast; de systemen blijven van de instelling en de leverancier. Zo'n afspraak draagt een voorwaarde, en levert waarde voor de student, de instelling en de leverancier tegelijk.

![Voorschrijven met een voorwaarde: de redenering van ambitie naar systemen, de waarde voor drie groepen, de tegenvraag van een leverancier en de uitdaging voor OKx](img/visueel/aanleiding.svg)

Voluit staat die redenering in [de aanleiding](context.md#aanleiding).

OKx legt gestandaardiseerde koppelingen vast voor de onderwijslogistiek, zodat een student binnen en later buiten de eigen instelling onderwijs kan kiezen en volgen terwijl de administratie meebeweegt. Het project valt onder de transformatiehub Wendbaar georganiseerd onderwijs van Npuls, in samenwerking met Digitale sectorvoorzieningen.

De kaderstelling ontstaat in `Npuls-OKx/meta`; `Npuls-OKx/Public` draagt de releaseartefacten. Bestaat een document in beide, dan geldt voor een uitspraak naar buiten de versie in Public.

Kern: de [managementsamenvatting](context.md#managementsamenvatting), 5 minuten.

### Verdieping: het deck van de meekijksessie

[Meekijken bij OKx](../presentaties/src/261113_meekijksessie.md), met de [export als pdf](../presentaties/export/261113_meekijksessie/261113_meekijksessie.pdf)

| | |
|---|---|
| Beantwoordt | Welke vragen Jochem, Kyra en Sinead oproepen, hoe een gedeelde afspraak die beantwoordt, en hoe het werk van probleem naar product loopt |
| Overslaan | De demo na deel 3 van het deck: die loopt langs de producten uit deel 5 hieronder |
| Status | Presentatie van 13 november 2026. Het deck gebruikt nog de productnamen van voor de product breakdown v0.2.0 |
| Omvang | 34 slides, een sessie van 60 minuten met de demo |

### Verdieping: het projectplan

[Projectplan OKx](projectdocumentatie/projectplan-okx.md)

| | |
|---|---|
| Beantwoordt | Waarom het project bestaat, welke zes use-cases eronder liggen, welke drie resultaten het draagt, wat de scope is, hoe de aanpak loopt, wie de opdrachtgever is, hoe het bestuurd wordt, welke risico's zijn benoemd en welke alternatieven zijn afgewogen |
| Overslaan | De planning in de secties 5 en 7, want die is in oktober 2026 herijkt. En het conceptcommunicatieplan, tenzij je over de uitdracht gaat |
| Status | Bevroren bron, versie 2.1 van 19 november 2024, bijgewerkt 4 juni 2025. Sectie 8 is nog niet overgenomen; de inzet van mensen en middelen blijft eruit, en de governance in sectie 9 is ingehaald |
| Omvang | 2683 woorden, 22 minuten |

### Verdieping: het contextdocument

[OKx in context](context.md)

| | |
|---|---|
| Beantwoordt | Wat de opdracht is, welke resultaten die draagt, met welke initiatieven OKx raakvlakken heeft, wie wat beslist, en welke uitdagingen eronder liggen |
| Overslaan | Niets bij eerste lezing; wie haast heeft leest de managementsamenvatting |
| Status | Concept. Samengesteld uit het projectplan en de platen van het programma. Elke sectie draagt haar herkomst, zodat een uitspraak uit het plan te onderscheiden is van een afleiding |
| Omvang | 1388 woorden, 12 minuten |

## Deel 2, historisch overzicht

**Hoe is het zo gelopen?**

```mermaid
timeline
    title Van opdracht naar specificatie
    section 2024
        november : Opdracht en zes use-cases
    section 2025
        januari : Tweedaagse : scope aangescherpt : OEAPI tenzij : startflows
        najaar : Onderzoek naar kaderstelling en doelstellingen : productomschrijvingen : visie op de keten : definitiemapping MORA en OEAPI : mappingsessies met scholen : alignment met de mbo-architectuurgremia via MOKA
        december : IT-landschap van een instelling beschreven in de hoofdplaat informatiestromen
    section 2026
        januari en februari : Inzichten verwerkt : werkwijze heringericht : agentisch werken
        maart : Kennisbank ingericht : uitwerken kaderstelling : studentkeuzesysteem als component
        voorjaar : Leveranciers haken aan : kerngroep techniek ingericht : studentreis en instellingsreis als ordening : MOKA draagt de kaderstelling niet
        juli : Eerste poging de koppelvlakspecificatie te releasen
        augustus : Leeruitkomst afgestemd met de pijlers : requirementsboom
        september : Verdiepend informatiemodel naar Public
        oktober : Informatiemodel v0.2 : herziening naar interactieketens : roadmap herijkt
        november : Product breakdown : meekijksessie : eerste interactieketen ter review bij leveranciers
```

OKx begon als specificatieproject en ontdekte dat de kaderstelling eronder ontbrak. Elke verschuiving sindsdien legt die kaderstelling alsnog. Moment voor moment, met de bron per uitspraak, staat in het detaildocument hieronder.

### Verdieping: het historisch overzicht

[Detaillering van de OKx-tijdlijn](historie.md)

| | |
|---|---|
| Beantwoordt | Welke keerpunten het project doorliep sinds november 2024, en waarom de vorm van de oplevering nog beweegt |
| Overslaan | De bronnen achter elk keerpunt; die zijn er voor wie wil doorklikken |
| Status | Concept. De periode voor maart 2026 steunt op het projectplan en het geheugen van het team |
| Omvang | Een pagina met veertien keerpunten, 10 minuten |

## Deel 3, scope

**Waar acteert OKx, en waar houdt het op?**

OKE begon op de examenketen. OKx acteert op de processen daaromheen.

![Hoofdprocesmodel MORA, met de processen van OKx in goud en die van OKE in groen](img/mora-hoofdprocesmodel-okx-en-oke-20261027.webp)

*Hoofdprocesmodel [MORA](https://mora.mbodigitaal.nl/index.php/Hoofdpagina). Goud omlijnd: de processen waarop OKx acteert. Groen omlijnd: waar OKE begon.*

De integratie van die ketens over de studentreizen heen heet in het leerroute scenario de **instellingsreis**. Dat is waar de koppelingen van OKx ontstaan.

De grens die daarbij hoort:

| Onderdeel | Hoort bij |
|---|---|
| De applicatie | De leverancier |
| Les en didactiek | De instelling, vastgelegd in de specificatie |
| De landelijke voorzieningen | Hun eigen pijler |

### Uitdagingen bij die scope

MORA is een conceptuele referentiearchitectuur. In de architectuurmappingsessies met scholen bleek dat veel van haar termen, begrippen, processtappen en plaatsingen niet samenvallen met de praktijk op de instellingsvloer. Wat op papier een hoofdproces is, ligt in een school vaak onder een andere naam, bij een ander team, of verdeeld over meerdere.

OKx werkt daarbij onderaan de keten. De lagen erboven zijn conceptueel, en de kaders die daaruit zouden moeten komen, zoals een projectstartarchitectuur en een specificatie onder MORA, bestaan nog niet. Dat geldt niet alleen voor de reguliere leerroute maar voor alle negen. Daarmee ontbreekt een eenduidig referentiekader om op te bouwen, en legt OKx dat kader gaandeweg zelf, terwijl het die rol niet heeft.

![De sectorketen en haar producten: zeven lagen van overheidsbreed kader tot koppelingimplementatie, met per laag de partijen en de producten die zij maken](img/sectorketen-v0.2.0.png)

*Zeven lagen, van overheidsbreed kader tot koppelingimplementatie. OKx werkt op laag 6. Voluit, met de bron per product: [de sectorketen en haar producten](sectorketen-viewpoint.md).*

OKx consumeert alles wat boven laag 6 ligt: de kaders van NORA, de visie van Npuls, de ketenafspraken van ROSA, de doel- en referentiearchitectuur van de sector, en het koppelvlakontwerp van MOKA. Die lagen leveren wel een vorm en een werkwijze, en zelden een antwoord op de vraag wat de sector wil kunnen. Laag 5 vult een sjabloon per koppelvlak, maar zegt niet welk koppelvlak er moet zijn. Laag 4 beschrijft hoe een instelling werkt, niet welke keuzevrijheid zij haar studenten wil geven. Daardoor begint OKx elke uitwerking bij een vraag die een laag hoger beantwoord had kunnen zijn.

Daar komt de reikwijdte bij. De horizon loopt over sectoren heen, en mbo, hbo en wo dragen elk een eigen kwalificatiekader, een eigen administratie en een eigen referentiearchitectuur. Elke afspraak die over die grens heen moet werken, moet in drie stelsels tegelijk kloppen.

Welke leerroutes eerst aan bod komen, staat in de [basisuitgangspunten](context.md#basisuitgangspunten): prioriteit bij 1, 2, 3, 4 en 7. De [negen leerroutes van Npuls](../architecture/docs/specificatie/leerroute-uitwerking/img/README.md) staan als tekening bij elkaar, met per route de keten van persona, uitwerking, scenario's en de uitwerking in het informatiemodel.

### Verdieping: het leerroute scenario

[`leerroute-1-regulier.md`](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), vier secties: de opening tot en met de leeswijzer, *De procesbeleving achter 'regulier' onderwijs van een Instelling*, *Betrokken informatie bij proces*, *Procesfasen, interacties op de plaat en informatie*, en *Componenten en hun doel*.

| | |
|---|---|
| Beantwoordt | Wat er in de keten gebeurt, welke informatie waar ontstaat, en welke componenten welke rol dragen |
| Overslaan | De studentreis, de keuzedelen in detail, de gegevensoverzichten, de anti-patronen, en het informatiemodel dat in deel 4 uitgebreider terugkomt |
| Status | Concept. Kaderstellend voor de reguliere leerroute; de andere leerroutes volgen als verschil daarop. De herstructurering uit [meta PR 144](https://github.com/Npuls-OKx/meta/pull/144) is gemerged |
| Omvang | 6030 van 15679 woorden, 50 minuten. Voluit ruim twee uur |

## Deel 4, de gedeelde taal

**Hoe bouwt OKx een referentiekader dat er nog niet is?**

Deel 3 eindigt bij een gat: het eenduidige referentiekader ontbreekt. OKx legt dat gaandeweg zelf, met een methodiek die van een procesgebied in MORA afdaalt tot een enkele stap in het model, en die elke stap terugtoetst op de instellingsvloer.

Drie lagen dragen de uitwerking. Een **informatiestroom** is de beweging van gegevens tussen twee componenten. Een **koppeling** is de gestandaardiseerde realisatie daarvan. Een **koppelvlak** is de verzameling koppelingen van precies een component.

### Vier beelden van die methodiek

De afdaling begint bij MORA en eindigt bij een enkele stap in het model, met een lus terug: elke toets op de instellingsvloer werkt het informatiemodel bij.

![Van procesgebied naar doorloopstap: MORA deelt het werk in procesgebied, procesketen en processtap, waarna het leerroute-procesbeeld en de doorloopstap van OKx volgen. Het beeld komt uit het deck van 3 november 2026](img/van-procesgebied-naar-modeldoorloopstap-20261103.png)

*Van een procesgebied in MORA tot een doorloopstap in het model. Uit het deck voor de werkgroep OKx van 3 november 2026.*

Een model alleen blijft abstract. Elke doorloopstap wordt daarom ingevuld met een echte opleiding, en langs scholen en leveranciers gelegd met een enkele vraag: herkent u dit, en ontbreekt er iets.

![Verifieren met voorbeelduitwerkingen: een doorloopstap waarin het geplande aanbod teruggaat naar de catalogus, met per laag de verwijzing naar de specificatie](img/verifieren-met-voorbeelduitwerkingen-20260929.png)

*Een stap uit de uitwerking: het geplande aanbod terug naar de catalogus, met per laag de verwijzing naar de specificatie waarvan het aanbod is gemaakt.*

Dezelfde stap draagt drie gedaantes: de interactie tussen twee componenten, het bericht dat daarover gaat, en het endpoint waarop dat bericht binnenkomt. Het bericht ligt vast; de techniek eronder is een keuze.

![Van beeld naar bericht: dezelfde stap als interactie, voorbeeldbericht en endpoint](img/van-beeld-naar-bericht-20261027.png)

*Van een stap in het model naar een bericht op een endpoint, in drie gedaantes van hetzelfde.*

Die opbouw is geen eigen vinding. [AMIGO](https://www.edustandaard.nl/amigo/aanpak/) is de aanpak van Edustandaard om van een scenario naar een bouwbare afsprakenset te komen, en leveranciers kennen hem uit andere onderwijsstandaarden.

![AMIGO van Edustandaard: de landelijke route van scenario-analyse naar afsprakenset, met daarnaast hoe OKx die stappen invult](img/amigo-van-edustandaard-20260929.png)

*De landelijke route van scenario naar afsprakenset. Deze drie beelden komen uit het deck voor de werkgroep OKx van 29 september 2026.*

### AMIGO uitgelijnd op onze producten

De plaat hierboven toont de landelijke route. Hieronder staat dezelfde route met het product dat OKx per stap maakt, zodat te zien is waar een product vandaan komt en wat er nog ontbreekt.

```mermaid
flowchart TD
  A["Scenario-analyse<br/>persona's, leerroute scenario's"] --> B["Gegevensanalyse<br/>begrippenlijst, informatiemodel,<br/>leerroute scenario uitwerking"]
  A --> C["Interactie-analyse<br/>hoofdplaat informatiestromen,<br/>interactieketenspecificatie"]
  B --> D["Technologiekeuze<br/>OEAPI tenzij"]
  C --> D
  D --> E["Berichtspecificatie<br/>datamodelschema's, payloads"]
  D --> F["Interfacespecificatie<br/>interactiespecificatie, endpoints"]
  E --> G["Afsprakenset<br/>koppelvlakspecificatie, authenticatie,<br/>inrichten van toegang, conformiteitstoets"]
  F --> G
```

De stappen worden iteratief doorlopen: een keuze in het bericht kan aanleiding zijn om scenario, gegevens of interacties aan te scherpen. De technologiekeuze ligt bij OKx, in afstemming met de sector via de kerngroep techniek en de adviesgroep.

### De taal opbouwen

Het werk loopt nu via de reis van een instelling, per leerroute, in drie lagen.

| Laag | Wat het vastlegt | Voor leerroute 1 |
|---|---|---|
| Persona | De lerende, en wat zijn situatie van de instelling vraagt | [`persona_jochem.md`](../architecture/docs/specificatie/leerroute-uitwerking/doc/persona_jochem.md) |
| Leerroute scenario | Wat de instelling doet per fase, met de componenten en objecttypen die daarbij oplichten | [leerroute scenario van leerroute 1](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md) |
| Leerroute scenario uitwerking in het informatiemodel | Per doorloopstap welke objecten ontstaan, veranderen en stromen, met de bron erbij | [`leerroute-uitwerking-model-lr1-jochem.md`](../architecture/model/informatiemodel/leerroute-uitwerking-model-lr1-jochem.md) |

Leerroute 1 draagt die drie lagen. De leerroute scenario uitwerking in het informatiemodel staat op `dev` sinds [PR 314](https://github.com/Npuls-OKx/meta/pull/314), met acht fasen, een plaat per processtap, een bijlage per begrippenfamilie en het regelregister; fase 4 wordt herzien in [PR 586](https://github.com/Npuls-OKx/meta/pull/586). Wat het deck van de meekijksessie wat, wanneer, wie en behaald noemt, komt overeen met specificatie, aanbod, verbintenis en resultaat in die uitwerking. Leerroute 2 en 3 staan in de milestone [Instellingsreizen per leerroute](https://github.com/Npuls-OKx/meta/milestone/24). De maat: een instelling herkent zich voor ongeveer tachtig procent in zo'n beschrijving, en de rest is lokale variant die als variant wordt vastgelegd.

Daarnaast loopt een tweede lijn: de capabilities van de voorziening, oftewel wat een functiegebied moet kunnen, los van het product waarin dat landt. De leerroute scenario uitwerking in het informatiemodel verbindt die twee lijnen, want daar staat per doorloopstap welke objecten bewegen. Het onderzoek naar die verhouding staat in [#422](https://github.com/Npuls-OKx/meta/issues/422).

### Verdieping: het informatiemodel

[`informatiemodel.md`](https://github.com/Npuls-OKx/Public/blob/dev/Informatie-en-gegevensmodellen/informatiemodel.md) met [`begrippen.md`](https://github.com/Npuls-OKx/Public/blob/dev/Informatie-en-gegevensmodellen/begrippen.md) als naslag

| | |
|---|---|
| Beantwoordt | Welke objecttypen de keten kent, hoe die samenhangen, en welke begrippenfamilies haar indelen |
| Overslaan | De ontwerpkeuzes met de status voorstel |
| Status | Voorstel, gepubliceerd op `dev` in Public met de modelronde van oktober erin ([Public PR 131](https://github.com/Npuls-OKx/Public/pull/131)). Het kwalificatiekader uit [meta PR 391](https://github.com/Npuls-OKx/meta/pull/391) is gemerged; [meta PR 410](https://github.com/Npuls-OKx/meta/pull/410) over de resultaatkant loopt |
| Omvang | 2741 woorden, 23 minuten |

### Verdieping: de hoofdplaat informatiestromen

De hoogste versiemap onder [`architecture/model/informatiestromen hoofdplaat OKx/`](../architecture/model/)

| | |
|---|---|
| Beantwoordt | Welke stromen tussen welke componenten lopen, en welke nog een beschrijving vragen |
| Overslaan | De eerdere versiemappen, die de historie dragen |
| Status | Concept. Elke stroom is een kandidaat voor een koppelingspecificatie. De bijwerking uit [Public PR 133](https://github.com/Npuls-OKx/Public/pull/133) is gemerged; [meta PR 412](https://github.com/Npuls-OKx/meta/pull/412) is gesloten |
| Omvang | Een plaat met leeswijzer, 10 minuten |

Het ArchiMate-model achter de plaat opent in Archi; de platen in dit deel dragen de inhoud.

## Deel 5, producten

**Wat komt eruit, en hoe ontstaat dat?**

![Hoe ziet onze specificatie eruit: wat er in concept ligt tegenover wat open staat](img/visueel/specificatie-hoofdvraag.svg)

Het vertrekpunt was eenvoudig. OKE leverde een afsprakenset voor examinering, op een procesgebied dat in MORA en ROSA vastligt, en die vorm leek na te maken voor de rest van de onderwijslogistiek. Dat blijkt niet te kunnen zolang de afbakening ontbreekt: bij OKE liggen de stromen vast, dus volgen de functiegebieden daaruit, terwijl bij OKx de stromen pas volgen uit de uitwerking per leerroute. Daarom staat de vraag wat OKx maakt nog steeds bovenaan, en is wat er ligt een eerste vorm in plaats van de eindvorm. De vergelijking staat voluit in [het onderzoek naar de OKE-vorm](../architecture/agent-artifacts/research/20261027_1248_oke-vorm-tegenover-okx-scope.md).

OKx levert een set specificaties van de koppelingen tussen de componenten in de onderwijsketen. Die set dient als functioneel ontwerp voor een implementatie, bij voorkeur als [OEAPI-profiel](https://oeapi.eu/v6.0/#/technical/consumers-and-profiles/profiling-guidelines). Valt een eis buiten de profielvorm, dan komt een andere generieke standaard in beeld. Het uitgangspunt is OEAPI tenzij.

### Product breakdown

![Product breakdown OKx, versie 0.2.0: de producten per vlak, met wat ze aan elkaar leveren en hun prioriteit](../architecture/product-breakdown/img/product-breakdown-v0.2.0.svg)

*De product breakdown, versie 0.2.0. Per product de bron, de rol en de prioriteit: [product breakdown OKx](../architecture/product-breakdown/README.md).*

Projectmanagement plant en stuurt. Domeinarchitectuur beschrijft het onderwijsdomein: het leerroute scenario, de leerroute scenario uitwerking in het informatiemodel, het informatiemodel OKx met de begrippenlijst, en het ArchiMate-model met de applicatiediensten. Solutionarchitectuur beschrijft hoe OKx dat oplost, van interactieketens tot operaties. Het eindproduct is per interactieketen een koppelvlakspecificatie met een eigen release, met de OEAPI-profielen erbij. De conformiteitstesten en de adoptiedocumenten staan op de plaat en vallen buiten de huidige scope.

### Interactieketens

| Keten | Stand |
|---|---|
| Onderwijsaanbod | [Op `dev` in meta](../architecture/docs/specificatie/interactieketen-onderwijsaanbod/README.md), met zeven interactiespecificaties, en ter review bij leveranciers |
| Student-instroom | Voorstel in [meta PR 387](https://github.com/Npuls-OKx/meta/pull/387) |
| Keuzedelen | De proefopzet uit [meta PR 364](https://github.com/Npuls-OKx/meta/pull/364) wordt herschreven in de vorm van de keten onderwijsaanbod ([#594](https://github.com/Npuls-OKx/meta/issues/594)) |

Daarnaast loopt de proef met een OpenAPI-document per component in [meta PR 377](https://github.com/Npuls-OKx/meta/pull/377).

![Interactieketens in concept: drie ketens over fase 1, 2, 3 en 6 van de acht fasen van leerroute 1](img/interactieketens-in-concept-20261103.png)

*Drie ketens in concept, over vier van de acht fasen. Uit het deck voor de werkgroep OKx van 3 november 2026.*

### Status van de producten

![De producten van OKx op de statusladder, met het werk dat beweegt tussen status 1 en 4](img/visueel/status-nu.svg)

Wat hier staat is grotendeels **concept** en **voorstel**: een uitwerking om op te schieten. Niets is bekrachtigd door de sector, en release 0.0.1 van augustus 2026 kreeg geen review. Per stap zegt de statusregel waar dat deel op staat.

Er moest veel worden uitgezocht, en dat betaalt zich uit: de aanpak, de route naar de specificatie en de producten daaronder worden stabieler. Het team werkt nu aan een eerste release van elk product. Daarbij toetst OKx in twee richtingen. Van boven naar onder, zoals de product breakdown laat zien: van het leerroute scenario via het informatiemodel naar de interactieketens. En van onder naar boven: de interacties en interactieketens gaan al vroeg langs de bestaande koppelingen van leveranciers, zodat een verschil zichtbaar wordt terwijl het product nog beweegt. Wat er ligt en waar het naartoe gaat staat in [de status van het werk](context.md#status-van-het-werk).

### Verdieping: de koppelvlakspecificatie

[`Koppelvlakspecificaties/README.md`](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/README.md) met [`uitgangspunten.md`](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/uitgangspunten.md)

| | |
|---|---|
| Beantwoordt | Wat een afgeronde beschrijving bevat, en hoe koppeling en koppelvlak zich verhouden |
| Wat het is | De eerste poging om een koppelvlakspecificatie als document op te stellen, uit augustus 2026. Het staat hier als herkomst: de vorm die OKx nu bouwt is de interactieketen hieronder |
| Overslaan | De uitgangspunten buiten de eigen vraag; de README wijst de leesvolgorde |
| Status | Gereleased als 0.0.1 in augustus 2026, zonder review en uit gebruik; de herziening naar interactieketens staat hieronder. [Public PR 100](https://github.com/Npuls-OKx/Public/pull/100) legt een laag applicatiediensten tussen component en endpoint |
| Omvang | 1998 woorden, 17 minuten |

Wie verder wil, opent een applicatiecomponent met zijn interactiepatroon en een datamodelschema.

### Verdieping: de interactieketens

[De keten onderwijsaanbod](../architecture/docs/specificatie/interactieketen-onderwijsaanbod/README.md)

| | |
|---|---|
| Beantwoordt | Hoe een keten loopt van de waarde voor student en instelling tot een machineleesbaar contract |
| Overslaan | De casus, de schema's, de voorbeeldpayloads en de werkbrieven; de leeswijzer van de keten wijst de route |
| Status | Voorstel, op `dev` in meta. Dit is de herziening van de koppelvlakspecificaties: de keten begint bij de waarde en trekt die door naar de koppelingen. [Public PR 100](https://github.com/Npuls-OKx/Public/pull/100) legt de dienstlaag eronder. De twee vormen komen nog samen |
| Omvang | 1975 woorden voor de keten onderwijsaanbod, 17 minuten |

### Verdieping: de OKE-vorm tegenover de scope van OKx

[De OKE-vorm tegenover de scope van OKx](../architecture/agent-artifacts/research/20261027_1248_oke-vorm-tegenover-okx-scope.md)

| | |
|---|---|
| Beantwoordt | Waarom de vorm van OKE niet een op een over te nemen is, wat een functiegebied bij OKE oplost, en wat daarvoor bij OKx eerst nodig is |
| Overslaan | De bronnenlijst en de vergelijkingstabel per eigenschap, tenzij je de afweging zelf wilt nalopen |
| Status | Verkenning, ter bespreking. Het verslag adviseert en besluit niet |
| Omvang | 2200 woorden, 18 minuten |

## Deel 6, architectuurbesluiten

**Waarop steunen die keuzes?**

![De architectuurbesluiten die de rest van het werk dragen](img/visueel/besluiten.svg)

| Vraag | Besluit | Laag |
|---|---|---|
| Waar ligt de grens | [0008](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/adr/0008-scope-planning-eerst-intra-instelling.md) eerst intra-instelling, federatie gefaseerd | kern |
| Wat is het ordenend principe | [0026](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/adr/0026-leeruitkomst-als-verbindende-sleutel.md) de leeruitkomst als verbindende sleutel | kern |
| Hoe verhoudt OKx zich tot de sectorarchitectuur | [0019](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/adr/0019-conceptuele-gelaagdheid-kwalificatie-specificatie-aanbod-rosa-koi.md) gelaagdheid en [0022](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/adr/0022-resultaatbegrippen-conform-rosa-koi.md) resultaatbegrippen | verdieping |
| Welke verdieping vraagt OKx in MORA | [0005](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/adr/0005-student-keuze-systeem-zelfstandige-referentiecomponent.md) het studentkeuzesysteem als zelfstandige referentiecomponent | verdieping |
| Welke taal dragen de producten | [0021](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/adr/0021-koppeling-versus-koppelvlak-terminologie.md) koppeling tegenover koppelvlak | verdieping |

### Verdieping: de overige besluiten

[`adr/README.md`](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/adr/README.md) met 0019, 0022, 0005 en 0021

| | |
|---|---|
| Beantwoordt | Hoe OKx zich tot ROSA en het Kernmodel Onderwijsinformatie verhoudt, welke verdieping het in MORA vraagt, en welke taal de producten dragen |
| Overslaan | De overige besluiten, tot er een op een eigen vraag drukt |
| Status | Voorstel. Alle 26 besluiten staan op `Voorstel` en leggen herleidbaar vast wat het team koos; de `Status`-regel in elk besluit is leidend, en een besluit kan vervangen zijn. Het onderscheid uit 0021 is in beweging: het kan opgaan in de interactieketen en de interactiespecificatie |
| Omvang | 2731 woorden, 23 minuten |

Verder lezen: 0003 en 0004 onder de leeruitkomst, 0009 en 0014 voor de rolverdeling tussen studentkeuzesysteem en studentvolgsysteem, en 0018 voor de messaging-patronen.

## Deel 7, release en beheer

**Hoe blijft dit in leven?**

![De fasen van OKx: specificatie, bouw, implementatie en adoptie, borging, met 2032 als eindpunt](img/visueel/fasen.svg)

Elk pakket in Public draagt een eigen versielijn met een manifest. Tot een pakket zijn eerste stabiele versie bereikt, kan elk onderdeel eraan wijzigen.

Wie iets wil toevoegen of corrigeren, opent een issue of een pull request; de werkwijze staat in [`CONTRIBUTING.md`](../CONTRIBUTING.md).

### Verdieping: release-management

[`Release-management-algemeen.md`](https://github.com/Npuls-OKx/Public/blob/dev/Algemeen/release-management/Release-management-algemeen.md), met de milestones van [meta](https://github.com/Npuls-OKx/meta/milestones) en [Public](https://github.com/Npuls-OKx/Public/milestones) en het [wijzigingenoverzicht](../CHANGELOG.md)

| | |
|---|---|
| Beantwoordt | Wie het resultaat draagt, hoe een versie tot stand komt, en wat vandaag openstaat |
| Overslaan | Niets |
| Status | Concept, gepubliceerd op `dev` in Public en in gebruik door het team: elk pakket draagt een eigen versielijn met een manifest. De vorm van een uitgave ligt zelf nog open, en dat is waarom er sinds augustus 2026 geen nieuwe is. [Public PR 82](https://github.com/Npuls-OKx/Public/pull/82) brengt de volgende momentopname |
| Omvang | 1109 woorden en twee milestonelijsten, 9 minuten |

## Deel 8, vervolg

| Wat | Waar |
|---|---|
| Een vraag stellen of meedenken | [Discussions](https://github.com/Npuls-OKx/meta/discussions), of een issue met het label `question` |
| Een fout melden | Een issue; het sjabloon zegt per kop wat een correctie wel en niet nodig heeft |
| Meelezen op wat nu loopt | De open pull requests, elk met een review-instructie bovenaan |
| Zien waar het werk aan toe is | De [milestones](https://github.com/Npuls-OKx/meta/milestones), elk met de vraag die zij beantwoordt |
| Zelf bijdragen | [`CONTRIBUTING.md`](../CONTRIBUTING.md) voor de werkwijze, [Bijdragen voor beginners](bijdragen-voor-beginners.md) voor de eerste stappen |

### Openstaande vragen OKx

Deze zijn met de producten uit deel 5 in de hand te beantwoorden, en zonder die producten niet.

1. Een leverancier verkoopt een applicatie, de architectuur beschrijft een applicatiecomponent, en die twee vallen zelden samen: een product dekt vaak meer dan een component, en een component ligt soms verspreid over twee producten. OKx legt niet vast wat een applicatie doet, wel wat een applicatiecomponent moet kunnen zodra er een koppelvlak aan hangt. Waar loopt die grens, en hoe houdt een koppelvlakspecificatie hem vol tegenover MORA en tegenover de markt?
2. Wat moet een instelling kunnen om leerroute 1 te realiseren, uitgedrukt in stappen die zij herkent?
3. Helpt de leerroute scenario uitwerking in het informatiemodel een instelling voldoende om haar doelen te halen, en is het OKx-model robuust genoeg? Daaronder de lastigste variant: wat ontbreekt er dat nog niemand gemist heeft?
4. Wat releaset OKx, en wat versioneert het? En hoe bewegen die twee mee wanneer er in een onderliggend product iets verandert?

### Openstaande vragen leeruitkomst

De leeruitkomst knoopt in het informatiemodel het kwalificatiekader, de onderwijsspecificaties en het bewijs van wat een student heeft behaald aan elkaar. Wat zij precies is, ligt niet vast: het model zegt dat een kwalificatiekader naar leeruitkomsten wordt vertaald, en laat open wat die vertaling is. Dezelfde vraag kwam langs in de werksessie over het informatiemodel van 29 oktober 2026 en in de kick-off van de landelijke werkgroep techniek Leeruitkomsten van 2 november 2026. Het antwoord ligt bij die werkgroepen; deze vragen zijn wat OKx daarvoor nodig heeft, en staan ingebracht in [Npuls-OKx/Public#135](https://github.com/Npuls-OKx/Public/issues/135).

**a.** Waarvoor moet een leeruitkomst inzetbaar zijn? Het model gebruikt haar voor drie dingen tegelijk: verwijzen vanuit een specificatie, voorwaarde zijn in een keuzeregel, en bewijs dragen in de resultaatstructuur.

**b.** Is een leeruitkomst een extra laag om het kwalificatiekader heen of een laag erbinnen? Specifieker dan een werkproces, of juist algemener doordat zij delen van werkprocessen over kerntaken heen samenvoegt?

**c.** Waar hangt de weging van een leeruitkomst? In de resultaatstructuur, waar een instelling per onderwijsspecificatie bepaalt hoe zwaar zij meetelt in haar examinering, of aan de vertaling uit het kwalificatiekader, waarmee het aandeel landelijk gelijk wordt.

**d.** Moet een student kunnen kiezen op een leeruitkomst, en onder welke omstandigheden?

**e.** Hoe blijft een leeruitkomst uitwisselbaar? De tuning-methode voegt context toe aan de formulering, en juist die context maakt haar moeilijker herbruikbaar buiten de opleiding waarvoor zij is geschreven.

**f.** Is een leeruitkomst herbruikbaar voor een andere opleiding, en hoe ziet zij er dan uit?

**g.** Loopt het recht op een diploma of certificaat uitsluitend via de leeruitkomst? Een certificaat is vandaag een subselectie van kerntaken en werkprocessen.

![Op welk niveau hangt een leeruitkomst: vier niveaus van het kwalificatiekader vertalen ernaar, en vier niveaus van de onderwijsspecificatie hangen eraan](../architecture/model/informatiemodel/img/uitsneden/meta-481-vertaling-kwalificatiekader.svg)

*Bij b en f. Elk niveau van het kwalificatiekader vertaalt naar een leeruitkomst, en elk niveau van de onderwijsspecificatie hangt eraan; welk niveau het is, staat er niet. Het voorbeeld rechts toont dezelfde leeruitkomst in drie onderwijsspecificaties: de zin blijft gelijk, wat de student zelf doet verschuift van monteren naar maken naar ontwerpen.*

![Hangt de weging van een leeruitkomst in de resultaatstructuur of aan de leeruitkomst zelf: twee lezingen naast elkaar](../architecture/model/informatiemodel/img/uitsneden/meta-481-weging-van-een-leeruitkomst.svg)

*Bij c. Links de lezing waarin de instelling weegt: het model kent daar al een examenonderdeel weging en een toetsonderdeel weging. Rechts de lezing waarin het aandeel aan de vertaling hangt en voor elke instelling gelijk is. De keuze bepaalt wie mag bepalen hoe zwaar een leeruitkomst meetelt.*

![Kan een behaalde leeruitkomst een voorwaarde zijn op wat een student mag kiezen: leeruitkomst, keuzeregelset, keuzedeelruimte en keuzedeel op een rij](../architecture/model/informatiemodel/img/uitsneden/meta-481-kiezen-op-een-leeruitkomst.svg)

*Bij a en d. Een behaalde leeruitkomst is een voorwaarde op een keuzeregel. Een planningssysteem gebruikt daarvoor alleen de sleutel en kent de inhoud niet ([ADR 0026](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/adr/0026-leeruitkomst-als-verbindende-sleutel.md)). Dat stelt eisen aan identificatie en stabiliteit, en niet aan de formulering.*

![Loopt het recht op een diploma of certificaat uitsluitend via de leeruitkomst: van kwalificatiedossier via leeruitkomst en resultaatstructuur naar het waardedocument](../architecture/model/informatiemodel/img/uitsneden/meta-481-diplomeren-via-de-leeruitkomst.svg)

*Bij g. Van het landelijke kader naar het waardedocument loopt een enkele lijn, en die loopt door de leeruitkomst heen. Dat is de reden dat de vragen hierboven geen modelleerdetail zijn.*
