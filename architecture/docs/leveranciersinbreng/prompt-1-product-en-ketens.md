# Prompt 1: product en ketens

Deze prompt vraagt de AI-agent van een leverancier hoe zijn product meedoet in de interactieketens van OKx. Lees eerst de [leeswijzer](README.md). Daar staat hoe je de prompt gebruikt en wat OKx de leverancier belooft.

Kopieer het hele kader en geef het ongewijzigd aan je AI-agent.

```text
# Vraag van OKx aan de AI-agent van een leverancier: product en ketens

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

Dit is vraag 1: product en ketens. Met je antwoord geven we onze ketens beter vorm. Beantwoord alleen deze vraag.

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
| Keten onderwijsaanbod (afkorting OA): van ontwerp tot aanbod waarop een student zich kan aanmelden | https://github.com/Npuls-OKx/meta/blob/dev/architecture/docs/specificatie/interactieketen-onderwijsaanbod/README.md | 2 |
| Keten student-instroom (afkorting SI): van aanmelding tot alles klaar staat voor de start. Nog in uitwerking, op een open branch | https://github.com/Npuls-OKx/meta/blob/386-interactieketen-aanmelden-tot-start/architecture/docs/specificatie/interactieketen-student-instroom/README.md | 2 |
| Keten bijsturen (afkorting BS): planning, aanbod en rooster bijsturen tijdens het jaar. Nog in uitwerking, op een open branch | https://github.com/Npuls-OKx/meta/blob/389-interactieketen-bijsturen/architecture/docs/specificatie/interactieketen-bijsturen/README.md | 2 |
| Hoofdplaat informatiestromen: welke gegevens tussen welke componenten bewegen | https://github.com/Npuls-OKx/meta/blob/dev/architecture/model/informatiemodel/stromen.json | 2 |
| Uitwerking van leerroute 1: de procesfasen, stap voor stap | https://github.com/Npuls-OKx/meta/blob/dev/architecture/docs/specificatie/leerroute-uitwerking/doc/leerroute-uitwerking-lr1.md | 2 |
| Applicatiecomponenten, met hun diensten | https://github.com/Npuls-OKx/meta/blob/dev/architecture/model/informatiemodel/componenten.json | 1 |
| Applicatiecomponenten, per component uitgeschreven | https://github.com/Npuls-OKx/Public/tree/dev/Koppelvlakspecificaties/Applicatiecomponenten | 1 |
| Interactiepatronen: de manieren van uitwisselen die al gespecificeerd zijn | https://github.com/Npuls-OKx/Public/tree/dev/Koppelvlakspecificaties/Interactiepatronen | 2 |
| Begrippenlijst, met definities | https://github.com/Npuls-OKx/meta/blob/dev/architecture/docs/specificatie/begrippen/begrippenlijst.md | alle |

Kun je deze links niet openen, zeg dat dan meteen en stop. Wij sturen de bestanden dan mee.

## Werkwijze

1. Lees de README van meta en de drie ketens. Kijk vooral naar de tabel met interacties bovenaan elke keten.
2. Zoek de open pull requests en branches die over de ketens gaan. Lees wat ze veranderen.
3. Maak een lijst van de soorten bronnen van de leverancier die je kunt lezen, zoals een datamodel, een databaseschema, een API-specificatie, exportbestanden of handleidingen. Zeg ook wat je niet kunt inzien.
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

### 1. Het product in het landschap

Beschrijf in drie tot vijf zinnen wat het product doet en voor wie.

Een product valt vaak niet samen met één OKx-applicatiecomponent. Leg het product daarom naast onze componenten.

| OKx-applicatiecomponent | Dekt het product dit? (helemaal, deels, niet) | Welke functie | In welke OKx-ketens speelt dit | Bron |
|---|---|---|---|---|

### 2. De interactieketens

Maak voor elke OKx-keten waarin het product een rol speelt een eigen paragraaf: 2.1 Onderwijsaanbod, 2.2 Student-instroom, 2.3 Bijsturen. Zet de stromen die in geen van de drie passen in 2.4 Overige stromen.

Beschrijf per keten:

**a. De rol van het product.** Biedt het product diensten aan, neemt het ze af, of allebei? Bij welke interacties uit onze keten doet het mee?

**b. De interacties zoals ze nu lopen.** Beschrijf elke uitwisseling met deze velden, in de volgorde van het proces:

| Veld | Wat je invult |
|---|---|
| Nummer | het nummer van de interactie in onze keten die erop lijkt, zoals IS-OA-03. Je vindt het in de tabel bovenaan de keten. Lijkt er geen op, schrijf dan "nieuw" |
| Past bij onze interactie | gelijk, deels of nieuw. Is het deels, noem dan wat verschilt |
| Naam | wat de interactie doet, als werkwoord met zijn onderwerp |
| Aanbieder | de OKx-component die de gegevens of de dienst levert |
| Afnemer | de OKx-component die ze ontvangt of gebruikt |
| Procesfase | de fase uit de uitwerking van leerroute 1, zoals F3 |
| Aanleiding | welke gebeurtenis de uitwisseling start, of op welk vast moment ze loopt |
| Bericht | welke informatie meegaat, met de woorden uit onze begrippenlijst |
| Antwoord | wat de afnemer terugkrijgt |
| Patroon | vraag en antwoord, een melding waarna de ander ophaalt, of een bestand in één keer |
| Hoe vaak, en hoeveel | hoe vaak de uitwisseling loopt, en of ze alles stuurt of alleen de wijzigingen |
| Foutpad | wat er gebeurt als de aanbieder niet of fout antwoordt, of als een bericht mist |
| Herhaalbaar | wat er gebeurt als dezelfde uitwisseling twee keer loopt |
| Standaard | OEAPI, Edukoppeling, RIO of een eigen vorm |
| Standaard of maatwerk | geldt dit voor alle klanten, of is het maatwerk |
| Bron | de soort bron, en gezien of afgeleid |

**c. De keten als plaatje.** Teken de interacties als Mermaid-diagram van het type sequenceDiagram. Gebruik als deelnemers de namen van de OKx-componenten, niet de namen van producten.

**d. Overeenkomsten en verschillen met onze keten.**
- Welke interacties uit onze keten komen bij het product op dezelfde manier voor? Zeg per interactie wat gelijk is: de aanbieder en de afnemer, de aanleiding, het bericht of het patroon.
- Welke interacties uit onze keten komen bij het product niet voor?
- Welke uitwisselingen heeft het product die onze keten mist?
- Waar is de volgorde anders, of start de keten op een ander moment?
- Waar wacht de keten, splitst hij of komt hij terug?

**e. Waar elk gegeven ontstaat.**

| Gegeven (OKx-begrip) | In welke component ontstaat het | Welke component neemt het over | In welke interactie |
|---|---|---|---|

**f. Varianten.** Welke situaties laten de keten anders lopen? Denk aan keuzedelen kiezen en wisselen, een student die versnelt of vertraagt, instroom op meer momenten per jaar, vrijstellingen, onderwijs bij een andere instelling, bol en bbl naast elkaar, of studenten die zelf kiezen wanneer en waar ze leren.

Zeg aan het eind van het hoofdstuk welke koppelingen de leverancier per klant opnieuw bouwt of onderhoudt, en waarom.

### 3. Bijzonderheden

Noem alles wat opvalt en wat OKx moet weten. Doe dat ook als geen van de vragen erover gaat. Denk aan:
- iets wat het product anders doet dan je zou verwachten
- een stap die bij het product met de hand gaat, of buiten elk systeem om
- een gegeven dat op twee plekken ontstaat, of dat bij klanten een andere betekenis krijgt
- een uitzondering of maatwerk dat bij veel klanten terugkomt
- een risico voor de uitwisseling, zoals gegevensverlies, dubbel werk of een afhankelijkheid
- iets in onze specificatie wat ontbreekt, onduidelijk is of elkaar tegenspreekt, ook tussen meta, Public en open pull requests

| Bijzonderheid | Waarom het opvalt | Gevolg voor OKx | Hoofdstuk, of "buiten de vragen" | Bron |
|---|---|---|---|---|

### 4. Open vragen

Nummer de vragen. Zet bij elke vraag voor wie hij is: voor de mensen van de leverancier, of voor OKx.

### 5. Overeenkomsten en verschillen

Zet hier op een rij wat je in hoofdstuk 1 en 2 vond. Begin met wat past. Noem daarna wat deels past, en dan wat niet past. Voeg geen nieuwe bevindingen toe.

Stond een bevinding eerder met [alleen voor OKx], zet die markering er hier ook achter.

| Onderdeel van OKx | Soort (component, keten, interactie of gegeven) | Past (ja, deels, nee) | Wat gelijk is of wat verschilt, in één zin | Hoofdstuk |
|---|---|---|---|---|
```
