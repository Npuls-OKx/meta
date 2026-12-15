---
name: OKx issue
about: De vorm voor elk issue in deze repository
title: ""
labels: []
---

<!-- TITEL: gebied, dan onderdeel, dan het object dat verandert met de bewerking erbij.
     Voorbeeld: "Hoofdplaat, landschap: leeruitkomstenregister als applicatiecomponent gemodelleerd".
     Het gebied is een naam die in de repository terugkomt, geen scriptnaam. Het derde deel noemt
     het object en wat ermee gebeurt, niet het gevolg. Tachtig tekens is de richting, geen grens.

     Elke kop hieronder is een label van een woord. Laat een kop weg wanneer hij niet van
     toepassing is; laat hem niet leeg staan. -->

<!-- ROUTE: de lichte route is de standaard. Kiest de opdrachtgever bij het akkoord op de criteria
     de zware route (de eisenketen uit de skill okx-eisenketen), zet dan hier op een eigen regel
     de koppeling `Eisen: eisen/<nr>-<naam>/`, met nummer en naam ingevuld, bijvoorbeeld
     `Eisen: eisen/613-vergrendelde-testgevallen/`. Zonder die regel volgt het issue de lichte route;
     tools/scripts/aftekenen.py leest hem. -->

## Aanleiding

<!-- Wat dit issue moet opleveren, in een zin. Niet wat er is gebeurd, maar welk besluit of welke
     wijziging eruit moet komen. Toets: kan iemand over een maand aan deze zin zien of het issue
     klaar is?
     Voorbeeld: "Het landschap van OKx kent geen vak voor een landelijk register van
     leeruitkomsten. Dit issue moet opleveren dat vaststaat of dat vak er hoort te komen."
     Altijd invullen. -->

## Inbreng

<!-- Wat iemand van buiten heeft gezegd, letterlijk. Een reviewronde, een gremium, een
     leverancier, een werksessie. Citaat, datum, waar het staat, en de inbrenger getagd, zodat hij
     kan zien dat hij goed begrepen is. Niet jouw samenvatting ervan: die hoort onder Observaties.
     Een leverancier spreekt voor zijn product en niet voor de sector; houd uit elkaar wat een
     product vandaag doet, wat een component moet kunnen, en wat OKx als grootst gemene deler
     vastlegt.
     Voorbeeld: "Kick-off werkgroep techniek Leeruitkomsten, 2 november 2026: 'hangt een werkproces
     aan twee leeruitkomsten, dan heb je bijna een verdeelsleutel nodig'."
     Laat deze kop weg wanneer het issue uit eigen werk komt. -->

## Observaties

<!-- Wat er vandaag in de repository staat, met de vindplaats erbij, en pas daarna wat dat
     betekent. Waarneming en duiding gescheiden, zodat een lezer je conclusie kan wegen zonder
     hem te moeten geloven. Bullets of een tabel.
     Voorbeeld: "`Curriculum ontwerptool` bestaat in componenten.json met de dienst
     `Curriculum ontwerp`. De definitie noemt leerdoelen, kerntaken en werkprocessen; een bron
     voor leeruitkomsten staat er niet bij."
     Altijd invullen. -->

## Story

Als [rol] wil ik [wat] zodat [waarde].

<!-- Rol: een lezerspersona uit .agents/personas/, of een rol die in de leerroute-uitwerking
     bestaat. Geen systeem, geen "wij", en nooit een rol verzinnen om de zin kloppend te krijgen.
     Wat: het effect in de keten, niet de werking binnen een systeem.
     Waarde: wat er daarna mogelijk is dat nu niet kan. Lukt het zodat-deel niet, dan is de wens
     nog niet scherp.
     Voorbeeld: "Als enterprise architect van een instelling wil ik op de hoofdplaat zien waar
     een leeruitkomst vandaan komt, zodat ik weet welk systeem in mijn landschap haar houdt."
     Laat deze kop weg bij een correctie zonder keuze in de oplossingsrichting, hoogstens een
     enkel bestand. Dan volstaan aanleiding, observaties, een criterium en een business-eis. -->

## Acceptatiecriteria

1.
2.

<!-- Per criterium wat waarneembaar klopt zodra het werk er is, niet hoe het gebouwd wordt.
     Toetsbaar betekent: twee mensen komen los van elkaar tot hetzelfde oordeel.
     Dek ook de randen: wat mag juist niet gebeuren, en wat gebeurt er als het misgaat.
     Vermijd "moet ondersteunen" zonder waarneembaar resultaat.
     Voorbeeld: "Het register staat in componenten.json met een definitie die zegt wat het houdt
     en wie het beheert, zonder productnaam."
     Deze criteria zijn het eerste stopmoment: zonder akkoord erop geen plan en geen uitwerking. -->

## Business-eisen

| ID | MoSCoW | Eis | Criterium |
|---|---|---|---|
| BE-1 | Must | | 1 |

<!-- Wat de gebruiker uit de story nodig heeft, per eis een regel, met een MoSCoW-prioriteit en
     het criterium waar de eis uit volgt. Een test bij een script begint met de BE-id in zijn naam,
     bijvoorbeeld test_be1_given_..._when_..._then_...
     Voorbeeld: "BE-1 | Must | Een kleine taak gaat door de aftekening zonder eisenmap | 1". -->

## Testgevallen

- Bij 1: gegeven [uitgangssituatie], wanneer [handeling], dan [verwacht resultaat].
- Bij 2:

<!-- Per criterium ten minste een geval, in die drieslag. Dek het gangbare verloop, per faalmodus
     een geval, en de randen: lege invoer, ontbrekende gegevens, grenswaarden.
     Een verwacht resultaat is waarneembaar: een melding, een status, een exitcode, een zichtbaar
     gevolg in de keten.
     Voorbeeld: "Bij 1: gegeven de bijgewerkte modellering, wanneer de stromenlijst wordt
     gegenereerd, dan staat er een stroom tussen register en curriculumontwerptool."
     Voor scripts gelden de conventies uit de skill okx-test-persona. Bij een document of deck
     toetst de reviewer rechtstreeks aan de criteria; laat deze kop dan weg. -->

## Vragen

1.

<!-- Genummerd, een onderwerp per vraag, in een regel te beantwoorden, met de opties en de eigen
     voorkeur erbij. Een vraag zonder voorkeur legt het werk bij de lezer.
     Voorbeeld: "Valt het register binnen de scope van OKx? Binnen: OKx beschrijft de uitwisseling
     ermee. Erbuiten maar in beeld: een vak als context, zonder koppelvlak. Mijn voorkeur is de
     tweede, omdat het beeld dan klopt zonder vooruit te lopen op een besluit."
     Zijn er geen vragen, laat deze kop dan weg. -->
