# Prompts voor de AI-agent van een leverancier

OKx beschrijft de uitwisseling tussen systemen als interactieketens. Een interactieketen is een reeks interacties die samen één stuk van het onderwijsproces afmaken. Elke interactie bouwen we op uit vaste bouwstenen: applicatiecomponenten, koppelvlakdiensten, operaties en berichten met een JSON-schema. Daaronder liggen het informatiemodel en de begrippenlijst.

De data van een leverancier zien wij niet zelf in, ook niet met onze eigen agents. Daarom sturen we prompts naar de AI-agent van de leverancier. Die agent leest de data en documentatie van de leverancier. Onze repositories [meta](https://github.com/Npuls-OKx/meta) en [Public](https://github.com/Npuls-OKx/Public) zijn openbaar. De agent leest dus ook onze specificaties, met de open branches en pull requests. Zo legt hij het product naast onze nieuwste stand.

## Prompts

Er zijn drie prompts, elk over één onderwerp. Elke prompt staat op zichzelf en bevat de hele context. De leverancier kan ze dus aan verschillende mensen of agents geven.

| Prompt | Onderwerp | Voor wie bij de leverancier |
|---|---|---|
| [1. Product en ketens](prompt-1-product-en-ketens.md) | hoe het product meedoet in onze interactieketens | productmanager of functioneel beheerder |
| [2. Koppelvlak](prompt-2-koppelvlak.md) | diensten en operaties, OEAPI, eisen en belangen | integratiespecialist of architect |
| [3. Datamodel](prompt-3-datamodel.md) | begrippen, objecttypen, velden, waardelijsten en niveaus | data-architect |

Je hoeft niet alle prompts te beantwoorden. OKx geeft aan welke nu het meest helpen.

## Vertrouwelijkheid

Onze repositories zijn openbaar. De interne opbouw van een product en de manier waarop een leverancier zijn koppelingen maakt, zijn bedrijfsgevoelig. Daarom vragen de prompts wat het product doet en welke gegevens het nodig heeft, in OKx-woorden. Naar de interne opbouw vragen we niet. Die is ook niet nodig om een keten te ontwerpen.

Persoonsgegevens van studenten en medewerkers vragen we evenmin.

## Gebruik

### Bij de leverancier

1. Kies de prompt of prompts die je beantwoordt.
2. Kopieer het hele kader uit het bestand. Je hoeft niets in te vullen.
3. Laat de prompt draaien door een AI-agent in je eigen omgeving. Die agent moet bij de documentatie en het datamodel van het product kunnen.
4. Kan de agent niet bij GitHub, vraag je contactpersoon bij OKx dan om de bestanden uit de leeslijst.
5. Lees het antwoord na. Pas de markeringen "openbaar" en "alleen voor OKx" aan waar dat nodig is. Je beslist zelf wat je deelt.
6. Stuur het antwoord naar je contactpersoon bij OKx. Zet het niet op GitHub.

### Bij OKx

1. Zet het antwoord nooit in een repository, ook niet tijdelijk. Bewaar het op een afgeschermde plek buiten GitHub die alleen het OKx-team kan openen.
2. Wat als "alleen voor OKx" is gemarkeerd, blijft binnen het OKx-team. Dat geldt ook voor werkgroepen, want daarin zitten ook andere leveranciers.
3. Verwerk het antwoord per hoofdstuk, zoals in de tabel onder Verwerking. In de repository komt alleen een samenvatting zonder de naam van de leverancier, gemaakt uit de delen die als openbaar zijn gemarkeerd. Voeg zo mogelijk eerst de antwoorden van meer leveranciers samen. Dan is een bevinding niet naar één leverancier te herleiden.
4. De diagrammen in het antwoord staan in LikeC4. Bekijk ze buiten de repository. Zet de twee bestanden uit het LikeC4-sjabloon van de prompt in een lege map, zet de code uit het antwoord ernaast in een eigen bestand, en start `npx likec4 start <map>`.

Elke prompt bevat onder "Onze belofte" een toezegging van OKx aan de leverancier. Die toezegging gaat altijd voor, ook als het werk daardoor langer duurt.

## Verwerking

| Prompt en hoofdstuk | Product in de [productafbakening](../../product-breakdown/README.md) | Gebruik bij OKx |
|---|---|---|
| 1, hoofdstuk 1: het product in het landschap | applicatiecomponenten | het product van de leverancier naast onze componenten leggen |
| 1, hoofdstuk 2: de interactieketens | interactieketens | per keten de volgorde, de aanleiding, het foutpad en de gegevensoorsprong toetsen en aanvullen |
| 2, hoofdstuk 1: diensten en operaties | interacties, koppelvlakdiensten en operaties | zien welke diensten en patronen de praktijk al kent, en waar OEAPI wel of niet past |
| 2, hoofdstuk 2: eisen en beperkingen | technische eisen aan interacties | kandidaat-eisen opstellen, met de leverancier als bron |
| 2, hoofdstuk 3: belangen | leveranciersbelangen | meewegen bij versies, profielen en het tempo van wijzigen |
| 3, hoofdstuk 1 tot en met 6: datamodel | begrippenlijst, informatiemodel, logisch gegevensmodel en JSON-schema's | in beide richtingen vergelijken: wat gelijk is, wat zij hebben en wij missen, en andersom |
| elke prompt: bijzonderheden | het onderdeel waar de bijzonderheid over gaat | elke bijzonderheid beoordelen en een vervolg geven: een vraag aan de leverancier, een issue in meta, of een variant of gat |
| elke prompt: open vragen | geen | terugvragen aan de leverancier, of als issue in meta zetten |
| elke prompt: overeenkomsten en verschillen | alle | per onderdeel bijhouden of de praktijk het bevestigt |

Hoofdstuk 2 van prompt 1 volgt de velden van het [sjabloon Interactieketens](../sjablonen/README.md). Een interactie uit het antwoord is daardoor zonder omzetten naast een interactie uit onze ketens te leggen.

Een overeenkomst met OKx is ook een bevinding. Die laat zien dat dat deel van onze specificatie bij de praktijk past. Houd per onderdeel bij hoeveel leveranciers het bevestigen. Zo weten we welke delen al getoetst zijn.

Deel elk verschil met OKx in als een van twee soorten. Een **variant** is een eigen keuze van deze leverancier. Een **gat** is iets wat de OKx-specificatie mist. Een gat krijgt altijd een vervolg: een vraag aan de kerngroep, een ADR-voorstel of een signalering richting OEAPI.

Een voorbeeld van zo'n analyse staat in [issue #522](https://github.com/Npuls-OKx/meta/issues/522). Daar zijn vier exportbestanden van RijnIJssel naast het OKx-model gelegd. Die bestanden leverde de instelling zelf aan.

## Onderhoud

De prompts verwijzen met volledige GitHub-links. De linkcontrole van deze repository ziet die links niet.

Elk onderdeel van OKx dat een prompt noemt, krijgt een link. De prompts vragen hetzelfde van het antwoord: een link bij elk onderdeel waarmee het product wordt vergeleken. Voeg je een verwijzing toe, zet de link er dan bij.

- De drie prompts delen zeven stukken tekst: Aanleiding, Onze belofte, Spelregels, het begin van de Leeslijst, het LikeC4-sjabloon, de laatste stap van de Werkwijze en het hoofdstuk Bijzonderheden. Alleen de zin met het nummer en het doel van de vraag verschilt. Wijzig je een gedeeld stuk, wijzig het dan in alle drie.
- De ketens student-instroom en bijsturen staan nog op werkbranches: [`386-interactieketen-aanmelden-tot-start`](https://github.com/Npuls-OKx/meta/tree/386-interactieketen-aanmelden-tot-start) ([pull request 387](https://github.com/Npuls-OKx/meta/pull/387)) en [`389-interactieketen-bijsturen`](https://github.com/Npuls-OKx/meta/tree/389-interactieketen-bijsturen). Zet de links op `dev` zodra die zijn gemerged. Onderwijsaanbod staat al op `dev`.
- De herindeling van Public ([pull request 100](https://github.com/Npuls-OKx/Public/pull/100)) verplaatst vijf mappen en bestanden uit de leeslijsten. `Applicatiecomponenten`, `Interactiepatronen`, `uitgangspunten.md` en `auth-standaard.md` gaan van `Koppelvlakspecificaties/` naar `Algemeen/`. De JSON-schema's gaan naar `Informatie-en-gegevensmodellen/schemas/`. Pas die links aan zodra de herindeling op `dev` staat.
- Het LikeC4-sjabloon in de prompts volgt `spec.c4` en `likec4.config.json` uit [het LikeC4-model van Public](https://github.com/Npuls-OKx/Public/tree/feature/restructure-and-versioning/Algemeen/src/likec4-model). Het neemt daaruit de kleuren, de soorten elementen en pijlen en de zeven componenten over, zonder iconen; de soorten `objecttype` en `relatie` zijn er voor de prompts bij gekomen. Wijzigt de stijl in Public, pas het sjabloon dan aan in alle drie. Het model staat nog op de branch van pull request 100. Zet de links op `dev` zodra die is gemerged.
- Verhuist of verdwijnt een ander bestand uit een leeslijst, pas de link dan aan in elke prompt die het noemt.
