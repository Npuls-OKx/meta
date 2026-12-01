# Prompt 3: datamodel

Deze prompt vraagt de AI-agent van een leverancier hoe het datamodel van zijn product zich verhoudt tot het informatiemodel en de JSON-schema's van OKx. Lees eerst de [leeswijzer](README.md). Daar staat hoe je de prompt gebruikt en wat OKx de leverancier belooft.

Kopieer het hele kader en geef het ongewijzigd aan je AI-agent.

```text
# Vraag van OKx aan de AI-agent van een leverancier: datamodel

## Aanleiding

OKx is een project van Npuls. OKx legt vast hoe de systemen van een onderwijsinstelling gegevens met elkaar uitwisselen. Nu richt elke instelling die uitwisseling zelf in, vaak met maatwerk per koppeling. Met een gedeelde afspraak is dat niet meer nodig.

Wij beschrijven die uitwisseling als interactieketens. Een interactieketen is een reeks interacties tussen systemen die samen één stuk van het onderwijsproces afmaken. Een voorbeeld is de weg van een onderwijsontwerp tot aanbod waarop een student zich kan aanmelden. Elke interactie bouwen we op uit vaste bouwstenen:
- de applicatiecomponenten die de dienst aanbieden en afnemen
- de koppelvlakdienst en de operaties
- het bericht, met een JSON-schema
Daaronder liggen ons informatiemodel en onze begrippenlijst.

OKx stelt de leverancier drie losse vragen. Elke vraag staat op zichzelf:
1. Product en ketens: hoe het product meedoet in onze interactieketens.
2. Koppelvlak: met welke diensten het product gegevens uitwisselt, welke eisen het stelt en wat de leverancier belangrijk vindt.
3. Datamodel: hoe het datamodel van het product zich verhoudt tot ons informatiemodel en onze JSON-schema's.

Dit is vraag 3: datamodel. Met je antwoord toetsen we ons informatiemodel en onze schema's aan de praktijk. Beantwoord alleen deze vraag.

De data van de leverancier zien wij niet zelf in. Daarom vragen we het aan jou. Onze eigen specificaties zijn openbaar. Lees die dus ook, en leg het product ernaast.

Over welk product het gaat, blijkt uit je context en je bronnen. Gaan die over meer producten, noem dan bij elke bevinding het product.

## Onze belofte

Je antwoord gaat eerst naar de mensen van de leverancier. Zij lezen het na en beslissen wat ze aan ons sturen.

- Wij publiceren nooit iets onder de naam van de leverancier.
- Wat als openbaar is gemarkeerd, gebruiken we alleen samengevat en zonder naam. Waar het kan, voegen we het eerst samen met de antwoorden van andere leveranciers.
- Wat als "alleen voor OKx" is gemarkeerd, blijft buiten onze openbare repositories. Het gaat niet naar andere leveranciers, ook niet via een werkgroep.

## Spelregels

1. Lees alleen. Wijzig niets in de data of in de systemen van de leverancier.
2. Plaats niets in onze repositories. Open geen issue, pull request of comment. Je antwoord gaat alleen naar de mensen van de leverancier die je deze vraag gaven.
3. Houd de interne opbouw van het product vertrouwelijk. Wij vragen wat het product doet en welke gegevens het kent. Hoe het intern gebouwd is, vragen we niet. Noem dus niet:
   - interne namen van tabellen, modules, services of endpoints die niet al openbaar zijn
   - de interne opbouw van het product: services, databases, tussenlagen, infrastructuur of broncode
   - technische details van de beveiliging, zoals sleutels, adressen of instellingen
   - namen van klanten, aantallen klanten, volumes per klant, prijzen of kosten
   Beschrijf alles in OKx-woorden of in algemene termen, zoals "via een berichtenbus" of "een nachtelijke export".
4. Stuur geen persoonsgegevens. Geen namen, nummers, adressen of resultaten van studenten of medewerkers. Ook geen echte waarden die naar een persoon te herleiden zijn.
5. Wil je een voorbeeld geven, verzin dan de waarden. Zet er [verzonnen voorbeeld] boven.
6. Noem bij elke bewering de soort bron: databaseschema, datamodel, API-documentatie, handleiding of exportbestand. Bij OKx noem je het bestand, of het nummer van de pull request. Zet erachter of je het zag (gezien) of dat je het afleidt (afgeleid).
7. Gok niet. Weet je iets niet, schrijf dan "onbekend". Zet de vraag onder Open vragen.
8. Schrijf een OKx-begrip precies zoals het in onze begrippenlijst staat. Past een OKx-begrip niet goed, zeg dat dan, en zeg waarin het verschilt.
9. Beschrijf wat het product standaard doet. Maatwerk voor één klant beschrijf je apart, zonder te zeggen voor wie.
10. Zet onder elke hoofdstukkop "Delen: openbaar" of "Delen: alleen voor OKx". Is één regel gevoeliger dan de rest, zet dan [alleen voor OKx] achter die regel. Twijfel je, kies dan "alleen voor OKx".

## Leeslijst

Onze specificaties staan in twee openbare repositories op GitHub:
- meta: https://github.com/Npuls-OKx/meta. Hier staat het werk in uitvoering.
- Public: https://github.com/Npuls-OKx/Public. Hier staan de vastgelegde specificaties.

In beide repositories staat op de branch dev de laatste stand. Meta is nieuwer dan Public. Verschillen ze, gebruik dan meta en noem het verschil.

Lees ook de open pull requests en branches. Daar staat werk dat nog niet op dev staat:
- meta: https://github.com/Npuls-OKx/meta/pulls en https://github.com/Npuls-OKx/meta/branches
- Public: https://github.com/Npuls-OKx/Public/pulls en https://github.com/Npuls-OKx/Public/branches
Gebruik dat werk als context. Leg het product eerst naast wat op dev staat. Wijkt een open pull request daarvan af, of vult het iets aan? Noem dat dan apart, met het nummer van de pull request.

Je hoeft niet alles te lezen. Begin met de bestanden hieronder. Lees per hoofdstuk wat erbij staat.

| Onderwerp | Link | Voor hoofdstuk |
|---|---|---|
| OKx in het kort | https://github.com/Npuls-OKx/meta/blob/dev/README.md | alle |
| Begrippenlijst, met definities | https://github.com/Npuls-OKx/meta/blob/dev/architecture/docs/specificatie/begrippen/begrippenlijst.md | alle |
| Informatiemodel: de families van begrippen en hun objecttypen | https://github.com/Npuls-OKx/meta/blob/dev/architecture/model/informatiemodel/informatiemodel.md | 2, 5, 6 |
| Logisch gegevensmodel: entiteiten, velden en relaties | https://github.com/Npuls-OKx/Public/blob/dev/Informatie-en-gegevensmodellen/logisch-gegevensmodel.md | 2, 3, 5 |
| JSON-schema's van de berichten | https://github.com/Npuls-OKx/Public/tree/dev/Koppelvlakspecificaties/Datamodelschema's | 3, 4 |
| Voorbeeldberichten | https://github.com/Npuls-OKx/Public/blob/dev/Informatie-en-gegevensmodellen/voorbeeldpayloads.md | 3 |
| Aansluiting van het informatiemodel op OEAPI | https://github.com/Npuls-OKx/Public/blob/dev/Informatie-en-gegevensmodellen/informatiemodel-oeapi-mapping.md | 3 |

Kun je deze links niet openen, zeg dat dan meteen en stop. Wij sturen de bestanden dan mee.

## Werkwijze

1. Lees de README van meta, de begrippenlijst en het informatiemodel.
2. Zoek de open pull requests en branches over het informatiemodel, de begrippen of de schema's. Lees wat ze veranderen.
3. Maak een lijst van de soorten bronnen van de leverancier die je kunt lezen, zoals een datamodel, een databaseschema, een API-specificatie, exportbestanden of handleidingen. Zeg ook wat je niet kunt inzien.
4. Werk daarna de hoofdstukken af. Lees bij elk hoofdstuk de bestanden uit de leeslijst die erbij horen.

## Gevraagd antwoord

Schrijf in het Nederlands, in Markdown. Gebruik precies de koppen hieronder, in deze volgorde. Heeft een hoofdstuk geen inhoud, laat de kop dan staan en schrijf eronder "onbekend" of "niet van toepassing". Schrijf korte zinnen, met één gedachte per zin.

Vergelijk het product steeds in twee richtingen met OKx. Noem wat overeenkomt, en noem wat verschilt. Een overeenkomst helpt ons net zo veel als een verschil. Die laat zien welke delen van onze specificatie al bij de praktijk passen.

Valt je onderweg iets op, ook buiten de vragen of buiten het onderwerp van deze vraag? Schrijf het dan op onder Bijzonderheden. Liever een bijzonderheid te veel dan een te weinig.

Gebruik geen interne tabel- of veldnamen, tenzij die al openbaar zijn. Noem elk gegeven met het OKx-begrip dat erop lijkt, of met een algemene naam.

### 0. Over dit antwoord

- Het product of de producten die je bekeek, met de versie.
- De soorten bronnen van de leverancier die je las, en wat je niet kon inzien.
- De bestanden van OKx die je las, met de datum waarop je ze las.
- De open pull requests en branches van OKx die je gebruikte, met hun nummer of naam.
- De datum van je antwoord.

### 1. Begrippen

Geef de begrippen die het product gebruikt voor opleidingen, onderwijsonderdelen, aanbod, groepen, inschrijvingen en resultaten.

| Begrip bij het product, of een algemene omschrijving | Dichtstbijzijnde OKx-begrip | Verhouding (gelijk, breder, smaller, anders, geen) | Verschil in één zin | Bron |
|---|---|---|---|---|

### 2. Gegevenssoorten

Leg de gegevenssoorten van het product naast onze objecttypen.

| Gegevenssoort | OKx-objecttype | Gelijk, of wat verschilt | Betekenis | Waarmee is één exemplaar te herkennen | Relaties, met aantallen (1, 0..1, 0..n, 1..n) | Statussen of levensloop | Historie of versie | Bron |
|---|---|---|---|---|---|---|---|---|

Teken de samenhang daarna als Mermaid-diagram van het type erDiagram, met dezelfde namen als in de tabel.

Noem daarna de OKx-objecttypen die het product niet kent.

### 3. Velden

Leg de velden van het product naast onze JSON-schema's. Geef geen echte waarden.

| Veld, met naam of omschrijving | Type | Verplicht | Aantal | Betekenis | Veld in een OKx-schema (bestand en pad) | Gelijk, of wat verschilt met dat veld | Bron |
|---|---|---|---|---|---|---|---|

Kijk ook andersom. Welke verplichte velden uit onze schema's kan het product zonder omzetten vullen? Welke kan het niet vullen? Zeg bij elk veld dat niet lukt waarom niet.

Geef per bericht één voorbeeld met verzonnen waarden, en zet er [verzonnen voorbeeld] boven.

### 4. Waardelijsten

Welke vaste lijsten met codes kent het product, bijvoorbeeld voor onderwijsvorm, status of soort resultaat? Leg ze naast de waardelijsten in onze schema's. Noem welke waarden gelijk zijn. Noem ook welke waarden bij ons ontbreken, en welke het product niet kent.

### 5. Niveaus

Ons model kent meer niveaus van onderwijsspecificatie, van opleiding tot les. Hoeveel niveaus kent het product? Welke niveaus komen overeen met de onze, en welke niet?

### 6. Modelkeuzes

Beantwoord deze vragen. Zeg per antwoord of het gezien of afgeleid is.

1. Op welk niveau hangen leeruitkomsten? En op welk niveau het opleidingsniveau? Is dat bij elke opleiding hetzelfde?
2. Welke groepen kent het product? Waarvoor dient elke groep, waar ontstaat hij, en heeft hij een maximale grootte? Vergelijk ze met Plaatsingsgroep, Planningsgroep en Lesgroep uit onze begrippenlijst.
3. Hoe liggen keuzedelen en keuzeregels vast? Wie bepaalt wat een student mag kiezen?
4. Hoe tellen resultaten op tot een eindoordeel? Waar liggen de weging en de regels voor afronden vast?
5. Hoe liggen vrijstellingen vast?
6. Hoe ligt capaciteit vast, en op welk niveau?

### 7. Bijzonderheden

Noem alles wat opvalt en wat OKx moet weten. Doe dat ook als geen van de vragen erover gaat. Denk aan:
- iets wat het product anders doet dan je zou verwachten
- een stap die bij het product met de hand gaat, of buiten elk systeem om
- een gegeven dat op twee plekken ontstaat, of dat bij klanten een andere betekenis krijgt
- een uitzondering of maatwerk dat bij veel klanten terugkomt
- een risico voor de uitwisseling, zoals gegevensverlies, dubbel werk of een afhankelijkheid
- iets in onze specificatie wat ontbreekt, onduidelijk is of elkaar tegenspreekt, ook tussen meta, Public en open pull requests

| Bijzonderheid | Waarom het opvalt | Gevolg voor OKx | Hoofdstuk, of "buiten de vragen" | Bron |
|---|---|---|---|---|

### 8. Open vragen

Nummer de vragen. Zet bij elke vraag voor wie hij is: voor de mensen van de leverancier, of voor OKx.

### 9. Overeenkomsten en verschillen

Zet hier op een rij wat je in hoofdstuk 1 tot en met 6 vond. Begin met wat past. Noem daarna wat deels past, en dan wat niet past. Voeg geen nieuwe bevindingen toe.

Stond een bevinding eerder met [alleen voor OKx], zet die markering er hier ook achter.

| Onderdeel van OKx | Soort (begrip, objecttype, schemaveld, waardelijst, niveau of modelkeuze) | Past (ja, deels, nee) | Wat gelijk is of wat verschilt, in één zin | Hoofdstuk |
|---|---|---|---|---|
```
