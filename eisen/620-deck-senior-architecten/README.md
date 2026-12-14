# Deck senior architecten

Bouwpakket voor het deck waarmee de projectleider en Niek op 16 december 2026 de aanpak van OKx presenteren aan de senior architecten van Leren Zonder Drempels. De vraag erachter komt van de Verbinder Architectuur van Npuls: hoe verbinden sector, domein, solution en implementatie, en wat gebeurt er als de middenlaag ontbreekt.

Relateert aan: #620

## Eisen

Alle business-eisen, een kolom per criterium, gekleurd naar MoSCoW (Must rood, Should oranje, Could geel, Won't grijs en gestippeld). Onder elke eis staat hoeveel functionele eisen (FE), technische eisen (TE) en testgevallen eronder hangen. De diagrammen per criterium tonen die keten uit; de tabel onderaan geeft de volle tekst.

```mermaid
%%{init: {"flowchart": {"wrappingWidth": 600}}}%%
flowchart LR
  classDef ac fill:#1f3a5f,color:#ffffff,stroke:#1f3a5f,font-size:12px
  classDef must fill:#f4cccc,stroke:#990000,color:#1a1a1a,font-size:11px
  classDef should fill:#fce5cd,stroke:#b45f06,color:#1a1a1a,font-size:11px
  classDef could fill:#fff2cc,stroke:#bf9000,color:#1a1a1a,font-size:11px
  classDef wont fill:#eeeeee,stroke:#999999,stroke-dasharray:4 3,color:#555555,font-size:11px
  subgraph SAC1["AC-1 Omvang"]
    direction TB
    BE1["<b>BE-1</b> Must<br/>De architect krijgt het verhaal in acht<br/>slides in een vaste volgorde: titel,<br/>inhoudsopgave, context en vijf<br/>inhoudsslides, zodat het past in de<br/>beschikbare tijd en de spreker de lijn<br/>vasthoudt.<br/><i>4 FE, 5 TE, 5 tests</i>"]:::must
    BE2["<b>BE-2</b> Must<br/>De inhoudsopgave noemt de vijf<br/>inhoudsslides in de volgorde van het<br/>deck, zodat het publiek vooraf weet waar<br/>het verhaal naartoe gaat.<br/><i>2 FE, 2 TE, 2 tests</i>"]:::must
    BE1 ~~~ BE2
  end
  subgraph SAC2["AC-2 Context"]
    direction TB
    BE3["<b>BE-3</b> Must<br/>De contextslide geeft de vraag van de<br/>Verbinder Architectuur in eigen woorden:<br/>hoe OKx sector, domein, solution en<br/>implementatie met elkaar verbindt, zodat<br/>de architect zijn eigen vraag herkent<br/>als vertrekpunt.<br/><i>1 FE, 1 TE, 1 tests</i>"]:::must
    BE4["<b>BE-4</b> Must<br/>De contextslide noemt het risico dat OKx<br/>alleen in de implementatielaag werkt<br/>terwijl de middenlaag ontbreekt, zodat<br/>het publiek ziet dat OKx dat risico<br/>onderkent.<br/><i>1 FE, 1 TE, 1 tests</i>"]:::must
    BE3 ~~~ BE4
    BE5["<b>BE-5</b> Must<br/>Het deck citeert de mail van de<br/>Verbinder Architectuur nergens en noemt<br/>de afzender alleen bij zijn rol, omdat<br/>het repository meta openbaar is.<br/><i>1 FE, 1 TE, 1 tests</i>"]:::must
    BE4 ~~~ BE5
  end
  subgraph SAC3["AC-3 Lagen en route"]
    direction TB
    BE6["<b>BE-6</b> Must<br/>Elk product uit de product breakdown<br/>staat in een van de vier lagen (sector,<br/>domein, solution, implementatie), zodat<br/>de architect ziet welke producten van<br/>OKx de middenlaag vullen.<br/><i>2 FE, 3 TE, 6 tests</i>"]:::must
    BE7["<b>BE-7</b> Must<br/>De route van leerroute naar<br/>specificatiedocument is als volgorde van<br/>producten te volgen, tot en met de<br/>koppelvlakspecificatie, zodat de<br/>architect ziet hoe een onderwijsscenario<br/>een afspraak tussen systemen wordt.<br/><i>1 FE, 1 TE, 1 tests</i>"]:::must
    BE6 ~~~ BE7
    BE8["<b>BE-8</b> Should<br/>Het informatiemodel met zijn zeven<br/>begrippenfamilies staat in beeld als de<br/>herbruikbare schakel tussen de lagen,<br/>zodat de architect het herkent als het<br/>product dat ook buiten OKx bruikbaar is.<br/><i>1 FE, 1 TE, 1 tests</i>"]:::should
    BE7 ~~~ BE8
    BE19["<b>BE-19</b> Should<br/>Het deck gebruikt de bestaande platen,<br/>zoals productoverzicht-concept.png,<br/>zodat het beeld herkenbaar is voor wie<br/>de eerdere decks zag.<br/><i>2 FE, 2 TE, 3 tests</i>"]:::should
    BE8 ~~~ BE19
    BE25["<b>BE-25</b> Won't<br/>Het deck brengt een nieuwe versie van de<br/>hoofdplaat of het informatiemodel uit.<br/>Reden: het deck gebruikt de bestaande<br/>exports<br/>een nieuwe plaatversie volgt de route<br/>uit het versiemanifest en raakt het<br/>ArchiMate-model, buiten dit issue.<br/><i>buiten dit issue</i>"]:::wont
    BE19 ~~~ BE25
  end
  subgraph SAC4["AC-4 Brede werking"]
    direction TB
    BE8AC4["<b>BE-8</b> Should<br/>Het informatiemodel met zijn zeven<br/>begrippenfamilies staat in beeld als de<br/>herbruikbare schakel tussen de lagen,<br/>zodat de architect het herkent als het<br/>product dat ook buiten OKx bruikbaar is.<br/><i>1 FE, 1 TE, 1 tests</i>"]:::should
    BE9["<b>BE-9</b> Must<br/>Per initiatief (MORA met de Verbinder<br/>Architectuur, het Afsprakenstelsel<br/>leermiddelen, andere pijlers) staat<br/>welke begrippenfamilies uit het<br/>informatiemodel passen, zodat de<br/>architect de brede werking per<br/>initiatief kan wegen.<br/><i>1 FE, 1 TE, 1 tests</i>"]:::must
    BE8AC4 ~~~ BE9
    BE10["<b>BE-10</b> Must<br/>Elke bewering over een ander initiatief<br/>heeft een bron in de sprekersnotitie,<br/>zodat Niek haar bij een vraag uit de<br/>zaal kan onderbouwen.<br/><i>3 FE, 3 TE, 5 tests</i>"]:::must
    BE9 ~~~ BE10
    BE11["<b>BE-11</b> Should<br/>De slide brede werking brengt de brede<br/>vraag als hypothese, met het<br/>Afsprakenstelsel leermiddelen (#591) als<br/>voorbeeld van een pijler die naar een<br/>gedeeld begrippenkader zoekt, zodat de<br/>architect de claim op haar waarde kan<br/>toetsen.<br/><i>1 FE, 1 TE, 1 tests</i>"]:::should
    BE10 ~~~ BE11
    BE27["<b>BE-27</b> Won't<br/>Het deck werkt de begrippen van andere<br/>initiatieven per begrip uit tegen het<br/>informatiemodel. Reden: het deck toont<br/>de passing per begrippenfamilie<br/>een uitwerking per begrip is een eigen<br/>issue na een ja.<br/><i>buiten dit issue</i>"]:::wont
    BE11 ~~~ BE27
  end
  subgraph SAC5["AC-5 Werkwijze"]
    direction TB
    BE12["<b>BE-12</b> Must<br/>De slide werkwijze laat zien hoe OKx met<br/>agents en een poort werkt, van criteria<br/>tot aftekening, zodat de architect ziet<br/>dat de werkwijze opschaalt zonder dat de<br/>kwaliteit afhangt van een enkele<br/>persoon.<br/><i>1 FE, 1 TE, 1 tests</i>"]:::must
    BE13["<b>BE-13</b> Must<br/>De slide werkwijze noemt ten minste een<br/>meetbaar feit uit de comment Nulmeting<br/>criterium 7 in #613, met dezelfde<br/>getallen, zodat het feit naloopbaar is.<br/><i>2 FE, 2 TE, 7 tests</i>"]:::must
    BE12 ~~~ BE13
    BE14["<b>BE-14</b> Should<br/>Het feit uit #613 staat er als<br/>nulmeting, het vertrekpunt waarop de<br/>poort wordt gemeten, met de nameting als<br/>vervolg, zodat het deck de werking van<br/>de poort op het gemeten niveau houdt.<br/><i>1 FE, 1 TE, 1 tests</i>"]:::should
    BE13 ~~~ BE14
  end
  subgraph SAC6["AC-6 Vraag"]
    direction TB
    BE15["<b>BE-15</b> Must<br/>De laatste inhoudsslide noemt concreet<br/>wat OKx biedt: het informatiemodel, de<br/>route naar de koppelvlakspecificatie en<br/>de werkwijze, als bruikbaar voor de<br/>middenlaag.<br/><i>1 FE, 1 TE, 1 tests</i>"]:::must
    BE16["<b>BE-16</b> Must<br/>De laatste inhoudsslide stelt de vraag<br/>aan de architecten in een vorm waarop ja<br/>of nee mogelijk is: OKx inzetten als<br/>verbinder van de middenlaag en het OKx-<br/>team laten opschalen.<br/><i>1 FE, 2 TE, 3 tests</i>"]:::must
    BE15 ~~~ BE16
    BE17["<b>BE-17</b> Could<br/>De vraag om op te schalen verwijst naar<br/>de capaciteitsschatting tot eind Q1 2027<br/>uit het deck van 8 november, zodat de<br/>architect ziet waar de vraag op rust.<br/><i>2 FE, 1 TE, 3 tests</i>"]:::could
    BE16 ~~~ BE17
    BE26["<b>BE-26</b> Won't<br/>Het deck bevat een besluitvoorstel of<br/>ADR over de rol van OKx in de<br/>middenlaag. Reden: het besluit ligt bij<br/>de architecten en het programma<br/>een ADR volgt na een ja, in Npuls-<br/>OKx/Public.<br/><i>buiten dit issue</i>"]:::wont
    BE17 ~~~ BE26
  end
  subgraph SAC7["AC-7 Hergebruik"]
    direction TB
    BE18["<b>BE-18</b> Must<br/>De notitie per slide noemt het bronslide<br/>uit de decks van 21 september, 8<br/>november of 13 november (#592), of de<br/>reden voor een nieuwe slide, zodat het<br/>deck aansluit op wat het publiek eerder<br/>zag.<br/><i>2 FE, 2 TE, 4 tests</i>"]:::must
    BE19AC7["<b>BE-19</b> Should<br/>Het deck gebruikt de bestaande platen,<br/>zoals productoverzicht-concept.png,<br/>zodat het beeld herkenbaar is voor wie<br/>de eerdere decks zag.<br/><i>2 FE, 2 TE, 3 tests</i>"]:::should
    BE18 ~~~ BE19AC7
  end
  subgraph SAC8["AC-8 Twee rollen"]
    direction TB
    BE20["<b>BE-20</b> Must<br/>Elke slide draagt een kernzin,<br/>sleutelwoorden en een beeld, zodat de<br/>architect de boodschap uit de slide<br/>haalt en de spreker het verhaal vertelt.<br/><i>7 FE, 7 TE, 10 tests</i>"]:::must
    BE21["<b>BE-21</b> Must<br/>De sprekersnotitie heeft per slide een<br/>deel Pitch voor Hans, zodat de<br/>projectleider het deck brengt zonder de<br/>inhoud zelf te reconstrueren.<br/><i>2 FE, 2 TE, 4 tests</i>"]:::must
    BE20 ~~~ BE21
    BE22["<b>BE-22</b> Must<br/>De sprekersnotitie heeft per slide een<br/>deel Inhoud voor Niek, zodat de<br/>onderbouwing per slide klaarligt voor<br/>vragen uit de zaal.<br/><i>2 FE, 2 TE, 4 tests</i>"]:::must
    BE21 ~~~ BE22
    BE24["<b>BE-24</b> Could<br/>De pptx draagt de sprekersnotities,<br/>zodat Hans de delen Pitch en Inhoud in<br/>de presentatorweergave ziet.<br/><i>1 FE, 0 TE, 0 tests</i>"]:::could
    BE22 ~~~ BE24
  end
  subgraph SAC9["AC-9 Levering"]
    direction TB
    BE23["<b>BE-23</b> Must<br/>Een pdf en een pptx van het deck staan<br/>dinsdag 15 december 2026 in<br/>presentaties/export/, een dag voor de<br/>presentatie, zodat Hans kan oefenen en<br/>het deck kan delen.<br/><i>2 FE, 3 TE, 5 tests</i>"]:::must
    BE24AC9["<b>BE-24</b> Could<br/>De pptx draagt de sprekersnotities,<br/>zodat Hans de delen Pitch en Inhoud in<br/>de presentatorweergave ziet.<br/><i>1 FE, 0 TE, 0 tests</i>"]:::could
    BE23 ~~~ BE24AC9
  end
  SAC1 ~~~ SAC2 ~~~ SAC3 ~~~ SAC4 ~~~ SAC5 ~~~ SAC6 ~~~ SAC7 ~~~ SAC8 ~~~ SAC9
```

### Per criterium

Een eis die onder meer criteria valt, staat bij elk daarvan.

#### AC-1 Omvang

```mermaid
%%{init: {"flowchart": {"wrappingWidth": 600}}}%%
flowchart LR
  classDef ac fill:#1f3a5f,color:#ffffff,stroke:#1f3a5f,font-size:12px
  classDef must fill:#f4cccc,stroke:#990000,color:#1a1a1a,font-size:11px
  classDef should fill:#fce5cd,stroke:#b45f06,color:#1a1a1a,font-size:11px
  classDef could fill:#fff2cc,stroke:#bf9000,color:#1a1a1a,font-size:11px
  classDef wont fill:#eeeeee,stroke:#999999,stroke-dasharray:4 3,color:#555555,font-size:11px
  classDef fe fill:#d9ead3,stroke:#38761d,color:#1a1a1a,font-size:11px
  classDef te fill:#cfe2f3,stroke:#0b5394,color:#1a1a1a,font-size:11px
  AC1["<b>AC-1</b><br/>Omvang. Het deck heeft een<br/>titelslide, een inhoudsopgave, een<br/>contextslide en vijf inhoudsslides."]:::ac
  BE1["<b>BE-1</b> Must<br/>De architect krijgt het verhaal in acht<br/>slides in een vaste volgorde: titel,<br/>inhoudsopgave, context en vijf<br/>inhoudsslides, zodat het past in de<br/>beschikbare tijd en de spreker de lijn<br/>vasthoudt."]:::must
  AC1 --> BE1
  FE1["<b>FE-1</b><br/>Het deck staat in<br/>presentaties/src/261216_senior_architecten.md.<br/>Na de deckkop (frontmatter) splitst de regel<br/>\n---\n het bestand in slides, zoals tel() in<br/>presentaties/tel-woorden.py doet<br/>dat levert precies acht slides op. Binnen een<br/>slide staat geen regel --- en geen slide heeft<br/>een eigen kop met layout, zodat deze telling<br/>gelijk is aan die van Slidev. Er is geen<br/>afsluitslide. De deckkop heeft de sleutels van<br/>de brondecks (theme, title, info, author,<br/>colorSchema, transition, mdc, fonts)."]:::fe
  BE1 --> FE1
  TE1["<b>TE-1</b>, 1 tests<br/>presentaties/src/261216_senior_architecten.md splitst na de<br/>deckkop met \n---\n in precies acht slides<br/>geen slide bevat een regel --- of een regel die begint met<br/>layout:."]:::te
  FE1 --> TE1
  TE2["<b>TE-2</b>, 1 tests<br/>Het deck begint met een deckkop (---) die ten minste de<br/>sleutels theme, title, info, author, colorSchema,<br/>transition, mdc en fonts bevat."]:::te
  FE1 --> TE2
  FE2["<b>FE-2</b><br/>De eerste niet-lege regel van elke slide is een<br/>markering ‹!-- ‹n›. ‹LABEL› --›, met n van 1 tot<br/>en met 8 in oplopende volgorde en de labels<br/>TITEL, INHOUDSOPGAVE, CONTEXT, LAGEN, ROUTE,<br/>BREDE WERKING, WERKWIJZE en VRAAG. De eisen<br/>hieronder wijzen een slide met dit label aan."]:::fe
  BE1 --> FE2
  TE3["<b>TE-3</b>, 1 tests<br/>De eerste niet-lege regel van slide n is ‹!-- n. LABEL --›,<br/>met n van 1 tot en met 8 en de labels TITEL, INHOUDSOPGAVE,<br/>CONTEXT, LAGEN, ROUTE, BREDE WERKING, WERKWIJZE, VRAAG in<br/>die volgorde."]:::te
  FE2 --> TE3
  FE3["<b>FE-3</b><br/>TITEL draagt de Npuls-titelachtergrond (np-bg<br/>met /npuls/powerpoint_slides/Slide1.PNG), een<br/>‹h1› met de titel, direct daaronder de kernzin<br/>van het deck, en een regel met senior<br/>architecten, Leren Zonder Drempels en 16<br/>december 2026."]:::fe
  BE1 --> FE3
  TE4["<b>TE-4</b>, 1 tests<br/>TITEL bevat een element met klasse np-bg en<br/>url(/npuls/powerpoint_slides/Slide1.PNG), een ‹h1› met tekst<br/>de zichtbare tekst direct na de titel begint met de kernzin<br/>uit de notitie, en een bronregel van de slide bevat<br/>zichtbaar senior architecten, Leren Zonder Drempels en 16<br/>december 2026."]:::te
  FE3 --> TE4
  FE15["<b>FE-15</b><br/>python3 presentaties/tel-woorden.py<br/>presentaties/src/261216_senior_architecten.md<br/>eindigt met exitcode 0: geen slide boven zestig<br/>zichtbare woorden en geen slide boven twaalf<br/>coderegels. Het deck bevat geen em-dash (U+2014,<br/>&mdash<br/>, &#8212<br/>)."]:::fe
  BE1 --> FE15
  TE16["<b>TE-16</b>, 1 tests<br/>python3 presentaties/tel-woorden.py op het deck eindigt met<br/>exitcode 0, en het deck bevat geen U+2014, &mdash<br/>, &#8212<br/>of &#x2014<br/>."]:::te
  FE15 --> TE16
  BE2["<b>BE-2</b> Must<br/>De inhoudsopgave noemt de vijf<br/>inhoudsslides in de volgorde van het<br/>deck, zodat het publiek vooraf weet waar<br/>het verhaal naartoe gaat."]:::must
  AC1 --> BE2
  FE4["<b>FE-4</b><br/>Slides 2 tot en met 8 hebben elk precies een kop<br/>van niveau 1: een regel die begint met # . De<br/>koppen zijn uniek binnen het deck."]:::fe
  BE2 --> FE4
  TE5["<b>TE-5</b>, 1 tests<br/>Slides 2 tot en met 8 hebben buiten notities en codeblokken<br/>elk precies een regel die begint met #<br/>de zeven koppen zijn onderling verschillend."]:::te
  FE4 --> TE5
  FE5["<b>FE-5</b><br/>De zichtbare tekst van INHOUDSOPGAVE bevat de<br/>koppen van LAGEN, ROUTE, BREDE WERKING,<br/>WERKWIJZE en VRAAG letterlijk en in die volgorde<br/>(oplopende positie in de tekst), elk met een<br/>volgnummer 1 tot en met 5 in een element met de<br/>klasse np-num. Andere slidekoppen staan er niet<br/>in."]:::fe
  BE2 --> FE5
  TE6["<b>TE-6</b>, 1 tests<br/>De zichtbare tekst van INHOUDSOPGAVE, zonder haar eigen kop,<br/>bevat de koppen van slides 4 tot en met 8 letterlijk en op<br/>oplopende positie<br/>de np-num-elementen bevatten in volgorde 1, 2, 3, 4, 5<br/>de kop van TITEL en van CONTEXT staan er niet in."]:::te
  FE5 --> TE6
```

#### AC-2 Context

```mermaid
%%{init: {"flowchart": {"wrappingWidth": 600}}}%%
flowchart LR
  classDef ac fill:#1f3a5f,color:#ffffff,stroke:#1f3a5f,font-size:12px
  classDef must fill:#f4cccc,stroke:#990000,color:#1a1a1a,font-size:11px
  classDef should fill:#fce5cd,stroke:#b45f06,color:#1a1a1a,font-size:11px
  classDef could fill:#fff2cc,stroke:#bf9000,color:#1a1a1a,font-size:11px
  classDef wont fill:#eeeeee,stroke:#999999,stroke-dasharray:4 3,color:#555555,font-size:11px
  classDef fe fill:#d9ead3,stroke:#38761d,color:#1a1a1a,font-size:11px
  classDef te fill:#cfe2f3,stroke:#0b5394,color:#1a1a1a,font-size:11px
  AC2["<b>AC-2</b><br/>Context. De contextslide geeft de<br/>vraag van de Verbinder Architectuur<br/>in eigen woorden: de lagen verbinden<br/>en het risico van een ontbrekende<br/>middenlaag."]:::ac
  BE3["<b>BE-3</b> Must<br/>De contextslide geeft de vraag van de<br/>Verbinder Architectuur in eigen woorden:<br/>hoe OKx sector, domein, solution en<br/>implementatie met elkaar verbindt, zodat<br/>de architect zijn eigen vraag herkent<br/>als vertrekpunt."]:::must
  AC2 --> BE3
  FE16["<b>FE-16</b><br/>De zichtbare tekst van CONTEXT noemt Verbinder<br/>Architectuur en de vier lagen sector, domein,<br/>solution en implementatie, van boven naar<br/>beneden in die volgorde, als trap: een rij per<br/>laag met een np-num en oplopende inspringing. De<br/>kernzin van CONTEXT bevat verbinden of verbindt."]:::fe
  BE3 --> FE16
  TE17["<b>TE-17</b>, 1 tests<br/>De zichtbare tekst van CONTEXT bevat Verbinder Architectuur.<br/>Per laag sector, domein, solution, implementatie is er een<br/>rij: het kleinste element dat een np-num en het woord van de<br/>laag bevat. De rijen staan in die volgorde in het document.<br/>De margin-left plus padding-left uit het inline style-<br/>attribuut van de rij zelf (px, of rem en em maal 16<br/>een stylesheet telt niet) loopt strikt op. De kernzin bevat<br/>verbinden of verbindt."]:::te
  FE16 --> TE17
  BE4["<b>BE-4</b> Must<br/>De contextslide noemt het risico dat OKx<br/>alleen in de implementatielaag werkt<br/>terwijl de middenlaag ontbreekt, zodat<br/>het publiek ziet dat OKx dat risico<br/>onderkent."]:::must
  AC2 --> BE4
  FE17["<b>FE-17</b><br/>In de trap op CONTEXT dragen domein en solution<br/>samen het label middenlaag. De zichtbare tekst<br/>noemt het risico in steekwoorden waarin<br/>implementatie en middenlaag voorkomen, en de<br/>kernzin of een sleutelwoord van CONTEXT bevat<br/>middenlaag."]:::fe
  BE4 --> FE17
  TE18["<b>TE-18</b>, 1 tests<br/>Op CONTEXT bevat een element met het woord middenlaag de<br/>rijen domein en solution en niet de rijen sector en<br/>implementatie<br/>een element buiten de rijen bevat zowel implementatie als<br/>middenlaag<br/>de kernzin of een sleutelwoord bevat middenlaag."]:::te
  FE17 --> TE18
  BE5["<b>BE-5</b> Must<br/>Het deck citeert de mail van de<br/>Verbinder Architectuur nergens en noemt<br/>de afzender alleen bij zijn rol, omdat<br/>het repository meta openbaar is."]:::must
  AC2 --> BE5
  FE18["<b>FE-18</b><br/>Het deck bevat geen citaat: geen regel die<br/>begint met ›, geen ‹blockquote›, en op CONTEXT<br/>en in haar notitie geen tekst tussen<br/>aanhalingstekens. De afzender van de mail staat<br/>er alleen als Verbinder Architectuur. Het deck<br/>bevat geen e-mailadres. De pull request voegt<br/>geen mail toe: geen .eml, geen .msg en geen<br/>afschrift in een ander bestand."]:::fe
  BE5 --> FE18
  TE19["<b>TE-19</b>, 1 tests<br/>Het deck bevat buiten codeblokken geen regel die begint met<br/>›, geen ‹blockquote, en geen e-mailadres<br/>de zichtbare tekst en de notitie van CONTEXT bevatten geen<br/>tekst tussen rechte of typografische aanhalingstekens<br/>git ls-files kent geen bestand *.eml of *.msg."]:::te
  FE18 --> TE19
```

#### AC-3 Lagen en route

```mermaid
%%{init: {"flowchart": {"wrappingWidth": 600}}}%%
flowchart LR
  classDef ac fill:#1f3a5f,color:#ffffff,stroke:#1f3a5f,font-size:12px
  classDef must fill:#f4cccc,stroke:#990000,color:#1a1a1a,font-size:11px
  classDef should fill:#fce5cd,stroke:#b45f06,color:#1a1a1a,font-size:11px
  classDef could fill:#fff2cc,stroke:#bf9000,color:#1a1a1a,font-size:11px
  classDef wont fill:#eeeeee,stroke:#999999,stroke-dasharray:4 3,color:#555555,font-size:11px
  classDef fe fill:#d9ead3,stroke:#38761d,color:#1a1a1a,font-size:11px
  classDef te fill:#cfe2f3,stroke:#0b5394,color:#1a1a1a,font-size:11px
  AC3["<b>AC-3</b><br/>Lagen en route. De producten uit de<br/>product breakdown staan in de vier<br/>lagen, en de route van leerroute<br/>naar specificatiedocument is te<br/>volgen."]:::ac
  BE6["<b>BE-6</b> Must<br/>Elk product uit de product breakdown<br/>staat in een van de vier lagen (sector,<br/>domein, solution, implementatie), zodat<br/>de architect ziet welke producten van<br/>OKx de middenlaag vullen."]:::must
  AC3 --> BE6
  FE19["<b>FE-19</b><br/>LAGEN bevat een mermaid-blok flowchart TB met<br/>precies vier subgraphs, in deze volgorde en met<br/>deze labels: Sector, Domein, Solution,<br/>Implementatie. De productset is de 25 blokken<br/>met een vlaklabel in architecture/product-<br/>breakdown/img/product-breakdown-v0.2.0.svg:<br/>Releasebeheer, Backlog, Roadmap, Leerroute<br/>scenario, Begrippenlijst, ArchiMate-model OKx,<br/>Architectuurprincipes, Leerroute scenario<br/>uitwerking, Informatiemodel OKx,<br/>Applicatiediensten, Logisch gegevensmodel,<br/>Interactieketens, Architectuurbesluiten,<br/>Uitgangspunten, Auth-standaard, Interacties,<br/>Operaties, JSON-schema's, Applicatiecomponenten,<br/>Koppelvlakdiensten, Interactiepatronen,<br/>Koppelvlakspecificaties, OEAPI-profielen,<br/>Conformiteitstesten en Adoptiedocumenten. Elk<br/>van die 25 staat precies een keer als knooplabel<br/>in het blok, binnen precies een subgraph. Een<br/>extra knoop, zoals MORA, staat alleen in Sector<br/>of Implementatie."]:::fe
  BE6 --> FE19
  TE20["<b>TE-20</b>, 4 tests<br/>LAGEN bevat precies een mermaid-flowchart, met kopregel<br/>flowchart TB en precies vier niet-geneste subgraphs met in<br/>volgorde de labels Sector, Domein, Solution, Implementatie.<br/>Elk van de 25 producten uit FE-19 is precies een keer een<br/>knooplabel (de eerste regel van het label), binnen een van<br/>die vier subgraphs. Een knoop met een ander label staat in<br/>Sector of Implementatie. Welke laag een product krijgt,<br/>toetst deze eis niet<br/>dat legt het bouwpakket vast."]:::te
  FE19 --> TE20
  TE21["<b>TE-21</b>, 1 tests<br/>Elk van de 25 producten uit FE-19 staat letterlijk in de<br/>samengevoegde ‹text›-inhoud van architecture/product-<br/>breakdown/img/product-breakdown-v0.2.0.svg."]:::te
  FE19 --> TE21
  FE20["<b>FE-20</b><br/>De vier lagen op LAGEN volgen de sectorketen in<br/>project/sectorketen-viewpoint.md: Sector is laag<br/>4 (MORA en MOSA), Domein en Solution vormen<br/>samen de middenlaag in laag 6<br/>(solutionarchitectuur), en Implementatie is laag<br/>7. De splitsing van laag 6 in Domein en Solution<br/>volgt de vlakken van de product breakdown in<br/>architecture/product-breakdown/README.md. Sector<br/>toont MORA als kader waar OKx aan bijdraagt.<br/>Welk product in welke laag staat, legt de<br/>opdrachtgever vast in een comment onder #620<br/>LAGEN volgt dat besluit. Het deel Inhoud van de<br/>notitie noemt laag 4, laag 6 en laag 7, en de<br/>notitie heeft de regels Bron:<br/>project/sectorketen-viewpoint.md, Bron:<br/>architecture/product-breakdown/README.md en een<br/>regel Bron: met een URL die begint met<br/>https://github.com/Npuls-<br/>OKx/meta/issues/620#issuecomment-."]:::fe
  BE6 --> FE20
  TE22["<b>TE-22</b>, 1 tests<br/>Op LAGEN staat een knoop met een label dat begint met MORA<br/>in de subgraph Sector. De regels onder ### Inhoud noemen<br/>laag 4, laag 6 en laag 7. De notitie heeft de regels Bron:<br/>project/sectorketen-viewpoint.md en Bron:<br/>architecture/product-breakdown/README.md, en een regel die<br/>begint met Bron: https://github.com/Npuls-<br/>OKx/meta/issues/620#issuecomment-."]:::te
  FE20 --> TE22
  BE7["<b>BE-7</b> Must<br/>De route van leerroute naar<br/>specificatiedocument is als volgorde van<br/>producten te volgen, tot en met de<br/>koppelvlakspecificatie, zodat de<br/>architect ziet hoe een onderwijsscenario<br/>een afspraak tussen systemen wordt."]:::must
  AC3 --> BE7
  FE21["<b>FE-21</b><br/>ROUTE bevat een np-pipeline met vijf np-step-<br/>elementen en een np-arrow tussen elk paar, in de<br/>volgorde van de product breakdown. Het eerste<br/>‹strong›-element van stap i heeft precies deze<br/>tekst: Leerroutes en persona's, Leerroute<br/>scenario, Leerroute scenario uitwerking,<br/>Interactieketens, Koppelvlakspecificaties. Stap<br/>1 draagt het label Kader: invoer uit laag 2 van<br/>de sectorketen (business architectuur), en het<br/>deel Inhoud van de notitie noemt laag 2. Stap 2<br/>tot en met 5 dragen als label de naam van de<br/>subgraph waarin dat product op LAGEN staat. Het<br/>informatiemodel staat buiten de pijplijn, als<br/>bouwsteen die de uitwerking gebruikt (zie<br/>FE-22). De notitie heeft Bron:<br/>architecture/product-breakdown/README.md."]:::fe
  BE7 --> FE21
  TE23["<b>TE-23</b>, 1 tests<br/>ROUTE bevat een np-pipeline met in documentvolgorde vijf np-<br/>step en een np-arrow tussen elk paar. De tekst van het<br/>eerste ‹strong› in stap i is exact Leerroutes en persona's,<br/>Leerroute scenario, Leerroute scenario uitwerking,<br/>Interactieketens, Koppelvlakspecificaties. Van de woorden<br/>Kader, Sector, Domein, Solution, Implementatie draagt stap 1<br/>alleen Kader, en stap 2 tot en met 5 alleen de naam van de<br/>subgraph waarin hun product op LAGEN staat. De regels onder<br/>### Inhoud noemen laag 2, en de notitie heeft Bron:<br/>architecture/product-breakdown/README.md."]:::te
  FE21 --> TE23
  BE8["<b>BE-8</b> Should<br/>Het informatiemodel met zijn zeven<br/>begrippenfamilies staat in beeld als de<br/>herbruikbare schakel tussen de lagen,<br/>zodat de architect het herkent als het<br/>product dat ook buiten OKx bruikbaar is."]:::should
  AC3 --> BE8
  FE22["<b>FE-22</b><br/>Op ROUTE staat Informatiemodel OKx buiten de np-<br/>pipeline, als een np-card met de klasse accent-<br/>orange, met als eerste ‹strong›-tekst<br/>Informatiemodel OKx, het woord herbruikbaar en<br/>de tekst gebruikt in Leerroute scenario<br/>uitwerking. Geen ander element op ROUTE draagt<br/>accent-orange. BREDE WERKING noemt de zeven<br/>begrippenfamilies letterlijk en in deze<br/>volgorde: kwalificatiekader, onderwijskundig<br/>kader instelling, onderwijsspecificatie,<br/>onderwijsaanbod, onderwijsverbintenis,<br/>onderwijsresultaat, resultaatstructuur. De<br/>notitie van BREDE WERKING heeft Bron: architectu<br/>re/model/informatiemodel/informatiemodel.md."]:::fe
  BE8 --> FE22
  TE24["<b>TE-24</b>, 1 tests<br/>Op ROUTE draagt precies een element de klasse accent-orange.<br/>Dat element heeft ook de klasse np-card en staat buiten elke<br/>np-pipeline. De tekst van zijn eerste ‹strong› is exact<br/>Informatiemodel OKx, en het bevat het woord herbruikbaar en<br/>de tekst gebruikt in Leerroute scenario uitwerking. De<br/>zichtbare tekst van BREDE WERKING bevat de zeven<br/>begrippenfamilies in de volgorde van FE-22, en haar notitie<br/>heeft Bron:<br/>architecture/model/informatiemodel/informatiemodel.md."]:::te
  FE22 --> TE24
  BE19["<b>BE-19</b> Should<br/>Het deck gebruikt de bestaande platen,<br/>zoals productoverzicht-concept.png,<br/>zodat het beeld herkenbaar is voor wie<br/>de eerdere decks zag."]:::should
  AC3 --> BE19
  FE14["<b>FE-14</b><br/>Elke verwijzing src='/...' en url(/...) in het<br/>deck wijst naar een bestaand bestand onder<br/>presentaties/src/public/. Elke gebruikte<br/>/platen/‹naam› heeft in presentaties/platen.json<br/>een regel met kopie gelijk aan ‹naam› en een<br/>veld hash. De eerste zestien tekens van de<br/>sha256 van de kopie<br/>presentaties/src/public/platen/‹naam› zijn<br/>gelijk aan dat veld hash, zodat de kopie gelijk<br/>is aan de plaat die het manifest beschrijft.<br/>Ligt de bron van de plaat in Npuls-OKx/meta, dan<br/>geldt hetzelfde voor het bronbestand op pad in<br/>de commit."]:::fe
  BE19 --> FE14
  TE15["<b>TE-15</b>, 2 tests<br/>Elke src='/...' en url(/...) in het deck wijst naar een<br/>bestand onder presentaties/src/public/. Elke gebruikte<br/>/platen/‹naam› is het veld kopie van een regel in<br/>presentaties/platen.json met een veld hash. De eerste<br/>zestien tekens van sha256 over<br/>presentaties/src/public/platen/‹naam› zijn gelijk aan die<br/>hash, en bij een bron in Npuls-OKx/meta geldt dat ook voor<br/>het bestand op pad onder de wortel van de commit. Dit is de<br/>toets van hash_van() uit platen-inventariseren.py op de<br/>commit zelf, zonder de vaste werkmappen van dat script."]:::te
  FE14 --> TE15
  FE32["<b>FE-32</b><br/>Ten minste twee slides tonen een bestaande plaat<br/>uit presentaties/platen.json via ‹img<br/>src='/platen/‹kopie›'›. Op LAGEN of ROUTE staat<br/>product-breakdown.svg (manifestregel product-<br/>breakdown, versie 0.2.0), de opvolger van<br/>productoverzicht-concept.png uit het deck van 13<br/>november. Een plaat zonder manifestregel, zoals<br/>productoverzicht-concept.png, krijgt eerst een<br/>regel in het manifest voordat een slide haar<br/>toont."]:::fe
  BE19 --> FE32
  TE34["<b>TE-34</b>, 1 tests<br/>Ten minste twee slides hebben een ‹img<br/>src='/platen/‹kopie›'› met een kopie uit<br/>presentaties/platen.json<br/>LAGEN of ROUTE heeft ‹img src='/platen/product-<br/>breakdown.svg'›, en het manifest heeft precies een regel<br/>product-breakdown met kopie product-breakdown.svg en versie<br/>0.2.0."]:::te
  FE32 --> TE34
  BE25["<b>BE-25</b> Won't<br/>Het deck brengt een nieuwe versie van de<br/>hoofdplaat of het informatiemodel uit.<br/>Reden: het deck gebruikt de bestaande<br/>exports<br/>een nieuwe plaatversie volgt de route<br/>uit het versiemanifest en raakt het<br/>ArchiMate-model, buiten dit issue."]:::wont
  AC3 --> BE25
```

#### AC-4 Brede werking

```mermaid
%%{init: {"flowchart": {"wrappingWidth": 600}}}%%
flowchart LR
  classDef ac fill:#1f3a5f,color:#ffffff,stroke:#1f3a5f,font-size:12px
  classDef must fill:#f4cccc,stroke:#990000,color:#1a1a1a,font-size:11px
  classDef should fill:#fce5cd,stroke:#b45f06,color:#1a1a1a,font-size:11px
  classDef could fill:#fff2cc,stroke:#bf9000,color:#1a1a1a,font-size:11px
  classDef wont fill:#eeeeee,stroke:#999999,stroke-dasharray:4 3,color:#555555,font-size:11px
  classDef fe fill:#d9ead3,stroke:#38761d,color:#1a1a1a,font-size:11px
  classDef te fill:#cfe2f3,stroke:#0b5394,color:#1a1a1a,font-size:11px
  AC4["<b>AC-4</b><br/>Brede werking. Per initiatief (MORA<br/>met de Verbinder Architectuur, het<br/>Afsprakenstelsel leermiddelen,<br/>andere pijlers) staat welke<br/>begrippenfamilies passen, met een<br/>bron per bewering."]:::ac
  BE8["<b>BE-8</b> Should<br/>Het informatiemodel met zijn zeven<br/>begrippenfamilies staat in beeld als de<br/>herbruikbare schakel tussen de lagen,<br/>zodat de architect het herkent als het<br/>product dat ook buiten OKx bruikbaar is."]:::should
  AC4 --> BE8
  FE22["<b>FE-22</b><br/>Op ROUTE staat Informatiemodel OKx buiten de np-<br/>pipeline, als een np-card met de klasse accent-<br/>orange, met als eerste ‹strong›-tekst<br/>Informatiemodel OKx, het woord herbruikbaar en<br/>de tekst gebruikt in Leerroute scenario<br/>uitwerking. Geen ander element op ROUTE draagt<br/>accent-orange. BREDE WERKING noemt de zeven<br/>begrippenfamilies letterlijk en in deze<br/>volgorde: kwalificatiekader, onderwijskundig<br/>kader instelling, onderwijsspecificatie,<br/>onderwijsaanbod, onderwijsverbintenis,<br/>onderwijsresultaat, resultaatstructuur. De<br/>notitie van BREDE WERKING heeft Bron: architectu<br/>re/model/informatiemodel/informatiemodel.md."]:::fe
  BE8 --> FE22
  TE24["<b>TE-24</b>, 1 tests<br/>Op ROUTE draagt precies een element de klasse accent-orange.<br/>Dat element heeft ook de klasse np-card en staat buiten elke<br/>np-pipeline. De tekst van zijn eerste ‹strong› is exact<br/>Informatiemodel OKx, en het bevat het woord herbruikbaar en<br/>de tekst gebruikt in Leerroute scenario uitwerking. De<br/>zichtbare tekst van BREDE WERKING bevat de zeven<br/>begrippenfamilies in de volgorde van FE-22, en haar notitie<br/>heeft Bron:<br/>architecture/model/informatiemodel/informatiemodel.md."]:::te
  FE22 --> TE24
  BE9["<b>BE-9</b> Must<br/>Per initiatief (MORA met de Verbinder<br/>Architectuur, het Afsprakenstelsel<br/>leermiddelen, andere pijlers) staat<br/>welke begrippenfamilies uit het<br/>informatiemodel passen, zodat de<br/>architect de brede werking per<br/>initiatief kan wegen."]:::must
  AC4 --> BE9
  FE23["<b>FE-23</b><br/>BREDE WERKING bevat een ‹table› met een kolom<br/>per begrippenfamilie (de zeven namen uit FE-22<br/>als kolomkop, in die volgorde) en een rij per<br/>initiatief<br/>de eerste cel van een rij is het label van het<br/>initiatief. Er zijn ten minste drie rijen: MORA<br/>en Verbinder Architectuur, Afsprakenstelsel<br/>leermiddelen, en ten minste een rij met de naam<br/>van een andere Npuls-pijler of voorziening<br/>het label andere pijlers telt daarvoor niet. Een<br/>passende familie staat in haar cel als ‹carbon-<br/>checkmark /›<br/>een lege cel is geen passing. Elke rij heeft ten<br/>minste een vinkje."]:::fe
  BE9 --> FE23
  TE25["<b>TE-25</b>, 1 tests<br/>BREDE WERKING bevat een ‹table›. De eerste rij heeft acht<br/>cellen, waarvan de laatste zeven hoofdletterongevoelig de<br/>families in volgorde zijn<br/>elke volgende rij heeft acht cellen. Er zijn rijen met<br/>eerste cel MORA en Verbinder Architectuur en<br/>Afsprakenstelsel leermiddelen, en ten minste een rij met een<br/>andere niet-lege eerste cel dan die twee en andere pijlers.<br/>Elke rij heeft ten minste een cel met ‹carbon-checkmark /›."]:::te
  FE23 --> TE25
  BE10["<b>BE-10</b> Must<br/>Elke bewering over een ander initiatief<br/>heeft een bron in de sprekersnotitie,<br/>zodat Niek haar bij een vraag uit de<br/>zaal kan onderbouwen."]:::must
  AC4 --> BE10
  FE8["<b>FE-8</b><br/>Het deel Inhoud is de onderbouwing voor vragen<br/>uit de zaal. Elk getal in de zichtbare tekst van<br/>de slide, behalve een volgnummer in een np-num,<br/>staat ook in het deel Inhoud, en een notitie met<br/>zo'n getal heeft ten minste een regel Bron:."]:::fe
  BE10 --> FE8
  TE9["<b>TE-9</b>, 1 tests<br/>Elk getal in de zichtbare tekst van een slide, na het<br/>weghalen van elementen met klasse np-num, staat ook als<br/>getal in de regels onder ### Inhoud<br/>een notitie van een slide met zo'n getal heeft ten minste<br/>een regel Bron:. Een getal is een reeks cijfers, eventueel<br/>met , of . en cijfers, niet direct na of voor een letter."]:::te
  FE8 --> TE9
  FE9["<b>FE-9</b><br/>Een regel Bron: heeft de vorm Bron: ‹verwijzing›<br/>of Bron: ‹verwijzing› | ‹onderwerp›. Een<br/>verwijzing is een pad vanaf de wortel van meta<br/>dat in de commit bestaat, bij een deck in<br/>presentaties/src/ eventueel gevolgd door , slide<br/>‹n› met n hooguit het aantal slides van dat deck<br/>volgens de splitsing uit FE-1, of een URL die<br/>begint met https://github.com/Npuls-OKx/. Een<br/>onderwerp is een label dat zichtbaar op de slide<br/>staat."]:::fe
  BE10 --> FE9
  TE10["<b>TE-10</b>, 3 tests<br/>Elke regel Bron: past op Bron: ‹verwijzing› of Bron:<br/>‹verwijzing› | ‹onderwerp›. Een URL begint met<br/>https://github.com/Npuls-OKx/<br/>een pad is relatief, zonder .., en git ls-files kent het<br/>, slide ‹n› mag alleen na een deck in presentaties/src/ en n<br/>ligt tussen 1 en het aantal slides van dat deck. Een<br/>onderwerp staat, hoofdletterongevoelig, in de zichtbare<br/>tekst van de slide."]:::te
  FE9 --> TE10
  FE24["<b>FE-24</b><br/>In de notitie van BREDE WERKING heeft elke rij<br/>van de tabel ten minste een regel Bron:<br/>‹verwijzing› | ‹label›, met ‹label› gelijk aan<br/>de eerste cel van die rij. Het deel Inhoud noemt<br/>per rij de passende families met dezelfde namen<br/>als de kolomkoppen."]:::fe
  BE10 --> FE24
  TE26["<b>TE-26</b>, 1 tests<br/>Voor elke rij van de tabel heeft de notitie van BREDE<br/>WERKING een regel Bron: ‹verwijzing› | ‹label› met label<br/>gelijk aan de eerste cel, en onder ### Inhoud een regel die<br/>het label en de namen van alle aangevinkte families van die<br/>rij bevat."]:::te
  FE24 --> TE26
  BE11["<b>BE-11</b> Should<br/>De slide brede werking brengt de brede<br/>vraag als hypothese, met het<br/>Afsprakenstelsel leermiddelen (#591) als<br/>voorbeeld van een pijler die naar een<br/>gedeeld begrippenkader zoekt, zodat de<br/>architect de claim op haar waarde kan<br/>toetsen."]:::should
  AC4 --> BE11
  FE25["<b>FE-25</b><br/>De zichtbare tekst van BREDE WERKING bevat het<br/>woord hypothese. De notitie heeft Bron:<br/>https://github.com/Npuls-OKx/meta/issues/591 |<br/>Afsprakenstelsel leermiddelen."]:::fe
  BE11 --> FE25
  TE27["<b>TE-27</b>, 1 tests<br/>De zichtbare tekst van BREDE WERKING bevat het woord<br/>hypothese, en de notitie heeft de regel Bron:<br/>https://github.com/Npuls-OKx/meta/issues/591 |<br/>Afsprakenstelsel leermiddelen."]:::te
  FE25 --> TE27
  BE27["<b>BE-27</b> Won't<br/>Het deck werkt de begrippen van andere<br/>initiatieven per begrip uit tegen het<br/>informatiemodel. Reden: het deck toont<br/>de passing per begrippenfamilie<br/>een uitwerking per begrip is een eigen<br/>issue na een ja."]:::wont
  AC4 --> BE27
```

#### AC-5 Werkwijze

```mermaid
%%{init: {"flowchart": {"wrappingWidth": 600}}}%%
flowchart LR
  classDef ac fill:#1f3a5f,color:#ffffff,stroke:#1f3a5f,font-size:12px
  classDef must fill:#f4cccc,stroke:#990000,color:#1a1a1a,font-size:11px
  classDef should fill:#fce5cd,stroke:#b45f06,color:#1a1a1a,font-size:11px
  classDef could fill:#fff2cc,stroke:#bf9000,color:#1a1a1a,font-size:11px
  classDef wont fill:#eeeeee,stroke:#999999,stroke-dasharray:4 3,color:#555555,font-size:11px
  classDef fe fill:#d9ead3,stroke:#38761d,color:#1a1a1a,font-size:11px
  classDef te fill:#cfe2f3,stroke:#0b5394,color:#1a1a1a,font-size:11px
  AC5["<b>AC-5</b><br/>Werkwijze. De werkwijze met agents<br/>en poort staat erin met ten minste<br/>een meetbaar feit uit de nulmeting<br/>van #613."]:::ac
  BE12["<b>BE-12</b> Must<br/>De slide werkwijze laat zien hoe OKx met<br/>agents en een poort werkt, van criteria<br/>tot aftekening, zodat de architect ziet<br/>dat de werkwijze opschaalt zonder dat de<br/>kwaliteit afhangt van een enkele<br/>persoon."]:::must
  AC5 --> BE12
  FE26["<b>FE-26</b><br/>WERKWIJZE bevat een np-pipeline waarvan de<br/>stappen in deze volgorde noemen: Criteria, Plan,<br/>Tegenlezing, Uitwerking, Review, Aftekening. De<br/>stap Criteria draagt het woord akkoord, de stap<br/>Tegenlezing de woorden groen licht: de twee<br/>stopmomenten bij de opdrachtgever. De zichtbare<br/>tekst bevat agent en poort, en de agents staan<br/>er met het pictogram carbon-machine-learning-<br/>model. De notitie heeft Bron:<br/>.agents/skills/okx-product-flow/SKILL.md."]:::fe
  BE12 --> FE26
  TE28["<b>TE-28</b>, 1 tests<br/>WERKWIJZE bevat een np-pipeline met precies zes np-step die<br/>in volgorde Criteria, Plan, Tegenlezing, Uitwerking, Review<br/>en Aftekening noemen<br/>de stap Criteria bevat akkoord, de stap Tegenlezing groen<br/>licht. De zichtbare tekst bevat agent en poort, de slide<br/>bevat ‹carbon-machine-learning-model, en de notitie heeft<br/>Bron: .agents/skills/okx-product-flow/SKILL.md."]:::te
  FE26 --> TE28
  BE13["<b>BE-13</b> Must<br/>De slide werkwijze noemt ten minste een<br/>meetbaar feit uit de comment Nulmeting<br/>criterium 7 in #613, met dezelfde<br/>getallen, zodat het feit naloopbaar is."]:::must
  AC5 --> BE13
  FE9["<b>FE-9</b><br/>Een regel Bron: heeft de vorm Bron: ‹verwijzing›<br/>of Bron: ‹verwijzing› | ‹onderwerp›. Een<br/>verwijzing is een pad vanaf de wortel van meta<br/>dat in de commit bestaat, bij een deck in<br/>presentaties/src/ eventueel gevolgd door , slide<br/>‹n› met n hooguit het aantal slides van dat deck<br/>volgens de splitsing uit FE-1, of een URL die<br/>begint met https://github.com/Npuls-OKx/. Een<br/>onderwerp is een label dat zichtbaar op de slide<br/>staat."]:::fe
  BE13 --> FE9
  TE10["<b>TE-10</b>, 3 tests<br/>Elke regel Bron: past op Bron: ‹verwijzing› of Bron:<br/>‹verwijzing› | ‹onderwerp›. Een URL begint met<br/>https://github.com/Npuls-OKx/<br/>een pad is relatief, zonder .., en git ls-files kent het<br/>, slide ‹n› mag alleen na een deck in presentaties/src/ en n<br/>ligt tussen 1 en het aantal slides van dat deck. Een<br/>onderwerp staat, hoofdletterongevoelig, in de zichtbare<br/>tekst van de slide."]:::te
  FE9 --> TE10
  FE27["<b>FE-27</b><br/>WERKWIJZE toont in een element met de klasse np-<br/>big-number ten minste een feit uit de tabel<br/>Totalen van de comment Nulmeting criterium 7,<br/>met het getal en de maat zoals daar.<br/>Vaststellingen, zonder label: 20 pull requests<br/>129 acceptatiecriteria<br/>52 reviewbevindingen. Tellingen waarin volgens<br/>de comment een oordeel zit (kolom Oordeel en<br/>oordelen.json) mogen er alleen staan met het<br/>woord inschatting in hetzelfde ouderelement: 44<br/>(34%) criteria met een testgeval<br/>62 (48%) criteria met een testgeval of alleen<br/>een controlescript<br/>15 van 20 pull requests met minstens een<br/>criterium met testgeval<br/>36 (69%) bevindingen die een testgeval had<br/>kunnen vangen. Ten minste een getoond feit is<br/>een vaststelling. Elk getal in een np-big-number<br/>op WERKWIJZE komt uit deze lijsten. De notitie<br/>heeft Bron: https://github.com/Npuls-<br/>OKx/meta/issues/613#issuecomment-7702805954 |<br/>nulmeting."]:::fe
  BE13 --> FE27
  TE29["<b>TE-29</b>, 4 tests<br/>WERKWIJZE heeft ten minste een element met klasse np-big-<br/>number. Voor elk zo'n element geldt: van de zeven maten uit<br/>FE-27 staat er ten minste een in de tekst van het<br/>ouderelement, en de langste daarvan bepaalt het feit. Het<br/>element bevat het hoofdgetal van dat feit (20, 129, 52, 44,<br/>62, 15 of 36) en alleen getallen van dat feit. Is het feit<br/>een telling met oordeel (44, 62, 15 of 36), dan staat het<br/>woord inschatting in het ouderelement. Ten minste een<br/>getoond feit is een vaststelling (20, 129 of 52). De notitie<br/>heeft Bron: https://github.com/Npuls-<br/>OKx/meta/issues/613#issuecomment-7702805954 | nulmeting."]:::te
  FE27 --> TE29
  BE14["<b>BE-14</b> Should<br/>Het feit uit #613 staat er als<br/>nulmeting, het vertrekpunt waarop de<br/>poort wordt gemeten, met de nameting als<br/>vervolg, zodat het deck de werking van<br/>de poort op het gemeten niveau houdt."]:::should
  AC5 --> BE14
  FE28["<b>FE-28</b><br/>Bij het feit op WERKWIJZE staat het label<br/>nulmeting met de omvang uit de comment: twintig<br/>pull requests van 11 november tot en met 9<br/>december 2026. De zichtbare tekst van WERKWIJZE<br/>bevat ook nameting, als de herhaling na twintig<br/>pull requests onder de poort."]:::fe
  BE14 --> FE28
  TE30["<b>TE-30</b>, 1 tests<br/>De zichtbare tekst van WERKWIJZE bevat hoofdletterongevoelig<br/>nulmeting, nameting, 20 pull requests of twintig pull<br/>requests, 11 november en 9 december 2026."]:::te
  FE28 --> TE30
```

#### AC-6 Vraag

```mermaid
%%{init: {"flowchart": {"wrappingWidth": 600}}}%%
flowchart LR
  classDef ac fill:#1f3a5f,color:#ffffff,stroke:#1f3a5f,font-size:12px
  classDef must fill:#f4cccc,stroke:#990000,color:#1a1a1a,font-size:11px
  classDef should fill:#fce5cd,stroke:#b45f06,color:#1a1a1a,font-size:11px
  classDef could fill:#fff2cc,stroke:#bf9000,color:#1a1a1a,font-size:11px
  classDef wont fill:#eeeeee,stroke:#999999,stroke-dasharray:4 3,color:#555555,font-size:11px
  classDef fe fill:#d9ead3,stroke:#38761d,color:#1a1a1a,font-size:11px
  classDef te fill:#cfe2f3,stroke:#0b5394,color:#1a1a1a,font-size:11px
  AC6["<b>AC-6</b><br/>Vraag. De laatste inhoudsslide noemt<br/>concreet wat OKx biedt en wat OKx<br/>vraagt."]:::ac
  BE15["<b>BE-15</b> Must<br/>De laatste inhoudsslide noemt concreet<br/>wat OKx biedt: het informatiemodel, de<br/>route naar de koppelvlakspecificatie en<br/>de werkwijze, als bruikbaar voor de<br/>middenlaag."]:::must
  AC6 --> BE15
  FE29["<b>FE-29</b><br/>VRAAG bevat onder het label OKx biedt drie<br/>kaarten (np-card) met in de titel, in deze<br/>volgorde, informatiemodel,<br/>koppelvlakspecificatie en werkwijze<br/>(hoofdletterongevoelig). De zichtbare tekst van<br/>VRAAG bevat middenlaag."]:::fe
  BE15 --> FE29
  TE31["<b>TE-31</b>, 1 tests<br/>De zichtbare tekst van VRAAG bevat OKx biedt en het woord<br/>middenlaag<br/>VRAAG heeft precies drie elementen met klasse np-card,<br/>waarvan de eerste tekst in volgorde informatiemodel,<br/>koppelvlakspecificatie en werkwijze bevat."]:::te
  FE29 --> TE31
  BE16["<b>BE-16</b> Must<br/>De laatste inhoudsslide stelt de vraag<br/>aan de architecten in een vorm waarop ja<br/>of nee mogelijk is: OKx inzetten als<br/>verbinder van de middenlaag en het OKx-<br/>team laten opschalen."]:::must
  AC6 --> BE16
  FE30["<b>FE-30</b><br/>VRAAG bevat een ‹dl class='np-besluit'› met de<br/>termen Besluit nodig op en Door. Onder Besluit<br/>nodig op staan precies twee genummerde vragen<br/>die elk eindigen op een vraagteken en niet<br/>beginnen met een vraagwoord (wat, welke, hoe,<br/>waarom, wanneer, wie, waar), zodat ja of nee het<br/>antwoord is. De eerste vraag bevat verbinder en<br/>middenlaag, de tweede opschalen. Onder Door<br/>staat senior architecten. De zichtbare tekst van<br/>het deck bevat de woorden u, je en jullie niet."]:::fe
  BE16 --> FE30
  TE32["<b>TE-32</b>, 2 tests<br/>VRAAG bevat een ‹dl class='np-besluit'› met dt Besluit nodig<br/>op en Door. Onder Besluit nodig op staan precies twee<br/>vragen, als ‹li› of als genummerde regels<br/>elke vraag eindigt op ? en begint niet met wat, welke, hoe,<br/>waarom, wanneer, wie of waar. De eerste bevat verbinder en<br/>middenlaag, de tweede opschalen<br/>de dd bij Door bevat senior architecten."]:::te
  FE30 --> TE32
  TE33["<b>TE-33</b>, 1 tests<br/>De zichtbare tekst van geen enkele slide bevat de woorden u,<br/>je of jullie."]:::te
  FE30 --> TE33
  BE17["<b>BE-17</b> Could<br/>De vraag om op te schalen verwijst naar<br/>de capaciteitsschatting tot eind Q1 2027<br/>uit het deck van 8 november, zodat de<br/>architect ziet waar de vraag op rust."]:::could
  AC6 --> BE17
  FE9["<b>FE-9</b><br/>Een regel Bron: heeft de vorm Bron: ‹verwijzing›<br/>of Bron: ‹verwijzing› | ‹onderwerp›. Een<br/>verwijzing is een pad vanaf de wortel van meta<br/>dat in de commit bestaat, bij een deck in<br/>presentaties/src/ eventueel gevolgd door , slide<br/>‹n› met n hooguit het aantal slides van dat deck<br/>volgens de splitsing uit FE-1, of een URL die<br/>begint met https://github.com/Npuls-OKx/. Een<br/>onderwerp is een label dat zichtbaar op de slide<br/>staat."]:::fe
  BE17 --> FE9
  TE10["<b>TE-10</b>, 3 tests<br/>Elke regel Bron: past op Bron: ‹verwijzing› of Bron:<br/>‹verwijzing› | ‹onderwerp›. Een URL begint met<br/>https://github.com/Npuls-OKx/<br/>een pad is relatief, zonder .., en git ls-files kent het<br/>, slide ‹n› mag alleen na een deck in presentaties/src/ en n<br/>ligt tussen 1 en het aantal slides van dat deck. Een<br/>onderwerp staat, hoofdletterongevoelig, in de zichtbare<br/>tekst van de slide."]:::te
  FE9 --> TE10
  FE31["<b>FE-31</b><br/>Noemt VRAAG een capaciteitsgetal, dan staat dat<br/>getal letterlijk in slide 7 of 8 van<br/>261108_product_breakdown_en_projectopzet.md,<br/>zoals 4,9–6,9 of 2,8 met het streepje uit de<br/>bron. De zichtbare tekst bevat dan eind Q1 2027,<br/>en de notitie heeft Bron: presentaties/src/26110<br/>8_product_breakdown_en_projectopzet.md, slide 7<br/>| capaciteit."]:::fe
  BE17 --> FE31
  BE26["<b>BE-26</b> Won't<br/>Het deck bevat een besluitvoorstel of<br/>ADR over de rol van OKx in de<br/>middenlaag. Reden: het besluit ligt bij<br/>de architecten en het programma<br/>een ADR volgt na een ja, in Npuls-<br/>OKx/Public."]:::wont
  AC6 --> BE26
```

#### AC-7 Hergebruik

```mermaid
%%{init: {"flowchart": {"wrappingWidth": 600}}}%%
flowchart LR
  classDef ac fill:#1f3a5f,color:#ffffff,stroke:#1f3a5f,font-size:12px
  classDef must fill:#f4cccc,stroke:#990000,color:#1a1a1a,font-size:11px
  classDef should fill:#fce5cd,stroke:#b45f06,color:#1a1a1a,font-size:11px
  classDef could fill:#fff2cc,stroke:#bf9000,color:#1a1a1a,font-size:11px
  classDef wont fill:#eeeeee,stroke:#999999,stroke-dasharray:4 3,color:#555555,font-size:11px
  classDef fe fill:#d9ead3,stroke:#38761d,color:#1a1a1a,font-size:11px
  classDef te fill:#cfe2f3,stroke:#0b5394,color:#1a1a1a,font-size:11px
  AC7["<b>AC-7</b><br/>Hergebruik. De slides bouwen voort<br/>op de decks van 21 september, 8<br/>november en 13 november (#592)."]:::ac
  BE18["<b>BE-18</b> Must<br/>De notitie per slide noemt het bronslide<br/>uit de decks van 21 september, 8<br/>november of 13 november (#592), of de<br/>reden voor een nieuwe slide, zodat het<br/>deck aansluit op wat het publiek eerder<br/>zag."]:::must
  AC7 --> BE18
  FE9["<b>FE-9</b><br/>Een regel Bron: heeft de vorm Bron: ‹verwijzing›<br/>of Bron: ‹verwijzing› | ‹onderwerp›. Een<br/>verwijzing is een pad vanaf de wortel van meta<br/>dat in de commit bestaat, bij een deck in<br/>presentaties/src/ eventueel gevolgd door , slide<br/>‹n› met n hooguit het aantal slides van dat deck<br/>volgens de splitsing uit FE-1, of een URL die<br/>begint met https://github.com/Npuls-OKx/. Een<br/>onderwerp is een label dat zichtbaar op de slide<br/>staat."]:::fe
  BE18 --> FE9
  TE10["<b>TE-10</b>, 3 tests<br/>Elke regel Bron: past op Bron: ‹verwijzing› of Bron:<br/>‹verwijzing› | ‹onderwerp›. Een URL begint met<br/>https://github.com/Npuls-OKx/<br/>een pad is relatief, zonder .., en git ls-files kent het<br/>, slide ‹n› mag alleen na een deck in presentaties/src/ en n<br/>ligt tussen 1 en het aantal slides van dat deck. Een<br/>onderwerp staat, hoofdletterongevoelig, in de zichtbare<br/>tekst van de slide."]:::te
  FE9 --> TE10
  FE10["<b>FE-10</b><br/>De regel Herkomst: heeft de vorm Herkomst:<br/>‹deck›, slide ‹n›, met meer bronslides<br/>gescheiden door<br/>, of de vorm Herkomst: nieuw, ‹reden› met een<br/>reden van ten minste drie woorden. ‹deck› is<br/>260921_alignment_npuls_pijlers.md,<br/>261108_product_breakdown_en_projectopzet.md of<br/>261113_meekijksessie.md. ‹n› is de positie van<br/>de slide in dat deck volgens de splitsing uit<br/>FE-1, en niet het nummer in de markering: in<br/>261113_meekijksessie.md lopen die uiteen. Elk<br/>van de drie decks komt in het deck ten minste<br/>een keer voor als herkomst."]:::fe
  BE18 --> FE10
  TE11["<b>TE-11</b>, 1 tests<br/>Elke regel Herkomst: is Herkomst: nieuw, ‹reden› met ten<br/>minste drie woorden, of een of meer delen ‹deck›, slide ‹n›<br/>gescheiden door<br/>, met deck een van de drie brondecks en n tussen 1 en het<br/>aantal slides van dat deck volgens de splitsing van tel().<br/>Elk van de drie brondecks komt in het deck ten minste een<br/>keer voor."]:::te
  FE10 --> TE11
  BE19["<b>BE-19</b> Should<br/>Het deck gebruikt de bestaande platen,<br/>zoals productoverzicht-concept.png,<br/>zodat het beeld herkenbaar is voor wie<br/>de eerdere decks zag."]:::should
  AC7 --> BE19
  FE14["<b>FE-14</b><br/>Elke verwijzing src='/...' en url(/...) in het<br/>deck wijst naar een bestaand bestand onder<br/>presentaties/src/public/. Elke gebruikte<br/>/platen/‹naam› heeft in presentaties/platen.json<br/>een regel met kopie gelijk aan ‹naam› en een<br/>veld hash. De eerste zestien tekens van de<br/>sha256 van de kopie<br/>presentaties/src/public/platen/‹naam› zijn<br/>gelijk aan dat veld hash, zodat de kopie gelijk<br/>is aan de plaat die het manifest beschrijft.<br/>Ligt de bron van de plaat in Npuls-OKx/meta, dan<br/>geldt hetzelfde voor het bronbestand op pad in<br/>de commit."]:::fe
  BE19 --> FE14
  TE15["<b>TE-15</b>, 2 tests<br/>Elke src='/...' en url(/...) in het deck wijst naar een<br/>bestand onder presentaties/src/public/. Elke gebruikte<br/>/platen/‹naam› is het veld kopie van een regel in<br/>presentaties/platen.json met een veld hash. De eerste<br/>zestien tekens van sha256 over<br/>presentaties/src/public/platen/‹naam› zijn gelijk aan die<br/>hash, en bij een bron in Npuls-OKx/meta geldt dat ook voor<br/>het bestand op pad onder de wortel van de commit. Dit is de<br/>toets van hash_van() uit platen-inventariseren.py op de<br/>commit zelf, zonder de vaste werkmappen van dat script."]:::te
  FE14 --> TE15
  FE32["<b>FE-32</b><br/>Ten minste twee slides tonen een bestaande plaat<br/>uit presentaties/platen.json via ‹img<br/>src='/platen/‹kopie›'›. Op LAGEN of ROUTE staat<br/>product-breakdown.svg (manifestregel product-<br/>breakdown, versie 0.2.0), de opvolger van<br/>productoverzicht-concept.png uit het deck van 13<br/>november. Een plaat zonder manifestregel, zoals<br/>productoverzicht-concept.png, krijgt eerst een<br/>regel in het manifest voordat een slide haar<br/>toont."]:::fe
  BE19 --> FE32
  TE34["<b>TE-34</b>, 1 tests<br/>Ten minste twee slides hebben een ‹img<br/>src='/platen/‹kopie›'› met een kopie uit<br/>presentaties/platen.json<br/>LAGEN of ROUTE heeft ‹img src='/platen/product-<br/>breakdown.svg'›, en het manifest heeft precies een regel<br/>product-breakdown met kopie product-breakdown.svg en versie<br/>0.2.0."]:::te
  FE32 --> TE34
```

#### AC-8 Twee rollen

```mermaid
%%{init: {"flowchart": {"wrappingWidth": 600}}}%%
flowchart LR
  classDef ac fill:#1f3a5f,color:#ffffff,stroke:#1f3a5f,font-size:12px
  classDef must fill:#f4cccc,stroke:#990000,color:#1a1a1a,font-size:11px
  classDef should fill:#fce5cd,stroke:#b45f06,color:#1a1a1a,font-size:11px
  classDef could fill:#fff2cc,stroke:#bf9000,color:#1a1a1a,font-size:11px
  classDef wont fill:#eeeeee,stroke:#999999,stroke-dasharray:4 3,color:#555555,font-size:11px
  classDef fe fill:#d9ead3,stroke:#38761d,color:#1a1a1a,font-size:11px
  classDef te fill:#cfe2f3,stroke:#0b5394,color:#1a1a1a,font-size:11px
  AC8["<b>AC-8</b><br/>Twee rollen. Elke slide heeft een<br/>kernzin, sleutelwoorden en een<br/>beeld, en de sprekersnotitie heeft<br/>per slide een deel Pitch voor Hans<br/>en een deel Inhoud voor Niek."]:::ac
  BE20["<b>BE-20</b> Must<br/>Elke slide draagt een kernzin,<br/>sleutelwoorden en een beeld, zodat de<br/>architect de boodschap uit de slide<br/>haalt en de spreker het verhaal vertelt."]:::must
  AC8 --> BE20
  FE3["<b>FE-3</b><br/>TITEL draagt de Npuls-titelachtergrond (np-bg<br/>met /npuls/powerpoint_slides/Slide1.PNG), een<br/>‹h1› met de titel, direct daaronder de kernzin<br/>van het deck, en een regel met senior<br/>architecten, Leren Zonder Drempels en 16<br/>december 2026."]:::fe
  BE20 --> FE3
  TE4["<b>TE-4</b>, 1 tests<br/>TITEL bevat een element met klasse np-bg en<br/>url(/npuls/powerpoint_slides/Slide1.PNG), een ‹h1› met tekst<br/>de zichtbare tekst direct na de titel begint met de kernzin<br/>uit de notitie, en een bronregel van de slide bevat<br/>zichtbaar senior architecten, Leren Zonder Drempels en 16<br/>december 2026."]:::te
  FE3 --> TE4
  FE6["<b>FE-6</b><br/>De sprekersnotitie is het laatste HTML-<br/>commentaar van een slide, zoals Slidev haar<br/>leest<br/>elke slide heeft daarom naast de markering een<br/>tweede commentaar. De notitie heeft deze opbouw,<br/>elk element op een eigen regel en in deze<br/>volgorde: Kernzin: ‹zin›, Sleutelwoorden:<br/>‹woord›, ‹woord›, ..., de kop ### Pitch met ten<br/>minste een regel tekst, de kop ### Inhoud met<br/>ten minste een regel tekst, nul of meer regels<br/>Bron: ..., en als laatste precies een regel<br/>Herkomst: .... Elke kop komt per notitie precies<br/>een keer voor."]:::fe
  BE20 --> FE6
  TE7["<b>TE-7</b>, 3 tests<br/>Elke slide heeft ten minste twee HTML-commentaren<br/>het laatste is de notitie. Haar niet-lege regels zijn in<br/>volgorde: Kernzin:, Sleutelwoorden:, ### Pitch, ten minste<br/>een regel, ### Inhoud, ten minste een regel, nul of meer<br/>regels Bron:, en als laatste Herkomst:. Elk van Kernzin:,<br/>Sleutelwoorden:, ### Pitch, ### Inhoud en Herkomst: komt<br/>precies een keer voor."]:::te
  FE6 --> TE7
  FE11["<b>FE-11</b><br/>De tekst na Kernzin: telt hooguit vijftien<br/>woorden en staat letterlijk in de zichtbare<br/>tekst van de slide, na het samenvoegen van<br/>witruimte. Zichtbare tekst is de uitvoer van<br/>zichtbare_tekst() uit presentaties/tel-<br/>woorden.py. Op slides 2 tot en met 8 staat de<br/>kernzin in een element met de klasse np-<br/>bottomline<br/>op TITEL is het de regel onder de titel."]:::fe
  BE20 --> FE11
  TE12["<b>TE-12</b>, 1 tests<br/>De kernzin telt hooguit vijftien woorden en staat, na<br/>samenvoegen van witruimte, letterlijk in de zichtbare tekst<br/>van de slide<br/>op slides 2 tot en met 8 staat zij in de tekst van een<br/>element met klasse np-bottomline."]:::te
  FE11 --> TE12
  FE12["<b>FE-12</b><br/>De regel Sleutelwoorden: noemt drie tot en met<br/>vijf woorden of woordgroepen, gescheiden door<br/>komma's. Elk staat, hoofdletterongevoelig, in de<br/>zichtbare tekst van de slide of in een<br/>knooplabel van een mermaid-blok op die slide."]:::fe
  BE20 --> FE12
  TE13["<b>TE-13</b>, 1 tests<br/>Sleutelwoorden: bevat drie tot en met vijf door komma's<br/>gescheiden items<br/>elk staat hoofdletterongevoelig in de zichtbare tekst van de<br/>slide of in een knoop- of subgraphlabel van een mermaid-blok<br/>op die slide."]:::te
  FE12 --> TE13
  FE13["<b>FE-13</b><br/>Elke slide bevat ten minste een drager: een<br/>‹img› met een src onder /platen/, een mermaid-<br/>blok, een inline ‹svg›, een element met de<br/>klasse np-pipeline, of een pictogram<br/>‹carbon-...› of ‹mdi-...› met een woord ernaast.<br/>De achtergrond np-bg telt niet als drager."]:::fe
  BE20 --> FE13
  TE14["<b>TE-14</b>, 1 tests<br/>Elke slide bevat een ‹img› met src onder /platen/, een<br/>mermaid-blok, een ‹svg›, een element met klasse np-pipeline,<br/>of een ‹carbon-...›- of ‹mdi-...›-pictogram waarvan het<br/>ouderelement een woord bevat."]:::te
  FE13 --> TE14
  FE14["<b>FE-14</b><br/>Elke verwijzing src='/...' en url(/...) in het<br/>deck wijst naar een bestaand bestand onder<br/>presentaties/src/public/. Elke gebruikte<br/>/platen/‹naam› heeft in presentaties/platen.json<br/>een regel met kopie gelijk aan ‹naam› en een<br/>veld hash. De eerste zestien tekens van de<br/>sha256 van de kopie<br/>presentaties/src/public/platen/‹naam› zijn<br/>gelijk aan dat veld hash, zodat de kopie gelijk<br/>is aan de plaat die het manifest beschrijft.<br/>Ligt de bron van de plaat in Npuls-OKx/meta, dan<br/>geldt hetzelfde voor het bronbestand op pad in<br/>de commit."]:::fe
  BE20 --> FE14
  TE15["<b>TE-15</b>, 2 tests<br/>Elke src='/...' en url(/...) in het deck wijst naar een<br/>bestand onder presentaties/src/public/. Elke gebruikte<br/>/platen/‹naam› is het veld kopie van een regel in<br/>presentaties/platen.json met een veld hash. De eerste<br/>zestien tekens van sha256 over<br/>presentaties/src/public/platen/‹naam› zijn gelijk aan die<br/>hash, en bij een bron in Npuls-OKx/meta geldt dat ook voor<br/>het bestand op pad onder de wortel van de commit. Dit is de<br/>toets van hash_van() uit platen-inventariseren.py op de<br/>commit zelf, zonder de vaste werkmappen van dat script."]:::te
  FE14 --> TE15
  FE15["<b>FE-15</b><br/>python3 presentaties/tel-woorden.py<br/>presentaties/src/261216_senior_architecten.md<br/>eindigt met exitcode 0: geen slide boven zestig<br/>zichtbare woorden en geen slide boven twaalf<br/>coderegels. Het deck bevat geen em-dash (U+2014,<br/>&mdash<br/>, &#8212<br/>)."]:::fe
  BE20 --> FE15
  TE16["<b>TE-16</b>, 1 tests<br/>python3 presentaties/tel-woorden.py op het deck eindigt met<br/>exitcode 0, en het deck bevat geen U+2014, &mdash<br/>, &#8212<br/>of &#x2014<br/>."]:::te
  FE15 --> TE16
  BE21["<b>BE-21</b> Must<br/>De sprekersnotitie heeft per slide een<br/>deel Pitch voor Hans, zodat de<br/>projectleider het deck brengt zonder de<br/>inhoud zelf te reconstrueren."]:::must
  AC8 --> BE21
  BE21 --> FE6
  FE6 --> TE7
  FE7["<b>FE-7</b><br/>Het deel Pitch is gesproken tekst voor de<br/>projectleider: hooguit honderd woorden, zonder<br/>issuenummer (# direct gevolgd door cijfers),<br/>zonder bestandspad en zonder URL. Wat een<br/>onderbouwing vraagt, staat onder Inhoud."]:::fe
  BE21 --> FE7
  TE8["<b>TE-8</b>, 1 tests<br/>De regels onder ### Pitch tellen samen hooguit honderd<br/>woorden (een woord bevat ten minste een letter of cijfer) en<br/>bevatten geen # gevolgd door een cijfer, geen http://,<br/>https:// of www., en geen bestandspad (tekst met / tussen<br/>woordtekens of een woord met extensie .md, .json, .py, .svg,<br/>.png, .jpg, .pdf, .pptx, .yaml, .yml)."]:::te
  FE7 --> TE8
  BE22["<b>BE-22</b> Must<br/>De sprekersnotitie heeft per slide een<br/>deel Inhoud voor Niek, zodat de<br/>onderbouwing per slide klaarligt voor<br/>vragen uit de zaal."]:::must
  AC8 --> BE22
  BE22 --> FE6
  FE6 --> TE7
  FE8["<b>FE-8</b><br/>Het deel Inhoud is de onderbouwing voor vragen<br/>uit de zaal. Elk getal in de zichtbare tekst van<br/>de slide, behalve een volgnummer in een np-num,<br/>staat ook in het deel Inhoud, en een notitie met<br/>zo'n getal heeft ten minste een regel Bron:."]:::fe
  BE22 --> FE8
  TE9["<b>TE-9</b>, 1 tests<br/>Elk getal in de zichtbare tekst van een slide, na het<br/>weghalen van elementen met klasse np-num, staat ook als<br/>getal in de regels onder ### Inhoud<br/>een notitie van een slide met zo'n getal heeft ten minste<br/>een regel Bron:. Een getal is een reeks cijfers, eventueel<br/>met , of . en cijfers, niet direct na of voor een letter."]:::te
  FE8 --> TE9
  BE24["<b>BE-24</b> Could<br/>De pptx draagt de sprekersnotities,<br/>zodat Hans de delen Pitch en Inhoud in<br/>de presentatorweergave ziet."]:::could
  AC8 --> BE24
  FE35["<b>FE-35</b><br/>De pptx heeft per slide een notitiepagina<br/>(ppt/notesSlides/) met de tekst van de<br/>sprekersnotitie van dezelfde slide, met de<br/>koppen Pitch en Inhoud. De route via de pdf<br/>neemt geen notities mee<br/>./deck ‹naam› pptx voegt ze daarom na de<br/>omzetting toe, op volgorde van de slides, met<br/>testgevallen in tools/tests/. Een pakket dat<br/>daarvoor nodig is, komt in<br/>.devcontainer/requirements.txt."]:::fe
  BE24 --> FE35
```

#### AC-9 Levering

```mermaid
%%{init: {"flowchart": {"wrappingWidth": 600}}}%%
flowchart LR
  classDef ac fill:#1f3a5f,color:#ffffff,stroke:#1f3a5f,font-size:12px
  classDef must fill:#f4cccc,stroke:#990000,color:#1a1a1a,font-size:11px
  classDef should fill:#fce5cd,stroke:#b45f06,color:#1a1a1a,font-size:11px
  classDef could fill:#fff2cc,stroke:#bf9000,color:#1a1a1a,font-size:11px
  classDef wont fill:#eeeeee,stroke:#999999,stroke-dasharray:4 3,color:#555555,font-size:11px
  classDef fe fill:#d9ead3,stroke:#38761d,color:#1a1a1a,font-size:11px
  classDef te fill:#cfe2f3,stroke:#0b5394,color:#1a1a1a,font-size:11px
  AC9["<b>AC-9</b><br/>Levering. Een pdf en een pptx staan<br/>dinsdag 15 december 2026 in<br/>presentaties/export/."]:::ac
  BE23["<b>BE-23</b> Must<br/>Een pdf en een pptx van het deck staan<br/>dinsdag 15 december 2026 in<br/>presentaties/export/, een dag voor de<br/>presentatie, zodat Hans kan oefenen en<br/>het deck kan delen."]:::must
  AC9 --> BE23
  FE33["<b>FE-33</b><br/>./deck senior_architecten pdf en ./deck<br/>senior_architecten pptx schrijven presentaties/e<br/>xport/261216_senior_architecten/261216_senior_ar<br/>chitecten.pdf en presentaties/export/261216_seni<br/>or_architecten/261216_senior_architecten.pptx.<br/>Beide staan in git (git ls-files). De commit die<br/>een exportbestand het laatst toevoegde (git log<br/>--diff-filter=A) heeft een auteursdatum<br/>uiterlijk 15 december 2026 23:59:59 (+01:00)<br/>de auteursdatum blijft bij een rebase staan. De<br/>laatste commit op het bronbestand van het deck<br/>is een voorouder van of gelijk aan de laatste<br/>commit op elk exportbestand, zodat de export<br/>niet achterloopt op de bron. De pptx-route<br/>vraagt soffice, uit de Dockerfile van de dev-<br/>container."]:::fe
  BE23 --> FE33
  TE35["<b>TE-35</b>, 1 tests<br/>git ls-files kent presentaties/export/261216_senior_architec<br/>ten/261216_senior_architecten.pdf en .pptx. Voor elk heeft<br/>de commit die het bestand het laatst toevoegde (git log<br/>--diff-filter=A) een auteursdatum uiterlijk 2026-12-15<br/>23:59:59 +01:00. De laatste commit op het deck is een<br/>voorouder van of gelijk aan de laatste commit op dat bestand<br/>(git merge-base --is-ancestor)."]:::te
  FE33 --> TE35
  FE34["<b>FE-34</b><br/>De pdf telt acht pagina's en de pptx acht slides<br/>(ppt/slides/slide‹n›.xml). Pagina n en slide n<br/>bevatten de kop van slide n uit de bron, na het<br/>samenvoegen van witruimte. In de pptx staat die<br/>kop als bewerkbare tekst in ‹a:t›-elementen,<br/>zodat geen slide alleen een afbeelding is."]:::fe
  BE23 --> FE34
  TE36["<b>TE-36</b>, 2 tests<br/>De gecommitte pdf telt acht objecten /Type /Page, ook in met<br/>zlib gecomprimeerde stromen, en /Type /Pages telt niet mee."]:::te
  FE34 --> TE36
  TE37["<b>TE-37</b>, 2 tests<br/>De gecommitte pptx heeft precies de bestanden<br/>ppt/slides/slide1.xml tot en met slide8.xml<br/>de tekst van de ‹a:t›-elementen van slide n, samengevoegd en<br/>met NFKC genormaliseerd, bevat de kop van slide n uit het<br/>deck (de ‹h1› op TITEL, de regel #  op de andere slides)."]:::te
  FE34 --> TE37
  BE24["<b>BE-24</b> Could<br/>De pptx draagt de sprekersnotities,<br/>zodat Hans de delen Pitch en Inhoud in<br/>de presentatorweergave ziet."]:::could
  AC9 --> BE24
  FE35["<b>FE-35</b><br/>De pptx heeft per slide een notitiepagina<br/>(ppt/notesSlides/) met de tekst van de<br/>sprekersnotitie van dezelfde slide, met de<br/>koppen Pitch en Inhoud. De route via de pdf<br/>neemt geen notities mee<br/>./deck ‹naam› pptx voegt ze daarom na de<br/>omzetting toe, op volgorde van de slides, met<br/>testgevallen in tools/tests/. Een pakket dat<br/>daarvoor nodig is, komt in<br/>.devcontainer/requirements.txt."]:::fe
  BE24 --> FE35
```

<details>
<summary>Alle eisen met volle tekst</summary>

| Id | Prioriteit | Eis | Herleid naar | Maker |
|---|---|---|---|---|
| BE-1 | Must | De architect krijgt het verhaal in acht slides in een vaste volgorde: titel, inhoudsopgave, context en vijf inhoudsslides, zodat het past in de beschikbare tijd en de spreker de lijn vasthoudt. | AC-1 | business-analist |
| BE-2 | Must | De inhoudsopgave noemt de vijf inhoudsslides in de volgorde van het deck, zodat het publiek vooraf weet waar het verhaal naartoe gaat. | AC-1 | business-analist |
| BE-3 | Must | De contextslide geeft de vraag van de Verbinder Architectuur in eigen woorden: hoe OKx sector, domein, solution en implementatie met elkaar verbindt, zodat de architect zijn eigen vraag herkent als vertrekpunt. | AC-2 | business-analist |
| BE-4 | Must | De contextslide noemt het risico dat OKx alleen in de implementatielaag werkt terwijl de middenlaag ontbreekt, zodat het publiek ziet dat OKx dat risico onderkent. | AC-2 | business-analist |
| BE-5 | Must | Het deck citeert de mail van de Verbinder Architectuur nergens en noemt de afzender alleen bij zijn rol, omdat het repository meta openbaar is. | AC-2 | business-analist |
| BE-6 | Must | Elk product uit de product breakdown staat in een van de vier lagen (sector, domein, solution, implementatie), zodat de architect ziet welke producten van OKx de middenlaag vullen. | AC-3 | business-analist |
| BE-7 | Must | De route van leerroute naar specificatiedocument is als volgorde van producten te volgen, tot en met de koppelvlakspecificatie, zodat de architect ziet hoe een onderwijsscenario een afspraak tussen systemen wordt. | AC-3 | business-analist |
| BE-8 | Should | Het informatiemodel met zijn zeven begrippenfamilies staat in beeld als de herbruikbare schakel tussen de lagen, zodat de architect het herkent als het product dat ook buiten OKx bruikbaar is. | AC-3, AC-4 | business-analist |
| BE-9 | Must | Per initiatief (MORA met de Verbinder Architectuur, het Afsprakenstelsel leermiddelen, andere pijlers) staat welke begrippenfamilies uit het informatiemodel passen, zodat de architect de brede werking per initiatief kan wegen. | AC-4 | business-analist |
| BE-10 | Must | Elke bewering over een ander initiatief heeft een bron in de sprekersnotitie, zodat Niek haar bij een vraag uit de zaal kan onderbouwen. | AC-4 | business-analist |
| BE-11 | Should | De slide brede werking brengt de brede vraag als hypothese, met het Afsprakenstelsel leermiddelen (#591) als voorbeeld van een pijler die naar een gedeeld begrippenkader zoekt, zodat de architect de claim op haar waarde kan toetsen. | AC-4 | business-analist |
| BE-12 | Must | De slide werkwijze laat zien hoe OKx met agents en een poort werkt, van criteria tot aftekening, zodat de architect ziet dat de werkwijze opschaalt zonder dat de kwaliteit afhangt van een enkele persoon. | AC-5 | business-analist |
| BE-13 | Must | De slide werkwijze noemt ten minste een meetbaar feit uit de comment Nulmeting criterium 7 in #613, met dezelfde getallen, zodat het feit naloopbaar is. | AC-5 | business-analist |
| BE-14 | Should | Het feit uit #613 staat er als nulmeting, het vertrekpunt waarop de poort wordt gemeten, met de nameting als vervolg, zodat het deck de werking van de poort op het gemeten niveau houdt. | AC-5 | business-analist |
| BE-15 | Must | De laatste inhoudsslide noemt concreet wat OKx biedt: het informatiemodel, de route naar de koppelvlakspecificatie en de werkwijze, als bruikbaar voor de middenlaag. | AC-6 | business-analist |
| BE-16 | Must | De laatste inhoudsslide stelt de vraag aan de architecten in een vorm waarop ja of nee mogelijk is: OKx inzetten als verbinder van de middenlaag en het OKx-team laten opschalen. | AC-6 | business-analist |
| BE-17 | Could | De vraag om op te schalen verwijst naar de capaciteitsschatting tot eind Q1 2027 uit het deck van 8 november, zodat de architect ziet waar de vraag op rust. | AC-6 | business-analist |
| BE-18 | Must | De notitie per slide noemt het bronslide uit de decks van 21 september, 8 november of 13 november (#592), of de reden voor een nieuwe slide, zodat het deck aansluit op wat het publiek eerder zag. | AC-7 | business-analist |
| BE-19 | Should | Het deck gebruikt de bestaande platen, zoals productoverzicht-concept.png, zodat het beeld herkenbaar is voor wie de eerdere decks zag. | AC-3, AC-7 | business-analist |
| BE-20 | Must | Elke slide draagt een kernzin, sleutelwoorden en een beeld, zodat de architect de boodschap uit de slide haalt en de spreker het verhaal vertelt. | AC-8 | business-analist |
| BE-21 | Must | De sprekersnotitie heeft per slide een deel Pitch voor Hans, zodat de projectleider het deck brengt zonder de inhoud zelf te reconstrueren. | AC-8 | business-analist |
| BE-22 | Must | De sprekersnotitie heeft per slide een deel Inhoud voor Niek, zodat de onderbouwing per slide klaarligt voor vragen uit de zaal. | AC-8 | business-analist |
| BE-23 | Must | Een pdf en een pptx van het deck staan dinsdag 15 december 2026 in presentaties/export/, een dag voor de presentatie, zodat Hans kan oefenen en het deck kan delen. | AC-9 | business-analist |
| BE-24 | Could | De pptx draagt de sprekersnotities, zodat Hans de delen Pitch en Inhoud in de presentatorweergave ziet. | AC-8, AC-9 | business-analist |
| BE-25 | Won't | Het deck brengt een nieuwe versie van de hoofdplaat of het informatiemodel uit. Reden: het deck gebruikt de bestaande exports; een nieuwe plaatversie volgt de route uit het versiemanifest en raakt het ArchiMate-model, buiten dit issue. | AC-3 | business-analist |
| BE-26 | Won't | Het deck bevat een besluitvoorstel of ADR over de rol van OKx in de middenlaag. Reden: het besluit ligt bij de architecten en het programma; een ADR volgt na een ja, in Npuls-OKx/Public. | AC-6 | business-analist |
| BE-27 | Won't | Het deck werkt de begrippen van andere initiatieven per begrip uit tegen het informatiemodel. Reden: het deck toont de passing per begrippenfamilie; een uitwerking per begrip is een eigen issue na een ja. | AC-4 | business-analist |
| FE-1 |  | Het deck staat in `presentaties/src/261216_senior_architecten.md`. Na de deckkop (frontmatter) splitst de regel `\n---\n` het bestand in slides, zoals `tel()` in `presentaties/tel-woorden.py` doet; dat levert precies acht slides op. Binnen een slide staat geen regel `---` en geen slide heeft een eigen kop met `layout`, zodat deze telling gelijk is aan die van Slidev. Er is geen afsluitslide. De deckkop heeft de sleutels van de brondecks (`theme`, `title`, `info`, `author`, `colorSchema`, `transition`, `mdc`, `fonts`). | BE-1 | architect |
| FE-2 |  | De eerste niet-lege regel van elke slide is een markering `<!-- <n>. <LABEL> -->`, met n van 1 tot en met 8 in oplopende volgorde en de labels `TITEL`, `INHOUDSOPGAVE`, `CONTEXT`, `LAGEN`, `ROUTE`, `BREDE WERKING`, `WERKWIJZE` en `VRAAG`. De eisen hieronder wijzen een slide met dit label aan. | BE-1 | architect |
| FE-3 |  | TITEL draagt de Npuls-titelachtergrond (`np-bg` met `/npuls/powerpoint_slides/Slide1.PNG`), een `<h1>` met de titel, direct daaronder de kernzin van het deck, en een regel met `senior architecten`, `Leren Zonder Drempels` en `16 december 2026`. | BE-1, BE-20 | architect |
| FE-4 |  | Slides 2 tot en met 8 hebben elk precies een kop van niveau 1: een regel die begint met `# `. De koppen zijn uniek binnen het deck. | BE-2 | architect |
| FE-5 |  | De zichtbare tekst van INHOUDSOPGAVE bevat de koppen van LAGEN, ROUTE, BREDE WERKING, WERKWIJZE en VRAAG letterlijk en in die volgorde (oplopende positie in de tekst), elk met een volgnummer 1 tot en met 5 in een element met de klasse `np-num`. Andere slidekoppen staan er niet in. | BE-2 | architect |
| FE-6 |  | De sprekersnotitie is het laatste HTML-commentaar van een slide, zoals Slidev haar leest; elke slide heeft daarom naast de markering een tweede commentaar. De notitie heeft deze opbouw, elk element op een eigen regel en in deze volgorde: `Kernzin: <zin>`, `Sleutelwoorden: <woord>, <woord>, ...`, de kop `### Pitch` met ten minste een regel tekst, de kop `### Inhoud` met ten minste een regel tekst, nul of meer regels `Bron: ...`, en als laatste precies een regel `Herkomst: ...`. Elke kop komt per notitie precies een keer voor. | BE-21, BE-22, BE-20 | architect |
| FE-7 |  | Het deel Pitch is gesproken tekst voor de projectleider: hooguit honderd woorden, zonder issuenummer (`#` direct gevolgd door cijfers), zonder bestandspad en zonder URL. Wat een onderbouwing vraagt, staat onder Inhoud. | BE-21 | architect |
| FE-8 |  | Het deel Inhoud is de onderbouwing voor vragen uit de zaal. Elk getal in de zichtbare tekst van de slide, behalve een volgnummer in een `np-num`, staat ook in het deel Inhoud, en een notitie met zo'n getal heeft ten minste een regel `Bron:`. | BE-22, BE-10 | architect |
| FE-9 |  | Een regel `Bron:` heeft de vorm `Bron: <verwijzing>` of `Bron: <verwijzing> \| <onderwerp>`. Een verwijzing is een pad vanaf de wortel van meta dat in de commit bestaat, bij een deck in `presentaties/src/` eventueel gevolgd door `, slide <n>` met n hooguit het aantal slides van dat deck volgens de splitsing uit FE-1, of een URL die begint met `https://github.com/Npuls-OKx/`. Een onderwerp is een label dat zichtbaar op de slide staat. | BE-10, BE-13, BE-17, BE-18 | architect |
| FE-10 |  | De regel `Herkomst:` heeft de vorm `Herkomst: <deck>, slide <n>`, met meer bronslides gescheiden door `; `, of de vorm `Herkomst: nieuw, <reden>` met een reden van ten minste drie woorden. `<deck>` is `260921_alignment_npuls_pijlers.md`, `261108_product_breakdown_en_projectopzet.md` of `261113_meekijksessie.md`. `<n>` is de positie van de slide in dat deck volgens de splitsing uit FE-1, en niet het nummer in de markering: in `261113_meekijksessie.md` lopen die uiteen. Elk van de drie decks komt in het deck ten minste een keer voor als herkomst. | BE-18 | architect |
| FE-11 |  | De tekst na `Kernzin:` telt hooguit vijftien woorden en staat letterlijk in de zichtbare tekst van de slide, na het samenvoegen van witruimte. Zichtbare tekst is de uitvoer van `zichtbare_tekst()` uit `presentaties/tel-woorden.py`. Op slides 2 tot en met 8 staat de kernzin in een element met de klasse `np-bottomline`; op TITEL is het de regel onder de titel. | BE-20 | architect |
| FE-12 |  | De regel `Sleutelwoorden:` noemt drie tot en met vijf woorden of woordgroepen, gescheiden door komma's. Elk staat, hoofdletterongevoelig, in de zichtbare tekst van de slide of in een knooplabel van een mermaid-blok op die slide. | BE-20 | architect |
| FE-13 |  | Elke slide bevat ten minste een drager: een `<img>` met een `src` onder `/platen/`, een mermaid-blok, een inline `<svg>`, een element met de klasse `np-pipeline`, of een pictogram `<carbon-...>` of `<mdi-...>` met een woord ernaast. De achtergrond `np-bg` telt niet als drager. | BE-20 | architect |
| FE-14 |  | Elke verwijzing `src="/..."` en `url(/...)` in het deck wijst naar een bestaand bestand onder `presentaties/src/public/`. Elke gebruikte `/platen/<naam>` heeft in `presentaties/platen.json` een regel met `kopie` gelijk aan `<naam>` en een veld `hash`. De eerste zestien tekens van de sha256 van de kopie `presentaties/src/public/platen/<naam>` zijn gelijk aan dat veld `hash`, zodat de kopie gelijk is aan de plaat die het manifest beschrijft. Ligt de bron van de plaat in `Npuls-OKx/meta`, dan geldt hetzelfde voor het bronbestand op `pad` in de commit. | BE-20, BE-19 | architect |
| FE-15 |  | `python3 presentaties/tel-woorden.py presentaties/src/261216_senior_architecten.md` eindigt met exitcode 0: geen slide boven zestig zichtbare woorden en geen slide boven twaalf coderegels. Het deck bevat geen em-dash (U+2014, `&mdash;`, `&#8212;`). | BE-20, BE-1 | architect |
| FE-16 |  | De zichtbare tekst van CONTEXT noemt `Verbinder Architectuur` en de vier lagen `sector`, `domein`, `solution` en `implementatie`, van boven naar beneden in die volgorde, als trap: een rij per laag met een `np-num` en oplopende inspringing. De kernzin van CONTEXT bevat `verbinden` of `verbindt`. | BE-3 | architect |
| FE-17 |  | In de trap op CONTEXT dragen domein en solution samen het label `middenlaag`. De zichtbare tekst noemt het risico in steekwoorden waarin `implementatie` en `middenlaag` voorkomen, en de kernzin of een sleutelwoord van CONTEXT bevat `middenlaag`. | BE-4 | architect |
| FE-18 |  | Het deck bevat geen citaat: geen regel die begint met `>`, geen `<blockquote>`, en op CONTEXT en in haar notitie geen tekst tussen aanhalingstekens. De afzender van de mail staat er alleen als `Verbinder Architectuur`. Het deck bevat geen e-mailadres. De pull request voegt geen mail toe: geen `.eml`, geen `.msg` en geen afschrift in een ander bestand. | BE-5 | architect |
| FE-19 |  | LAGEN bevat een mermaid-blok `flowchart TB` met precies vier subgraphs, in deze volgorde en met deze labels: `Sector`, `Domein`, `Solution`, `Implementatie`. De productset is de 25 blokken met een vlaklabel in `architecture/product-breakdown/img/product-breakdown-v0.2.0.svg`: Releasebeheer, Backlog, Roadmap, Leerroute scenario, Begrippenlijst, ArchiMate-model OKx, Architectuurprincipes, Leerroute scenario uitwerking, Informatiemodel OKx, Applicatiediensten, Logisch gegevensmodel, Interactieketens, Architectuurbesluiten, Uitgangspunten, Auth-standaard, Interacties, Operaties, JSON-schema's, Applicatiecomponenten, Koppelvlakdiensten, Interactiepatronen, Koppelvlakspecificaties, OEAPI-profielen, Conformiteitstesten en Adoptiedocumenten. Elk van die 25 staat precies een keer als knooplabel in het blok, binnen precies een subgraph. Een extra knoop, zoals MORA, staat alleen in `Sector` of `Implementatie`. | BE-6 | architect |
| FE-20 |  | De vier lagen op LAGEN volgen de sectorketen in `project/sectorketen-viewpoint.md`: `Sector` is laag 4 (MORA en MOSA), `Domein` en `Solution` vormen samen de middenlaag in laag 6 (solutionarchitectuur), en `Implementatie` is laag 7. De splitsing van laag 6 in `Domein` en `Solution` volgt de vlakken van de product breakdown in `architecture/product-breakdown/README.md`. `Sector` toont MORA als kader waar OKx aan bijdraagt. Welk product in welke laag staat, legt de opdrachtgever vast in een comment onder #620; LAGEN volgt dat besluit. Het deel Inhoud van de notitie noemt `laag 4`, `laag 6` en `laag 7`, en de notitie heeft de regels `Bron: project/sectorketen-viewpoint.md`, `Bron: architecture/product-breakdown/README.md` en een regel `Bron:` met een URL die begint met `https://github.com/Npuls-OKx/meta/issues/620#issuecomment-`. | BE-6 | architect |
| FE-21 |  | ROUTE bevat een `np-pipeline` met vijf `np-step`-elementen en een `np-arrow` tussen elk paar, in de volgorde van de product breakdown. Het eerste `<strong>`-element van stap i heeft precies deze tekst: `Leerroutes en persona's`, `Leerroute scenario`, `Leerroute scenario uitwerking`, `Interactieketens`, `Koppelvlakspecificaties`. Stap 1 draagt het label `Kader`: invoer uit laag 2 van de sectorketen (business architectuur), en het deel Inhoud van de notitie noemt `laag 2`. Stap 2 tot en met 5 dragen als label de naam van de subgraph waarin dat product op LAGEN staat. Het informatiemodel staat buiten de pijplijn, als bouwsteen die de uitwerking gebruikt (zie FE-22). De notitie heeft `Bron: architecture/product-breakdown/README.md`. | BE-7 | architect |
| FE-22 |  | Op ROUTE staat Informatiemodel OKx buiten de `np-pipeline`, als een `np-card` met de klasse `accent-orange`, met als eerste `<strong>`-tekst `Informatiemodel OKx`, het woord `herbruikbaar` en de tekst `gebruikt in Leerroute scenario uitwerking`. Geen ander element op ROUTE draagt `accent-orange`. BREDE WERKING noemt de zeven begrippenfamilies letterlijk en in deze volgorde: kwalificatiekader, onderwijskundig kader instelling, onderwijsspecificatie, onderwijsaanbod, onderwijsverbintenis, onderwijsresultaat, resultaatstructuur. De notitie van BREDE WERKING heeft `Bron: architecture/model/informatiemodel/informatiemodel.md`. | BE-8 | architect |
| FE-23 |  | BREDE WERKING bevat een `<table>` met een kolom per begrippenfamilie (de zeven namen uit FE-22 als kolomkop, in die volgorde) en een rij per initiatief; de eerste cel van een rij is het label van het initiatief. Er zijn ten minste drie rijen: `MORA en Verbinder Architectuur`, `Afsprakenstelsel leermiddelen`, en ten minste een rij met de naam van een andere Npuls-pijler of voorziening; het label `andere pijlers` telt daarvoor niet. Een passende familie staat in haar cel als `<carbon-checkmark />`; een lege cel is geen passing. Elke rij heeft ten minste een vinkje. | BE-9 | architect |
| FE-24 |  | In de notitie van BREDE WERKING heeft elke rij van de tabel ten minste een regel `Bron: <verwijzing> \| <label>`, met `<label>` gelijk aan de eerste cel van die rij. Het deel Inhoud noemt per rij de passende families met dezelfde namen als de kolomkoppen. | BE-10 | architect |
| FE-25 |  | De zichtbare tekst van BREDE WERKING bevat het woord `hypothese`. De notitie heeft `Bron: https://github.com/Npuls-OKx/meta/issues/591 \| Afsprakenstelsel leermiddelen`. | BE-11 | architect |
| FE-26 |  | WERKWIJZE bevat een `np-pipeline` waarvan de stappen in deze volgorde noemen: Criteria, Plan, Tegenlezing, Uitwerking, Review, Aftekening. De stap Criteria draagt het woord `akkoord`, de stap Tegenlezing de woorden `groen licht`: de twee stopmomenten bij de opdrachtgever. De zichtbare tekst bevat `agent` en `poort`, en de agents staan er met het pictogram `carbon-machine-learning-model`. De notitie heeft `Bron: .agents/skills/okx-product-flow/SKILL.md`. | BE-12 | architect |
| FE-27 |  | WERKWIJZE toont in een element met de klasse `np-big-number` ten minste een feit uit de tabel Totalen van de comment Nulmeting criterium 7, met het getal en de maat zoals daar. Vaststellingen, zonder label: 20 pull requests; 129 acceptatiecriteria; 52 reviewbevindingen. Tellingen waarin volgens de comment een oordeel zit (kolom Oordeel en `oordelen.json`) mogen er alleen staan met het woord `inschatting` in hetzelfde ouderelement: 44 (34%) criteria met een testgeval; 62 (48%) criteria met een testgeval of alleen een controlescript; 15 van 20 pull requests met minstens een criterium met testgeval; 36 (69%) bevindingen die een testgeval had kunnen vangen. Ten minste een getoond feit is een vaststelling. Elk getal in een `np-big-number` op WERKWIJZE komt uit deze lijsten. De notitie heeft `Bron: https://github.com/Npuls-OKx/meta/issues/613#issuecomment-7702805954 \| nulmeting`. | BE-13 | architect |
| FE-28 |  | Bij het feit op WERKWIJZE staat het label `nulmeting` met de omvang uit de comment: twintig pull requests van 11 november tot en met 9 december 2026. De zichtbare tekst van WERKWIJZE bevat ook `nameting`, als de herhaling na twintig pull requests onder de poort. | BE-14 | architect |
| FE-29 |  | VRAAG bevat onder het label `OKx biedt` drie kaarten (`np-card`) met in de titel, in deze volgorde, `informatiemodel`, `koppelvlakspecificatie` en `werkwijze` (hoofdletterongevoelig). De zichtbare tekst van VRAAG bevat `middenlaag`. | BE-15 | architect |
| FE-30 |  | VRAAG bevat een `<dl class="np-besluit">` met de termen `Besluit nodig op` en `Door`. Onder `Besluit nodig op` staan precies twee genummerde vragen die elk eindigen op een vraagteken en niet beginnen met een vraagwoord (wat, welke, hoe, waarom, wanneer, wie, waar), zodat ja of nee het antwoord is. De eerste vraag bevat `verbinder` en `middenlaag`, de tweede `opschalen`. Onder `Door` staat `senior architecten`. De zichtbare tekst van het deck bevat de woorden `u`, `je` en `jullie` niet. | BE-16 | architect |
| FE-31 |  | Noemt VRAAG een capaciteitsgetal, dan staat dat getal letterlijk in slide 7 of 8 van `261108_product_breakdown_en_projectopzet.md`, zoals `4,9–6,9` of `2,8` met het streepje uit de bron. De zichtbare tekst bevat dan `eind Q1 2027`, en de notitie heeft `Bron: presentaties/src/261108_product_breakdown_en_projectopzet.md, slide 7 \| capaciteit`. | BE-17 | architect |
| FE-32 |  | Ten minste twee slides tonen een bestaande plaat uit `presentaties/platen.json` via `<img src="/platen/<kopie>">`. Op LAGEN of ROUTE staat `product-breakdown.svg` (manifestregel `product-breakdown`, versie 0.2.0), de opvolger van `productoverzicht-concept.png` uit het deck van 13 november. Een plaat zonder manifestregel, zoals `productoverzicht-concept.png`, krijgt eerst een regel in het manifest voordat een slide haar toont. | BE-19 | architect |
| FE-33 |  | `./deck senior_architecten pdf` en `./deck senior_architecten pptx` schrijven `presentaties/export/261216_senior_architecten/261216_senior_architecten.pdf` en `presentaties/export/261216_senior_architecten/261216_senior_architecten.pptx`. Beide staan in git (`git ls-files`). De commit die een exportbestand het laatst toevoegde (`git log --diff-filter=A`) heeft een auteursdatum uiterlijk 15 december 2026 23:59:59 (+01:00); de auteursdatum blijft bij een rebase staan. De laatste commit op het bronbestand van het deck is een voorouder van of gelijk aan de laatste commit op elk exportbestand, zodat de export niet achterloopt op de bron. De pptx-route vraagt `soffice`, uit de `Dockerfile` van de dev-container. | BE-23 | architect |
| FE-34 |  | De pdf telt acht pagina's en de pptx acht slides (`ppt/slides/slide<n>.xml`). Pagina n en slide n bevatten de kop van slide n uit de bron, na het samenvoegen van witruimte. In de pptx staat die kop als bewerkbare tekst in `<a:t>`-elementen, zodat geen slide alleen een afbeelding is. | BE-23 | architect |
| FE-35 |  | De pptx heeft per slide een notitiepagina (`ppt/notesSlides/`) met de tekst van de sprekersnotitie van dezelfde slide, met de koppen Pitch en Inhoud. De route via de pdf neemt geen notities mee; `./deck <naam> pptx` voegt ze daarom na de omzetting toe, op volgorde van de slides, met testgevallen in `tools/tests/`. Een pakket dat daarvoor nodig is, komt in `.devcontainer/requirements.txt`. | BE-24 | architect |
| FE-36 | Won't | De bouwstraat van dit deck exporteert een nieuwe versie van de hoofdplaat of het informatiemodel met `tools/scripts/exporteer-archimate-platen.py`, legt die vast in `architecture/model/bron/versiemanifest.json` en wijzigt daarvoor een bestand onder `architecture/model/`. | BE-25 | architect |
| FE-37 | Won't | Het deck of zijn notities bevatten een besluitvoorstel in ADR-vorm, met de koppen Context, Besluit en Gevolgen, of het werk voegt een ADR toe onder `Referentiemateriaal/adr`. | BE-26 | architect |
| FE-38 | Won't | De tabel op BREDE WERKING heeft naast de zeven begrippenfamilies een kolom of rij per afzonderlijk begrip of objecttype uit de begrippenlijst. | BE-27 | architect |
| TE-1 |  | `presentaties/src/261216_senior_architecten.md` splitst na de deckkop met `\n---\n` in precies acht slides; geen slide bevat een regel `---` of een regel die begint met `layout:`. | FE-1 | test engineer |
| TE-2 |  | Het deck begint met een deckkop (`---`) die ten minste de sleutels `theme`, `title`, `info`, `author`, `colorSchema`, `transition`, `mdc` en `fonts` bevat. | FE-1 | test engineer |
| TE-3 |  | De eerste niet-lege regel van slide n is `<!-- n. LABEL -->`, met n van 1 tot en met 8 en de labels `TITEL`, `INHOUDSOPGAVE`, `CONTEXT`, `LAGEN`, `ROUTE`, `BREDE WERKING`, `WERKWIJZE`, `VRAAG` in die volgorde. | FE-2 | test engineer |
| TE-4 |  | TITEL bevat een element met klasse `np-bg` en `url(/npuls/powerpoint_slides/Slide1.PNG)`, een `<h1>` met tekst; de zichtbare tekst direct na de titel begint met de kernzin uit de notitie, en een bronregel van de slide bevat zichtbaar `senior architecten`, `Leren Zonder Drempels` en `16 december 2026`. | FE-3 | test engineer |
| TE-5 |  | Slides 2 tot en met 8 hebben buiten notities en codeblokken elk precies een regel die begint met `# `; de zeven koppen zijn onderling verschillend. | FE-4 | test engineer |
| TE-6 |  | De zichtbare tekst van INHOUDSOPGAVE, zonder haar eigen kop, bevat de koppen van slides 4 tot en met 8 letterlijk en op oplopende positie; de `np-num`-elementen bevatten in volgorde 1, 2, 3, 4, 5; de kop van TITEL en van CONTEXT staan er niet in. | FE-5 | test engineer |
| TE-7 |  | Elke slide heeft ten minste twee HTML-commentaren; het laatste is de notitie. Haar niet-lege regels zijn in volgorde: `Kernzin:`, `Sleutelwoorden:`, `### Pitch`, ten minste een regel, `### Inhoud`, ten minste een regel, nul of meer regels `Bron:`, en als laatste `Herkomst:`. Elk van `Kernzin:`, `Sleutelwoorden:`, `### Pitch`, `### Inhoud` en `Herkomst:` komt precies een keer voor. | FE-6 | test engineer |
| TE-8 |  | De regels onder `### Pitch` tellen samen hooguit honderd woorden (een woord bevat ten minste een letter of cijfer) en bevatten geen `#` gevolgd door een cijfer, geen `http://`, `https://` of `www.`, en geen bestandspad (tekst met `/` tussen woordtekens of een woord met extensie `.md`, `.json`, `.py`, `.svg`, `.png`, `.jpg`, `.pdf`, `.pptx`, `.yaml`, `.yml`). | FE-7 | test engineer |
| TE-9 |  | Elk getal in de zichtbare tekst van een slide, na het weghalen van elementen met klasse `np-num`, staat ook als getal in de regels onder `### Inhoud`; een notitie van een slide met zo'n getal heeft ten minste een regel `Bron:`. Een getal is een reeks cijfers, eventueel met `,` of `.` en cijfers, niet direct na of voor een letter. | FE-8 | test engineer |
| TE-10 |  | Elke regel `Bron:` past op `Bron: <verwijzing>` of `Bron: <verwijzing> \| <onderwerp>`. Een URL begint met `https://github.com/Npuls-OKx/`; een pad is relatief, zonder `..`, en `git ls-files` kent het; `, slide <n>` mag alleen na een deck in `presentaties/src/` en n ligt tussen 1 en het aantal slides van dat deck. Een onderwerp staat, hoofdletterongevoelig, in de zichtbare tekst van de slide. | FE-9 | test engineer |
| TE-11 |  | Elke regel `Herkomst:` is `Herkomst: nieuw, <reden>` met ten minste drie woorden, of een of meer delen `<deck>, slide <n>` gescheiden door `; `, met deck een van de drie brondecks en n tussen 1 en het aantal slides van dat deck volgens de splitsing van `tel()`. Elk van de drie brondecks komt in het deck ten minste een keer voor. | FE-10 | test engineer |
| TE-12 |  | De kernzin telt hooguit vijftien woorden en staat, na samenvoegen van witruimte, letterlijk in de zichtbare tekst van de slide; op slides 2 tot en met 8 staat zij in de tekst van een element met klasse `np-bottomline`. | FE-11 | test engineer |
| TE-13 |  | `Sleutelwoorden:` bevat drie tot en met vijf door komma's gescheiden items; elk staat hoofdletterongevoelig in de zichtbare tekst van de slide of in een knoop- of subgraphlabel van een mermaid-blok op die slide. | FE-12 | test engineer |
| TE-14 |  | Elke slide bevat een `<img>` met `src` onder `/platen/`, een mermaid-blok, een `<svg>`, een element met klasse `np-pipeline`, of een `<carbon-...>`- of `<mdi-...>`-pictogram waarvan het ouderelement een woord bevat. | FE-13 | test engineer |
| TE-15 |  | Elke `src="/..."` en `url(/...)` in het deck wijst naar een bestand onder `presentaties/src/public/`. Elke gebruikte `/platen/<naam>` is het veld `kopie` van een regel in `presentaties/platen.json` met een veld `hash`. De eerste zestien tekens van sha256 over `presentaties/src/public/platen/<naam>` zijn gelijk aan die `hash`, en bij een bron in `Npuls-OKx/meta` geldt dat ook voor het bestand op `pad` onder de wortel van de commit. Dit is de toets van `hash_van()` uit `platen-inventariseren.py` op de commit zelf, zonder de vaste werkmappen van dat script. | FE-14 | test engineer |
| TE-16 |  | `python3 presentaties/tel-woorden.py` op het deck eindigt met exitcode 0, en het deck bevat geen U+2014, `&mdash;`, `&#8212;` of `&#x2014;`. | FE-15 | test engineer |
| TE-17 |  | De zichtbare tekst van CONTEXT bevat `Verbinder Architectuur`. Per laag sector, domein, solution, implementatie is er een rij: het kleinste element dat een `np-num` en het woord van de laag bevat. De rijen staan in die volgorde in het document. De `margin-left` plus `padding-left` uit het inline `style`-attribuut van de rij zelf (px, of rem en em maal 16; een stylesheet telt niet) loopt strikt op. De kernzin bevat `verbinden` of `verbindt`. | FE-16 | test engineer |
| TE-18 |  | Op CONTEXT bevat een element met het woord `middenlaag` de rijen domein en solution en niet de rijen sector en implementatie; een element buiten de rijen bevat zowel `implementatie` als `middenlaag`; de kernzin of een sleutelwoord bevat `middenlaag`. | FE-17 | test engineer |
| TE-19 |  | Het deck bevat buiten codeblokken geen regel die begint met `>`, geen `<blockquote`, en geen e-mailadres; de zichtbare tekst en de notitie van CONTEXT bevatten geen tekst tussen rechte of typografische aanhalingstekens; `git ls-files` kent geen bestand `*.eml` of `*.msg`. | FE-18 | test engineer |
| TE-20 |  | LAGEN bevat precies een mermaid-flowchart, met kopregel `flowchart TB` en precies vier niet-geneste subgraphs met in volgorde de labels `Sector`, `Domein`, `Solution`, `Implementatie`. Elk van de 25 producten uit FE-19 is precies een keer een knooplabel (de eerste regel van het label), binnen een van die vier subgraphs. Een knoop met een ander label staat in `Sector` of `Implementatie`. Welke laag een product krijgt, toetst deze eis niet; dat legt het bouwpakket vast. | FE-19 | test engineer |
| TE-21 |  | Elk van de 25 producten uit FE-19 staat letterlijk in de samengevoegde `<text>`-inhoud van `architecture/product-breakdown/img/product-breakdown-v0.2.0.svg`. | FE-19 | test engineer |
| TE-22 |  | Op LAGEN staat een knoop met een label dat begint met `MORA` in de subgraph `Sector`. De regels onder `### Inhoud` noemen `laag 4`, `laag 6` en `laag 7`. De notitie heeft de regels `Bron: project/sectorketen-viewpoint.md` en `Bron: architecture/product-breakdown/README.md`, en een regel die begint met `Bron: https://github.com/Npuls-OKx/meta/issues/620#issuecomment-`. | FE-20 | test engineer |
| TE-23 |  | ROUTE bevat een `np-pipeline` met in documentvolgorde vijf `np-step` en een `np-arrow` tussen elk paar. De tekst van het eerste `<strong>` in stap i is exact `Leerroutes en persona's`, `Leerroute scenario`, `Leerroute scenario uitwerking`, `Interactieketens`, `Koppelvlakspecificaties`. Van de woorden `Kader`, `Sector`, `Domein`, `Solution`, `Implementatie` draagt stap 1 alleen `Kader`, en stap 2 tot en met 5 alleen de naam van de subgraph waarin hun product op LAGEN staat. De regels onder `### Inhoud` noemen `laag 2`, en de notitie heeft `Bron: architecture/product-breakdown/README.md`. | FE-21 | test engineer |
| TE-24 |  | Op ROUTE draagt precies een element de klasse `accent-orange`. Dat element heeft ook de klasse `np-card` en staat buiten elke `np-pipeline`. De tekst van zijn eerste `<strong>` is exact `Informatiemodel OKx`, en het bevat het woord `herbruikbaar` en de tekst `gebruikt in Leerroute scenario uitwerking`. De zichtbare tekst van BREDE WERKING bevat de zeven begrippenfamilies in de volgorde van FE-22, en haar notitie heeft `Bron: architecture/model/informatiemodel/informatiemodel.md`. | FE-22 | test engineer |
| TE-25 |  | BREDE WERKING bevat een `<table>`. De eerste rij heeft acht cellen, waarvan de laatste zeven hoofdletterongevoelig de families in volgorde zijn; elke volgende rij heeft acht cellen. Er zijn rijen met eerste cel `MORA en Verbinder Architectuur` en `Afsprakenstelsel leermiddelen`, en ten minste een rij met een andere niet-lege eerste cel dan die twee en `andere pijlers`. Elke rij heeft ten minste een cel met `<carbon-checkmark />`. | FE-23 | test engineer |
| TE-26 |  | Voor elke rij van de tabel heeft de notitie van BREDE WERKING een regel `Bron: <verwijzing> \| <label>` met label gelijk aan de eerste cel, en onder `### Inhoud` een regel die het label en de namen van alle aangevinkte families van die rij bevat. | FE-24 | test engineer |
| TE-27 |  | De zichtbare tekst van BREDE WERKING bevat het woord `hypothese`, en de notitie heeft de regel `Bron: https://github.com/Npuls-OKx/meta/issues/591 \| Afsprakenstelsel leermiddelen`. | FE-25 | test engineer |
| TE-28 |  | WERKWIJZE bevat een `np-pipeline` met precies zes `np-step` die in volgorde Criteria, Plan, Tegenlezing, Uitwerking, Review en Aftekening noemen; de stap Criteria bevat `akkoord`, de stap Tegenlezing `groen licht`. De zichtbare tekst bevat `agent` en `poort`, de slide bevat `<carbon-machine-learning-model`, en de notitie heeft `Bron: .agents/skills/okx-product-flow/SKILL.md`. | FE-26 | test engineer |
| TE-29 |  | WERKWIJZE heeft ten minste een element met klasse `np-big-number`. Voor elk zo'n element geldt: van de zeven maten uit FE-27 staat er ten minste een in de tekst van het ouderelement, en de langste daarvan bepaalt het feit. Het element bevat het hoofdgetal van dat feit (20, 129, 52, 44, 62, 15 of 36) en alleen getallen van dat feit. Is het feit een telling met oordeel (44, 62, 15 of 36), dan staat het woord `inschatting` in het ouderelement. Ten minste een getoond feit is een vaststelling (20, 129 of 52). De notitie heeft `Bron: https://github.com/Npuls-OKx/meta/issues/613#issuecomment-7702805954 \| nulmeting`. | FE-27 | test engineer |
| TE-30 |  | De zichtbare tekst van WERKWIJZE bevat hoofdletterongevoelig `nulmeting`, `nameting`, `20 pull requests` of `twintig pull requests`, `11 november` en `9 december 2026`. | FE-28 | test engineer |
| TE-31 |  | De zichtbare tekst van VRAAG bevat `OKx biedt` en het woord `middenlaag`; VRAAG heeft precies drie elementen met klasse `np-card`, waarvan de eerste tekst in volgorde `informatiemodel`, `koppelvlakspecificatie` en `werkwijze` bevat. | FE-29 | test engineer |
| TE-32 |  | VRAAG bevat een `<dl class="np-besluit">` met `dt` `Besluit nodig op` en `Door`. Onder `Besluit nodig op` staan precies twee vragen, als `<li>` of als genummerde regels; elke vraag eindigt op `?` en begint niet met wat, welke, hoe, waarom, wanneer, wie of waar. De eerste bevat `verbinder` en `middenlaag`, de tweede `opschalen`; de `dd` bij `Door` bevat `senior architecten`. | FE-30 | test engineer |
| TE-33 |  | De zichtbare tekst van geen enkele slide bevat de woorden `u`, `je` of `jullie`. | FE-30 | test engineer |
| TE-34 |  | Ten minste twee slides hebben een `<img src="/platen/<kopie>">` met een kopie uit `presentaties/platen.json`; LAGEN of ROUTE heeft `<img src="/platen/product-breakdown.svg">`, en het manifest heeft precies een regel `product-breakdown` met kopie `product-breakdown.svg` en versie `0.2.0`. | FE-32 | test engineer |
| TE-35 |  | `git ls-files` kent `presentaties/export/261216_senior_architecten/261216_senior_architecten.pdf` en `.pptx`. Voor elk heeft de commit die het bestand het laatst toevoegde (`git log --diff-filter=A`) een auteursdatum uiterlijk 2026-12-15 23:59:59 +01:00. De laatste commit op het deck is een voorouder van of gelijk aan de laatste commit op dat bestand (`git merge-base --is-ancestor`). | FE-33 | test engineer |
| TE-36 |  | De gecommitte pdf telt acht objecten `/Type /Page`, ook in met zlib gecomprimeerde stromen, en `/Type /Pages` telt niet mee. | FE-34 | test engineer |
| TE-37 |  | De gecommitte pptx heeft precies de bestanden `ppt/slides/slide1.xml` tot en met `slide8.xml`; de tekst van de `<a:t>`-elementen van slide n, samengevoegd en met NFKC genormaliseerd, bevat de kop van slide n uit het deck (de `<h1>` op TITEL, de regel `# ` op de andere slides). | FE-34 | test engineer |

</details>

## Verhaallijn

Acht slides. De kernzin staat op de slide; de projectleider vertelt de pitch, Niek de inhoud.

| # | Slide | Kernzin | Drager | Herkomst |
|---|---|---|---|---|
| 0 | Titel | OKx verbindt de middenlaag | titel met de vier lagen | nieuw |
| 1 | Inhoudsopgave | Vijf stappen naar een vraag aan jullie | genummerde lijst | nieuw |
| 2 | Context | Zonder middenlaag landt geen koppelvlak | vier lagen, middenlaag open | nieuw, vraag van de Verbinder Architectuur |
| 3 | Lagen | De producten van OKx vullen de middenlaag tussen kader en implementatie | mermaid met vier lagen en de 25 producten, plus de product breakdown | 8 en 13 november |
| 4 | Route | In vijf stappen van leerroute naar koppelvlakspecificatie, met het informatiemodel als vaste schakel | stappenrij en een kaart informatiemodel | 21 september en 13 november |
| 5 | Brede werking | Hetzelfde informatiemodel past bij meer dan OKx: wij toetsen de hypothese dat de vraag breed is | tabel initiatieven tegen zeven begrippenfamilies | 21 september |
| 6 | Werkwijze | Agents bouwen, mensen beslissen, en de poort houdt de testgevallen vast | stappenrij en een groot getal uit de nulmeting | nieuw, #613 |
| 7 | Vraag | Zet OKx in als verbinder van de middenlaag en laat het team opschalen | besluitblok met twee ja/nee-vragen | 8 november, capaciteit |

De rijen op Brede werking: MORA en Verbinder Architectuur, Afsprakenstelsel leermiddelen, eduXchange en EduHub, Onderwijscatalogus en Leeruitkomsten. De passing per begrippenfamilie krijgt per rij een bron.

## Besluit lagen

De vier lagen liggen op de [sectorketen](../../project/sectorketen-viewpoint.md): sector is laag 4, domein en solution samen zijn de middenlaag in laag 6, implementatie is laag 7. De splitsing tussen domein en solution volgt de vlakken van de [product breakdown](../../architecture/product-breakdown/README.md). Welk product in welke laag staat, beslist de opdrachtgever; dat besluit komt als comment onder #620 en de slide verwijst ernaar.

| Laag | Voorstel | Aantal |
|---|---|---|
| Sector, laag 4 | MORA, als kader waaraan OKx bijdraagt | extra |
| Domein, laag 6 | Leerroute scenario, Begrippenlijst, ArchiMate-model OKx, Architectuurprincipes, Leerroute scenario uitwerking, Informatiemodel OKx, Applicatiediensten, Logisch gegevensmodel | 8 |
| Solution, laag 6 | Interactieketens, Architectuurbesluiten, Uitgangspunten, Auth-standaard, Interacties, Operaties, JSON-schema's, Applicatiecomponenten, Koppelvlakdiensten, Interactiepatronen, Backlog, Roadmap, Releasebeheer, Koppelvlakspecificaties, OEAPI-profielen, Conformiteitstesten | 16 |
| Implementatie, laag 7 | Adoptiedocumenten | 1 |

Koppelvlakspecificaties, OEAPI-profielen en conformiteitstesten staan in laag 6, omdat de sectorketen daar de uitwisselafspraak en de conformiteitsvoorziening legt. In laag 7 bouwen leveranciers en instellingen; OKx levert daar het adoptiedocument. Dat maakt het verhaal scherp: OKx vult de middenlaag, en de lagen erboven en eronder vragen andere partijen.

## Bouwplan

1. Platen klaarzetten: de kopie van `product-breakdown.svg` verversen en de hash in `presentaties/platen.json` bijwerken (TE-15).
2. Verhaallijn in een werkbestand naast het deck, volgens de skill okx-presentatie-visueel.
3. Deck schrijven in `presentaties/src/261216_senior_architecten.md`, slide voor slide tot de tests groen zijn.
4. Beelden renderen met `./deck 261216_senior_architecten beelden` en elke slide bekijken.
5. Review in verse contexten: tester, semantiek en schrijfstijl, met de punten die alleen een mens beoordeelt.
6. Na de rebuild van de container: export naar pdf en pptx in `presentaties/export/`, en de exporttests groen.
7. Demo aan de opdrachtgever.

## Restrisico

| Risico | Gevolg | Opvang |
|---|---|---|
| Container zonder LibreOffice op dinsdag | geen pptx | pdf eerst; pptx na de merge van workspace#7 en een rebuild |
| Sprekersnotities gaan niet mee in de pptx | Hans ziet Pitch en Inhoud niet in PowerPoint | notities ook als los bestand naast de export |
| Passing per initiatief is een inschatting | een architect betwist een vinkje | bron per rij en het woord hypothese op de slide |
| Persona's staan in de sectorketen in laag 6, leerroutes in laag 2 | vraag uit de zaal bij de eerste stap van de route | Inhoud benoemt het verschil |
