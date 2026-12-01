# Prompts voor de AI-agent van een leverancier

OKx beschrijft de uitwisseling tussen systemen als interactieketens. Een interactieketen is een reeks interacties die samen één stuk van het onderwijsproces afmaken. Elke interactie bouwen we op uit vaste bouwstenen: applicatiecomponenten, koppelvlakdiensten, operaties en berichten met een JSON-schema. Daaronder liggen het informatiemodel en de begrippenlijst.

Wij mogen de data van een leverancier niet zelf inzien, ook niet met onze eigen agents. Daarom sturen we prompts naar de AI-agent van de leverancier. Die agent leest hun data en documentatie. Onze repositories [meta](https://github.com/Npuls-OKx/meta) en [Public](https://github.com/Npuls-OKx/Public) zijn openbaar. De agent leest dus ook onze specificaties, met de open branches en pull requests. Zo legt hij hun product naast onze nieuwste stand.

## Prompts

Er zijn drie prompts, elk over één onderwerp. Elke prompt staat op zichzelf en bevat de hele context. De leverancier kan ze dus aan verschillende mensen of agents geven.

| Prompt | Onderwerp | Voor wie bij de leverancier |
|---|---|---|
| [1. Product en ketens](prompt-1-product-en-ketens.md) | hoe het product meedoet in onze interactieketens | productmanager of functioneel beheerder |
| [2. Koppelvlak](prompt-2-koppelvlak.md) | diensten en operaties, OEAPI, eisen en belangen | integratiespecialist of architect |
| [3. Datamodel](prompt-3-datamodel.md) | begrippen, objecttypen, velden, waardelijsten en niveaus | data-architect |

Stuur alleen de prompts die je nu nodig hebt.

## Gevoeligheid

Een leverancier is vooral bang dat zijn architectuur bij een concurrent terechtkomt: hoe zijn product intern is opgebouwd en hoe hij zijn koppelingen maakt. Onze repositories zijn openbaar, en concurrenten lezen mee. Daarom vragen de prompts om wat het product doet en welke gegevens het nodig heeft, in OKx-woorden. Hoe het product intern gebouwd is, vragen we niet. Dat hebben we ook niet nodig om een keten te ontwerpen.

Persoonsgegevens van studenten en medewerkers vragen we evenmin.

## Gebruik

1. Kies de prompt of prompts die je nodig hebt.
2. Kopieer het hele kader uit het bestand.
3. Vul drie velden in: `{leverancier}`, `{product}` en `{focus}`. Bij `{focus}` noem je de keten waar we nu het meest aan hebben, bijvoorbeeld "de keten onderwijsaanbod". Laat je `{focus}` leeg, dan kijkt de agent naar alles.
4. Stuur de prompt naar de contactpersoon bij de leverancier. Die laat hem draaien door hun eigen agent.
5. Kan hun agent niet bij GitHub, stuur dan de bestanden uit de leeslijst in de prompt mee als bijlage.
6. Vraag de leverancier het antwoord na te lezen voordat het terugkomt. De leverancier beslist wat openbaar mag.
7. Zet het antwoord nooit in een repository, ook niet tijdelijk. Bewaar het op een afgeschermde plek buiten GitHub die alleen het OKx-team kan openen.
8. Deel wat als "alleen voor OKx" is gemarkeerd met niemand buiten het OKx-team. Ook niet in een werkgroep, want in de technische werkgroep zitten ook leveranciers.
9. Verwerk het antwoord per hoofdstuk, zoals in de tabel hieronder. In de repository komt alleen een samenvatting zonder de naam van de leverancier, gemaakt uit de delen die als openbaar zijn gemarkeerd. Voeg zo mogelijk eerst de antwoorden van meer leveranciers samen. Dan is een bevinding niet naar één leverancier te herleiden.

De belofte onder "Onze belofte" in elke prompt is een toezegging van OKx aan de leverancier. Houd je eraan, ook als het werk daardoor trager gaat.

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

Een voorbeeld van zo'n analyse staat in issue #522. Daar zijn vier exportbestanden van RijnIJssel naast het OKx-model gelegd. Die bestanden leverde de instelling zelf aan.

## Onderhoud

De prompts verwijzen met volledige GitHub-links. De linkcontrole van deze repository ziet die links niet.

- De drie prompts delen vijf stukken tekst: Aanleiding, Onze belofte, Spelregels, het begin van de Leeslijst en het hoofdstuk Bijzonderheden. Alleen de zin met het nummer en het doel van de vraag verschilt. Wijzig je een gedeeld stuk, wijzig het dan in alle drie.
- De ketens student-instroom en bijsturen staan nog op werkbranches: `386-interactieketen-aanmelden-tot-start` (pull request 387) en `389-interactieketen-bijsturen`. Zet de links op `dev` zodra die zijn gemerged. Onderwijsaanbod staat al op `dev`.
- De herindeling van Public verplaatst vier mappen en bestanden uit de leeslijsten. `Applicatiecomponenten`, `Interactiepatronen` en `uitgangspunten.md` gaan van `Koppelvlakspecificaties/` naar `Algemeen/`. De JSON-schema's gaan naar `Informatie-en-gegevensmodellen/schemas/`. Pas die links aan zodra de herindeling op `dev` staat.
- Verhuist of verdwijnt een ander bestand uit een leeslijst, pas de link dan aan in elke prompt die het noemt.
