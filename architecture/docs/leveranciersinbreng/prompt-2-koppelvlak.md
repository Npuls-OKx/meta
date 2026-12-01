# Prompt 2: koppelvlak

Deze prompt vraagt de AI-agent van een leverancier met welke diensten zijn product gegevens uitwisselt, welke eisen het stelt en wat de leverancier belangrijk vindt. Lees eerst de [leeswijzer](README.md). Daar staat hoe je de prompt gebruikt en wat OKx de leverancier belooft.

Kopieer het hele kader en geef het ongewijzigd aan je AI-agent.

```text
# Vraag van OKx aan de AI-agent van een leverancier: koppelvlak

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

Dit is vraag 2: koppelvlak. Met je antwoord zien we welke diensten en afspraken de praktijk al kent, en waar OEAPI past. OEAPI is de Open Education API, de standaard waar wij op bouwen. Beantwoord alleen deze vraag.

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
| Keten onderwijsaanbod (afkorting OA): van ontwerp tot aanbod waarop een student zich kan aanmelden | https://github.com/Npuls-OKx/meta/blob/dev/architecture/docs/specificatie/interactieketen-onderwijsaanbod/README.md | 1, 2 |
| Keten student-instroom (afkorting SI): van aanmelding tot alles klaar staat voor de start. Nog in uitwerking, op een open branch | https://github.com/Npuls-OKx/meta/blob/386-interactieketen-aanmelden-tot-start/architecture/docs/specificatie/interactieketen-student-instroom/README.md | 1, 2 |
| Keten bijsturen (afkorting BS): planning, aanbod en rooster bijsturen tijdens het jaar. Nog in uitwerking, op een open branch | https://github.com/Npuls-OKx/meta/blob/389-interactieketen-bijsturen/architecture/docs/specificatie/interactieketen-bijsturen/README.md | 1, 2 |
| Applicatiecomponenten, met hun diensten | https://github.com/Npuls-OKx/meta/blob/dev/architecture/model/informatiemodel/componenten.json | 1 |
| Applicatiecomponenten, per component uitgeschreven | https://github.com/Npuls-OKx/Public/tree/dev/Koppelvlakspecificaties/Applicatiecomponenten | 1 |
| Interactiepatronen: de manieren van uitwisselen die al gespecificeerd zijn | https://github.com/Npuls-OKx/Public/tree/dev/Koppelvlakspecificaties/Interactiepatronen | 1 |
| Uitgangspunten voor de koppelvlakken | https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/uitgangspunten.md | 1, 2 |
| JSON-schema's van de berichten | https://github.com/Npuls-OKx/Public/tree/dev/Koppelvlakspecificaties/Datamodelschema's | 1 |
| Voorbeeldberichten | https://github.com/Npuls-OKx/Public/blob/dev/Informatie-en-gegevensmodellen/voorbeeldpayloads.md | 1 |
| Aansluiting van het informatiemodel op OEAPI | https://github.com/Npuls-OKx/Public/blob/dev/Informatie-en-gegevensmodellen/informatiemodel-oeapi-mapping.md | 1 |
| Architectuurbesluiten | https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/adr/README.md | 2, 3 |
| Begrippenlijst, met definities | https://github.com/Npuls-OKx/meta/blob/dev/architecture/docs/specificatie/begrippen/begrippenlijst.md | alle |

Kun je deze links niet openen, zeg dat dan meteen en stop. Wij sturen de bestanden dan mee.

## Werkwijze

1. Lees de README van meta, de drie ketens en de uitgangspunten. Kijk bij de ketens vooral naar de tabel met interacties bovenaan.
2. Zoek de open pull requests en branches over koppelvlakken, diensten, interactiepatronen of architectuurbesluiten. Lees wat ze veranderen.
3. Maak een lijst van de soorten bronnen van de leverancier die je kunt lezen, zoals een API-specificatie, integratiedocumentatie, exportbestanden of handleidingen. Zeg ook wat je niet kunt inzien.
4. Werk daarna de hoofdstukken af. Lees bij elk hoofdstuk de bestanden uit de leeslijst die erbij horen.

## Gevraagd antwoord

Schrijf in het Nederlands, in Markdown. Gebruik precies de koppen hieronder, in deze volgorde. Heeft een hoofdstuk geen inhoud, laat de kop dan staan en schrijf eronder "onbekend" of "niet van toepassing". Schrijf korte zinnen, met één gedachte per zin.

Vergelijk het product steeds in twee richtingen met OKx. Noem wat overeenkomt, en noem wat verschilt. Een overeenkomst helpt ons net zo veel als een verschil. Die laat zien welke delen van onze specificatie al bij de praktijk passen.

Valt je onderweg iets op, ook buiten de vragen of buiten het onderwerp van deze vraag? Schrijf het dan op onder Bijzonderheden. Liever een bijzonderheid te veel dan een te weinig.

### 0. Over dit antwoord

- Het product of de producten die je bekeek, met de versie.
- De soorten bronnen van de leverancier die je las, en wat je niet kon inzien.
- De bestanden van OKx die je las, met de datum waarop je ze las.
- De open pull requests en branches van OKx die je gebruikte, met hun nummer of naam.
- De datum van je antwoord.

### 1. Diensten en operaties

Is een interface openbaar gedocumenteerd, dan mag je de echte namen gebruiken. Is hij dat niet, beschrijf hem dan in OKx-woorden en laat de interne namen weg.

Beschrijf de diensten en operaties waarmee het product gegevens uitwisselt met andere systemen. Koppel elke dienst aan de interactie uit onze ketens die erop lijkt. Het nummer staat in de tabel bovenaan de keten, zoals IS-OA-03. Lijkt er geen op, schrijf dan "nieuw" en omschrijf de uitwisseling kort.

| Interactie in onze keten (nummer of "nieuw") | Past bij onze interactie (gelijk, deels, nieuw) | Dienst of operatie, met naam of omschrijving | Wat ze doet | Invoer | Uitvoer | Patroon (vraag en antwoord, melding waarna de ander ophaalt, of bestand) | Soort authenticatie (bijvoorbeeld OAuth 2.0) | Versie | Bron |
|---|---|---|---|---|---|---|---|---|---|

Beantwoord daarna:

1. Welke versie van OEAPI gebruikt het product, en voor welke interacties?
2. Waar volgt het product OEAPI zoals OKx het gebruikt? Waar wijkt het af, of breidt het OEAPI uit? Waarom?
3. Hoe lang ondersteunt de leverancier een versie van een interface? Hoe horen klanten dat er iets verandert?
4. Hoe snel antwoordt een dienst, wat doet een herhaalde aanroep, en wat gebeurt er als de dienst niet beschikbaar is?

Heeft de leverancier een openbare API-beschrijving, geef dan de link.

### 2. Eisen en beperkingen

Schrijf per regel één behoefte of beperking op.

| Soort (functioneel, technisch, beperking, klantwens) | Wat | Bij welke interactie | Waarom | Past bij of botst met een OKx-besluit of uitgangspunt? Noem welk | Bron |
|---|---|---|---|---|---|

- Functioneel: wat het product van een ander systeem nodig heeft om te werken. Schrijf: "Het product heeft ... nodig van ..., om ...".
- Technisch: randvoorwaarden zoals volumes, tijdvensters, limieten en beveiliging.
- Beperking: wat het product niet kan, of bewust niet doet.
- Klantwens: wat klanten vaak vragen en nu met maatwerk krijgen.

### 3. Belangen

Beantwoord in een paar zinnen:

1. Waar zit nu het meeste werk in het onderhoud van koppelingen? Noem geen bedragen en geen aantallen klanten.
2. Wat levert een gedeelde afspraak de leverancier op?
3. Welke aandachtspunten ziet de leverancier bij een gedeelde afspraak? Denk aan versies, het tempo van wijzigen, of afspraken die het product inperken.

### 4. Bijzonderheden

Noem alles wat opvalt en wat OKx moet weten. Doe dat ook als geen van de vragen erover gaat. Denk aan:
- iets wat het product anders doet dan je zou verwachten
- een stap die bij het product met de hand gaat, of buiten elk systeem om
- een gegeven dat op twee plekken ontstaat, of dat bij klanten een andere betekenis krijgt
- een uitzondering of maatwerk dat bij veel klanten terugkomt
- een risico voor de uitwisseling, zoals gegevensverlies, dubbel werk of een afhankelijkheid
- iets in onze specificatie wat ontbreekt, onduidelijk is of elkaar tegenspreekt, ook tussen meta, Public en open pull requests

| Bijzonderheid | Waarom het opvalt | Gevolg voor OKx | Hoofdstuk, of "buiten de vragen" | Bron |
|---|---|---|---|---|

### 5. Open vragen

Nummer de vragen. Zet bij elke vraag voor wie hij is: voor de mensen van de leverancier, of voor OKx.

### 6. Overeenkomsten en verschillen

Zet hier op een rij wat je in hoofdstuk 1 en 2 vond. Begin met wat past. Noem daarna wat deels past, en dan wat niet past. Voeg geen nieuwe bevindingen toe.

Stond een bevinding eerder met [alleen voor OKx], zet die markering er hier ook achter.

| Onderdeel van OKx | Soort (interactie, dienst, operatie, patroon, OEAPI, uitgangspunt of besluit) | Past (ja, deels, nee) | Wat gelijk is of wat verschilt, in één zin | Hoofdstuk |
|---|---|---|---|---|
```
