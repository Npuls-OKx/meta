# De opleiding van Jochem in het informatiemodel

Relateert aan: het [kaderscenario leerroute 1](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md) (persona Jochem, Apothekersassistent, cohort 2026), het architectuurkader van OKx, en het [informatiemodel OKx](informatiemodel.md). Gegenereerd uit `leerroute-uitwerking-model-lr1.json`; gecontroleerd tegen `informatiemodel.json` op commit 0cf6e29 en `begrippen.json` op commit 8ebfaca.

## Leeswijzer

Dit document loopt stap voor stap door de instellingsreis van het kaderscenario en toont per stap wat er in het informatiemodel ontstaat en wat er tussen systemen beweegt, met de waarde voor Jochem erin. Het is een leeshulp op conceptueel niveau (MIM 1 en 2): geen payloads, geen endpoints, geen diensten. Eén instantie per objecttype toont het type, niet het aantal.

Elk beeld heeft een ID en een titel die zegt wat het toont: F1-02 is het tweede beeld van fase 1. Beide staan in het beeld zelf, als kop erboven (met een eigen anker in dit document) en in het regelregister achterin; de bijlage noemt het ID. Verwijs naar een beeld met zijn ID, en naar een regel met dat ID en het objecttype.

Vier termen, overal gelijk:

| Term | Betekenis |
|---|---|
| Objecttype | Element van de informatiemodelplaat (ArchiMate business object), met de plaatnaam letterlijk |
| Instantie | De waarde voor Jochem: een leesbare naam |
| Applicatiedienst | De ArchiMate-applicatiedienst op de hoofdplaat en in MORA; alleen context |
| Koppeling | Een pijl op de hoofdplaat tussen twee componenten; met de koppeling-ID uit Public waar die er is |

Vier lagen waarin hetzelfde onderwijs steeds concreter wordt. Dit onderscheid draagt het hele document, en
elk beeld staat in een van deze lagen:

| Laag | Wat het is | In dit voorbeeld |
|---|---|---|
| Specificatie | Wat de instelling aanbiedt, los van tijd, plaats en student: de opleiding zoals ontworpen | `Apothekersassistent, versie 2026.1` |
| Aanbod | Diezelfde specificatie in de tijd gezet, met een plaats en een capaciteit | `Apothekersassistent 2026` met perioden en plaatsen |
| Verbintenis | De band tussen een student en een aanbod: waarop hij staat ingeschreven | `Jochem op Regulier BOL 2026` |
| Resultaat | Wat de student op die verbintenis heeft laten zien | het cijfer op de praktijktoets baliegesprek |

Een specificatie bestaat dus zonder dat er iemand voor kiest, een aanbod zonder dat er iemand op zit, en een
verbintenis zonder dat er al een resultaat is. Dezelfde naam komt in meer lagen voor: `Opleidingaanbod` is het
aanbod, `Opleiding aanbod verbintenis` de inschrijving daarop.

Een specialisatie op de plaat (open pijlpunt) zegt dat het ene objecttype de structuur van het andere overneemt
en er eigen eigenschappen bij krijgt. Het keuzedeel is daarvan het duidelijkste voorbeeld, en het loopt door
alle vier de lagen heen:

| Laag | Algemeen | Specialisatie |
|---|---|---|
| Specificatie | `Opleidingsprogramma specificatie` | `Keuzedeel specificatie`, `Keuzedeelruimte` |
| Aanbod | `Opleidingsprogramma aanbod` | `Keuzedeel aanbod` |
| Verbintenis | `Opleidingsprogramma aanbod verbintenis` | `Keuzedeel aanbod verbintenis` |
| Resultaat | `Opleidingsprogramma resultaat` | `Keuzedeel resultaat` |

Een keuzedeel is daarmee in opbouw bijna hetzelfde als een programma: het erft die opbouw en vult hem aan. Wat
het eigen heeft komt in het logisch gegevensmodel erbij. Het algemene begrip staat dus al op de plaat, en het
keuzedeel is de invulling die het mbo eraan geeft.

Soorten regels, in de vormtaal van de plaat:

- **Ontstaat**: een rol (geel, rolicoon) voert een processtap uit (geel, procesicoon) en daaruit ontstaan objecttypen (geel, objecticoon) met Jochems waarde. "Bestaat uit" is nesting; een relatielabel van de plaat staat tussen twee objecten of als verwijzing op een object dat aan een eerdere stap hangt. Een gestippelde rand is een aanname; grijs is een objecttype dat de plaat buiten de uitwisseling zet en dit voorbeeld toch meeneemt. Een object dat al bestond en verandert, staat er op dezelfde manier, met zijn nieuwe toestand eronder.
- **Bestaat** (grijs vlak "Eerder ontstaan", links): een object uit een eerder beeld, onder de rol en de processtap van dat beeld. Die processtap zet de huidige in gang (trigger). Rechts, in het witte vlak met oranje rand ("Ontstaat hier"), staat wat in dit beeld ontstaat. Een lijn tussen de vlakken is een relatie van de plaat, in haar leesrichting: het nieuwe object verwijst naar het object dat eenmaal gemaakt is. Onder het beeld staat de herkomst als link.
- **Stroomt** (blauwe rand): van welk systeem naar welk systeem gaat welk object, met de koppeling-ID of "zonder koppelingspecificatie", en de processtap waarna het gebeurt.

Waar de herkomst loopt: het kwalificatiedossier, de kwalificatie, de kerntaken en de werkprocessen staan in het eerste beeld van fase 1, en het derde beeld vertaalt ze naar leeruitkomsten. Daarna verwijzen specificaties, toets- en examenonderdelen, aanbod, verbintenissen en resultaten naar de leeruitkomst; de plaat kent buiten die route alleen een directe verwijzing vanuit het examenplan en de OER. Een dossiercode in een instantienaam (B1-K1, B1-K1-W1) is daarom een leeshulp die zegt over welk deel van het dossier het gaat, en geen relatie. Op de conceptplaat loopt daarnaast een eigen pad binnen de instelling: de kerntaak wordt daar onderwijskundig vertaald tot een leerdoel.

Een **verdieping** (zelfde rol en stap, met "verdieping" op de processtap) zoomt in op een regel erboven. Een paars objecttype komt van de conceptplaat "Informatiemodel Onderwijsontwerp" in het ArchiMate-model (een verdieping daaruit heeft ook een gestippelde rand en een chip): het laat zien waar de informatiemodelplaat kan groeien en telt niet mee in de bijlage.

Koppeling-ID's op hoofdplaat 1.7.2: OC-P&R is Onderwijscatalogus naar Planningssysteem; OC-P&R is Planningssysteem naar Onderwijscatalogus; OC-KRS is Onderwijscatalogus naar Kernregistratie systeem studenten (KRS); OC-SVS is Onderwijscatalogus naar Student volg systeem (SVS); OC-LMS is Onderwijscatalogus naar Leer management systeem (LMS). Een pijl die op de hoofdplaat staat maar geen koppelingspecificatie heeft, staat als "zonder koppelingspecificatie"; een stroom uit het kaderscenario zonder pijl op de hoofdplaat staat als "geen pijl op de hoofdplaat".

De fasenamen zijn de sectiekoppen "Fase 1" tot "Fase 8" van het kaderscenario. Fase 4 draagt de namen van haar treden; haar inleiding noemt de naam in het kaderscenario. Het kaderscenario noemt fase 3 in de fasenlijst "Instroom, afstemming en plaatsing" en in de sectiekop "Instroom, intake en plaatsing"; hier geldt de sectiekop.

Wat hier staat is feedback, geen commitment: het voorbeeld beslist niets over het model. Per objecttype staan in de bijlage twee lege kolommen, "heet bij u" en "hangt bij u onder", voor wie het naast het eigen model legt.
## De hoofdplaat als kaart

De beelden met een blauwe rand tonen een stroom tussen twee componenten. Die componenten en pijlen komen van de hoofdplaat informatiestromen; de plaat hieronder is de kaart waarop die lijnen te vinden zijn, getekend uit het model.

![De hoofdplaat informatiestromen van OKx, getekend uit het model](img/hoofdplaat/hoofdplaat.svg)

Alle stromen die dit voorbeeld gebruikt, met de beelden waarin ze voorkomen:

| Van | Naar | Op de hoofdplaat | Beelden |
|---|---|---|---|
| Curriculum ontwerptool | Onderwijscatalogus | geen pijl op de hoofdplaat | F1-12, F1-13 |
| Onderwijscatalogus | Planningssysteem | OC-P&R | F2-03 |
| Planningssysteem | Onderwijscatalogus | OC-P&R | F2-04, F2-09, F6-07, F7-05 |
| Onderwijscatalogus | Student volg systeem (SVS) | OC-SVS | F2-10 |
| Onderwijscatalogus | Kernregistratie systeem studenten (KRS) | OC-KRS | F3-01 |
| Kernregistratie systeem studenten (KRS) | AII (centraal aanmelden) | geen pijl op de hoofdplaat | F3-02 |
| AII (centraal aanmelden) | Intake systeem | geen pijl op de hoofdplaat | F3-04 |
| Voorziening Centraal Aanmelden (CAMBO) | Kernregistratie systeem studenten (KRS) | zonder koppelingspecificatie | F3-07 |
| Kernregistratie systeem studenten (KRS) | Student Keuze Systeem (SKS) | zonder koppelingspecificatie | F3-08, F6-11 |
| Onderwijscatalogus | Leer management systeem (LMS) | OC-LMS | F4-01 |
| Leer management systeem (LMS) | Onderwijscatalogus | geen pijl op de hoofdplaat | F4-03 |
| Kernregistratie systeem studenten (KRS) | Planningssysteem | zonder koppelingspecificatie | F4-04, F7-03 |
| Planningssysteem | Roostersysteem | zonder koppelingspecificatie | F4-07, F6-12, F7-06 |
| Roostersysteem | Kernregistratie systeem studenten (KRS) | zonder koppelingspecificatie | F4-11 |
| Roostersysteem | Student Keuze Systeem (SKS) | zonder koppelingspecificatie | F4-12, F6-14, F6-15 |
| Student Keuze Systeem (SKS) | Leer management systeem (LMS) | zonder koppelingspecificatie | F4-13, F6-16 |
| Student Keuze Systeem (SKS) | Student volg systeem (SVS) | zonder koppelingspecificatie | F4-14 |
| Leer management systeem (LMS) | Student volg systeem (SVS) | zonder koppelingspecificatie | F5-04 |
| Onderwijscatalogus | Student Keuze Systeem (SKS) | zonder koppelingspecificatie | F6-02 |
| Planningssysteem | Student Keuze Systeem (SKS) | zonder koppelingspecificatie | F6-03 |
| Student Keuze Systeem (SKS) | Planningssysteem | zonder koppelingspecificatie | F6-05 |
| Student Keuze Systeem (SKS) | Kernregistratie systeem studenten (KRS) | zonder koppelingspecificatie | F6-08 |
| Kernregistratie systeem studenten (KRS) | Student volg systeem (SVS) | geen pijl op de hoofdplaat | F6-10 |
| Toets- en examen afname systeem | Student volg systeem (SVS) | geen pijl op de hoofdplaat | F8-04 |
| Student volg systeem (SVS) | Kernregistratie systeem studenten (KRS) | geen pijl op de hoofdplaat | F8-06 |

Een stroom die het kaderscenario noemt en die de plaat nog niet kent, staat als "geen pijl op de hoofdplaat": dat is een signalering voor de plaat, geen omweg in het voorbeeld.

## De systemen en wat zij doen

De componenten in de stroombeelden komen uit het ArchiMate-model, dat de beschrijvingen van MORA draagt. Per systeem staat hieronder wat het doet en welke applicatiediensten het levert; zo is te zien waarom een stroom loopt zoals zij loopt.

| Systeem | Wat het doet | Applicatiediensten |
|---|---|---|
| AII (centraal aanmelden) | nog geen beschrijving in het model | nog geen diensten in het model |
| Curriculum ontwerptool | Een systeem ter ondersteuning van het ontwerp- en planningsproces van het curriculum (de samenhangende structuur) van een opleiding. Dit omvat onder andere de opbouw in opleidingsonderdelen met hun onderlinge afhankelijkheden, logsche volgorde, relatie met leerdoelen, kerntaken en werkprocessen en de omvang in studiebelasting. Daarnaast omvat dit ook het in de tijd plannen van het curriculum. Dit is een tijdplanning, hoe de opleidingsonderdelen ten opzichte van elkaar in onderwijsperiodes gepland kunnen worden zodat het qua belasting een studeerbaar en organiseerbaar geheel is. | Curriculum ontwerp, Curriculum planning |
| Intake systeem | Een systeem voor het plannen, inschrijven, afhandelen, verslagleggen en beoordelen van de intake van studenten. Dit zowel voor initiele aanmeldingen als voor tussentijdse loopbaanadviestrajecten | Intake dienst |
| Kernregistratie systeem studenten (KRS) | Een systeem voor het beheren van gegevens van studenten zoals in- en uitschrijvingsgegevens, BPV-contractgegevens, bekostigingsgegevens, studieresultaten, diploma's, studentbegeleidingsgegevens, studievoortganggegevens Bijvoorbeeld: Eduarte Osiris Magister TP Ellucian (Sungard/SCT) Banner Student Oracle Peopelsoft Campus Solutions | BPV overeenkomst beheer, Doorstroomdossier beheer, Inschijving op opleidingsprogramma, Inschrijvingen beheer, Kwalificering, Onderwijskosten facturering, Student gegevens beheer, Studentgegevens uitwisseling, Uitschrijvingen beheer, Uitwisseling BRON |
| Leer management systeem (LMS) | Systeem ten behoeve van het aanbieden en gebruiken van leermateriaal, de ondersteuning van het leerproces en de interactie tussen student en docent. | Communicatie en samenwerking, Leercontent gebruik, Onderwijs begeleiding ondersteuning, Overhandiging opdrachten, Studieroute beheer |
| Onderwijscatalogus | Een systeem voor het beheren en publiceren van het onderwijsaanbod, zoals dat is opgebouwd uit de onderwijsprogramma's, opleidingsonderdelen en leeractiviteiten en alle metadata die daarbij relevant is. Deze metadata omvat bijvoorbeeld de leerdoelen, kerntaken, werkprocessen, studiebelastingsuren etc. Het onderwijsaanbod omvat ook per onderwijsprogramma de bijbehorende standaard leerroutes en eventuele keuzemogelijkheden. De publicatie van het onderwijsaanbod kan in verschillende vormen plaatsvinden, bijvoorbeeld in de vorm van een Onderwijs en Examenreglement (OER) of een studiegids. | Onderwijs aanbod publicatie, Onderwijs beheer |
| Planningssysteem | nog geen beschrijving in het model | Jaar planning, Meerjaren planning |
| Roostersysteem | Een systeem dat het maken van roosters ondersteunt op basis van beschikbaarheid van mensen en middelen en de leerroutes van de studenten. Bijvoorbeeld: GPUntis Xedule | Aanmelding rooster activiteit, Groepen beheer, Rooster constructie, Rooster wijziging |
| Student Keuze Systeem (SKS) | nog geen beschrijving in het model | Accorderen van keuzes, Keuze op leergelegenheid |
| Student volg systeem (SVS) | Een systeem voor het registreren en meten van de studievoortgang en resultaten van een student. | Formatief resultaten beheer, Persoonlijke leerroute beheer, Studie voortgang bepaling, Summatief resultaten beheer |
| Toets- en examen afname systeem | Systeem voor het afnemen van toetsen en examens, denk aan een veilige afnameomgeving (BLDC - bootable lock down client) Bijvoorbeeld: * Safetyboot * Facet * QMP | Toets of examen afname |
| Voorziening Centraal Aanmelden (CAMBO) | Een landelijk digitaal portaal voor het mbo waar een aspirant-student zich voor een opleiding kan aanmelden. Het is een generieke voorziening, dus niet instellingsspecifiek. Afkorting CAMBO | nog geen diensten in het model |

Zonder beschrijving in het model: AII (centraal aanmelden), Planningssysteem, Student Keuze Systeem (SKS). Dat is een signalering voor het model, geen keuze van dit voorbeeld.

## Fase 1: Kwalificatiekader analyseren en grofmazig ontwerpen

De fase in detail: [kaderscenario leerroute 1, fase 1](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-1--kwalificatiekader-analyseren-en-grofmazig-ontwerpen).

**Ontstaat:** `Kwalificatie dossier`, `Kwalificatie`, `Kerntaak`, `Werkproces`, `Examenplan`, `Summatieve resultaat structuur`, `Cohort`, `Leeruitkomst`, `Onderwijskundige taxonomie`, `Competenties / Skills`, `Vaardigheid`, `Kennis`, `Inzicht`, `Opleiding specificatie`, `Opleidingsprogramma specificatie`, `Onderwijseenheid specificatie`, `Leeronderdeel specificatie`, `Keuzedeelruimte`, `Student keuze regelset`, `Keuzedeel specificatie`, `Minor specificatie`, `Toetsonderdeel specificatie`, `Examenonderdeelspecificatie`, `Examenonderdeel weging`, `Summatief Afrondingscriterium`. **Stroomt:** Curriculum ontwerptool naar Onderwijscatalogus. **MORA-hoofdproces:** Ontwikkelen.

![De hoofdplaat met de stromen van fase 1 gemarkeerd](img/hoofdplaat/f1.svg)

De gemarkeerde lijnen zijn de stromen die deze fase raakt, met het beeld waarin ze staan; een gestippelde lijn is een stroom die de plaat nog niet kent.

### F1-01 - Onderwijsontwerper ontleedt het kwalificatiedossier

![ontstaat: Kwalificatiedossier analyseren](img/regels/f1-01-onderwijsontwerper-ontleedt-het-kwalificatiedossier.svg)

### F1-02 - Onderwijsontwerper stelt het examenplan en de eerste resultaatstructuur op

![ontstaat: Examenplan opstellen](img/regels/f1-02-onderwijsontwerper-stelt-het-examenplan-en-de-eerste-resultaatstructuur-op.svg)

### F1-03 - Onderwijsontwerper vertaalt het dossier naar leeruitkomsten

![ontstaat: Kwalificatiedossier vertalen naar leeruitkomsten](img/regels/f1-03-onderwijsontwerper-vertaalt-het-dossier-naar-leeruitkomsten.svg)

### F1-04 - Onderwijsontwerper verdiept de leeruitkomst naar CompetentNL-skills

![ontstaat: Kwalificatiedossier vertalen naar leeruitkomsten, verdieping: leeruitkomst naar skills](img/regels/f1-04-onderwijsontwerper-verdiept-de-leeruitkomst-naar-competentnl-skills.svg)

### F1-05 - Onderwijsontwerper koppelt de leeruitkomsten aan eenheid en leeronderdelen

![ontstaat: Kwalificatiedossier vertalen naar leeruitkomsten, verdieping: van kerntaak naar eenheid en leeronderdelen](img/regels/f1-05-onderwijsontwerper-koppelt-de-leeruitkomsten-aan-eenheid-en-leeronderdelen.svg)

### F1-06 - Onderwijsontwerper geeft de eenheid haar onderwijsontwerp

![ontstaat: Kwalificatiedossier vertalen naar leeruitkomsten, verdieping: onderwijsontwerp met ruimte en middelen](img/regels/f1-06-onderwijsontwerper-geeft-de-eenheid-haar-onderwijsontwerp.svg)

### F1-07 - Onderwijsontwerper beschrijft de opleiding met programma, eenheden en keuzedeelruimte

![ontstaat: Opleidingsspecificatie met programma en eenheden beschrijven](img/regels/f1-07-onderwijsontwerper-beschrijft-de-opleiding-met-programma-eenheden-en-keuzedeelruimte.svg)

### F1-08 - Onderwijsontwerper geeft keuzedelen en minor een eigen specificatie

![ontstaat: Keuzedeelprogramma als eigen specificatie vormgeven](img/regels/f1-08-onderwijsontwerper-geeft-keuzedelen-en-minor-een-eigen-specificatie.svg)

### F1-09 - Onderwijsontwerper leidt toetsonderdelen en wegingen af uit het examenplan

![ontstaat: Toetsonderdelen en resultaatstructuur uit het examenplan afleiden](img/regels/f1-09-onderwijsontwerper-leidt-toetsonderdelen-en-wegingen-af-uit-het-examenplan.svg)

### F1-10 - Examencommissie bepaalt toetsvorm en instrumenten per examenonderdeel

![ontstaat: Exameninstrumenten bepalen, inkopen of construeren, verdieping: examenvorm, instrument en beoordelaar](img/regels/f1-10-examencommissie-bepaalt-toetsvorm-en-instrumenten-per-examenonderdeel.svg)

### F1-11 - Examencommissie stelt het examenplan vast

![ontstaat: Examenplan vaststellen](img/regels/f1-11-examencommissie-stelt-het-examenplan-vast.svg)

### F1-12 - Curriculum ontwerptool publiceert de opleiding naar de onderwijscatalogus

![stroomt: Grofmazig resultaat publiceren naar de onderwijscatalogus](img/regels/f1-12-curriculum-ontwerptool-publiceert-de-opleiding-naar-de-onderwijscatalogus.svg)

**Interactie:** Curriculum ontwerptool naar Onderwijscatalogus, geen pijl op de hoofdplaat. In de faseplaat hierboven staat deze lijn gestippeld met F1-12.

### F1-13 - Curriculum ontwerptool publiceert het onderwijsontwerp naar de onderwijscatalogus

![stroomt: Grofmazig resultaat publiceren naar de onderwijscatalogus](img/regels/f1-13-curriculum-ontwerptool-publiceert-het-onderwijsontwerp-naar-de-onderwijscatalogus.svg)

**Interactie:** Curriculum ontwerptool naar Onderwijscatalogus, geen pijl op de hoofdplaat. In de faseplaat hierboven staat deze lijn gestippeld met F1-13.

## Fase 2: Publiceren en planbaar maken

De fase in detail: [kaderscenario leerroute 1, fase 2](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-2--publiceren-en-planbaar-maken).

**Ontstaat:** `Onderwijsvorm`, `Verzoek tot Aanbod / Intekening op specificatie`, `Medewerker`, `Prognose`, `Opleidingsaanbod van Instelling`, `Opleiding aanbod`, `Opleidingsprogramma aanbod`, `Onderwijseenheid aanbod`, `Leergelegenheid`, `Toetsgelegenheid`, `Keuzedeel aanbod`, `Plaatsingsgroep`, `Planningsgroep`. **Verandert:** `Opleidingsprogramma specificatie`, `Onderwijseenheid specificatie`, `Leeronderdeel specificatie`. **Stroomt:** Onderwijscatalogus naar Planningssysteem; Planningssysteem naar Onderwijscatalogus; Onderwijscatalogus naar Student volg systeem (SVS). **MORA-hoofdproces:** Plannen en roosteren.

![De hoofdplaat met de stromen van fase 2 gemarkeerd](img/hoofdplaat/f2.svg)

De gemarkeerde lijnen zijn de stromen die deze fase raakt, met het beeld waarin ze staan; een gestippelde lijn is een stroom die de plaat nog niet kent.

### F2-01 - Onderwijsontwerper maakt de specificatie planbaar

![ontstaat: Specificatie aanvullen tot planbare specificatie](img/regels/f2-01-onderwijsontwerper-maakt-de-specificatie-planbaar.svg)

### F2-02 - Planner stelt het verzoek om onderwijsaanbod op

![ontstaat: Planningssysteem verzoeken om onderwijsaanbod](img/regels/f2-02-planner-stelt-het-verzoek-om-onderwijsaanbod-op.svg)

### F2-03 - Onderwijscatalogus stuurt het verzoek met de specificatie naar het planningssysteem

![stroomt: Planningssysteem verzoeken om onderwijsaanbod](img/regels/f2-03-onderwijscatalogus-stuurt-het-verzoek-met-de-specificatie-naar-het-planningssysteem.svg)

**Interactie:** Onderwijscatalogus naar Planningssysteem, OC-P&R. Op de [hoofdplaat](#de-hoofdplaat-als-kaart) en in de faseplaat hierboven staat deze lijn gemarkeerd met F2-03.

### F2-04 - Planningssysteem stuurt het getoetste verzoek terug naar de onderwijscatalogus

![stroomt: Specificatie op haalbaarheid toetsen](img/regels/f2-04-planningssysteem-stuurt-het-getoetste-verzoek-terug-naar-de-onderwijscatalogus.svg)

**Interactie:** Planningssysteem naar Onderwijscatalogus, OC-P&R. Op de [hoofdplaat](#de-hoofdplaat-als-kaart) en in de faseplaat hierboven staat deze lijn gemarkeerd met F2-04.

### F2-05 - Planner maakt de prognose en toetst de aanbodvraag aan de schaarste

![ontstaat: Aanbodvraag per opleiding bepalen, verdieping: ruimtes en mensen op de specificatie](img/regels/f2-05-planner-maakt-de-prognose-en-toetst-de-aanbodvraag-aan-de-schaarste.svg)

### F2-06 - Planner stelt de jaarplanning op instellingsniveau vast

![ontstaat: Jaarplanning op instellingsniveau vaststellen, verdieping: jaarplanning op instellingsniveau](img/regels/f2-06-planner-stelt-de-jaarplanning-op-instellingsniveau-vast.svg)

### F2-07 - Planner leidt de examenbehoefte af uit de resultaatstructuur

![ontstaat: Jaarplanning op instellingsniveau vaststellen, verdieping: examenplanning uit de resultaatstructuur](img/regels/f2-07-planner-leidt-de-examenbehoefte-af-uit-de-resultaatstructuur.svg)

### F2-08 - Planner plant opleiding, programma, eenheid en gelegenheid

![ontstaat: Aanbod plannen](img/regels/f2-08-planner-plant-opleiding-programma-eenheid-en-gelegenheid.svg)

**Herkomst:** uit [F1-07](#f1-07---onderwijsontwerper-beschrijft-de-opleiding-met-programma-eenheden-en-keuzedeelruimte): `Opleiding specificatie` Apothekersassistent, versie 2026.1. Uit [F2-01](#f2-01---onderwijsontwerper-maakt-de-specificatie-planbaar): `Opleidingsprogramma specificatie` BOL voltijd, planbaar: tijdvensters en capaciteit; `Onderwijseenheid specificatie` Blok B1-K1, leerjaar 1: plek in de opleidingsduur en groepsgrootte; `Leeronderdeel specificatie` Baliegesprekken 101: BOT 50 uur, praktijkruimte, docent farmacie; `Leeronderdeel specificatie` Medicatiebewaking in de leerapotheek: BOT 30 uur, praktijkruimte, docent farmacie. Uit [F1-09](#f1-09---onderwijsontwerper-leidt-toetsonderdelen-en-wegingen-af-uit-het-examenplan): `Toetsonderdeel specificatie` Praktijktoets baliegesprek (OSCE), summatief: schaal 1,0 tot 10,0 met een decimaal, afname in de simulatieapotheek, 30 minuten, geen hulpmiddelen, twee pogingen. Uit [F1-08](#f1-08---onderwijsontwerper-geeft-keuzedelen-en-minor-een-eigen-specificatie): `Keuzedeel specificatie` K0037 Farmaceutische Patientenzorg (480 SBU, aard verdiepend), beroepsspecifiek keuzedeel.

### F2-09 - Planningssysteem stuurt het geplande aanbod naar de onderwijscatalogus

![stroomt: Gepland aanbod terugleveren aan de onderwijscatalogus](img/regels/f2-09-planningssysteem-stuurt-het-geplande-aanbod-naar-de-onderwijscatalogus.svg)

**Interactie:** Planningssysteem naar Onderwijscatalogus, OC-P&R. Op de [hoofdplaat](#de-hoofdplaat-als-kaart) en in de faseplaat hierboven staat deze lijn gemarkeerd met F2-09.

### F2-10 - Onderwijscatalogus stuurt de summatieve resultaatstructuur naar het studentvolgsysteem

![stroomt: Resultaatstructuur leveren aan het studentvolgsysteem](img/regels/f2-10-onderwijscatalogus-stuurt-de-summatieve-resultaatstructuur-naar-het-studentvolgsysteem.svg)

**Interactie:** Onderwijscatalogus naar Student volg systeem (SVS), OC-SVS. Op de [hoofdplaat](#de-hoofdplaat-als-kaart) en in de faseplaat hierboven staat deze lijn gemarkeerd met F2-10.

### Variant capaciteitsgestuurd

Het basisvoorbeeld plant een groep op de prognose en heroverweegt die na de keuzes; deze variant legt vooraf twee groepen vast op de inzetbare capaciteit, zoals docenten met de juiste expertise en lokaaltypen. Voor K0037 vervangt F2-C01 het beeld F2-08. Fase 1, 3, 4, 5 en 8 blijven gelijk.

![Hoofdplaat met de stromen van fase 2 in de variant capaciteitsgestuurd gemarkeerd](img/hoofdplaat/f2-capaciteitsgestuurd.svg)

#### F2-C01 - Planner plant K0037 vooraf op capaciteit

![ontstaat: Keuzedeelaanbod plannen op inzetbare capaciteit en prognose](img/regels/f2-c01-planner-plant-k0037-vooraf-op-capaciteit.svg)

#### F2-C02 - Planningssysteem stuurt de geplande keuzedeelgroepen naar de onderwijscatalogus

![stroomt: Gepland keuzedeelaanbod terugleveren aan de onderwijscatalogus](img/regels/f2-c02-planningssysteem-stuurt-de-geplande-keuzedeelgroepen-naar-de-onderwijscatalogus.svg)

**Interactie:** Planningssysteem naar Onderwijscatalogus, OC-P&R. Op de [hoofdplaat](#de-hoofdplaat-als-kaart) en in de faseplaat hierboven staat deze lijn gemarkeerd met F2-C02.

## Fase 3: Instroom, intake en plaatsing

De fase in detail: [kaderscenario leerroute 1, fase 3](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-3--instroom-intake-en-plaatsing).

**Ontstaat:** `Persoon`, `Aanmelding`, `Opleiding aanbod verbintenis`, `Opleidingsprogramma aanbod verbintenis`, `Student`, `Inschrijving`. **Verandert:** `Plaatsingsgroep`. **Stroomt:** Onderwijscatalogus naar Kernregistratie systeem studenten (KRS); Kernregistratie systeem studenten (KRS) naar AII (centraal aanmelden); AII (centraal aanmelden) naar Intake systeem; Voorziening Centraal Aanmelden (CAMBO) naar Kernregistratie systeem studenten (KRS); Kernregistratie systeem studenten (KRS) naar Student Keuze Systeem (SKS). **MORA-hoofdproces:** Informeren, aanmelden, intake en plaatsen.

![De hoofdplaat met de stromen van fase 3 gemarkeerd](img/hoofdplaat/f3.svg)

De gemarkeerde lijnen zijn de stromen die deze fase raakt, met het beeld waarin ze staan; een gestippelde lijn is een stroom die de plaat nog niet kent.

### F3-01 - Onderwijscatalogus ontsluit het aanmeldbare aanbod naar de kernregistratie

![stroomt: Orienteren op het gepubliceerde aanbod](img/regels/f3-01-onderwijscatalogus-ontsluit-het-aanmeldbare-aanbod-naar-de-kernregistratie.svg)

**Interactie:** Onderwijscatalogus naar Kernregistratie systeem studenten (KRS), OC-KRS. Op de [hoofdplaat](#de-hoofdplaat-als-kaart) en in de faseplaat hierboven staat deze lijn gemarkeerd met F3-01.

### F3-02 - Kernregistratie ontsluit het aanmeldbare aanbod naar AII

![stroomt: Orienteren op het gepubliceerde aanbod](img/regels/f3-02-kernregistratie-ontsluit-het-aanmeldbare-aanbod-naar-aii.svg)

**Interactie:** Kernregistratie systeem studenten (KRS) naar AII (centraal aanmelden), geen pijl op de hoofdplaat. In de faseplaat hierboven staat deze lijn gestippeld met F3-02.

### F3-03 - Jochem meldt zich aan voor de opleiding

![ontstaat: Aanmelden via het intakesysteem](img/regels/f3-03-jochem-meldt-zich-aan-voor-de-opleiding.svg)

### F3-04 - AII stuurt de aanmelding naar het intakesysteem

![stroomt: Aanmelden via het intakesysteem](img/regels/f3-04-aii-stuurt-de-aanmelding-naar-het-intakesysteem.svg)

**Interactie:** AII (centraal aanmelden) naar Intake systeem, geen pijl op de hoofdplaat. In de faseplaat hierboven staat deze lijn gestippeld met F3-04.

### F3-05 - SLB'er plaatst Jochem in een plaatsingsgroep

![ontstaat: Intake doorlopen en plaatsen](img/regels/f3-05-slb-er-plaatst-jochem-in-een-plaatsingsgroep.svg)

### F3-06 - SLB'er schrijft Jochem in

![ontstaat: Persoon en verbintenissen vastleggen in de kernregistratie](img/regels/f3-06-slb-er-schrijft-jochem-in.svg)

### F3-07 - CAMBO stuurt inschrijving en verbintenissen naar de kernregistratie

![stroomt: Persoon en verbintenissen vastleggen in de kernregistratie](img/regels/f3-07-cambo-stuurt-inschrijving-en-verbintenissen-naar-de-kernregistratie.svg)

**Interactie:** Voorziening Centraal Aanmelden (CAMBO) naar Kernregistratie systeem studenten (KRS), zonder koppelingspecificatie. Op de [hoofdplaat](#de-hoofdplaat-als-kaart) en in de faseplaat hierboven staat deze lijn gemarkeerd met F3-07.

### F3-08 - Kernregistratie stuurt student, verbintenis en groep naar het studentkeuzesysteem

![stroomt: Persoon en verbintenissen vastleggen in de kernregistratie](img/regels/f3-08-kernregistratie-stuurt-student-verbintenis-en-groep-naar-het-studentkeuzesysteem.svg)

**Interactie:** Kernregistratie systeem studenten (KRS) naar Student Keuze Systeem (SKS), zonder koppelingspecificatie. Op de [hoofdplaat](#de-hoofdplaat-als-kaart) en in de faseplaat hierboven staat deze lijn gemarkeerd met F3-08.

## Fase 4: Detailleren, plannen en roosteren

De fase in detail: [kaderscenario leerroute 1, fase 4](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-4--detailleren-roosteren-en-inschrijven).

Na fase 3 zijn de studenten geplaatst en ingeschreven. Fase 4 maakt het onderwijs logistiek uitvoerbaar: aan het eind staat alles klaar, is iedereen geroosterd en kan het onderwijs beginnen. Het grofmazig plannen gebeurde in fase 2; hier volgen de andere treden.

| Stap | Systeem | Wat de planning bepaalt | Beelden |
|---|---|---|---|
| Detailleren | onderwijscatalogus, LMS | het ontwerp uit fase 1, per leeronderdeel | F4-01 tot en met F4-03 |
| Groepen bijwerken | kernregistratie, planningssysteem | de geplaatste studenten in de groepen uit F2-08 | F4-04, F4-05 |
| Fijnmazig plannen | planningssysteem | het lokaaltype met zijn capaciteit, het aantal docenten per expertise en het aantal studenten | F4-06, F4-07 |
| Conceptrooster | roostersysteem | of het in de tijd past, zonder overlap van studenten en docenten | F4-08 |
| Roosteren | roostersysteem | per lesgroep een lokaal, een tijd, een docent en de studenten | F4-09, F4-10 |
| Verdelen | roostersysteem, kernregistratie, studentkeuzesysteem | wie toegang krijgt tot het LMS, en waarop het studentvolgsysteem resultaten vastlegt | F4-11 tot en met F4-14 |

Ontwerpkeuze bij detailleren: het LMS legt het fijnmazige ontwerp vast, en de onderwijscatalogus houdt het ontwerp op hoofdlijn met een identificatie van de uitwerking (F4-03). Het fijnmazige ontwerp is de vrijheid van de docent en wijzigt vaak; de catalogus hoeft het daarom niet te kennen.

Groepen bijwerken, fijnmazig plannen en het conceptrooster herhalen zich. Bestaande en doorstromende studenten staan er vroeg in, nieuwe inschrijvingen komen er later bij. Enkele weken voor de start wordt het rooster definitief, en dan volgen roosteren en verdelen. Hoe vaak de cyclus draait, verschilt per instelling. Het kaderscenario noemt deze fase "Detailleren, roosteren en inschrijven".

**Ontstaat:** `Toetsonderdeel specificatie`, `Les specificatie`, `Toetsgelegenheid`, `Expertise of functieprofiel`, `Lesgroep`, `Onderwijslocatie type`, `Lesgelegenheid`, `Onderwijslocatie`, `Onderwijseenheid aanbod verbintenis`, `Leergelegenheid verbintenis`, `Lesgelegenheid verbintenis`. **Verandert:** `Leeronderdeel specificatie`, `Planningsgroep`, `Leergelegenheid`. **Stroomt:** Onderwijscatalogus naar Leer management systeem (LMS); Leer management systeem (LMS) naar Onderwijscatalogus; Kernregistratie systeem studenten (KRS) naar Planningssysteem; Planningssysteem naar Roostersysteem; Roostersysteem naar Kernregistratie systeem studenten (KRS); Roostersysteem naar Student Keuze Systeem (SKS); Student Keuze Systeem (SKS) naar Leer management systeem (LMS); Student Keuze Systeem (SKS) naar Student volg systeem (SVS). **MORA-hoofdproces:** Plannen en roosteren.

![De hoofdplaat met de stromen van fase 4 gemarkeerd](img/hoofdplaat/f4.svg)

De gemarkeerde lijnen zijn de stromen die deze fase raakt, met het beeld waarin ze staan; een gestippelde lijn is een stroom die de plaat nog niet kent.

### F4-01 - Onderwijscatalogus stuurt de grofmazige specificaties naar het LMS

![stroomt: Detailleren](img/regels/f4-01-onderwijscatalogus-stuurt-de-grofmazige-specificaties-naar-het-lms.svg)

**Interactie:** Onderwijscatalogus naar Leer management systeem (LMS), OC-LMS. Op de [hoofdplaat](#de-hoofdplaat-als-kaart) en in de faseplaat hierboven staat deze lijn gemarkeerd met F4-01.

### F4-02 - Onderwijsontwikkelaar werkt het leeronderdeel fijnmazig uit in het LMS

![ontstaat: Detailleren, verdieping: wat in het LMS ontstaat, grijs](img/regels/f4-02-onderwijsontwikkelaar-werkt-het-leeronderdeel-fijnmazig-uit-in-het-lms.svg)

**Herkomst:** uit [F1-05](#f1-05---onderwijsontwerper-koppelt-de-leeruitkomsten-aan-eenheid-en-leeronderdelen): `Leeruitkomst` Voert een baliegesprek met triage uit, volgens het triageprotocol en met een onderbouwd advies of doorverwijzing, in de simulatieapotheek (apothekersassistent NLQF 4, werkproces B1-K1-W1). Uit [F1-07](#f1-07---onderwijsontwerper-beschrijft-de-opleiding-met-programma-eenheden-en-keuzedeelruimte): `Onderwijseenheid specificatie` Blok B1-K1 Biedt farmaceutische patiëntenzorg; `Leeronderdeel specificatie` Baliegesprekken 101: simulatie in de leerapotheek, theorie ondersteunend, grofmazig. Uit [F1-09](#f1-09---onderwijsontwerper-leidt-toetsonderdelen-en-wegingen-af-uit-het-examenplan): `Toetsonderdeel specificatie` Praktijktoets baliegesprek (OSCE), summatief: schaal 1,0 tot 10,0 met een decimaal, afname in de simulatieapotheek, 30 minuten, geen hulpmiddelen, twee pogingen.

### F4-03 - LMS meldt de vindplaats van de uitwerking aan de onderwijscatalogus

![stroomt: Detailleren](img/regels/f4-03-lms-meldt-de-vindplaats-van-de-uitwerking-aan-de-onderwijscatalogus.svg)

**Interactie:** Leer management systeem (LMS) naar Onderwijscatalogus, geen pijl op de hoofdplaat. In de faseplaat hierboven staat deze lijn gestippeld met F4-03.

### F4-04 - Kernregistratie stuurt de plaatsingsgroepen met de geplaatste studenten naar het planningssysteem

![stroomt: Groepen bijwerken](img/regels/f4-04-kernregistratie-stuurt-de-plaatsingsgroepen-met-de-geplaatste-studenten-naar-het-planningssysteem.svg)

**Interactie:** Kernregistratie systeem studenten (KRS) naar Planningssysteem, zonder koppelingspecificatie. Op de [hoofdplaat](#de-hoofdplaat-als-kaart) en in de faseplaat hierboven staat deze lijn gemarkeerd met F4-04.

### F4-05 - Planner werkt de groepen uit F2-08 bij met de geplaatste studenten

![ontstaat: Groepen bijwerken](img/regels/f4-05-planner-werkt-de-groepen-uit-f2-08-bij-met-de-geplaatste-studenten.svg)

**Herkomst:** uit [F2-01](#f2-01---onderwijsontwerper-maakt-de-specificatie-planbaar): `Opleidingsprogramma specificatie` BOL voltijd, planbaar: tijdvensters en capaciteit. Uit [F2-08](#f2-08---planner-plant-opleiding-programma-eenheid-en-gelegenheid): `Opleidingsprogramma aanbod` Regulier BOL 2026: tot 96 studenten; `Plaatsingsgroep` APO26-1A: prognose 24 studenten, de eerste van vier plaatsingsgroepen. Uit [F3-05](#f3-05---slber-plaatst-jochem-in-een-plaatsingsgroep): `Student` Jochem, cohort 2026.

### F4-06 - Planner plant de lesgroepen fijnmazig over alle opleidingen

![ontstaat: Fijnmazig plannen](img/regels/f4-06-planner-plant-de-lesgroepen-fijnmazig-over-alle-opleidingen.svg)

**Herkomst:** uit [F2-01](#f2-01---onderwijsontwerper-maakt-de-specificatie-planbaar): `Onderwijseenheid specificatie` Blok B1-K1, leerjaar 1: plek in de opleidingsduur en groepsgrootte; `Leeronderdeel specificatie` Baliegesprekken 101: BOT 50 uur, praktijkruimte, docent farmacie; `Leeronderdeel specificatie` Medicatiebewaking in de leerapotheek: BOT 30 uur, praktijkruimte, docent farmacie; `Onderwijsvorm` Praktijkles in een praktijkruimte, met rollenspel; `Onderwijsvorm` Practicum in de leerapotheek, aan twaalf werkplekken. Uit [F2-08](#f2-08---planner-plant-opleiding-programma-eenheid-en-gelegenheid): `Onderwijseenheid aanbod` B1-K1, leerjaar 1, periode 1 tot 4; `Leergelegenheid` Baliegesprekken 101, periode 1, vier groepen van 24; `Leergelegenheid` Medicatiebewaking in de leerapotheek, periode 1: twaalf werkplekken. Uit [F3-05](#f3-05---slber-plaatst-jochem-in-een-plaatsingsgroep): `Plaatsingsgroep` APO26-1A: Jochem en 23 andere studenten geplaatst. Uit [F4-05](#f4-05---planner-werkt-de-groepen-uit-f2-08-bij-met-de-geplaatste-studenten): `Planningsgroep` Baliegesprekken 101-A: APO26-1A, 24 geplaatste studenten, past in de simulatieruimte; `Planningsgroep` Medicatiebewaking 1A: APO26-1A, 24 geplaatste studenten, vraagt twee keer twaalf werkplekken.

### F4-07 - Planningssysteem stuurt leergelegenheden en geplande lesgroepen naar het roostersysteem

![stroomt: Fijnmazig plannen](img/regels/f4-07-planningssysteem-stuurt-leergelegenheden-en-geplande-lesgroepen-naar-het-roostersysteem.svg)

**Interactie:** Planningssysteem naar Roostersysteem, zonder koppelingspecificatie. Op de [hoofdplaat](#de-hoofdplaat-als-kaart) en in de faseplaat hierboven staat deze lijn gemarkeerd met F4-07.

### F4-08 - Roosteraar toetst de planning in een conceptrooster

![ontstaat: Conceptrooster](img/regels/f4-08-roosteraar-toetst-de-planning-in-een-conceptrooster.svg)

**Herkomst:** uit [F4-05](#f4-05---planner-werkt-de-groepen-uit-f2-08-bij-met-de-geplaatste-studenten): `Planningsgroep` Baliegesprekken 101-A: APO26-1A, 24 geplaatste studenten, past in de simulatieruimte. Uit [F4-06](#f4-06---planner-plant-de-lesgroepen-fijnmazig-over-alle-opleidingen): `Expertise of functieprofiel` Docent farmacie met baliepraktijk, drie beschikbaar in periode 1; `Lesgroep` Baliegesprekken 101-A: de 24 studenten van APO26-1A, nog zonder namen; `Leergelegenheid` Baliegesprekken 101, periode 1: simulatieruimte, docenten farmacie.

### F4-09 - Roosteraar roostert de lesgroepen met lokaal en tijd

![ontstaat: Roosteren](img/regels/f4-09-roosteraar-roostert-de-lesgroepen-met-lokaal-en-tijd.svg)

**Herkomst:** uit [F4-06](#f4-06---planner-plant-de-lesgroepen-fijnmazig-over-alle-opleidingen): `Leergelegenheid` Baliegesprekken 101, periode 1: simulatieruimte, docenten farmacie; `Leergelegenheid` Medicatiebewaking in de leerapotheek, periode 1: twaalf werkplekken, docent farmacie; `Onderwijslocatie type` Simulatieruimte apotheekbalie, 24 plaatsen; `Onderwijslocatie type` Leerapotheek, twaalf werkplekken. Uit [F4-05](#f4-05---planner-werkt-de-groepen-uit-f2-08-bij-met-de-geplaatste-studenten): `Planningsgroep` Baliegesprekken 101-A: APO26-1A, 24 geplaatste studenten, past in de simulatieruimte; `Planningsgroep` Medicatiebewaking 1A: APO26-1A, 24 geplaatste studenten, vraagt twee keer twaalf werkplekken.

### F4-10 - Roosteraar maakt de verbintenissen van Jochem en docent 4711

![ontstaat: Roosteren](img/regels/f4-10-roosteraar-maakt-de-verbintenissen-van-jochem-en-docent-4711.svg)

**Herkomst:** uit [F2-08](#f2-08---planner-plant-opleiding-programma-eenheid-en-gelegenheid): `Onderwijseenheid aanbod` B1-K1, leerjaar 1, periode 1 tot 4. Uit [F4-09](#f4-09---roosteraar-roostert-de-lesgroepen-met-lokaal-en-tijd): `Leergelegenheid` Baliegesprekken 101, periode 1: geroosterd in vier lesgroepen; `Lesgelegenheid` Les 1, maandag 1 september 09:00, simulatieruimte 2.14; `Lesgroep` Baliegesprekken 101-A: Jochem en 23 andere studenten van APO26-1A, docent 4711. Uit [F3-05](#f3-05---slber-plaatst-jochem-in-een-plaatsingsgroep): `Student` Jochem, cohort 2026. Uit [F2-05](#f2-05---planner-maakt-de-prognose-en-toetst-de-aanbodvraag-aan-de-schaarste): `Medewerker` Docent 4711, apothekersassistent-docent.

### F4-11 - Roostersysteem stuurt de lesgroep met studenten naar de kernregistratie

![stroomt: Verdelen](img/regels/f4-11-roostersysteem-stuurt-de-lesgroep-met-studenten-naar-de-kernregistratie.svg)

**Interactie:** Roostersysteem naar Kernregistratie systeem studenten (KRS), zonder koppelingspecificatie. Op de [hoofdplaat](#de-hoofdplaat-als-kaart) en in de faseplaat hierboven staat deze lijn gemarkeerd met F4-11.

### F4-12 - Roostersysteem stuurt de verbintenissen met de planningsgroep naar het studentkeuzesysteem

![stroomt: Verdelen](img/regels/f4-12-roostersysteem-stuurt-de-verbintenissen-met-de-planningsgroep-naar-het-studentkeuzesysteem.svg)

**Interactie:** Roostersysteem naar Student Keuze Systeem (SKS), zonder koppelingspecificatie. Op de [hoofdplaat](#de-hoofdplaat-als-kaart) en in de faseplaat hierboven staat deze lijn gemarkeerd met F4-12.

### F4-13 - Studentkeuzesysteem stuurt de verbintenissen met de planningsgroep naar het LMS

![stroomt: Verdelen](img/regels/f4-13-studentkeuzesysteem-stuurt-de-verbintenissen-met-de-planningsgroep-naar-het-lms.svg)

**Interactie:** Student Keuze Systeem (SKS) naar Leer management systeem (LMS), zonder koppelingspecificatie. Op de [hoofdplaat](#de-hoofdplaat-als-kaart) en in de faseplaat hierboven staat deze lijn gemarkeerd met F4-13.

### F4-14 - Studentkeuzesysteem stuurt de verbintenissen naar het studentvolgsysteem

![stroomt: Verdelen](img/regels/f4-14-studentkeuzesysteem-stuurt-de-verbintenissen-naar-het-studentvolgsysteem.svg)

**Interactie:** Student Keuze Systeem (SKS) naar Student volg systeem (SVS), zonder koppelingspecificatie. Op de [hoofdplaat](#de-hoofdplaat-als-kaart) en in de faseplaat hierboven staat deze lijn gemarkeerd met F4-14.

### Variant catalogus

In deze vorm legt de onderwijscatalogus het fijnmazige ontwerp vast: de onderwijsontwikkelaar werkt daar het leeronderdeel uit, en de catalogus stuurt het uitgewerkte leeronderdeel naar het LMS (F4-D02). De andere fasen blijven gelijk aan de basis.

Vervalt in deze vorm of schuift hierheen: [F4-01](#f4-01---onderwijscatalogus-stuurt-de-grofmazige-specificaties-naar-het-lms), [F4-02](#f4-02---onderwijsontwikkelaar-werkt-het-leeronderdeel-fijnmazig-uit-in-het-lms).

![Hoofdplaat met de stromen van fase 4 in de variant catalogus gemarkeerd](img/hoofdplaat/f4-catalogus.svg)

#### F4-D01 - Onderwijsontwikkelaar werkt het leeronderdeel fijnmazig uit in de catalogus

![ontstaat: Fijnmazig uitwerken in de catalogus](img/regels/f4-d01-onderwijsontwikkelaar-werkt-het-leeronderdeel-fijnmazig-uit-in-de-catalogus.svg)

**Herkomst:** uit [F1-05](#f1-05---onderwijsontwerper-koppelt-de-leeruitkomsten-aan-eenheid-en-leeronderdelen): `Leeruitkomst` Voert een baliegesprek met triage uit, volgens het triageprotocol en met een onderbouwd advies of doorverwijzing, in de simulatieapotheek (apothekersassistent NLQF 4, werkproces B1-K1-W1). Uit [F1-07](#f1-07---onderwijsontwerper-beschrijft-de-opleiding-met-programma-eenheden-en-keuzedeelruimte): `Onderwijseenheid specificatie` Blok B1-K1 Biedt farmaceutische patiëntenzorg; `Leeronderdeel specificatie` Baliegesprekken 101: simulatie in de leerapotheek, theorie ondersteunend, grofmazig.

#### F4-D02 - Onderwijscatalogus stuurt het fijnmazige ontwerp naar het LMS

![stroomt: Fijnmazig ontwerp naar het LMS sturen](img/regels/f4-d02-onderwijscatalogus-stuurt-het-fijnmazige-ontwerp-naar-het-lms.svg)

**Interactie:** Onderwijscatalogus naar Leer management systeem (LMS), OC-LMS. Op de [hoofdplaat](#de-hoofdplaat-als-kaart) en in de faseplaat hierboven staat deze lijn gemarkeerd met F4-D02.

## Fase 5: Onderwijs uitvoeren en voortgang begeleiden

De fase in detail: [kaderscenario leerroute 1, fase 5](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-5--onderwijs-uitvoeren-en-voortgang-begeleiden).

**Ontstaat:** `Aanwezigheid`, `Lesgelegenheid resultaat`, `Toetsgelegenheid verbintenis`, `Formatieve resultaat structuur`, `Toetsonderdeel weging`, `Toetsgelegenheid resultaat`, `Formatief resultaat`, `Formatieve beoordeling`, `Persoonlijke ontwikkeling`, `Leergelegenheid resultaat`, `Onderwijseenheid resultaat`, `Onderwijseenheid aanbod`, `Summatieve resultaat structuur`. **Verandert:** `Lesgelegenheid verbintenis`. **Stroomt:** Leer management systeem (LMS) naar Student volg systeem (SVS). **MORA-hoofdproces:** Verzorgen en begeleiden.

![De hoofdplaat met de stromen van fase 5 gemarkeerd](img/hoofdplaat/f5.svg)

De gemarkeerde lijnen zijn de stromen die deze fase raakt, met het beeld waarin ze staan; een gestippelde lijn is een stroom die de plaat nog niet kent.

### F5-01 - Docent registreert aanwezigheid en lesresultaat

![ontstaat: Onderwijs verzorgen](img/regels/f5-01-docent-registreert-aanwezigheid-en-lesresultaat.svg)

### F5-02 - Docent plaatst Jochem op een toetsgelegenheid

![ontstaat: Toetsmomenten plannen tijdens lessen](img/regels/f5-02-docent-plaatst-jochem-op-een-toetsgelegenheid.svg)

### F5-03 - Docent houdt de formatieve voortgang bij

![ontstaat: Formatieve voortgang bijhouden](img/regels/f5-03-docent-houdt-de-formatieve-voortgang-bij.svg)

**Herkomst:** uit [F4-10](#f4-10---roosteraar-maakt-de-verbintenissen-van-jochem-en-docent-4711): `Leergelegenheid verbintenis` Jochem op Baliegesprekken 101, periode 1. Uit [F5-02](#f5-02---docent-plaatst-jochem-op-een-toetsgelegenheid): `Toetsgelegenheid verbintenis` Jochem op de OSCE, einde periode 1, via zijn plaatsingsgroep.

### F5-04 - LMS stuurt de formatieve resultaten naar het studentvolgsysteem

![stroomt: Formatieve voortgang bijhouden](img/regels/f5-04-lms-stuurt-de-formatieve-resultaten-naar-het-studentvolgsysteem.svg)

**Interactie:** Leer management systeem (LMS) naar Student volg systeem (SVS), zonder koppelingspecificatie. Op de [hoofdplaat](#de-hoofdplaat-als-kaart) en in de faseplaat hierboven staat deze lijn gemarkeerd met F5-04.

### F5-05 - SLB'er volgt het studiebeeld van Jochem

![ontstaat: Studiebeeld volgen in het studentvolgsysteem](img/regels/f5-05-slb-er-volgt-het-studiebeeld-van-jochem.svg)

**Herkomst:** uit [F4-10](#f4-10---roosteraar-maakt-de-verbintenissen-van-jochem-en-docent-4711): `Onderwijseenheid aanbod verbintenis` Jochem op B1-K1, leerjaar 1.

## Fase 6: Organiseren van keuzemomenten

De fase in detail: [kaderscenario leerroute 1, fase 6](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-6--organiseren-van-keuzemomenten).

**Ontstaat:** `Onderwijseenheid aanbod`, `Leergelegenheid`, `Aanmelding`, `Keuzedeel aanbod verbintenis`, `Onderwijseenheid aanbod verbintenis`, `Inschrijving`, `Lesgelegenheid`, `Lesgroep`, `Leergelegenheid verbintenis`. **Verandert:** `Keuzedeel aanbod`, `Planningsgroep`. **Stroomt:** Onderwijscatalogus naar Student Keuze Systeem (SKS); Planningssysteem naar Student Keuze Systeem (SKS); Student Keuze Systeem (SKS) naar Planningssysteem; Planningssysteem naar Onderwijscatalogus; Student Keuze Systeem (SKS) naar Kernregistratie systeem studenten (KRS); Kernregistratie systeem studenten (KRS) naar Student volg systeem (SVS); Kernregistratie systeem studenten (KRS) naar Student Keuze Systeem (SKS); Planningssysteem naar Roostersysteem; Roostersysteem naar Student Keuze Systeem (SKS); Student Keuze Systeem (SKS) naar Leer management systeem (LMS). **MORA-hoofdproces:** Plannen en roosteren.

![De hoofdplaat met de stromen van fase 6 gemarkeerd](img/hoofdplaat/f6.svg)

De gemarkeerde lijnen zijn de stromen die deze fase raakt, met het beeld waarin ze staan; een gestippelde lijn is een stroom die de plaat nog niet kent.

### F6-01 - Planner maakt het keuzedeelaanbod per laag

![ontstaat: Keuzedeel kiesbaar maken in het studentkeuzesysteem](img/regels/f6-01-planner-maakt-het-keuzedeelaanbod-per-laag.svg)

**Herkomst:** uit [F1-08](#f1-08---onderwijsontwerper-geeft-keuzedelen-en-minor-een-eigen-specificatie): `Keuzedeel specificatie` K0037 Farmaceutische Patientenzorg (480 SBU, aard verdiepend), beroepsspecifiek keuzedeel; `Onderwijseenheid specificatie` D1-K1 Voert farmaceutische patientenzorg uit; `Leeronderdeel specificatie` Het medicatieoverzicht opstellen; `Leeronderdeel specificatie` Zorg aan specifieke doelgroepen.

### F6-02 - Onderwijscatalogus ontsluit specificatie en keuzeregels naar het studentkeuzesysteem

![stroomt: Keuzedeel kiesbaar maken in het studentkeuzesysteem](img/regels/f6-02-onderwijscatalogus-ontsluit-specificatie-en-keuzeregels-naar-het-studentkeuzesysteem.svg)

**Interactie:** Onderwijscatalogus naar Student Keuze Systeem (SKS), zonder koppelingspecificatie. Op de [hoofdplaat](#de-hoofdplaat-als-kaart) en in de faseplaat hierboven staat deze lijn gemarkeerd met F6-02.

### F6-03 - Planningssysteem ontsluit het geplande aanbod naar het studentkeuzesysteem

![stroomt: Keuzedeel kiesbaar maken in het studentkeuzesysteem](img/regels/f6-03-planningssysteem-ontsluit-het-geplande-aanbod-naar-het-studentkeuzesysteem.svg)

**Interactie:** Planningssysteem naar Student Keuze Systeem (SKS), zonder koppelingspecificatie. Op de [hoofdplaat](#de-hoofdplaat-als-kaart) en in de faseplaat hierboven staat deze lijn gemarkeerd met F6-03.

### F6-04 - Jochem en medestudenten kiezen keuzedeel K0037

![ontstaat: Keuzedeel kiezen in het studentkeuzesysteem](img/regels/f6-04-jochem-en-medestudenten-kiezen-keuzedeel-k0037.svg)

**Herkomst:** uit [F6-01](#f6-01---planner-maakt-het-keuzedeelaanbod-per-laag): `Keuzedeel aanbod` K0037 Farmaceutische Patientenzorg, periode 7, locatie A: per laag uitgewerkt, 1 onderwijseenheid en 2 leergelegenheden; `Onderwijseenheid aanbod` D1-K1, periode 7, locatie A: tot 24 plaatsen.

### F6-05 - Studentkeuzesysteem stuurt Jochems verbintenissen op K0037 naar het planningssysteem

![stroomt: Keuzedeel kiezen in het studentkeuzesysteem](img/regels/f6-05-studentkeuzesysteem-stuurt-jochems-verbintenissen-op-k0037-naar-het-planningssysteem.svg)

**Interactie:** Student Keuze Systeem (SKS) naar Planningssysteem, zonder koppelingspecificatie. Op de [hoofdplaat](#de-hoofdplaat-als-kaart) en in de faseplaat hierboven staat deze lijn gemarkeerd met F6-05.

### F6-06 - Planner deelt de keuzes in de capaciteitsgroep van K0037 in

![ontstaat: Definitieve keuzes verwerken naar groepen en capaciteit](img/regels/f6-06-planner-deelt-de-keuzes-in-de-capaciteitsgroep-van-k0037-in.svg)

**Herkomst:** uit [F1-08](#f1-08---onderwijsontwerper-geeft-keuzedelen-en-minor-een-eigen-specificatie): `Keuzedeel specificatie` K0037 Farmaceutische Patientenzorg (480 SBU, aard verdiepend), beroepsspecifiek keuzedeel; `Onderwijseenheid specificatie` D1-K1 Voert farmaceutische patientenzorg uit; `Leeronderdeel specificatie` Het medicatieoverzicht opstellen; `Leeronderdeel specificatie` Zorg aan specifieke doelgroepen.

### F6-07 - Planningssysteem stuurt het bijgewerkte keuzedeelaanbod naar de onderwijscatalogus

![stroomt: Planbaar aanbod actualiseren](img/regels/f6-07-planningssysteem-stuurt-het-bijgewerkte-keuzedeelaanbod-naar-de-onderwijscatalogus.svg)

**Interactie:** Planningssysteem naar Onderwijscatalogus, OC-P&R. Op de [hoofdplaat](#de-hoofdplaat-als-kaart) en in de faseplaat hierboven staat deze lijn gemarkeerd met F6-07.

### F6-08 - Studentkeuzesysteem stuurt Jochems verbintenissen op K0037 naar de kernregistratie

![stroomt: Keuzedeel formeel inschrijven](img/regels/f6-08-studentkeuzesysteem-stuurt-jochems-verbintenissen-op-k0037-naar-de-kernregistratie.svg)

**Interactie:** Student Keuze Systeem (SKS) naar Kernregistratie systeem studenten (KRS), zonder koppelingspecificatie. Op de [hoofdplaat](#de-hoofdplaat-als-kaart) en in de faseplaat hierboven staat deze lijn gemarkeerd met F6-08.

### F6-09 - Studentadministratie schrijft Jochem in op het keuzedeel

![ontstaat: Keuzedeel formeel inschrijven](img/regels/f6-09-studentadministratie-schrijft-jochem-in-op-het-keuzedeel.svg)

### F6-10 - Kernregistratie stuurt de verbintenissen op K0037 naar het studentvolgsysteem

![stroomt: Keuzedeel formeel inschrijven](img/regels/f6-10-kernregistratie-stuurt-de-verbintenissen-op-k0037-naar-het-studentvolgsysteem.svg)

**Interactie:** Kernregistratie systeem studenten (KRS) naar Student volg systeem (SVS), geen pijl op de hoofdplaat. In de faseplaat hierboven staat deze lijn gestippeld met F6-10.

### F6-11 - Kernregistratie meldt de inschrijving op K0037 terug aan het studentkeuzesysteem

![stroomt: Keuzedeel formeel inschrijven](img/regels/f6-11-kernregistratie-meldt-de-inschrijving-op-k0037-terug-aan-het-studentkeuzesysteem.svg)

**Interactie:** Kernregistratie systeem studenten (KRS) naar Student Keuze Systeem (SKS), zonder koppelingspecificatie. Op de [hoofdplaat](#de-hoofdplaat-als-kaart) en in de faseplaat hierboven staat deze lijn gemarkeerd met F6-11.

### F6-12 - Planningssysteem stuurt de leergelegenheden van K0037 naar het roostersysteem

![stroomt: Gekozen keuzedeel roosteren en deelnemers delen](img/regels/f6-12-planningssysteem-stuurt-de-leergelegenheden-van-k0037-naar-het-roostersysteem.svg)

**Interactie:** Planningssysteem naar Roostersysteem, zonder koppelingspecificatie. Op de [hoofdplaat](#de-hoofdplaat-als-kaart) en in de faseplaat hierboven staat deze lijn gemarkeerd met F6-12.

### F6-13 - Roosteraar roostert K0037 voor Jochem

![ontstaat: Gekozen keuzedeel roosteren en deelnemers delen](img/regels/f6-13-roosteraar-roostert-k0037-voor-jochem.svg)

**Herkomst:** uit [F6-06](#f6-06---planner-deelt-de-keuzes-in-de-capaciteitsgroep-van-k0037-in): `Planningsgroep` K0037-P7-1: capaciteitsgroep tot 24, 18 studenten ingedeeld. Uit [F6-09](#f6-09---studentadministratie-schrijft-jochem-in-op-het-keuzedeel): `Onderwijseenheid aanbod verbintenis` Jochem op D1-K1, periode 7.

### F6-14 - Roostersysteem ontsluit de geroosterde leergelegenheid naar het studentkeuzesysteem

![stroomt: Gekozen keuzedeel roosteren en deelnemers delen](img/regels/f6-14-roostersysteem-ontsluit-de-geroosterde-leergelegenheid-naar-het-studentkeuzesysteem.svg)

**Interactie:** Roostersysteem naar Student Keuze Systeem (SKS), zonder koppelingspecificatie. Op de [hoofdplaat](#de-hoofdplaat-als-kaart) en in de faseplaat hierboven staat deze lijn gemarkeerd met F6-14.

### F6-15 - Roostersysteem stuurt Jochems verbintenis en lesgroep naar het studentkeuzesysteem

![stroomt: Gekozen keuzedeel roosteren en deelnemers delen](img/regels/f6-15-roostersysteem-stuurt-jochems-verbintenis-en-lesgroep-naar-het-studentkeuzesysteem.svg)

**Interactie:** Roostersysteem naar Student Keuze Systeem (SKS), zonder koppelingspecificatie. Op de [hoofdplaat](#de-hoofdplaat-als-kaart) en in de faseplaat hierboven staat deze lijn gemarkeerd met F6-15.

### F6-16 - Studentkeuzesysteem stuurt verbintenis en lesgroep naar het LMS

![stroomt: Gekozen keuzedeel roosteren en deelnemers delen](img/regels/f6-16-studentkeuzesysteem-stuurt-verbintenis-en-lesgroep-naar-het-lms.svg)

**Interactie:** Student Keuze Systeem (SKS) naar Leer management systeem (LMS), zonder koppelingspecificatie. Op de [hoofdplaat](#de-hoofdplaat-als-kaart) en in de faseplaat hierboven staat deze lijn gemarkeerd met F6-16.

### Variant capaciteitsgestuurd

In deze vorm liggen de groepen KD-A en KD-B sinds F2-C01 vast op capaciteit. De keuze in F6-04 geldt hier als animo, en de animocheck (F6-C01) toetst de capaciteitsplanning. De groep die blijft, gaat naar het roostersysteem (F6-C02), en de studenten kiezen er een plek in (F6-C03). De keuze valt op de onderwijseenheid, net als in de basis. F6-07 neemt de uitkomst van de animocheck mee, en F6-08 geldt ook hier.

Hieraan gaan vooraf: [F6-01](#f6-01---planner-maakt-het-keuzedeelaanbod-per-laag), [F6-02](#f6-02---onderwijscatalogus-ontsluit-specificatie-en-keuzeregels-naar-het-studentkeuzesysteem), [F6-03](#f6-03---planningssysteem-ontsluit-het-geplande-aanbod-naar-het-studentkeuzesysteem), [F6-04](#f6-04---jochem-en-medestudenten-kiezen-keuzedeel-k0037), [F6-05](#f6-05---studentkeuzesysteem-stuurt-jochems-verbintenissen-op-k0037-naar-het-planningssysteem).

Vervalt in deze vorm of schuift hierheen: [F6-06](#f6-06---planner-deelt-de-keuzes-in-de-capaciteitsgroep-van-k0037-in), [F6-09](#f6-09---studentadministratie-schrijft-jochem-in-op-het-keuzedeel).

![Hoofdplaat met de stromen van fase 6 in de variant capaciteitsgestuurd gemarkeerd](img/hoofdplaat/f6-capaciteitsgestuurd.svg)

#### F6-C01 - Planner toetst de capaciteitsplanning aan de animo

![ontstaat: Capaciteitsplanning toetsen aan de animo](img/regels/f6-c01-planner-toetst-de-capaciteitsplanning-aan-de-animo.svg)

#### F6-C02 - Planningssysteem geeft de vastgestelde groep KD-A aan het roostersysteem

![stroomt: Vastgestelde groep aan het roostersysteem geven](img/regels/f6-c02-planningssysteem-geeft-de-vastgestelde-groep-kd-a-aan-het-roostersysteem.svg)

**Interactie:** Planningssysteem naar Roostersysteem, zonder koppelingspecificatie. Op de [hoofdplaat](#de-hoofdplaat-als-kaart) en in de faseplaat hierboven staat deze lijn gemarkeerd met F6-C02.

#### F6-C03 - Jochem kiest een plek in de vastgestelde groep

![ontstaat: Plek kiezen binnen de vastgestelde groep](img/regels/f6-c03-jochem-kiest-een-plek-in-de-vastgestelde-groep.svg)

#### F6-C04 - Planner wijst Jochem toe binnen de capaciteit

![ontstaat: Toewijzen binnen de capaciteit](img/regels/f6-c04-planner-wijst-jochem-toe-binnen-de-capaciteit.svg)

## Fase 7: Bijsturen planning en aanbod

De fase in detail: [kaderscenario leerroute 1, fase 7](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-7--bijsturen-planning-en-aanbod).

**Ontstaat:** geen nieuwe objecttypen; deze fase raakt bestaande objecttypen. **Verandert:** `Plaatsingsgroep`, `Onderwijseenheid aanbod verbintenis`, `Onderwijseenheid aanbod`. **Stroomt:** Kernregistratie systeem studenten (KRS) naar Planningssysteem; Planningssysteem naar Onderwijscatalogus; Planningssysteem naar Roostersysteem. **MORA-hoofdproces:** Plannen en roosteren.

![De hoofdplaat met de stromen van fase 7 gemarkeerd](img/hoofdplaat/f7.svg)

De gemarkeerde lijnen zijn de stromen die deze fase raakt, met het beeld waarin ze staan; een gestippelde lijn is een stroom die de plaat nog niet kent.

### F7-01 - Planner verzamelt afwijkingen in een plaatsingsgroep

![ontstaat: Afwijkingen verzamelen in een planningsgroep](img/regels/f7-01-planner-verzamelt-afwijkingen-in-een-plaatsingsgroep.svg)

### F7-02 - Planner annuleert de verbintenis op de onderwijseenheid

![ontstaat: Bestaande verbintenissen annuleren](img/regels/f7-02-planner-annuleert-de-verbintenis-op-de-onderwijseenheid.svg)

### F7-03 - Kernregistratie stuurt de plaatsingsgroep naar het planningssysteem

![stroomt: Bestaande verbintenissen annuleren](img/regels/f7-03-kernregistratie-stuurt-de-plaatsingsgroep-naar-het-planningssysteem.svg)

**Interactie:** Kernregistratie systeem studenten (KRS) naar Planningssysteem, zonder koppelingspecificatie. Op de [hoofdplaat](#de-hoofdplaat-als-kaart) en in de faseplaat hierboven staat deze lijn gemarkeerd met F7-03.

### F7-04 - Planner maakt nieuw aanbod voor de plaatsingsgroep

![ontstaat: Nieuw aanbod maken en publiceren](img/regels/f7-04-planner-maakt-nieuw-aanbod-voor-de-plaatsingsgroep.svg)

### F7-05 - Planningssysteem stuurt het bijgestuurde aanbod naar de onderwijscatalogus

![stroomt: Nieuw aanbod maken en publiceren](img/regels/f7-05-planningssysteem-stuurt-het-bijgestuurde-aanbod-naar-de-onderwijscatalogus.svg)

**Interactie:** Planningssysteem naar Onderwijscatalogus, OC-P&R. Op de [hoofdplaat](#de-hoofdplaat-als-kaart) en in de faseplaat hierboven staat deze lijn gemarkeerd met F7-05.

### F7-06 - Planningssysteem stuurt de nieuwe leergelegenheden naar het roostersysteem

![stroomt: Nieuw aanbod maken en publiceren](img/regels/f7-06-planningssysteem-stuurt-de-nieuwe-leergelegenheden-naar-het-roostersysteem.svg)

**Interactie:** Planningssysteem naar Roostersysteem, zonder koppelingspecificatie. Op de [hoofdplaat](#de-hoofdplaat-als-kaart) en in de faseplaat hierboven staat deze lijn gemarkeerd met F7-06.

### Variant capaciteitsgestuurd

Bij bijsturen blijft de bestaande planningsgroep staan: een plek die vrijkomt, gaat binnen de capaciteit terug naar het studentkeuzesysteem.

![Hoofdplaat met de stromen van fase 7 in de variant capaciteitsgestuurd gemarkeerd](img/hoofdplaat/f7-capaciteitsgestuurd.svg)

#### F7-C01 - Planner verwerkt een vrijgekomen plek binnen de capaciteit

![ontstaat: Vrijgekomen plek binnen de capaciteit verwerken](img/regels/f7-c01-planner-verwerkt-een-vrijgekomen-plek-binnen-de-capaciteit.svg)

#### F7-C02 - Planningssysteem ontsluit de vrije plek naar het studentkeuzesysteem

![stroomt: Vrije plek ontsluiten naar het studentkeuzesysteem](img/regels/f7-c02-planningssysteem-ontsluit-de-vrije-plek-naar-het-studentkeuzesysteem.svg)

**Interactie:** Planningssysteem naar Student Keuze Systeem (SKS), zonder koppelingspecificatie. Op de [hoofdplaat](#de-hoofdplaat-als-kaart) en in de faseplaat hierboven staat deze lijn gemarkeerd met F7-C02.

## Fase 8: Examineren, vaststellen en diplomeren

De fase in detail: [kaderscenario leerroute 1, fase 8](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-8--examineren-vaststellen-en-diplomeren).

**Ontstaat:** `Examengelegenheid`, `Examengelegenheid verbintenis`, `Examengelegenheid resultaat`, `Zitting`, `Zittingsrapport`, `Examendossier`, `Summatief resultaat`, `Summatieve beoordeling`, `Opleidingsprogramma resultaat`, `Keuzedeel resultaat`, `Opleiding resultaat`, `Waarde document (diploma / certificaat)`. **Stroomt:** Toets- en examen afname systeem naar Student volg systeem (SVS); Student volg systeem (SVS) naar Kernregistratie systeem studenten (KRS). **MORA-hoofdproces:** Examens uitvoeren en vaststellen; diplomeren.

![De hoofdplaat met de stromen van fase 8 gemarkeerd](img/hoofdplaat/f8.svg)

De gemarkeerde lijnen zijn de stromen die deze fase raakt, met het beeld waarin ze staan; een gestippelde lijn is een stroom die de plaat nog niet kent.

### F8-01 - Examinator maakt examengelegenheden uit de examenspecificatie

![ontstaat: Examenspecificaties omzetten in examengelegenheden](img/regels/f8-01-examinator-maakt-examengelegenheden-uit-de-examenspecificatie.svg)

### F8-02 - SLB'er zet Jochem op de kandidatenlijst

![ontstaat: Kandidatenlijsten samenstellen](img/regels/f8-02-slb-er-zet-jochem-op-de-kandidatenlijst.svg)

### F8-03 - Examinator, beoordelaar en surveillant nemen het examen af en beoordelen het

![ontstaat: Zitting uitvoeren en resultaten doorgeven](img/regels/f8-03-examinator-beoordelaar-en-surveillant-nemen-het-examen-af-en-beoordelen-het.svg)

### F8-04 - Afnamesysteem stuurt het examenresultaat naar het studentvolgsysteem

![stroomt: Zitting uitvoeren en resultaten doorgeven](img/regels/f8-04-afnamesysteem-stuurt-het-examenresultaat-naar-het-studentvolgsysteem.svg)

**Interactie:** Toets- en examen afname systeem naar Student volg systeem (SVS), geen pijl op de hoofdplaat. In de faseplaat hierboven staat deze lijn gestippeld met F8-04.

### F8-05 - Examencommissie stelt het resultaat summatief vast

![ontstaat: Summatief vaststellen](img/regels/f8-05-examencommissie-stelt-het-resultaat-summatief-vast.svg)

### F8-06 - Studentvolgsysteem stuurt de vaststelling naar de kernregistratie

![stroomt: Summatief vaststellen](img/regels/f8-06-studentvolgsysteem-stuurt-de-vaststelling-naar-de-kernregistratie.svg)

**Interactie:** Student volg systeem (SVS) naar Kernregistratie systeem studenten (KRS), geen pijl op de hoofdplaat. In de faseplaat hierboven staat deze lijn gestippeld met F8-06.

### F8-07 - Examencommissie registreert kwalificering en diploma

![ontstaat: Kwalificering en diplomering registreren](img/regels/f8-07-examencommissie-registreert-kwalificering-en-diploma.svg)

## Bijlage: alle objecttypen per begrippenfamilie

Per objecttype het beeld waarin hij verschijnt (het ID uit de kop), de instantie voor Jochem, de fase, de status van de definitie in de begrippenlijst en het OEAPI-object uit de mapping. De laatste twee kolommen zijn voor de lezer.

### Kwalificatiekader

| Objecttype | Beeld | Jochem | Fase | Aanname | Definitie | OEAPI | Heet bij u | Hangt bij u onder |
|---|---|---|---|---|---|---|---|---|
| Eindkwalificatie |  | regels volgen na 30 september |  |  | nog te definieren | geen equivalent | | |
| Kerntaak | F1-01 | B1-K1 Biedt farmaceutische patiëntenzorg | 1 |  | ja | geen equivalent | | |
| Keuzedeel |  | regels volgen na 30 september |  |  | nog te definieren | geen equivalent | | |
| Kwalificatie | F1-01 | Apothekersassistent, 27141 | 1 |  | ja | geen equivalent | | |
| Kwalificatie dossier | F1-01 | Apothekersassistent, crebo 23450 | 1 |  | ja | geen equivalent | | |
| Kwalificatiestructuur SBB |  | regels volgen na 30 september |  |  | nog te definieren | geen equivalent | | |
| Landelijk Opleidingsprofiel |  | regels volgen na 30 september |  |  | nog te definieren | geen equivalent | | |
| Werkproces | F1-01 | B1-K1-W1 Neemt de zorg-/adviesvraag in behandeling | 1 |  | ja | geen equivalent | | |
| Werkveld of beroepenveld of deelnemer competentie |  | regels volgen na 30 september |  |  | nog te definieren | geen equivalent | | |

### Onderwijsspecificatie

| Objecttype | Beeld | Jochem | Fase | Aanname | Definitie | OEAPI | Heet bij u | Hangt bij u onder |
|---|---|---|---|---|---|---|---|---|
| Examenonderdeelspecificatie | F1-09 | Proeve van bekwaamheid B1-K1: schaal onvoldoende, voldoende of goed, afname op de bpv-werkplek, 120 minuten, eigen protocollenmap toegestaan, twee pogingen | 1 | ja | ja | TestComponent | | |
| Keuzedeel specificatie | F1-08 | K0262 ARBO, kwaliteitszorg en hulpverlening geschikt voor niveau 3 (240 SBU), generiek keuzedeel | 1 |  | nog te definieren | Programme | | |
| Keuzedeelruimte | F1-07 | 720 SBU, mbo-4: te vullen met 480 SBU beroepsspecifiek en 240 SBU generiek | 1 |  | ja | Programme | | |
| Leeronderdeel specificatie | F1-05 | Baliegesprekken 101 | 1 |  | ja | LearningComponent | | |
| Les specificatie | F4-02 | Les 1 Introductie WHAM-vragen en triage | 4 |  | ja | LearningComponent | | |
| Minor ruimte |  | regels volgen na 30 september |  |  | nog te definieren | Programme | | |
| Minor specificatie | F1-08 | Farmacotherapie en patiëntveiligheid, 30 EC (hbo-bachelor NLQF 6) | 1 | ja | nog te definieren | Programme | | |
| Nominale Leerroute |  | regels volgen na 30 september | 1 |  | ja | Programme | | |
| Onderwijseenheid specificatie | F1-05 | Blok B1-K1 Biedt farmaceutische patiëntenzorg | 1 |  | ja | Course | | |
| Onderwijslocatie type | F4-06 | Simulatieruimte apotheekbalie, 24 plaatsen | 4 |  | nog te definieren | roomType | | |
| Onderwijsvorm | F2-01 | Praktijkles in een praktijkruimte, met rollenspel | 2 |  | nog te definieren | geen equivalent | | |
| Opleiding specificatie | F1-07 | Apothekersassistent, versie 2026.1 | 1 |  | nog te definieren | Programme | | |
| Opleidingsprogramma specificatie | F1-07 | BOL voltijd, diplomaprogramma | 1 |  | ja | Programme | | |
| Student keuze regelset | F1-07 | 480 SBU uit de beroepsspecifieke keuzedelen: K0037 Farmaceutische Patientenzorg; 240 SBU uit de generieke keuzedelen: K0262 ARBO, kwaliteitszorg en hulpverlening, of Duurzaam ondernemen | 1 |  | nog te definieren | geen equivalent | | |
| Toetsonderdeel specificatie | F1-09 | Praktijktoets baliegesprek (OSCE), summatief: schaal 1,0 tot 10,0 met een decimaal, afname in de simulatieapotheek, 30 minuten, geen hulpmiddelen, twee pogingen | 1 |  | ja | TestComponent | | |

### Onderwijsaanbod

| Objecttype | Beeld | Jochem | Fase | Aanname | Definitie | OEAPI | Heet bij u | Hangt bij u onder |
|---|---|---|---|---|---|---|---|---|
| Examengelegenheid | F8-01 | Proeve van bekwaamheid B1-K1, periode 12 | 8 | ja | ja | TestComponentOffering | | |
| Keuzedeel aanbod | F2-08 | K0037 Farmaceutische Patientenzorg, periode 7, locatie A | 2 |  | nog te definieren | ProgrammeOffering | | |
| Leergelegenheid | F2-08 | Baliegesprekken 101, periode 1, vier groepen van 24 | 2 |  | nog te definieren | LearningComponentOffering | | |
| Lesgelegenheid | F4-08 | Les 1, week 1, een simulatieruimte, een docent farmacie (concept) | 4 |  | nog te definieren | LearningComponentOffering | | |
| Minor aanbod |  | regels volgen na 30 september |  |  | nog te definieren | ProgrammeOffering | | |
| Onderwijseenheid aanbod | F2-08 | B1-K1, leerjaar 1, periode 1 tot 4 | 2 |  | nog te definieren | CourseOffering | | |
| Onderwijslocatie | F4-09 | Lokaal 2.14, simulatieruimte, gebouw C, Campus Zuid (locatie A) | 4 |  | nog te definieren | Building, Room | | |
| Opleiding aanbod | F2-08 | Apothekersassistent 2026: vier perioden, 96 plaatsen | 2 |  | ja | ProgrammeOffering | | |
| Opleidingsaanbod van Instelling | F2-08 | ROC Leren Zonder Drempels: ambitie en verwachte instroom voor cohort 2026 | 2 | ja | ja | geen equivalent | | |
| Opleidingsprogramma aanbod | F2-08 | Regulier BOL 2026: tot 96 studenten | 2 |  | nog te definieren | ProgrammeOffering | | |
| Toetsgelegenheid | F2-08 | Praktijktoets baliegesprek (OSCE), einde periode 1 | 2 |  | ja | TestComponentOffering | | |

### Onderwijsverbintenis

| Objecttype | Beeld | Jochem | Fase | Aanname | Definitie | OEAPI | Heet bij u | Hangt bij u onder |
|---|---|---|---|---|---|---|---|---|
| Examengelegenheid verbintenis | F8-02 | Jochem op de proeve, periode 12 | 8 |  | ja | TestComponentOfferingAssociation | | |
| Inschrijving | F3-06 | Juni 2026 | 3 |  | ja | geen equivalent | | |
| Keuzedeel aanbod verbintenis | F6-04 | Jochem op K0037 Farmaceutische Patientenzorg, periode 7 | 6 |  | nog te definieren | ProgrammeOfferingAssociation | | |
| Leergelegenheid verbintenis | F4-10 | Jochem op Baliegesprekken 101, periode 1 | 4 |  | nog te definieren | LearningComponentOfferingAssociation | | |
| Lesgelegenheid verbintenis | F4-10 | Jochem op les 1, 1 september 09:00 | 4 |  | nog te definieren | LearningComponentOfferingAssociation | | |
| Lesgroep | F4-06 | Baliegesprekken 101-A: de 24 studenten van APO26-1A, nog zonder namen | 4 |  | ja | Group | | |
| Minor aanbod verbintenis |  | regels volgen na 30 september |  |  | nog te definieren | ProgrammeOfferingAssociation | | |
| Onderwijseenheid aanbod verbintenis | F4-10 | Jochem op B1-K1, leerjaar 1 | 4 |  | nog te definieren | CourseOfferingAssociation | | |
| Opleiding aanbod verbintenis | F3-03 | Jochem op Apothekersassistent 2026, aangemeld | 3 |  | nog te definieren | ProgrammeOfferingAssociation | | |
| Opleidingsprogramma aanbod verbintenis | F3-03 | Jochem op Regulier BOL 2026, aangemeld | 3 |  | nog te definieren | ProgrammeOfferingAssociation | | |
| Plaatsingsgroep | F2-08 | APO26-1A: prognose 24 studenten, de eerste van vier plaatsingsgroepen | 2 |  | nog te definieren | Group | | |
| Planningsgroep | F2-08 | B1-K1 periode 1: APO26-1A, 24 studenten | 2 |  | ja | Group | | |
| Toetsgelegenheid verbintenis | F5-02 | Jochem op de OSCE, einde periode 1, via zijn plaatsingsgroep | 5 |  | ja | TestComponentOfferingAssociation | | |

### Onderwijsresultaat

| Objecttype | Beeld | Jochem | Fase | Aanname | Definitie | OEAPI | Heet bij u | Hangt bij u onder |
|---|---|---|---|---|---|---|---|---|
| Aanwezigheid | F5-01 | Deelname Baliegesprekken 101: 90 procent van de lesgelegenheden bijgewoond | 5 |  | nog te definieren | geen equivalent | | |
| Examengelegenheid resultaat | F8-03 | Proeve B1-K1: voldoende | 8 |  | nog te definieren | Result | | |
| Formatief resultaat | F5-03 | Quiz WHAM-vragen: 8 | 5 | ja | ja | geen equivalent | | |
| Formatieve beoordeling | F5-03 | Op koers voor B1-K1-W1 | 5 | ja | ja | geen equivalent | | |
| Keuzedeel resultaat | F8-05 | K0037 Farmaceutische Patientenzorg: voldoende | 8 |  | nog te definieren | Result | | |
| Leergelegenheid resultaat | F5-03 | Baliegesprekken 101 afgerond, periode 1 | 5 |  | nog te definieren | Result | | |
| Lesgelegenheid resultaat | F5-01 | Les 1 gevolgd | 5 |  | nog te definieren | Result | | |
| Minor resultaat |  | regels volgen na 30 september |  |  | nog te definieren | Result | | |
| Onderwijseenheid resultaat | F5-05 | B1-K1: in uitvoering, twee van vier leeronderdelen afgerond | 5 |  | nog te definieren | Result | | |
| Opleiding resultaat | F8-07 | Apothekersassistent 2026: gediplomeerd | 8 |  | nog te definieren | Result | | |
| Opleidingsprogramma resultaat | F8-05 | Regulier BOL 2026: alle kerntaken en keuzedelen voldoende | 8 |  | nog te definieren | Result | | |
| Summatief resultaat | F8-05 | B1-K1: voldoende, vastgesteld | 8 |  | ja | geen equivalent | | |
| Summatieve beoordeling | F8-05 | Examencommissie, juni 2029 | 8 | ja | ja | geen equivalent | | |
| Toetsgelegenheid resultaat | F5-03 | OSCE: voldoende | 5 |  | nog te definieren | Result | | |

### Resultaatstructuur

| Objecttype | Beeld | Jochem | Fase | Aanname | Definitie | OEAPI | Heet bij u | Hangt bij u onder |
|---|---|---|---|---|---|---|---|---|
| Examenonderdeel weging | F1-09 | Proeve van bekwaamheid B1-K1: weging 2 | 1 | ja | nog te definieren | geen equivalent | | |
| Formatieve resultaat structuur | F5-03 | Voortgang Baliegesprekken 101: quiz WHAM-vragen en rollenspel, schaal 1,0 tot 10,0 met een decimaal | 5 | ja | ja | geen equivalent | | |
| Persoonlijke ontwikkeling | F5-03 | Jochems ontwikkeling in periode 1 | 5 | ja | nog te definieren | geen equivalent | | |
| Summatief Afrondingscriterium | F1-09 | Alle kerntaken voldoende, de keuzedeelruimte gevuld en afgerond, en het basisdeel behaald: Nederlands en rekenen op 2F of 3F met een eigen regeling, Engels en loopbaan en burgerschap voldaan | 1 |  | nog te definieren | geen equivalent | | |
| Summatieve resultaat structuur | F1-02 | Eerste opzet: kerntaken en keuzedelen, alle voldoende | 1 | ja | ja | geen equivalent | | |
| Toetsonderdeel weging | F5-03 | Quiz WHAM-vragen: weging 1 | 5 | ja | nog te definieren | geen equivalent | | |

### Buiten de kolommen (persoon, groep, cohort, verzoek)

| Objecttype | Beeld | Jochem | Fase | Aanname | Definitie | OEAPI | Heet bij u | Hangt bij u onder |
|---|---|---|---|---|---|---|---|---|
| Aanmelding | F3-03 | April 2026, Apothekersassistent BOL | 3 |  | ja | geen equivalent | | |
| Cohort | F1-02 | Cohort 2026 | 1 |  | ja | geen equivalent | | |
| Examenplan | F1-02 | Examenplan Apothekersassistent, cohort 2026 | 1 | ja | ja | geen equivalent | | |
| Expertise of functieprofiel | F4-06 | Docent farmacie met baliepraktijk, drie beschikbaar in periode 1 | 4 |  | nog te definieren | geen equivalent | | |
| Medewerker | F2-05 | Docent 4711, apothekersassistent-docent | 2 | ja | ja | geen equivalent | | |
| Onderwijslocatie vlekkenplan |  | regels volgen na 30 september |  |  | nog te definieren | geen equivalent | | |
| Organisatie-eenheid |  | regels volgen na 30 september |  |  | nog te definieren | geen equivalent | | |
| Persoon | F3-03 | Jochem, 17, na het vmbo | 3 |  | nog te definieren | Person | | |
| Student | F3-05 | Jochem, cohort 2026 | 3 |  | ja | geen equivalent | | |
| Verzoek tot Aanbod / Intekening op specificatie | F2-02 | Planopgave Apothekersassistent, cohort 2026, met het keuzedeel K0037 | 2 | ja | ja | geen equivalent | | |
| Waarde document (diploma / certificaat) | F8-07 | Diploma Apothekersassistent, juli 2029 | 8 |  | ja | geen equivalent | | |

## Vragen aan de kerngroep

De vragen die de regels zelf oproepen, met de regel waar de vraag zichtbaar wordt. Feedback, geen commitment.

1. Het cohort hangt op de plaat aan de student (Student heeft toegang tot Cohort / periode), terwijl een student meerdere verbintenissen kan hebben die elk op een eigen moment starten. Hoort het cohort op de verbintenis, zoals Luke voorstelt in Public PR 104? (F1-02, `Cohort`)
2. De plaat kent een `Student keuze regelset` zonder onderverdeling; hier draagt zij twee keuzeblokken, een beroepsspecifiek en een generiek. Heeft een regelset eigen keuzeblokken nodig (zie #409 en #331)? (F1-07, `Student keuze regelset`)
3. Het basisdeel (Nederlands, rekenen, Engels, loopbaan en burgerschap) is een generiek examenonderdeel uit het kwalificatiedossier met een eigen zak-slaagregeling. De plaat kent er geen objecttype voor en source.json geen waarde, dus is er geen manier om naar het landelijke onderdeel te verwijzen. Hoort dat erbij? (F1-09, `Examenonderdeelspecificatie`)
4. Het logisch gegevensmodel laat een resultaateenheid een keuzedeelruimte beoordelen, de plaat kent die relatie niet. Hoort de keuzedeelruimte in de summatieve resultaatstructuur? (F1-12, `Keuzedeelruimte`)
5. De catalogus clustert leeronderdelen inhoudelijk tot leergelegenheden, en zo'n leergelegenheid draagt leeronderdelen van verschillende onderwijseenheden. Op de plaat is Leergelegenheid een aanbodobject onder Onderwijseenheid aanbod, en aan de specificatiekant ontbreekt een container voor dat cluster. Hoort er een gewenste leergelegenheid bij? (F2-01, `Leeronderdeel specificatie`)
6. Planning krijgt de begeleide onderwijstijd, het ruimtetype en de docentexpertise per specificatieniveau. Op de leeronderdeel- en onderwijseenheidspecificatie staan die waarden hier; op de opleidings- en programmaspecificatie niet. Heeft planning die waarden ook als totaal per opleiding en per programma nodig? (F2-03, `Verzoek tot Aanbod / Intekening op specificatie`)
7. Wordt deze terugkoppeling een koppeling in OKx, of blijft zij buiten de uitwisseling? Een telefoontje naar de ontwerper is hier een logische vorm, en een volledige interface in de planningsapplicatie vraagt veel informatie. Zie issue 439. (F2-04, `Verzoek tot Aanbod / Intekening op specificatie`)

### Vragen, vervolg (2 van 3)

8. Komt `Prognose` als objecttype in het informatiemodel, met relaties naar het opleidingsaanbod (voorspelt de instroom van) en de plaatsingsgroep (wordt opgeknipt in)? Nu staat zij als voorstel (sparsessie 25 november 2026, #538). (F2-05, `Prognose`)
9. Komt het signaal dat de jaarplanning niet rond komt uit het planningssysteem, uit de onderwijscatalogus, of uit beide? Zie issue 436. (F2-06, `Jaarplanningsbeperkingen`)
10. De conceptplaat noemt hier Examenmoment, Examen instrument en Examen. Het OKx-framework kent examenspecificatie, examengelegenheid en examenresultaat, en het exameninstrument hoort bij de specificatie. Het grootste deel hiervan valt buiten de scope van OKx. Komt de conceptplaat op deze termen, en wat daarvan komt binnen de scope? Zie issue 438. (F2-07, `Jaarplanning`)
11. Op de plaat is een `Planningsgroep` een deel (compositie) van een `Plaatsingsgroep`. De herkansingsgroep en de capaciteitsgroep van K0037 halen studenten uit meer plaatsingsgroepen; In #579 (vraag 1) noemt Niels optie c, de compositie zoals de plaat haar nu tekent, 'een kern van correctheid'. Past de relatie zo, of hoort er voor die groepen een andere? (F2-08, `Planningsgroep`)
12. Het intakesysteem voert de intake uit (F3-05) maar is niet de afzender van de inschrijving: de plaat laat die lijn van de voorziening naar de kernregistratie lopen. Wat gaat er dan terug van het intakesysteem naar de voorziening, en langs welke lijn? De plaat kent geen stroom van het intakesysteem naar de voorziening. (F3-07, `Inschrijving`)
13. Een vrijstelling en een behaald resultaat lopen in de praktijk door elkaar. Een vrijstelling stelt de examencommissie vooraf vast en betekent dat er op dat onderdeel geen resultaat hoeft te komen; zij landt als vrijgesteld onderdeel in de resultaatstructuur. Wat eerder is behaald zijn resultaten, en die worden in die structuur ingepast. Hoe legt OKx dat verschil vast? (F3-08, `Leeruitkomst`)
14. Het kaderscenario zet groepen in twee richtingen tussen planning en de kernregistratie, en hoofdplaat v1.7 kent alleen de lijn van de kernregistratie naar planning. Een planningsgroep die de planner om logistieke redenen vormt, hoort die terug naar de kernregistratie als nieuwe plaatsingsgroep, en mist de plaat dan een stroom? (F4-04, `Plaatsingsgroep`)

### Vragen, vervolg (3 van 3)

15. Aanwezigheidsregistratie zelf valt buiten OKx. Wat de scope wel raakt is het afgeleide deelnameresultaat: bij een onderwijseenheid die niet wordt getoetst kan het aandeel bijgewoonde lesgelegenheden een studievoortgangsresultaat zijn dat in het keuzesysteem keuzes vrijgeeft of beperkt. Hoort dat afgeleide resultaat in de uitwisseling, en blijft de registratie erbuiten? (F5-01, `Aanwezigheid`)
16. Voor de proefopzet (proof of concept): welk systeem start het keuzemoment? Voorlopig het studentkeuzesysteem, waar alles samenkomt (Niels van Duin, #579 vraag 6); ook het studentvolgsysteem kan de start tegenhouden bij te weinig voortgang. (F6-07, `Keuzedeel aanbod`)
17. Draagt juist de lijn 'Student, opleidingsprogramma verbintenis, relevante groepen' de terugmelding van de inschrijving, of een andere lijn (#579)? (F6-11, `Keuzedeel aanbod verbintenis`)
18. Hoort er een relatie van `Medewerker` naar `Lesgelegenheid`, of loopt dat via de verbintenis? De relatie van `Planningsgroep` naar `Lesgroep` (vormt) staat voor de rijping die Niels van Duin in #579 beschrijft, en is een voorstel. (F6-13, `Lesgroep`)
19. Gaat maatwerkaanbod voor een specifieke groep achterblijvers terug naar de catalogus? Het voorbeeld publiceert het bijgestuurde aanbod, zodat de catalogus de bron blijft, en bij een maatwerkprogramma voor een handvol studenten is de waarde daarvan de vraag. (F7-05, `Onderwijseenheid aanbod`)
20. Examinering kent objecten en rollen die de informatiemodelplaat niet draagt: zitting, zittingsrapport en examendossier, en de rollen surveillant, beoordelaar en examenbureaumedewerker. Dit voorbeeld toont ze gestippeld, want OKx heeft ze nodig voor de verantwoording en uitwisseling naar de kernregistratie, en juist die stap behandelt OKE niet. Horen zij als uitbreiding op de plaat? (F8-05, `Examendossier`)

De eerste 7 vragen gaan als ronde mee naar de kerngroep; dat is wat een sessie kan wegen. De overige 13 staan hierboven en wachten op een volgende ronde.

Vragen over patronen, schema's, de toetslijst en endpoints horen bij de koppelvlakspecificatie en staan hier niet.

## Regelregister

Elke regel onder het ID en de titel van haar beeld (fase, stap, bestand) met de bron. Verwijs naar een beeld met zijn ID en naar een regel met dat ID en het objecttype.

**F1-01 - Onderwijsontwerper ontleedt het kwalificatiedossier** (fase 1, Kwalificatiedossier analyseren; [f1-01-onderwijsontwerper-ontleedt-het-kwalificatiedossier.svg](img/regels/f1-01-onderwijsontwerper-ontleedt-het-kwalificatiedossier.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| ontstaat | Kwalificatie dossier | Apothekersassistent, crebo 23450 | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [r52](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L52) en [r1026](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L1026) |
| ontstaat | Kwalificatie | Apothekersassistent, 27141 | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [r52](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L52) en [r1027](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L1027) |
| ontstaat | Kerntaak | B1-K1 Biedt farmaceutische patiëntenzorg | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [r1038](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L1038) |
| ontstaat | Werkproces | B1-K1-W1 Neemt de zorg-/adviesvraag in behandeling | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [r1045](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L1045) |

**F1-02 - Onderwijsontwerper stelt het examenplan en de eerste resultaatstructuur op** (fase 1, Examenplan opstellen; [f1-02-onderwijsontwerper-stelt-het-examenplan-en-de-eerste-resultaatstructuur-op.svg](img/regels/f1-02-onderwijsontwerper-stelt-het-examenplan-en-de-eerste-resultaatstructuur-op.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| ontstaat | Examenplan | Examenplan Apothekersassistent, cohort 2026 | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [Fase 1](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-1--kwalificatiekader-analyseren-en-grofmazig-ontwerpen): een initieel examenplan; [Fase 8](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-8--examineren-vaststellen-en-diplomeren): op basis van het examenplan uit fase 1 |
| ontstaat | Summatieve resultaat structuur | Eerste opzet: kerntaken en keuzedelen, alle voldoende | [voorbeeldpayloads.md](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/Datamodelschema's/voorbeeldpayloads.md), resultaatstructuur (08b4656d): aggregatie allenVoldoende |
| ontstaat | Cohort | Cohort 2026 | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [Fase 2](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-2--publiceren-en-planbaar-maken) en scenario: cohort 2026; ontwerpkeuze 17 |
| ontstaat | Examenplan | Keuzedeeleis: 720 SBU, waarvan een verdiepend keuzedeel | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [r52](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L52) (720 SBU keuzedelen verplicht voor niveau 4); het examenplan staat buiten de uitwisseling, de eis erin is de aanleiding voor de latere keuzeregelset |

**F1-03 - Onderwijsontwerper vertaalt het dossier naar leeruitkomsten** (fase 1, Kwalificatiedossier vertalen naar leeruitkomsten; [f1-03-onderwijsontwerper-vertaalt-het-dossier-naar-leeruitkomsten.svg](img/regels/f1-03-onderwijsontwerper-vertaalt-het-dossier-naar-leeruitkomsten.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| ontstaat | Leeruitkomst | Verleent farmaceutische patiëntenzorg, volgens de vigerende protocollen en met navolgbare vastlegging, in een levensechte apotheekomgeving (apothekersassistent NLQF 4, kerntaak B1-K1) | [informatiemodel.md](informatiemodel.md), familie Onderwijskundig kader instelling: de invulling door de instelling van de beoogde leeruitkomsten; leerroute-1-regulier.md, [r1046](informatiemodel.md?plain=1#L1046) en [r1052](informatiemodel.md?plain=1#L1052) (leervorm simulatie, theorie) en [r1092](informatiemodel.md?plain=1#L1092); geformuleerd met de vijfdeling uit de presentatie 'Komen tot leeruitkomsten' (conventie leeruitkomsten, 6 oktober 2026): actief werkwoord, type, onderwerp, standaard en context |
| ontstaat | Leeruitkomst | Voert een baliegesprek met triage uit, volgens het triageprotocol en met een onderbouwd advies of doorverwijzing, in de simulatieapotheek (apothekersassistent NLQF 4, werkproces B1-K1-W1) | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [r620](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L620) (Werkproces 1..* Leeruitkomst) en [r1092](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L1092); [r1021](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L1021) (onderwijseenheden corresponderen met kerntaken, leeronderdelen met werkprocessen); geformuleerd met de vijfdeling uit de presentatie 'Komen tot leeruitkomsten' (conventie leeruitkomsten, 6 oktober 2026): actief werkwoord, type, onderwerp, standaard en context |
| ontstaat | Onderwijskundige taxonomie | Romiszowski: de kerntaakuitkomst is cognitief en productief, de werkprocesuitkomsten volgen een protocol en zijn reproductief | presentatie 'Komen tot leeruitkomsten' (conventie leeruitkomsten, 6 oktober 2026); het objecttype staat niet op de informatiemodelplaat en is hier getoond om de uitbreiding bespreekbaar te maken |

**F1-04 - Onderwijsontwerper verdiept de leeruitkomst naar CompetentNL-skills** (fase 1, Kwalificatiedossier vertalen naar leeruitkomsten; [f1-04-onderwijsontwerper-verdiept-de-leeruitkomst-naar-competentnl-skills.svg](img/regels/f1-04-onderwijsontwerper-verdiept-de-leeruitkomst-naar-competentnl-skills.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| verandert | Leeruitkomst | Verleent farmaceutische patiëntenzorg, volgens de vigerende protocollen en met navolgbare vastlegging, in een levensechte apotheekomgeving (apothekersassistent NLQF 4, kerntaak B1-K1) | CompetentNL ontologie 2.1.0 (competentnl.nl, TTL, gewijzigd 14 juli 2026): cnlo:HumanCapability (Vaardigheid) gelaagd via skos:broader, drie lagen (6 verzamelconcepten, 24 generieke, 128 specifieke vaardigheden); cnlo:EducationalNorm (Opleidingsnorm) schrijft vaardigheden voor (cnlo:prescribes); leerroute-1-regulier.md, r1092; geformuleerd met de vijfdeling uit de presentatie 'Komen tot leeruitkomsten' (conventie leeruitkomsten, 6 oktober 2026): actief werkwoord, type, onderwerp, standaard en context |
| verandert | Leeruitkomst | Voert een baliegesprek met triage uit, volgens het triageprotocol en met een onderbouwd advies of doorverwijzing, in de simulatieapotheek (apothekersassistent NLQF 4, werkproces B1-K1-W1) | CompetentNL ontologie 2.1.0 (competentnl.nl, TTL, gewijzigd 14 juli 2026): cnlo:HumanCapability (Vaardigheid) gelaagd via skos:broader, drie lagen (6 verzamelconcepten, 24 generieke, 128 specifieke vaardigheden); cnlo:EducationalNorm (Opleidingsnorm) schrijft vaardigheden voor (cnlo:prescribes); leerroute-1-regulier.md, r1092; geformuleerd met de vijfdeling uit de presentatie 'Komen tot leeruitkomsten' (conventie leeruitkomsten, 6 oktober 2026): actief werkwoord, type, onderwerp, standaard en context |
| ontstaat | Competenties / Skills | Vaardigheden bij deze leeruitkomst (CompetentNL) | CompetentNL ontologie 2.1.0 (competentnl.nl, TTL, gewijzigd 14 juli 2026): cnlo:HumanCapability (Vaardigheid) gelaagd via skos:broader, drie lagen (6 verzamelconcepten, 24 generieke, 128 specifieke vaardigheden); cnlo:KnowledgeArea (Kennisgebied) met een ISCED-F detailed field als ouder; cnlo:EducationalNorm (Opleidingsnorm) schrijft vaardigheden en kennisgebieden voor (cnlo:prescribes) |
| ontstaat | Vaardigheid | Communicatieve vaardigheden (CompetentNL laag 2) | CompetentNL ontologie 2.1.0 (competentnl.nl, TTL, gewijzigd 14 juli 2026): cnlo:HumanCapability (Vaardigheid) gelaagd via skos:broader, drie lagen (6 verzamelconcepten, 24 generieke, 128 specifieke vaardigheden); cnlo:KnowledgeArea (Kennisgebied) met een ISCED-F detailed field als ouder; cnlo:EducationalNorm (Opleidingsnorm) schrijft vaardigheden en kennisgebieden voor (cnlo:prescribes) |
| ontstaat | Kennis | Farmacie (CompetentNL kennisgebied op ISCED-F 0916) | CompetentNL ontologie 2.1.0 (competentnl.nl, TTL, gewijzigd 14 juli 2026): cnlo:HumanCapability (Vaardigheid) gelaagd via skos:broader, drie lagen (6 verzamelconcepten, 24 generieke, 128 specifieke vaardigheden); cnlo:KnowledgeArea (Kennisgebied) met een ISCED-F detailed field als ouder; cnlo:EducationalNorm (Opleidingsnorm) schrijft vaardigheden en kennisgebieden voor (cnlo:prescribes); ISCED-F 2013, detailed field 0916 Pharmacy |
| ontstaat | Inzicht | Werking en risico van een geneesmiddel bij de vraag aan de balie | geen bron, keuze van het voorbeeld: de plaat kent inzicht als apart deel van competenties en skills, CompetentNL niet |

**F1-05 - Onderwijsontwerper koppelt de leeruitkomsten aan eenheid en leeronderdelen** (fase 1, Kwalificatiedossier vertalen naar leeruitkomsten; [f1-05-onderwijsontwerper-koppelt-de-leeruitkomsten-aan-eenheid-en-leeronderdelen.svg](img/regels/f1-05-onderwijsontwerper-koppelt-de-leeruitkomsten-aan-eenheid-en-leeronderdelen.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| verandert | Onderwijseenheid specificatie | Blok B1-K1 Biedt farmaceutische patiëntenzorg | informatiemodel.json: Onderwijseenheid specificatie naar Leeruitkomst (associatie); leerroute-1-regulier.md, r576 en r1021 (onderwijseenheden corresponderen met kerntaken) |
| verandert | Leeruitkomst | Verleent farmaceutische patiëntenzorg, volgens de vigerende protocollen en met navolgbare vastlegging, in een levensechte apotheekomgeving (apothekersassistent NLQF 4, kerntaak B1-K1) | informatiemodel.json: Onderwijseenheid specificatie naar Leeruitkomst (associatie); leerroute-1-regulier.md, r621; geformuleerd met de vijfdeling uit de presentatie 'Komen tot leeruitkomsten' (conventie leeruitkomsten, 6 oktober 2026): actief werkwoord, type, onderwerp, standaard en context |
| verandert | Leeruitkomst | Voert een baliegesprek met triage uit, volgens het triageprotocol en met een onderbouwd advies of doorverwijzing, in de simulatieapotheek (apothekersassistent NLQF 4, werkproces B1-K1-W1) | informatiemodel.json: Leeruitkomst aggregeert Leeruitkomst, Leeronderdeel specificatie naar Leeruitkomst; leerroute-1-regulier.md, r620, r1021 en r1044; geformuleerd met de vijfdeling uit de presentatie 'Komen tot leeruitkomsten' (conventie leeruitkomsten, 6 oktober 2026): actief werkwoord, type, onderwerp, standaard en context |
| verandert | Leeronderdeel specificatie | Baliegesprekken 101 | informatiemodel.json: Leeruitkomst aggregeert Leeruitkomst, Leeronderdeel specificatie naar Leeruitkomst; leerroute-1-regulier.md, r620, r1021 en r1044 |
| verandert | Leeronderdeel specificatie | Triage: theorie en protocollen | informatiemodel.json: Leeronderdeel specificatie naar Leeruitkomst (associatie, meer op meer); review Niels van Duin op PR 252: de verdieping van kerntaak naar werkproces is een andere dan die van onderwijseenheid naar leeronderdeel |
| verandert | Leeruitkomst | Voert medicatiebewaking uit op signalen uit het apotheeksysteem, volgens het bewakingsprotocol en met overleg bij twijfel, in de leerapotheek onder begeleiding (apothekersassistent NLQF 4, werkprocesniveau) | informatiemodel.json: Leeruitkomst aggregeert Leeruitkomst; leerroute-1-regulier.md, r1051 (werkproces B1-K1-W2); geformuleerd met de vijfdeling uit de presentatie 'Komen tot leeruitkomsten' (conventie leeruitkomsten, 6 oktober 2026): actief werkwoord, type, onderwerp, standaard en context |
| verandert | Leeronderdeel specificatie | Medicatiebewaking in de leerapotheek | informatiemodel.json: Onderwijseenheid specificatie aggregeert Leeronderdeel specificatie, Leeronderdeel specificatie naar Leeruitkomst; leerroute-1-regulier.md, r1051 |

**F1-06 - Onderwijsontwerper geeft de eenheid haar onderwijsontwerp** (fase 1, Kwalificatiedossier vertalen naar leeruitkomsten; [f1-06-onderwijsontwerper-geeft-de-eenheid-haar-onderwijsontwerp.svg](img/regels/f1-06-onderwijsontwerper-geeft-de-eenheid-haar-onderwijsontwerp.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| verandert | Onderwijseenheid specificatie | Blok B1-K1, met vorm, ruimte, mensen en middelen | informatiemodel.json: Onderwijseenheid specificatie aggregeert Leeronderdeel specificatie en verwijst naar Leeruitkomst; leerroute-1-regulier.md, r1021 (op leeronderdeelniveau staan de organiseerbaarheidswaarden) |
| ontstaat (conceptplaat) | Leervormstrategie | Leren door te doen in een levensechte omgeving, theorie ondersteunend | model.archimate, view Informatiemodel Onderwijsontwerp (conceptplaat): Strategisch kader instelling, Leervormstrategie naar Onderwijsvorm specificatie |
| ontstaat (conceptplaat) | Leerdoel | Zelfstandig farmaceutische patiëntenzorg bieden in een levensechte setting | model.archimate, view Informatiemodel Onderwijsontwerp (conceptplaat): Kerntaak 'Word onderwijskundig vertaald tot' Leerdoel; leerroute-1-regulier.md, r1046 en r1052 |
| ontstaat (conceptplaat) | Onderwijsvorm specificatie | Simulatie in de leerapotheek, theorie ondersteunend | model.archimate, view Informatiemodel Onderwijsontwerp (conceptplaat): Leeruitkomst naar Onderwijsvorm specificatie; leerroute-1-regulier.md, r1046 en r1052 |
| ontstaat (conceptplaat) | Gewenste Onderwijskundige Leeromgeving | Simulatiegeschikte praktijkruimte voor 24 studenten, balie-opstelling mogelijk | model.archimate, view Informatiemodel Onderwijsontwerp (conceptplaat): Onderwijsvorm specificatie naar Gewenste Onderwijskundige Leeromgeving, Gewenste Onderwijskundige Leeromgeving is een Onderwijsruimte type; leerroute-1-regulier.md, r1048 |
| ontstaat (conceptplaat) | Onderwijsruimte type | Praktijkruimte met baliesimulatie | model.archimate, view Informatiemodel Onderwijsontwerp (conceptplaat): Gewenste Onderwijskundige Leeromgeving is een Onderwijsruimte type, Onderwijsruimte type is een Lokaal |
| ontstaat (conceptplaat) | Onderwijs locatie | Vestiging Zuid | model.archimate, view Informatiemodel Onderwijsontwerp (conceptplaat): Onderwijs locatie aggregeert Lokaaltypes |
| ontstaat (conceptplaat) | Lokaaltypes | Praktijklokalen met servicebalie, 24 plaatsen | model.archimate, view Informatiemodel Onderwijsontwerp (conceptplaat): Onderwijs locatie aggregeert Lokaaltypes |
| ontstaat (conceptplaat) | Gewenst medewerker competentieprofiel | Apothekersassistent-docent: didactisch en communicatief (CompetentNL laag 2), farmacie (ISCED-F 0916) | model.archimate, view Informatiemodel Onderwijsontwerp (conceptplaat): Gewenst medewerker competentieprofiel naar Onderwijsvorm specificatie; CompetentNL ontologie 2.1.0 (competentnl.nl, TTL, gewijzigd 14 juli 2026): cnlo:HumanCapability (Vaardigheid) gelaagd via skos:broader; cnlo:KnowledgeArea (Kennisgebied) op ISCED-F |
| ontstaat (conceptplaat) | Medewerker Type / Expertise Profiel | Docent farmacie met baliepraktijk (expertiseprofiel) | model.archimate, view Informatiemodel Onderwijsontwerp (conceptplaat): Medewerker Type / Expertise Profiel 'Heeft meerdere' Gewenst medewerker competentieprofiel |
| ontstaat (conceptplaat) | Competenties / skills | Profiel docent farmacie: de skills die de instelling bij dit type verwacht | model.archimate, view Informatiemodel Onderwijsontwerp (conceptplaat): Competenties / skills aggregeert Vaardigheid, Kennis en Inzicht; CompetentNL ontologie 2.1.0 (competentnl.nl, TTL, gewijzigd 14 juli 2026): cnlo:HumanCapability (Vaardigheid) gelaagd via skos:broader; cnlo:KnowledgeArea (Kennisgebied) op ISCED-F |
| ontstaat (conceptplaat) | Vaardigheid | Didactische en communicatieve vaardigheden (CompetentNL laag 2) | CompetentNL ontologie 2.1.0 (competentnl.nl, TTL, gewijzigd 14 juli 2026): cnlo:HumanCapability (Vaardigheid) gelaagd via skos:broader; cnlo:KnowledgeArea (Kennisgebied) op ISCED-F |
| ontstaat (conceptplaat) | Kennis | Farmacie (ISCED-F 0916) | CompetentNL ontologie 2.1.0 (competentnl.nl, TTL, gewijzigd 14 juli 2026): cnlo:HumanCapability (Vaardigheid) gelaagd via skos:broader; cnlo:KnowledgeArea (Kennisgebied) op ISCED-F |
| ontstaat (conceptplaat) | Collectie van Medewerkertypes | Docent farmacie en praktijkbegeleider | model.archimate, view Informatiemodel Onderwijsontwerp (conceptplaat): Leeronderdeel / Leeractiviteit specificatie aggregeert Collectie van Medewerkertypes |
| ontstaat (conceptplaat) | Studiebelasting en begeleide onderwijstijd indicatie | BOT 50 / OOT 50 SBU | model.archimate, view Informatiemodel Onderwijsontwerp (conceptplaat): Studiebelasting en begeleide onderwijstijd indicatie naar Onderwijsvorm specificatie; leerroute-1-regulier.md, r1052 |
| ontstaat (conceptplaat) | Collectie van Leermiddelgroepen | Leermiddelen voor de baliesimulatie | model.archimate, view Informatiemodel Onderwijsontwerp (conceptplaat): Leeronderdeel / Leeractiviteit specificatie aggregeert Collectie van Leermiddelgroepen |
| ontstaat (conceptplaat) | Leermiddelgroep | Apotheekbalie-opstelling, receptenlijnsysteem, oefenmedicatie | model.archimate, view Informatiemodel Onderwijsontwerp (conceptplaat): Collectie van Leermiddelgroepen aggregeert Leermiddelgroep |

**F1-07 - Onderwijsontwerper beschrijft de opleiding met programma, eenheden en keuzedeelruimte** (fase 1, Opleidingsspecificatie met programma en eenheden beschrijven; [f1-07-onderwijsontwerper-beschrijft-de-opleiding-met-programma-eenheden-en-keuzedeelruimte.svg](img/regels/f1-07-onderwijsontwerper-beschrijft-de-opleiding-met-programma-eenheden-en-keuzedeelruimte.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| ontstaat | Opleiding specificatie | Apothekersassistent, versie 2026.1 | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [r1024](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L1024) tot [1030](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L1030) |
| ontstaat | Opleidingsprogramma specificatie | BOL voltijd, diplomaprogramma | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [r1032](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L1032) tot [1036](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L1036) |
| ontstaat | Onderwijseenheid specificatie | Blok B1-K1 Biedt farmaceutische patiëntenzorg | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [r1038](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L1038) tot [1043](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L1043) |
| ontstaat | Leeronderdeel specificatie | Baliegesprekken 101: simulatie in de leerapotheek, theorie ondersteunend, grofmazig | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [r1021](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L1021) (organiseerbaarheidswaarden op leeronderdeelniveau), [r1045](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L1045) tot [1052](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L1052) (leervorm simulatie, ruimtetype balie-simulatie) |
| ontstaat | Keuzedeelruimte | 720 SBU, mbo-4: te vullen met 480 SBU beroepsspecifiek en 240 SBU generiek | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [r1059](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L1059) en [r1072](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L1072) |
| ontstaat | Student keuze regelset | 480 SBU uit de beroepsspecifieke keuzedelen: K0037 Farmaceutische Patientenzorg; 240 SBU uit de generieke keuzedelen: K0262 ARBO, kwaliteitszorg en hulpverlening, of Duurzaam ondernemen | K0037-farmaceutische-patientenzorg.md (keuzedeel mbo K0037, 480 SBU, aard verdiepend, gevalideerd 26-11-2015); leerroute-1-regulier.md, r52 (720 SBU keuzedelen verplicht voor niveau 4); de eis komt uit het examenplan (F1-02); sessie OKx-werkverdeling en leerrouteontwerp, 10 november 2026 (Niels van Duin, Niek Derksen, Garik Hakopian): de regelset draagt een beroepsspecifiek en een generiek blok, met Duurzaam ondernemen als generiek voorbeeld; besluit van de opdrachtgever, 24 november 2026: een regelset met twee blokken |

**F1-08 - Onderwijsontwerper geeft keuzedelen en minor een eigen specificatie** (fase 1, Keuzedeelprogramma als eigen specificatie vormgeven; [f1-08-onderwijsontwerper-geeft-keuzedelen-en-minor-een-eigen-specificatie.svg](img/regels/f1-08-onderwijsontwerper-geeft-keuzedelen-en-minor-een-eigen-specificatie.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| ontstaat | Leeruitkomst | Draagt bij aan kwaliteitszorg en arbeidsomstandigheden, volgens de RI&E-systematiek en het kwaliteitshandboek van de apotheek, op de eigen werkplek (keuzedeel K0262 NLQF 3, kerntaakniveau) | K0262-arbo-kwaliteitszorg-en-hulpverlening-niveau-3.md (keuzedeel mbo K0262, gevalideerd 10-11-2015); leerroute-1-regulier.md, r1072 tot 1080; geformuleerd met de vijfdeling uit de presentatie 'Komen tot leeruitkomsten' (conventie leeruitkomsten, 6 oktober 2026): actief werkwoord, type, onderwerp, standaard en context |
| ontstaat | Leeruitkomst | Levert een bijdrage aan de inrichting van het kwaliteitszorgsysteem, toetsbaar aan de normen uit het kwaliteitshandboek, in de eigen apotheek (keuzedeel K0262 NLQF 3, werkprocesniveau) | K0262-arbo-kwaliteitszorg-en-hulpverlening-niveau-3.md (keuzedeel mbo K0262, gevalideerd 10-11-2015); leerroute-1-regulier.md, r1072 tot 1080; geformuleerd met de vijfdeling uit de presentatie 'Komen tot leeruitkomsten' (conventie leeruitkomsten, 6 oktober 2026): actief werkwoord, type, onderwerp, standaard en context |
| ontstaat | Keuzedeel specificatie | K0262 ARBO, kwaliteitszorg en hulpverlening geschikt voor niveau 3 (240 SBU), generiek keuzedeel | K0262-arbo-kwaliteitszorg-en-hulpverlening-niveau-3.md (keuzedeel mbo K0262, gevalideerd 10-11-2015); leerroute-1-regulier.md, r1072 tot 1080; sessie OKx-werkverdeling en leerrouteontwerp, 10 november 2026 (Niels van Duin, Niek Derksen, Garik Hakopian): het kenmerk generiek keuzedeel volstaat in de uitwisseling (#531) |
| ontstaat | Onderwijseenheid specificatie | D1-K1 Draagt bij aan kwaliteitszorg en arbeidsomstandigheden | K0262-arbo-kwaliteitszorg-en-hulpverlening-niveau-3.md (keuzedeel mbo K0262, gevalideerd 10-11-2015); leerroute-1-regulier.md, r1072 tot 1080 |
| ontstaat | Leeronderdeel specificatie | Kwaliteitszorg in de eigen praktijk | K0262-arbo-kwaliteitszorg-en-hulpverlening-niveau-3.md (keuzedeel mbo K0262, gevalideerd 10-11-2015); leerroute-1-regulier.md, r1072 tot 1080 |
| ontstaat | Leeronderdeel specificatie | RI&E van begin tot eind | K0262-arbo-kwaliteitszorg-en-hulpverlening-niveau-3.md (keuzedeel mbo K0262, gevalideerd 10-11-2015); leerroute-1-regulier.md, r1072 tot 1080 |
| ontstaat | Onderwijseenheid specificatie | D1-K2 Verleent EHBO en BHV | K0262-arbo-kwaliteitszorg-en-hulpverlening-niveau-3.md (keuzedeel mbo K0262, gevalideerd 10-11-2015); leerroute-1-regulier.md, r1072 tot 1080 |
| ontstaat | Leeronderdeel specificatie | Handelen bij calamiteiten | K0262-arbo-kwaliteitszorg-en-hulpverlening-niveau-3.md (keuzedeel mbo K0262, gevalideerd 10-11-2015); leerroute-1-regulier.md, r1072 tot 1080 |
| ontstaat | Leeruitkomst | Voert verdiepende farmaceutische patiëntenzorg uit, volgens de richtlijn farmaceutische patiëntenzorg en met een onderbouwd advies, bij patiënten met meervoudig geneesmiddelgebruik (keuzedeel K0037 NLQF 4, kerntaakniveau) | K0037-farmaceutische-patientenzorg.md (keuzedeel mbo K0037, 480 SBU, aard verdiepend, gevalideerd 26-11-2015); geformuleerd met de vijfdeling uit de presentatie 'Komen tot leeruitkomsten' (conventie leeruitkomsten, 6 oktober 2026): actief werkwoord, type, onderwerp, standaard en context |
| ontstaat | Leeruitkomst | Stelt een medicatieoverzicht op, volgens de richtlijn medicatieoverzicht en geverifieerd bij patiënt en voorschrijver, in de leerapotheek (keuzedeel K0037 NLQF 4, werkprocesniveau) | K0037-farmaceutische-patientenzorg.md (keuzedeel mbo K0037, 480 SBU, aard verdiepend, gevalideerd 26-11-2015); geformuleerd met de vijfdeling uit de presentatie 'Komen tot leeruitkomsten' (conventie leeruitkomsten, 6 oktober 2026): actief werkwoord, type, onderwerp, standaard en context |
| ontstaat | Keuzedeel specificatie | K0037 Farmaceutische Patientenzorg (480 SBU, aard verdiepend), beroepsspecifiek keuzedeel | K0037-farmaceutische-patientenzorg.md (keuzedeel mbo K0037, 480 SBU, aard verdiepend, gevalideerd 26-11-2015) |
| ontstaat | Onderwijseenheid specificatie | D1-K1 Voert farmaceutische patientenzorg uit | K0037-farmaceutische-patientenzorg.md (keuzedeel mbo K0037, 480 SBU, aard verdiepend, gevalideerd 26-11-2015) |
| ontstaat | Leeronderdeel specificatie | Het medicatieoverzicht opstellen | K0037-farmaceutische-patientenzorg.md (keuzedeel mbo K0037, 480 SBU, aard verdiepend, gevalideerd 26-11-2015) |
| ontstaat | Leeronderdeel specificatie | Zorg aan specifieke doelgroepen | K0037-farmaceutische-patientenzorg.md (keuzedeel mbo K0037, 480 SBU, aard verdiepend, gevalideerd 26-11-2015) |
| ontstaat | Minor specificatie | Farmacotherapie en patiëntveiligheid, 30 EC (hbo-bachelor NLQF 6) | Npuls-OKx/Public#104, review van Huib Jan Wielemaker op 6 oktober 2026: het keuzedeel staat op de plaat als vast gegeven terwijl het hoger onderwijs het niet kent. De minor staat hier als pendant; de plaat draagt het objecttype nog niet |
| ontstaat | Leeruitkomst | Beoordeelt farmacotherapie op patiëntveiligheid, volgens de vigerende richtlijnen en onderbouwd met literatuur, in een multidisciplinair overleg (minor NLQF 6) | Npuls-OKx/Public#104, review van Huib Jan Wielemaker op 6 oktober 2026: het keuzedeel staat op de plaat als vast gegeven terwijl het hoger onderwijs het niet kent. De minor staat hier als pendant; de plaat draagt het objecttype nog niet; geformuleerd met de vijfdeling uit de presentatie 'Komen tot leeruitkomsten' (conventie leeruitkomsten, 6 oktober 2026): actief werkwoord, type, onderwerp, standaard en context |

**F1-09 - Onderwijsontwerper leidt toetsonderdelen en wegingen af uit het examenplan** (fase 1, Toetsonderdelen en resultaatstructuur uit het examenplan afleiden; [f1-09-onderwijsontwerper-leidt-toetsonderdelen-en-wegingen-af-uit-het-examenplan.svg](img/regels/f1-09-onderwijsontwerper-leidt-toetsonderdelen-en-wegingen-af-uit-het-examenplan.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| verandert | Summatieve resultaat structuur | Resultaatstructuur Apothekersassistent, alle onderdelen voldoende | [voorbeeldpayloads.md](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/Datamodelschema's/voorbeeldpayloads.md), resultaatstructuur (08b4656d): aggregatie allenVoldoende |
| ontstaat | Toetsonderdeel specificatie | Praktijktoets baliegesprek (OSCE), summatief: schaal 1,0 tot 10,0 met een decimaal, afname in de simulatieapotheek, 30 minuten, geen hulpmiddelen, twee pogingen | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [r1114](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L1114) tot [1117](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L1117) |
| ontstaat | Examenonderdeelspecificatie | Proeve van bekwaamheid B1-K1: schaal onvoldoende, voldoende of goed, afname op de bpv-werkplek, 120 minuten, eigen protocollenmap toegestaan, twee pogingen | geen bron, keuze van het voorbeeld: het kaderscenario noemt een examenplan zonder onderdelen |
| ontstaat | Examenonderdeelspecificatie | Centraal examen Nederlands 3F: schaal 1,0 tot 10,0 met een decimaal, digitale afname op een examengelegenheid, 120 minuten, twee pogingen | review Niels van Duin en Luke Niesink op PR 252 en Public PR 104: het basisdeel hoort in de resultaatstructuur; begrippenlijst.md r188 (MORA Generiek examenonderdeel) |
| ontstaat | Examenonderdeel weging | Proeve van bekwaamheid B1-K1: weging 2 | [voorbeeldpayloads.md](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/Datamodelschema's/voorbeeldpayloads.md), toetsonderdelen (941f180d): weging 2 |
| ontstaat | Summatief Afrondingscriterium | Alle kerntaken voldoende, de keuzedeelruimte gevuld en afgerond, en het basisdeel behaald: Nederlands en rekenen op 2F of 3F met een eigen regeling, Engels en loopbaan en burgerschap voldaan | [voorbeeldpayloads.md](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/Datamodelschema's/voorbeeldpayloads.md), resultaatstructuur: aggregatie allenVoldoende |

**F1-10 - Examencommissie bepaalt toetsvorm en instrumenten per examenonderdeel** (fase 1, Exameninstrumenten bepalen, inkopen of construeren; [f1-10-examencommissie-bepaalt-toetsvorm-en-instrumenten-per-examenonderdeel.svg](img/regels/f1-10-examencommissie-bepaalt-toetsvorm-en-instrumenten-per-examenonderdeel.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| verandert | Examenonderdeelspecificatie | Proeve van bekwaamheid B1-K1, met vorm, instrumenten en ruimte | informatiemodel.json: Examenonderdeelspecificatie naar Leeruitkomst, Examenonderdeelspecificatie is een Toetsonderdeel specificatie; leerroute-1-regulier.md, r416 tot r426 (de examencommissie bepaalt de benodigde instrumenten en het materiaal, besluit inkopen of construeren en stelt specificatie, materiaal en instrumenten vast) |
| ontstaat (conceptplaat) | Toetsvormspecificatie | Proeve van bekwaamheid in de simulatieapotheek | model.archimate, view Informatiemodel Onderwijsontwerp (conceptplaat): Toetsvormspecificatie is een Onderwijsvorm specificatie en een Toetsvorm; leerroute-1-regulier.md, r416 tot r426 (de examencommissie stelt examenplan en examenspecificaties op, bepaalt de benodigde instrumenten en het materiaal, besluit inkopen of construeren, en stelt specificatie, materiaal en instrumenten vast) |
| ontstaat (conceptplaat) | Toetsvorm | Praktijkbeoordeling aan de balie, 45 minuten | model.archimate, view Informatiemodel Onderwijsontwerp (conceptplaat): Toetsvormspecificatie is een Toetsvorm, Toetsvorm heeft een Toets en verwijst naar Toetsinstrument |
| ontstaat (conceptplaat) | Toetsinstrument | Beoordelingsformulier met rubric, ingekocht bij de branche | model.archimate, view Informatiemodel Onderwijsontwerp (conceptplaat): Toetsvorm naar Toetsinstrument; Toetsinstrument is een Collectie van Leermiddelgroepen; leerroute-1-regulier.md, r416 tot r426 (de examencommissie stelt examenplan en examenspecificaties op, bepaalt de benodigde instrumenten en het materiaal, besluit inkopen of construeren, en stelt specificatie, materiaal en instrumenten vast) |
| ontstaat (conceptplaat) | Leermiddelgroep | Examenmateriaal: oefenrecepten, casuskaarten, baliemateriaal | model.archimate, view Informatiemodel Onderwijsontwerp (conceptplaat): Collectie van Leermiddelgroepen aggregeert Leermiddelgroep; leerroute-1-regulier.md, r416 tot r426 (de examencommissie bepaalt de benodigde instrumenten en het materiaal, besluit inkopen of construeren en stelt specificatie, materiaal en instrumenten vast) |
| ontstaat (conceptplaat) | Onderwijsruimte type | Praktijkruimte met baliesimulatie, afsluitbaar voor examinering | model.archimate, view Informatiemodel Onderwijsontwerp (conceptplaat): Les specificatie / toets specificatie aggregeert Onderwijsruimte type |
| ontstaat (conceptplaat) | Gewenst medewerker competentieprofiel | Examinator met baliepraktijk en toetsbekwaamheid | model.archimate, view Informatiemodel Onderwijsontwerp (conceptplaat): Gewenst medewerker competentieprofiel naar Toetsvormspecificatie |
| ontstaat (conceptplaat) | Competenties / skills | Profiel examinator: de skills die de instelling bij dit type verwacht | model.archimate, view Informatiemodel Onderwijsontwerp (conceptplaat): Competenties / skills aggregeert Vaardigheid, Kennis en Inzicht; CompetentNL ontologie 2.1.0 (competentnl.nl, TTL, gewijzigd 14 juli 2026): cnlo:HumanCapability (Vaardigheid) gelaagd via skos:broader; cnlo:KnowledgeArea (Kennisgebied) op ISCED-F |
| ontstaat (conceptplaat) | Vaardigheid | Beoordelen en feedback geven (CompetentNL laag 2) | CompetentNL ontologie 2.1.0 (competentnl.nl, TTL, gewijzigd 14 juli 2026): cnlo:HumanCapability (Vaardigheid) gelaagd via skos:broader; cnlo:KnowledgeArea (Kennisgebied) op ISCED-F |
| ontstaat (conceptplaat) | Kennis | Farmacie en toetsing (ISCED-F 0916) | CompetentNL ontologie 2.1.0 (competentnl.nl, TTL, gewijzigd 14 juli 2026): cnlo:HumanCapability (Vaardigheid) gelaagd via skos:broader; cnlo:KnowledgeArea (Kennisgebied) op ISCED-F |

**F1-11 - Examencommissie stelt het examenplan vast** (fase 1, Examenplan vaststellen; [f1-11-examencommissie-stelt-het-examenplan-vast.svg](img/regels/f1-11-examencommissie-stelt-het-examenplan-vast.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| verandert | Examenplan | Examenplan Apothekersassistent, cohort 2026: vastgesteld | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), stelExamenspecificatieEnInstrumentenVast; review Niels van Duin op PR 252: de examencommissie stelt enkel vast, het ontwikkelen ligt bij de ontwerper |
| verandert | Summatieve resultaat structuur | Resultaatstructuur Apothekersassistent: vastgesteld | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), stelExamenspecificatieEnInstrumentenVast; review Niels van Duin op PR 252: de examencommissie stelt enkel vast, het ontwikkelen ligt bij de ontwerper |

**F1-12 - Curriculum ontwerptool publiceert de opleiding naar de onderwijscatalogus** (fase 1, Grofmazig resultaat publiceren naar de onderwijscatalogus; [f1-12-curriculum-ontwerptool-publiceert-de-opleiding-naar-de-onderwijscatalogus.svg](img/regels/f1-12-curriculum-ontwerptool-publiceert-de-opleiding-naar-de-onderwijscatalogus.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| stroomt | Leeruitkomst | Verleent farmaceutische patiëntenzorg, volgens de vigerende protocollen en met navolgbare vastlegging, in een levensechte apotheekomgeving (apothekersassistent NLQF 4, kerntaak B1-K1) | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [Fase 1](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-1--kwalificatiekader-analyseren-en-grofmazig-ontwerpen): Curriculum-ontwerptool naar OC, alles op grofmazig niveau; AGENTS.md: de leeruitkomst is de sleutel, specificaties en de resultaatstructuur verwijzen ernaar; geformuleerd met de vijfdeling uit de presentatie 'Komen tot leeruitkomsten' (conventie leeruitkomsten, 6 oktober 2026): actief werkwoord, type, onderwerp, standaard en context |
| stroomt | Leeruitkomst | Voert een baliegesprek met triage uit, volgens het triageprotocol en met een onderbouwd advies of doorverwijzing, in de simulatieapotheek (apothekersassistent NLQF 4, werkproces B1-K1-W1) | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [Fase 1](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-1--kwalificatiekader-analyseren-en-grofmazig-ontwerpen): Curriculum-ontwerptool naar OC, alles op grofmazig niveau; geformuleerd met de vijfdeling uit de presentatie 'Komen tot leeruitkomsten' (conventie leeruitkomsten, 6 oktober 2026): actief werkwoord, type, onderwerp, standaard en context |
| stroomt | Competenties / Skills | Vaardigheden bij de leeruitkomst (CompetentNL) | CompetentNL ontologie 2.1.0: cnlo:HumanCapability, cnlo:KnowledgeArea; informatiemodel.md: Leeruitkomst is een specialisatie van Competenties / Skills |
| stroomt | Vaardigheid | Communicatieve vaardigheden (laag 2) | CompetentNL ontologie 2.1.0: cnlo:HumanCapability, cnlo:KnowledgeArea; informatiemodel.md: Leeruitkomst is een specialisatie van Competenties / Skills |
| stroomt | Kennis | Farmacie (ISCED-F 0916) | CompetentNL ontologie 2.1.0: cnlo:HumanCapability, cnlo:KnowledgeArea; informatiemodel.md: Leeruitkomst is een specialisatie van Competenties / Skills |
| stroomt | Inzicht | Werking en risico van een geneesmiddel | geen bron, keuze van het voorbeeld |
| stroomt | Opleiding specificatie | Apothekersassistent, versie 2026.1 | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [Fase 1](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-1--kwalificatiekader-analyseren-en-grofmazig-ontwerpen): Curriculum-ontwerptool naar OC, alles op grofmazig niveau |
| stroomt | Opleidingsprogramma specificatie | BOL voltijd | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [Fase 1](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-1--kwalificatiekader-analyseren-en-grofmazig-ontwerpen): Curriculum-ontwerptool naar OC, alles op grofmazig niveau |
| stroomt | Onderwijseenheid specificatie | Blok B1-K1 | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [Fase 1](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-1--kwalificatiekader-analyseren-en-grofmazig-ontwerpen): Curriculum-ontwerptool naar OC, alles op grofmazig niveau |
| stroomt | Leeronderdeel specificatie | Baliegesprekken 101, grofmazig | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [Fase 1](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-1--kwalificatiekader-analyseren-en-grofmazig-ontwerpen): Curriculum-ontwerptool naar OC, alles op grofmazig niveau |
| stroomt | Keuzedeelruimte | 720 SBU, mbo-4 | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [r1059](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L1059) en [r1072](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L1072) |
| stroomt | Student keuze regelset | Twee blokken: 480 SBU beroepsspecifiek (K0037), 240 SBU generiek (K0262 of Duurzaam ondernemen) | [voorbeeldpayloads.md](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/Datamodelschema's/voorbeeldpayloads.md), regelsets[0] (e4037953) |
| stroomt | Summatieve resultaat structuur | Resultaatstructuur Apothekersassistent | keuze van het voorbeeld: de resultaatstructuur ontstaat in de ontwerptool en gaat met de specificatie mee |
| stroomt | Toetsonderdeel specificatie | Praktijktoets baliegesprek (OSCE) | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [Fase 1](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-1--kwalificatiekader-analyseren-en-grofmazig-ontwerpen): toetsonderdeel-specificatie |
| stroomt | Examenonderdeelspecificatie | Proeve van bekwaamheid B1-K1 | geen bron, keuze van het voorbeeld |
| stroomt | Keuzedeelruimte | 720 SBU, mbo-4: weegt mee in de summatieve resultaatstructuur | review Niels van Duin op PR 252; logisch gegevensmodel: RESULTAATEENHEIDSPECIFICATIE.beoordeelt is onderwijseenheid of keuzedeelruimte |
| stroomt | Formatieve resultaat structuur | Concept: de formatieve voortgang per onderwijseenheid, nog zonder wegingen | review Niels van Duin op PR 252: idealiter ligt er bij publicatie al een concept formatieve resultaatstructuur |
| stroomt | Summatief Afrondingscriterium | Alle kerntaken voldoende, de keuzedeelruimte gevuld en afgerond, en het basisdeel behaald: Nederlands en rekenen op 2F of 3F met een eigen regeling, Engels en loopbaan en burgerschap voldaan | [voorbeeldpayloads.md](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/Datamodelschema's/voorbeeldpayloads.md), resultaatstructuur: aggregatie allenVoldoende |

**F1-13 - Curriculum ontwerptool publiceert het onderwijsontwerp naar de onderwijscatalogus** (fase 1, Grofmazig resultaat publiceren naar de onderwijscatalogus; [f1-13-curriculum-ontwerptool-publiceert-het-onderwijsontwerp-naar-de-onderwijscatalogus.svg](img/regels/f1-13-curriculum-ontwerptool-publiceert-het-onderwijsontwerp-naar-de-onderwijscatalogus.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| stroomt (conceptplaat) | Onderwijsvorm specificatie | Simulatie in de leerapotheek, theorie ondersteunend | model.archimate, view Informatiemodel Onderwijsontwerp (conceptplaat) |
| stroomt (conceptplaat) | Gewenste Onderwijskundige Leeromgeving | Balie-simulatie in het skillslab | model.archimate, view Informatiemodel Onderwijsontwerp (conceptplaat) |
| stroomt (conceptplaat) | Gewenst medewerker competentieprofiel | Apothekersassistent-docent met baliepraktijk | model.archimate, view Informatiemodel Onderwijsontwerp (conceptplaat) |
| stroomt (conceptplaat) | Studiebelasting en begeleide onderwijstijd indicatie | BOT 50 / OOT 50 SBU | model.archimate, view Informatiemodel Onderwijsontwerp (conceptplaat) |
| stroomt (conceptplaat) | Nominale Leerroute | Nominale leerroute Apothekersassistent, cohort 2026: Baliegesprekken 101 in periode 1, Medicatiebewaking in de leerapotheek in periode 2 | conceptplaat-onderwijsontwerp.json: Onderwijs programma aggregeert Nominale Leerroute; sparsessie met Niels van Duin en Garik Hakopian, 28 oktober 2026: de nominale leerroute draagt een verwijzing naar de specificatie en een gewenste periode, zodat de specificatie herbruikbaar blijft en planning toch weet wanneer een onderdeel gepland moet worden |
| stroomt (conceptplaat) | Toetsvormspecificatie | Proeve van bekwaamheid in de simulatieapotheek | model.archimate, view Informatiemodel Onderwijsontwerp (conceptplaat): Toetsvormspecificatie is een Onderwijsvorm specificatie |
| stroomt (conceptplaat) | Toetsinstrument | Beoordelingsformulier met rubric | model.archimate, view Informatiemodel Onderwijsontwerp (conceptplaat): Toetsvorm naar Toetsinstrument; Toetsinstrument is een Collectie van Leermiddelgroepen |
| stroomt (conceptplaat) | Gewenst medewerker competentieprofiel | Examinator met baliepraktijk en toetsbekwaamheid | model.archimate, view Informatiemodel Onderwijsontwerp (conceptplaat): Gewenst medewerker competentieprofiel naar Toetsvormspecificatie |
| stroomt (conceptplaat) | Onderwijsvorm specificatie | Simulatie in de leerapotheek, theorie ondersteunend | model.archimate, view Informatiemodel Onderwijsontwerp (conceptplaat) |
| stroomt (conceptplaat) | Gewenste Onderwijskundige Leeromgeving | Balie-simulatie in het skillslab | model.archimate, view Informatiemodel Onderwijsontwerp (conceptplaat) |
| stroomt (conceptplaat) | Gewenst medewerker competentieprofiel | Apothekersassistent-docent met baliepraktijk | model.archimate, view Informatiemodel Onderwijsontwerp (conceptplaat) |
| stroomt (conceptplaat) | Studiebelasting en begeleide onderwijstijd indicatie | BOT 50 / OOT 50 SBU | model.archimate, view Informatiemodel Onderwijsontwerp (conceptplaat) |

**F2-01 - Onderwijsontwerper maakt de specificatie planbaar** (fase 2, Specificatie aanvullen tot planbare specificatie; [f2-01-onderwijsontwerper-maakt-de-specificatie-planbaar.svg](img/regels/f2-01-onderwijsontwerper-maakt-de-specificatie-planbaar.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| verandert | Opleidingsprogramma specificatie | BOL voltijd, planbaar: tijdvensters en capaciteit | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [Fase 2](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-2--publiceren-en-planbaar-maken): aangevuld tot planbare specificatie |
| verandert | Onderwijseenheid specificatie | Blok B1-K1, leerjaar 1: plek in de opleidingsduur en groepsgrootte | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [r1021](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L1021) (op leeronderdeelniveau staan de organiseerbaarheidswaarden: BOT/OOT, BPV, ruimtetype, expertiseprofiel) en [r713](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L713) (planbaar als rijpheidskenmerk van de specificatie) |
| verandert | Leeronderdeel specificatie | Baliegesprekken 101: BOT 50 uur, praktijkruimte, docent farmacie | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [r1021](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L1021) (op leeronderdeelniveau staan de organiseerbaarheidswaarden: BOT/OOT, BPV, ruimtetype, expertiseprofiel) en [r713](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L713) (planbaar als rijpheidskenmerk van de specificatie) |
| ontstaat | Onderwijsvorm | Praktijkles in een praktijkruimte, met rollenspel | informatiemodel.json: Leeronderdeel specificatie beschrijft Onderwijsvorm, en Onderwijsvorm geeft een indicatie voor het gebruik van Onderwijslocatie type; besluit opdrachtgever, 16 december 2026 (#610), herstelronde 1: de onderwijsvorm hoort bij de specificatie in de catalogus, waar de planner haar nodig heeft |
| verandert | Leeronderdeel specificatie | Medicatiebewaking in de leerapotheek: BOT 30 uur, praktijkruimte, docent farmacie | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [r1021](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L1021) (op leeronderdeelniveau staan de organiseerbaarheidswaarden: BOT/OOT, BPV, ruimtetype, expertiseprofiel) en [r713](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L713) (planbaar als rijpheidskenmerk van de specificatie) |
| ontstaat | Onderwijsvorm | Practicum in de leerapotheek, aan twaalf werkplekken | informatiemodel.json: Leeronderdeel specificatie beschrijft Onderwijsvorm, en Onderwijsvorm geeft een indicatie voor het gebruik van Onderwijslocatie type; besluit opdrachtgever, 16 december 2026 (#610), herstelronde 1: de onderwijsvorm hoort bij de specificatie in de catalogus, waar de planner haar nodig heeft |

**F2-02 - Planner stelt het verzoek om onderwijsaanbod op** (fase 2, Planningssysteem verzoeken om onderwijsaanbod; [f2-02-planner-stelt-het-verzoek-om-onderwijsaanbod-op.svg](img/regels/f2-02-planner-stelt-het-verzoek-om-onderwijsaanbod-op.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| ontstaat | Verzoek tot Aanbod / Intekening op specificatie | Planopgave Apothekersassistent, cohort 2026, met het keuzedeel K0037 | geen bron, keuze van het voorbeeld: op de plaat een objecttype, in het kaderscenario een handeling van OC; sessie OKx-werkverdeling en leerrouteontwerp, 10 november 2026 (Niels van Duin, Niek Derksen, Garik Hakopian): het keuzedeelaanbod wordt bij planning aangevraagd en jaarlijks in de jaarplanning vastgesteld; besluit van de opdrachtgever, 24 november 2026: lijn b |

**F2-03 - Onderwijscatalogus stuurt het verzoek met de specificatie naar het planningssysteem** (fase 2, Planningssysteem verzoeken om onderwijsaanbod; [f2-03-onderwijscatalogus-stuurt-het-verzoek-met-de-specificatie-naar-het-planningssysteem.svg](img/regels/f2-03-onderwijscatalogus-stuurt-het-verzoek-met-de-specificatie-naar-het-planningssysteem.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| stroomt | Verzoek tot Aanbod / Intekening op specificatie | Planopgave Apothekersassistent, cohort 2026, met het keuzedeel K0037 | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [Fase 2](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-2--publiceren-en-planbaar-maken): OC verzoekt het Planningssysteem |
| stroomt | Opleiding specificatie | Apothekersassistent, versie 2026.1 | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [Fase 2](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-2--publiceren-en-planbaar-maken) |
| stroomt | Opleidingsprogramma specificatie | BOL voltijd, planbaar | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [Fase 2](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-2--publiceren-en-planbaar-maken) |
| stroomt | Onderwijseenheid specificatie | Blok B1-K1: BOT 80 uur, praktijkruimte, docent farmacie | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [Fase 2](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-2--publiceren-en-planbaar-maken); sparsessie met Niels van Duin en Garik Hakopian, 28 oktober 2026: planning krijgt per specificatieniveau de begeleide onderwijstijd, het ruimtetype en de docentexpertise. De tachtig uur is de som van de twee leeronderdelen in dit voorbeeld |
| stroomt | Leeronderdeel specificatie | Baliegesprekken 101: BOT 50 uur, praktijkruimte, docent farmacie | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [Fase 2](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-2--publiceren-en-planbaar-maken) |
| stroomt | Leeronderdeel specificatie | Medicatiebewaking in de leerapotheek: BOT 30 uur, praktijkruimte, docent farmacie | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [Fase 2](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-2--publiceren-en-planbaar-maken); leerroute-1-regulier.md, [r1051](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L1051) (leeronderdeel B1-K1-W2) |
| stroomt (conceptplaat) | Onderwijsvorm specificatie | Simulatie in de leerapotheek, theorie ondersteunend | model.archimate, view Informatiemodel Onderwijsontwerp (conceptplaat) |
| stroomt (conceptplaat) | Gewenste Onderwijskundige Leeromgeving | Balie-simulatie in het skillslab | model.archimate, view Informatiemodel Onderwijsontwerp (conceptplaat) |
| stroomt (conceptplaat) | Gewenst medewerker competentieprofiel | Apothekersassistent-docent met baliepraktijk | model.archimate, view Informatiemodel Onderwijsontwerp (conceptplaat) |
| stroomt (conceptplaat) | Studiebelasting en begeleide onderwijstijd indicatie | Begeleide onderwijstijd: 50 uur voor Baliegesprekken 101, 30 uur voor Medicatiebewaking | model.archimate, view Informatiemodel Onderwijsontwerp (conceptplaat); sparsessie met Niels van Duin en Garik Hakopian, 28 oktober 2026: de studiebelasting en de onbegeleide onderwijstijd gaan niet mee, planning plant alleen de begeleide onderwijstijd |
| stroomt | Nominale Leerroute | Nominale leerroute Apothekersassistent, cohort 2026: Baliegesprekken 101 in periode 1, Medicatiebewaking in de leerapotheek in periode 2 | conceptplaat-onderwijsontwerp.json: Onderwijs programma aggregeert Nominale Leerroute; sparsessie met Niels van Duin en Garik Hakopian, 28 oktober 2026: de nominale leerroute draagt een verwijzing naar de specificatie en een gewenste periode, zodat de specificatie herbruikbaar blijft en planning toch weet wanneer een onderdeel gepland moet worden |
| stroomt | Keuzedeel specificatie | K0037 Farmaceutische Patientenzorg (480 SBU, aard verdiepend), beroepsspecifiek keuzedeel | sessie OKx-werkverdeling en leerrouteontwerp, 10 november 2026 (Niels van Duin, Niek Derksen, Garik Hakopian); K0037-farmaceutische-patientenzorg.md |

**F2-04 - Planningssysteem stuurt het getoetste verzoek terug naar de onderwijscatalogus** (fase 2, Specificatie op haalbaarheid toetsen; [f2-04-planningssysteem-stuurt-het-getoetste-verzoek-terug-naar-de-onderwijscatalogus.svg](img/regels/f2-04-planningssysteem-stuurt-het-getoetste-verzoek-terug-naar-de-onderwijscatalogus.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| stroomt | Verzoek tot Aanbod / Intekening op specificatie | Planopgave Apothekersassistent, cohort 2026: niet haalbaar op docentexpertise | sparsessie met Niels van Duin en Garik Hakopian, 28 oktober 2026: planning toetst eerst of de specificatie uberhaupt te realiseren is. Een gevraagde docentexpertise die er niet is en binnen een jaar niet komt, gaat direct terug naar de ontwerper |
| stroomt | Onderwijseenheid specificatie | Blok B1-K1: de gevraagde docentexpertise is binnen een jaar niet te verwerven | sparsessie met Niels van Duin en Garik Hakopian, 28 oktober 2026: planning toetst eerst of de specificatie uberhaupt te realiseren is. Een gevraagde docentexpertise die er niet is en binnen een jaar niet komt, gaat direct terug naar de ontwerper |

**F2-05 - Planner maakt de prognose en toetst de aanbodvraag aan de schaarste** (fase 2, Aanbodvraag per opleiding bepalen; [f2-05-planner-maakt-de-prognose-en-toetst-de-aanbodvraag-aan-de-schaarste.svg](img/regels/f2-05-planner-maakt-de-prognose-en-toetst-de-aanbodvraag-aan-de-schaarste.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| ontstaat (conceptplaat) | Lokaaltypes | Balie-simulatie (skillslab), 24 plaatsen | model.archimate, view Informatiemodel Onderwijsontwerp (conceptplaat): Lokaaltypes naar Schaarste van middelen; leerroute-1-regulier.md, r723 en r736 (simulatieruimte apotheekbalie, max. 24 studenten) |
| ontstaat (conceptplaat) | Schaarste van middelen | Twee simulatieruimtes: bij tien weken en tien lesuren per dag samen 1000 lokaaluren per periode | model.archimate, view Informatiemodel Onderwijsontwerp (conceptplaat): Schaarste van middelen naar Onderwijsaanbod Model |
| ontstaat (conceptplaat) | Onderwijsaanbod Model | Jaarplan 2026-2027: prognose 96 instromers, vier groepen van 24, vier perioden van tien weken | model.archimate, view Informatiemodel Onderwijsontwerp (conceptplaat): Planning bevat Onderwijsaanbod Model; leerroute-1-regulier.md, Fase 2: strategische jaarplanning; scenario-1.1-regulier-happyflow.md, blok D (maatvoering uit de review van 29 september 2026) |
| ontstaat (conceptplaat) | Schaartste van mensen | Drie docenten met baliepraktijk: bij 80 procent inzet op uitvoering samen 1200 uur docentexpertise per periode | model.archimate, view Informatiemodel Onderwijsontwerp (conceptplaat): Schaartste van mensen naar Onderwijsaanbod Model (naam letterlijk van de conceptplaat) |
| ontstaat | Medewerker | Docent 4711, apothekersassistent-docent | model.archimate, view Informatiemodel Onderwijsontwerp (conceptplaat): Medewerker naar Schaartste van mensen; aanwijzing van de opdrachtgever, 26 november 2026: de medewerker ontstaat hier als object van het informatiemodel, het rooster wijst hem later toe (F4-10); de relatie naar de schaarste staat alleen op de conceptplaat |
| ontstaat | Prognose | Apothekersassistent 2026: 96 verwachte instromers, op te knippen in vier plaatsingsgroepen van 24 | sparsessie Niels van Duin en Niek Derksen, 25 november 2026: de planner maakt een prognose van de instroom en knipt die op in plaatsingsgroepen (Niels: 'ik verwacht 80 studenten, knip ik dat op in vier plaatsingsgroepen'); het informatiemodel kent nog geen prognose; 24 volgt de simulatieruimte uit leerroute-1-regulier.md, r723 en r736 |

**F2-06 - Planner stelt de jaarplanning op instellingsniveau vast** (fase 2, Jaarplanning op instellingsniveau vaststellen; [f2-06-planner-stelt-de-jaarplanning-op-instellingsniveau-vast.svg](img/regels/f2-06-planner-stelt-de-jaarplanning-op-instellingsniveau-vast.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| ontstaat (conceptplaat) | Meerjaren planning | Meerjarenplanning ROC Leren Zonder Drempels: zestien opleidingen op een locatie | conceptplaat-onderwijsontwerp.json: Meerjaren planning aggregeert Jaarplanning; sparsessie met Niels van Duin en Garik Hakopian, 28 oktober 2026: planning rekent per locatie, voor alle opleidingen die daar samen om dezelfde lokalen en docenten vragen |
| ontstaat (conceptplaat) | Jaarplanning | Jaarplanning 2026-2027: de totale vraag per periode naast de toegewezen capaciteit | conceptplaat-onderwijsontwerp.json: Meerjaren planning aggregeert Jaarplanning |
| ontstaat (conceptplaat) | Jaarplanningsbeperkingen | Periode 3: tekort aan docentexpertise integraal beroepsspecifiek | conceptplaat-onderwijsontwerp.json: Onderwijsaanbod Model naar Jaarplanningsbeperkingen; sparsessie met Niels van Duin en Garik Hakopian, 28 oktober 2026: het knelpunt zit op de expertise die pas in periode 3 nodig is |

**F2-07 - Planner leidt de examenbehoefte af uit de resultaatstructuur** (fase 2, Jaarplanning op instellingsniveau vaststellen; [f2-07-planner-leidt-de-examenbehoefte-af-uit-de-resultaatstructuur.svg](img/regels/f2-07-planner-leidt-de-examenbehoefte-af-uit-de-resultaatstructuur.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| ontstaat (conceptplaat) | Jaarplanning | Jaarplanning 2026-2027 | model.archimate, view Informatiemodel Onderwijsontwerp (conceptplaat): Planning bevat Jaarplanning; Jaarplanning naar Jaarplanning examens |
| ontstaat (conceptplaat) | Jaarplanning examens | Examenmomenten cohort 2026 | model.archimate, view Informatiemodel Onderwijsontwerp (conceptplaat): Jaarplanning naar Jaarplanning examens |
| ontstaat (conceptplaat) | Examenmoment | Vakexamen Nederlands 3F, cohort 2026: periode 8 | model.archimate, view Informatiemodel Onderwijsontwerp (conceptplaat): Jaarplanning examens 'bestaat uit' Examenmoment; sparsessie met Niels van Duin en Garik Hakopian, 28 oktober 2026: een generiek vakexamen draagt het planningsverhaal, want het is cohort- en periodegebonden. Een proeve van bekwaamheid wordt individueel en ongepland afgenomen zodra de student er klaar voor is. Het niveau 3F staat al in F1-10 als examenonderdeelspecificatie |
| ontstaat (conceptplaat) | Examen instrument | Digitale examenomgeving voor het centraal examen Nederlands 3F | model.archimate, view Informatiemodel Onderwijsontwerp (conceptplaat): Examenmoment 'Afgenomen tijdens' Examen instrument; sparsessie met Niels van Duin en Garik Hakopian, 28 oktober 2026: een generiek vakexamen draagt het planningsverhaal, want het is cohort- en periodegebonden. Een proeve van bekwaamheid wordt individueel en ongepland afgenomen zodra de student er klaar voor is. Het niveau 3F staat al in F1-10 als examenonderdeelspecificatie |
| ontstaat (conceptplaat) | Examen | Centraal examen Nederlands 3F | model.archimate, view Informatiemodel Onderwijsontwerp (conceptplaat): Examen instrument 'Wordt afgenomen door middel van' Examen; Examen 'Functionele koppeling aan' Summatieve resultaat structuur; Examenplan 'is uitgewekt in' Examen (labels letterlijk van de conceptplaat); sparsessie met Niels van Duin en Garik Hakopian, 28 oktober 2026: een generiek vakexamen draagt het planningsverhaal, want het is cohort- en periodegebonden. Een proeve van bekwaamheid wordt individueel en ongepland afgenomen zodra de student er klaar voor is. Het niveau 3F staat al in F1-10 als examenonderdeelspecificatie |

**F2-08 - Planner plant opleiding, programma, eenheid en gelegenheid** (fase 2, Aanbod plannen; [f2-08-planner-plant-opleiding-programma-eenheid-en-gelegenheid.svg](img/regels/f2-08-planner-plant-opleiding-programma-eenheid-en-gelegenheid.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| bestaat, uit F1-07 | Opleiding specificatie | Apothekersassistent, versie 2026.1 | aanwijzing van de opdrachtgever, 25 november 2026: de specificatie waarop het aanbod gepland wordt |
| bestaat, uit F2-01 | Opleidingsprogramma specificatie | BOL voltijd, planbaar: tijdvensters en capaciteit | aanwijzing van de opdrachtgever, 25 november 2026: de specificatie waarop het aanbod gepland wordt |
| bestaat, uit F2-01 | Onderwijseenheid specificatie | Blok B1-K1, leerjaar 1: plek in de opleidingsduur en groepsgrootte | aanwijzing van de opdrachtgever, 25 november 2026: de specificatie waarop het aanbod gepland wordt |
| bestaat, uit F2-01 | Leeronderdeel specificatie | Baliegesprekken 101: BOT 50 uur, praktijkruimte, docent farmacie | aanwijzing van de opdrachtgever, 25 november 2026: de specificatie waarop het aanbod gepland wordt |
| bestaat, uit F2-01 | Leeronderdeel specificatie | Medicatiebewaking in de leerapotheek: BOT 30 uur, praktijkruimte, docent farmacie | aanwijzing van de opdrachtgever, 25 november 2026: de specificatie waarop het aanbod gepland wordt |
| bestaat, uit F1-09 | Toetsonderdeel specificatie | Praktijktoets baliegesprek (OSCE), summatief: schaal 1,0 tot 10,0 met een decimaal, afname in de simulatieapotheek, 30 minuten, geen hulpmiddelen, twee pogingen | aanwijzing van de opdrachtgever, 25 november 2026: de specificatie waarop het aanbod gepland wordt |
| bestaat, uit F1-08 | Keuzedeel specificatie | K0037 Farmaceutische Patientenzorg (480 SBU, aard verdiepend), beroepsspecifiek keuzedeel | aanwijzing van de opdrachtgever, 25 november 2026: de specificatie waarop het aanbod gepland wordt |
| ontstaat | Opleidingsaanbod van Instelling | ROC Leren Zonder Drempels: ambitie en verwachte instroom voor cohort 2026 | geen bron, keuze van het voorbeeld: het objecttype heeft geen instantie in het kaderscenario; leerroute-1-regulier.md, r657 (drie stadia van onderwijsaanbod, parallel aan meerjaren-, jaar- en periodeplanning) |
| ontstaat | Opleiding aanbod | Apothekersassistent 2026: vier perioden, 96 plaatsen | [voorbeeldpayloads.md](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/Datamodelschema's/voorbeeldpayloads.md), aanbodInstanties[0] (7aa6609f); leerroute-1-regulier.md, [r738](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/Datamodelschema's/voorbeeldpayloads.md?plain=1#L738) (aanbod is minimaal gepland zodra perioden en capaciteit vastliggen) en [r1021](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/Datamodelschema's/voorbeeldpayloads.md?plain=1#L1021) (stadium 2a, nog zonder lokalen en docenten); scenario-1.1-regulier-happyflow.md, blok D (maatvoering uit de review van 29 september 2026) |
| ontstaat | Opleidingsprogramma aanbod | Regulier BOL 2026: tot 96 studenten | [voorbeeldpayloads.md](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/Datamodelschema's/voorbeeldpayloads.md), aanbodInstanties[1] (8c494250); leerroute-1-regulier.md, [r738](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/Datamodelschema's/voorbeeldpayloads.md?plain=1#L738) (aanbod is minimaal gepland zodra perioden en capaciteit vastliggen) en [r1021](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/Datamodelschema's/voorbeeldpayloads.md?plain=1#L1021) (stadium 2a, nog zonder lokalen en docenten); scenario-1.1-regulier-happyflow.md, blok D (maatvoering uit de review van 29 september 2026) |
| ontstaat | Onderwijseenheid aanbod | B1-K1, leerjaar 1, periode 1 tot 4 | [voorbeeldpayloads.md](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/Datamodelschema's/voorbeeldpayloads.md), aanbodInstanties[2] (04af26e6); leerroute-1-regulier.md, [r738](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/Datamodelschema's/voorbeeldpayloads.md?plain=1#L738) (aanbod is minimaal gepland zodra perioden en capaciteit vastliggen) en [r1021](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/Datamodelschema's/voorbeeldpayloads.md?plain=1#L1021) (stadium 2a, nog zonder lokalen en docenten) |
| ontstaat | Leergelegenheid | Baliegesprekken 101, periode 1, vier groepen van 24 | [voorbeeldpayloads.md](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/Datamodelschema's/voorbeeldpayloads.md), aanbodInstanties[3] (04070a96); scenario-1.1-regulier-happyflow.md, blok D (maatvoering uit de review van 29 september 2026); sparsessie met Niels van Duin en Garik Hakopian, 28 oktober 2026: in deze fase staan het lokaaltype en de docentexpertise vast, het lokaal, de persoon en het tijdvenster nog niet |
| ontstaat | Leergelegenheid | Medicatiebewaking in de leerapotheek, periode 1: twaalf werkplekken | sparsessie Niels van Duin en Niek Derksen, 25 november 2026: een practicum met plek voor twaalf vraagt van een plaatsingsgroep van 24 twee planningsgroepen; leeronderdeel uit F2-01 |
| ontstaat | Toetsgelegenheid | Praktijktoets baliegesprek (OSCE), einde periode 1 | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [r1114](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L1114) tot [1117](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L1117); sparsessie met Niels van Duin en Garik Hakopian, 28 oktober 2026: in deze fase staan het lokaaltype en de docentexpertise vast, het lokaal, de persoon en het tijdvenster nog niet |
| ontstaat | Toetsgelegenheid | Herkansing praktijktoets baliegesprek (OSCE), periode 2 | F1-09, Toetsonderdeel specificatie: twee pogingen; aanwijzing van de opdrachtgever, 25 november 2026 |
| ontstaat | Keuzedeel aanbod | K0037 Farmaceutische Patientenzorg, periode 7, locatie A | sessie OKx-werkverdeling en leerrouteontwerp, 10 november 2026 (Niels van Duin, Niek Derksen, Garik Hakopian): het keuzedeelaanbod bepaal je ieder jaar opnieuw, in de jaarplanning; besluit van de opdrachtgever, 24 november 2026: lijn b |
| bestaat, uit F2-05 | Prognose | Apothekersassistent 2026: 96 verwachte instromers, op te knippen in vier plaatsingsgroepen van 24 | sparsessie Niels van Duin en Niek Derksen, 25 november 2026: de prognose op het programma leidt tot het opknippen in plaatsingsgroepen |
| ontstaat | Plaatsingsgroep | APO26-1A: prognose 24 studenten, de eerste van vier plaatsingsgroepen | aanwijzing van de opdrachtgever, 25 november 2026: in de jaarplanning vult de planner het aanbod met groepen op de prognose, zodat een eerste roosteriteratie de haalbaarheid toetst; sparsessie Niels van Duin en Niek Derksen, 25 november 2026: een groep hangt altijd aan capaciteit en planning, niet aan alle studenten met dezelfde verbintenis; antwoord van Niels van Duin op #579, 25 november 2026, vraag 8: plaatsingsgroepen en de eerste planningsgroepen ontstaan in de jaarplanning op de prognose |
| ontstaat | Planningsgroep | B1-K1 periode 1: APO26-1A, 24 studenten | aanwijzing van de opdrachtgever, 25 november 2026: in de jaarplanning vult de planner het aanbod met groepen op de prognose, zodat een eerste roosteriteratie de haalbaarheid toetst; sparsessie Niels van Duin en Niek Derksen, 25 november 2026: een groep hangt altijd aan capaciteit en planning, niet aan alle studenten met dezelfde verbintenis; antwoord van Niels van Duin op #579, 25 november 2026, vraag 8: plaatsingsgroepen en de eerste planningsgroepen ontstaan in de jaarplanning op de prognose; sparsessie Niels van Duin en Niek Derksen, 25 november 2026: zodra een plaatsingsgroep met studenten naar planning gaat, is zij per definitie ook een planningsgroep, met een ander doel |
| ontstaat | Planningsgroep | Baliegesprekken 101-A: APO26-1A, 24 studenten, past in de simulatieruimte | aanwijzing van de opdrachtgever, 25 november 2026: in de jaarplanning vult de planner het aanbod met groepen op de prognose, zodat een eerste roosteriteratie de haalbaarheid toetst; sparsessie Niels van Duin en Niek Derksen, 25 november 2026: een groep hangt altijd aan capaciteit en planning, niet aan alle studenten met dezelfde verbintenis; antwoord van Niels van Duin op #579, 25 november 2026, vraag 8: plaatsingsgroepen en de eerste planningsgroepen ontstaan in de jaarplanning op de prognose; capaciteit uit leerroute-1-regulier.md, r723 en r736 (simulatieruimte apotheekbalie, max. 24 studenten) |
| ontstaat | Planningsgroep | Medicatiebewaking 1A: APO26-1A, 24 studenten, vraagt twee keer twaalf werkplekken | aanwijzing van de opdrachtgever, 25 november 2026: in de jaarplanning vult de planner het aanbod met groepen op de prognose, zodat een eerste roosteriteratie de haalbaarheid toetst; sparsessie Niels van Duin en Niek Derksen, 25 november 2026: een groep hangt altijd aan capaciteit en planning, niet aan alle studenten met dezelfde verbintenis; antwoord van Niels van Duin op #579, 25 november 2026, vraag 8: plaatsingsgroepen en de eerste planningsgroepen ontstaan in de jaarplanning op de prognose; sparsessie Niels van Duin en Niek Derksen, 25 november 2026: bij het grofmazig plannen blijkt dat de plaatsingsgroep in de leerapotheek twee keer twaalf werkplekken vraagt; de split in lesgroepen volgt bij het fijnmazig plannen (F4-06) |
| ontstaat | Planningsgroep | OSCE einde periode 1: APO26-1A, 24 studenten | aanwijzing van de opdrachtgever, 25 november 2026: in de jaarplanning vult de planner het aanbod met groepen op de prognose, zodat een eerste roosteriteratie de haalbaarheid toetst; sparsessie Niels van Duin en Niek Derksen, 25 november 2026: een groep hangt altijd aan capaciteit en planning, niet aan alle studenten met dezelfde verbintenis; antwoord van Niels van Duin op #579, 25 november 2026, vraag 8: plaatsingsgroepen en de eerste planningsgroepen ontstaan in de jaarplanning op de prognose; sparsessie Niels van Duin en Niek Derksen, 25 november 2026: de plaatsingsgroep die naar planning gaat is ook planningsgroep |
| ontstaat | Planningsgroep | Herkansing OSCE periode 2: prognose 10 studenten | aanwijzing van de opdrachtgever, 25 november 2026: in de jaarplanning vult de planner het aanbod met groepen op de prognose, zodat een eerste roosteriteratie de haalbaarheid toetst; sparsessie Niels van Duin en Niek Derksen, 25 november 2026: een groep hangt altijd aan capaciteit en planning, niet aan alle studenten met dezelfde verbintenis; antwoord van Niels van Duin op #579, 25 november 2026, vraag 8: plaatsingsgroepen en de eerste planningsgroepen ontstaan in de jaarplanning op de prognose; de herkansers komen uit meer plaatsingsgroepen, dus de groep hangt aan geen enkele |
| ontstaat | Planningsgroep | K0037-P7-1: capaciteitsgroep tot 24, prognose 18 studenten | besluit van de opdrachtgever, 24 november 2026: de planningsgroep ontstaat al bij ontwerp en capaciteitsgestuurd plannen, en wordt na de keuzes heroverwogen; antwoord van Niels van Duin op #579, 25 november 2026, vraag 8: zowel plaatsingsgroepen als de eerste planningsgroepen ontstaan in de jaarplanning op de prognose; plannen en roosteren lopen door, en op periodeniveau ontstaan nieuwe planningsgroepen; vraag 1: de planningsgroep van een keuzedeel is een capaciteitsgroep met een maximum, er zijn zo nodig meer instanties per keuzedeel, en tijdens plannen of roosteren wordt bepaald welke studenten erin zitten; capaciteit uit leerroute-1-regulier.md, r723 en r736 (simulatieruimte apotheekbalie, max. 24 studenten) |

**F2-09 - Planningssysteem stuurt het geplande aanbod naar de onderwijscatalogus** (fase 2, Gepland aanbod terugleveren aan de onderwijscatalogus; [f2-09-planningssysteem-stuurt-het-geplande-aanbod-naar-de-onderwijscatalogus.svg](img/regels/f2-09-planningssysteem-stuurt-het-geplande-aanbod-naar-de-onderwijscatalogus.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| stroomt | Opleidingsaanbod van Instelling | ROC Leren Zonder Drempels | informatiemodel.json: Opleidingsaanbod van Instelling omvat Opleiding aanbod (Composition); leerroute-1-regulier.md, r657 |
| stroomt | Opleiding aanbod | Apothekersassistent 2026: vier perioden, 96 plaatsen | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [Fase 2](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-2--publiceren-en-planbaar-maken): Planning naar OC (opleidingsaanbod als planbaar resultaat); informatiemodel.json: de specificatie is geassocieerd met haar aanbod; het verzoek leidt tot aanbod; scenario-1.1-regulier-happyflow.md, blok D (maatvoering uit de review van 29 september 2026) |
| stroomt | Opleidingsprogramma aanbod | Regulier BOL 2026: tot 96 studenten | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [Fase 2](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-2--publiceren-en-planbaar-maken); informatiemodel.json: de specificatie is geassocieerd met haar aanbod; het verzoek leidt tot aanbod; scenario-1.1-regulier-happyflow.md, blok D (maatvoering uit de review van 29 september 2026) |
| stroomt | Onderwijseenheid aanbod | B1-K1, leerjaar 1, periode 1 tot 4 | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [Fase 2](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-2--publiceren-en-planbaar-maken): planbaar aanbod, periode en capaciteit; informatiemodel.json: de specificatie is geassocieerd met haar aanbod; het verzoek leidt tot aanbod |
| stroomt | Leergelegenheid | Baliegesprekken 101, periode 1, vier groepen van 24 | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [Fase 2](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-2--publiceren-en-planbaar-maken): planbaar aanbod; informatiemodel.json: de specificatie is geassocieerd met haar aanbod; het verzoek leidt tot aanbod; scenario-1.1-regulier-happyflow.md, blok D (maatvoering uit de review van 29 september 2026); sparsessie met Niels van Duin en Garik Hakopian, 28 oktober 2026: in deze fase staan het lokaaltype en de docentexpertise vast, het lokaal, de persoon en het tijdvenster nog niet |
| stroomt | Toetsgelegenheid | Praktijktoets baliegesprek (OSCE), einde periode 1 | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [Fase 2](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-2--publiceren-en-planbaar-maken): planbaar aanbod; informatiemodel.json: de specificatie is geassocieerd met haar aanbod; het verzoek leidt tot aanbod; sparsessie met Niels van Duin en Garik Hakopian, 28 oktober 2026: in deze fase staan het lokaaltype en de docentexpertise vast, het lokaal, de persoon en het tijdvenster nog niet |
| stroomt | Keuzedeel aanbod | K0037 Farmaceutische Patientenzorg, periode 7, locatie A | review Niels van Duin op PR 252: gelegenheden van keuzedelen tonen maakt scherp dat capaciteit los kan staan van de bovenliggende structuur; scenario-1.1-regulier-happyflow.md, blok D (maatvoering uit de review van 29 september 2026); sparsessie met Niels van Duin en Garik Hakopian, 28 oktober 2026: in deze fase staan het lokaaltype en de docentexpertise vast, het lokaal, de persoon en het tijdvenster nog niet; sparsessie met Niels van Duin en Garik Hakopian, 28 oktober 2026: het keuzedeelaanbod stond als los blokje op de plaat. De plaat kent Keuzedeel aanbod als soort van Opleidingsprogramma aanbod; een relatie die zegt onder welk programma-aanbod het wordt aangeboden ontbreekt nog, en die staat in issue 434 |

**F2-10 - Onderwijscatalogus stuurt de summatieve resultaatstructuur naar het studentvolgsysteem** (fase 2, Resultaatstructuur leveren aan het studentvolgsysteem; [f2-10-onderwijscatalogus-stuurt-de-summatieve-resultaatstructuur-naar-het-studentvolgsysteem.svg](img/regels/f2-10-onderwijscatalogus-stuurt-de-summatieve-resultaatstructuur-naar-het-studentvolgsysteem.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| stroomt | Summatieve resultaat structuur | Summatieve resultaatstructuur Apothekersassistent, cohort 2026 | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [Fase 5](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-5--onderwijs-uitvoeren-en-voortgang-begeleiden): OC naar SVS (specificatie als referentiekader); koppelingspecificatie OC-SVS: resultaatstructuur; besluit 1 december 2026 (#502): de resultaatstructuur gaat in fase 2 naar het studentvolgsysteem |
| stroomt | Examenonderdeelspecificatie | Proeve van bekwaamheid B1-K1: schaal onvoldoende, voldoende of goed, afname op de bpv-werkplek, 120 minuten, eigen protocollenmap toegestaan, twee pogingen | informatiemodel.json: Summatieve resultaat structuur aggregeert Toetsonderdeel specificatie, Examenonderdeelspecificatie is een Toetsonderdeel specificatie, Examenonderdeel weging naar Examenonderdeelspecificatie |
| stroomt | Examenonderdeel weging | Proeve van bekwaamheid B1-K1: weging 2 | informatiemodel.json: Summatieve resultaat structuur aggregeert Toetsonderdeel specificatie, Examenonderdeelspecificatie is een Toetsonderdeel specificatie, Examenonderdeel weging naar Examenonderdeelspecificatie |
| stroomt | Summatief Afrondingscriterium | Zak- en slaagregeling: alle kerntaken voldoende, de keuzedeelruimte gevuld en afgerond, en het basisdeel behaald: Nederlands en rekenen op 2F of 3F met een eigen regeling, Engels en loopbaan en burgerschap voldaan | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [Fase 4](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-4--detailleren-roosteren-en-inschrijven): OC naar SVS |

**F3-01 - Onderwijscatalogus ontsluit het aanmeldbare aanbod naar de kernregistratie** (fase 3, Orienteren op het gepubliceerde aanbod; [f3-01-onderwijscatalogus-ontsluit-het-aanmeldbare-aanbod-naar-de-kernregistratie.svg](img/regels/f3-01-onderwijscatalogus-ontsluit-het-aanmeldbare-aanbod-naar-de-kernregistratie.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| stroomt | Opleidingsprogramma aanbod | Regulier BOL 2026 | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [Fase 3](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-3--instroom-intake-en-plaatsing): OC naar Intakesysteem (aanbod om op te orienteren) |

**F3-02 - Kernregistratie ontsluit het aanmeldbare aanbod naar AII** (fase 3, Orienteren op het gepubliceerde aanbod; [f3-02-kernregistratie-ontsluit-het-aanmeldbare-aanbod-naar-aii.svg](img/regels/f3-02-kernregistratie-ontsluit-het-aanmeldbare-aanbod-naar-aii.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| stroomt | Opleidingsprogramma aanbod | Regulier BOL 2026 | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [Fase 3](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-3--instroom-intake-en-plaatsing): OC naar Intakesysteem (aanbod om op te orienteren); persona_jochem.md, [r74](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L74) (aanmeldsysteem CAMBO/AII); keuze van de sectorarchitect: via de kernregistratie |

**F3-03 - Jochem meldt zich aan voor de opleiding** (fase 3, Aanmelden via het intakesysteem; [f3-03-jochem-meldt-zich-aan-voor-de-opleiding.svg](img/regels/f3-03-jochem-meldt-zich-aan-voor-de-opleiding.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| ontstaat | Persoon | Jochem, 17, na het vmbo | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [r52](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L52): Jochem, 17, na het vmbo |
| ontstaat | Aanmelding | April 2026, Apothekersassistent BOL | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [Fase 3](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-3--instroom-intake-en-plaatsing); persona_jochem.md, [r74](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L74) (aanmeldsysteem CAMBO/AII) |
| ontstaat | Opleiding aanbod verbintenis | Jochem op Apothekersassistent 2026, aangemeld | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [Fase 3](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-3--instroom-intake-en-plaatsing): opleidingsverbintenis in KRS |
| ontstaat | Opleidingsprogramma aanbod verbintenis | Jochem op Regulier BOL 2026, aangemeld | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [Fase 3](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-3--instroom-intake-en-plaatsing): opleidingsprogramma-verbintenis in KRS |

**F3-04 - AII stuurt de aanmelding naar het intakesysteem** (fase 3, Aanmelden via het intakesysteem; [f3-04-aii-stuurt-de-aanmelding-naar-het-intakesysteem.svg](img/regels/f3-04-aii-stuurt-de-aanmelding-naar-het-intakesysteem.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| stroomt | Persoon | Jochem, 17, na het vmbo | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [Fase 3](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-3--instroom-intake-en-plaatsing): naar KRS (opleidingsverbintenis, opleidingsprogramma-verbintenis en Persoon); v1.7 tekent deze pijl voor CAMBO; leerroute-1-regulier.md, [r860](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L860) en [r882](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L882) (het intakesysteem verwerkt aanmelding en intake en draagt de positieve uitkomst over aan KRS), [r945](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L945) en [r949](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L949) |
| stroomt | Aanmelding | April 2026, Apothekersassistent BOL | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [Fase 3](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-3--instroom-intake-en-plaatsing); leerroute-1-regulier.md, [r860](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L860) en [r882](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L882) (het intakesysteem verwerkt aanmelding en intake en draagt de positieve uitkomst over aan KRS), [r945](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L945) en [r949](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L949) |
| stroomt | Opleiding aanbod verbintenis | Jochem op Apothekersassistent 2026, aangemeld | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [Fase 3](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-3--instroom-intake-en-plaatsing); leerroute-1-regulier.md, [r860](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L860) en [r882](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L882) (het intakesysteem verwerkt aanmelding en intake en draagt de positieve uitkomst over aan KRS), [r945](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L945) en [r949](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L949) |
| stroomt | Opleidingsprogramma aanbod verbintenis | Jochem op Regulier BOL 2026, aangemeld | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [Fase 3](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-3--instroom-intake-en-plaatsing); leerroute-1-regulier.md, [r860](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L860) en [r882](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L882) (het intakesysteem verwerkt aanmelding en intake en draagt de positieve uitkomst over aan KRS), [r945](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L945) en [r949](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L949) |

**F3-05 - SLB'er plaatst Jochem in een plaatsingsgroep** (fase 3, Intake doorlopen en plaatsen; [f3-05-slb-er-plaatst-jochem-in-een-plaatsingsgroep.svg](img/regels/f3-05-slb-er-plaatst-jochem-in-een-plaatsingsgroep.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| ontstaat | Student | Jochem, cohort 2026 | [scenario-1.1-regulier-happyflow.md](../../docs/specificatie/leerroute-uitwerking/doc/scenario-uitwerkingen/scenario-1.1-regulier-happyflow.md), [r82](../../docs/specificatie/leerroute-uitwerking/doc/scenario-uitwerkingen/scenario-1.1-regulier-happyflow.md?plain=1#L82): intake, plaatsing op het nominale programma |
| verandert | Plaatsingsgroep | APO26-1A: Jochem en 23 andere studenten geplaatst | [voorbeeldpayloads.md](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/Datamodelschema's/voorbeeldpayloads.md), groepen (13cc9125); leerroute-1-regulier.md, Fase 3: initiele plaatsingsgroep; plek van ontstaan aangescherpt in de sparsessie PR 314, deel 2, 4 november 2026; aanwijzing van de opdrachtgever, 25 november 2026: de plaatsingsgroep uit de jaarplanning (F2-08) wordt gevuld met echte studenten |

**F3-06 - SLB'er schrijft Jochem in** (fase 3, Persoon en verbintenissen vastleggen in de kernregistratie; [f3-06-slb-er-schrijft-jochem-in.svg](img/regels/f3-06-slb-er-schrijft-jochem-in.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| ontstaat | Inschrijving | Juni 2026 | [scenario-1.1-regulier-happyflow.md](../../docs/specificatie/leerroute-uitwerking/doc/scenario-uitwerkingen/scenario-1.1-regulier-happyflow.md), [r15](../../docs/specificatie/leerroute-uitwerking/doc/scenario-uitwerkingen/scenario-1.1-regulier-happyflow.md?plain=1#L15): inschrijving in juni 2026 |
| verandert | Opleiding aanbod verbintenis | Jochem op Apothekersassistent 2026 | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [Fase 3](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-3--instroom-intake-en-plaatsing): inschrijving op opleiding en programma |
| verandert | Opleidingsprogramma aanbod verbintenis | Jochem op Regulier BOL 2026 | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [Fase 3](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-3--instroom-intake-en-plaatsing) |

**F3-07 - CAMBO stuurt inschrijving en verbintenissen naar de kernregistratie** (fase 3, Persoon en verbintenissen vastleggen in de kernregistratie; [f3-07-cambo-stuurt-inschrijving-en-verbintenissen-naar-de-kernregistratie.svg](img/regels/f3-07-cambo-stuurt-inschrijving-en-verbintenissen-naar-de-kernregistratie.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| stroomt | Inschrijving | Juni 2026 | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [r860](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L860) en [r882](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L882), [r945](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L945) en [r949](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L949); hoofdplaat 1.7.2, stroom Persoon(Student) Opleidingprogramma verbintenis van de Voorziening Centraal Aanmelden naar de kernregistratie; gecorrigeerd op aanwijzing van de opdrachtgever, 6 november 2026 |
| stroomt | Persoon | Jochem, 17, na het vmbo | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [r860](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L860) en [r882](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L882), [r945](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L945) en [r949](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L949); hoofdplaat 1.7.2, stroom Persoon(Student) Opleidingprogramma verbintenis van de Voorziening Centraal Aanmelden naar de kernregistratie; gecorrigeerd op aanwijzing van de opdrachtgever, 6 november 2026 |
| stroomt | Student | Jochem, cohort 2026 | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [r860](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L860) en [r882](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L882), [r945](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L945) en [r949](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L949); hoofdplaat 1.7.2, stroom Persoon(Student) Opleidingprogramma verbintenis van de Voorziening Centraal Aanmelden naar de kernregistratie; gecorrigeerd op aanwijzing van de opdrachtgever, 6 november 2026 |
| stroomt | Opleiding aanbod verbintenis | Jochem op Apothekersassistent 2026 | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [r860](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L860) en [r882](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L882), [r945](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L945) en [r949](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L949); hoofdplaat 1.7.2, stroom Persoon(Student) Opleidingprogramma verbintenis van de Voorziening Centraal Aanmelden naar de kernregistratie; gecorrigeerd op aanwijzing van de opdrachtgever, 6 november 2026 |
| stroomt | Opleidingsprogramma aanbod verbintenis | Jochem op Regulier BOL 2026 | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [r860](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L860) en [r882](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L882), [r945](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L945) en [r949](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L949); hoofdplaat 1.7.2, stroom Persoon(Student) Opleidingprogramma verbintenis van de Voorziening Centraal Aanmelden naar de kernregistratie; gecorrigeerd op aanwijzing van de opdrachtgever, 6 november 2026 |

**F3-08 - Kernregistratie stuurt student, verbintenis en groep naar het studentkeuzesysteem** (fase 3, Persoon en verbintenissen vastleggen in de kernregistratie; [f3-08-kernregistratie-stuurt-student-verbintenis-en-groep-naar-het-studentkeuzesysteem.svg](img/regels/f3-08-kernregistratie-stuurt-student-verbintenis-en-groep-naar-het-studentkeuzesysteem.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| stroomt | Student | Jochem, cohort 2026 | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [r850](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L850) (het studentkeuzesysteem krijgt van de kernregistratie student, verbintenis en groepen) en [r860](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L860) (het intakesysteem draagt de uitkomst over aan de kernregistratie) |
| stroomt | Opleidingsprogramma aanbod verbintenis | Jochem op Regulier BOL 2026 | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [r850](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L850) (het studentkeuzesysteem krijgt van de kernregistratie student, verbintenis en groepen) en [r860](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L860) (het intakesysteem draagt de uitkomst over aan de kernregistratie) |
| stroomt | Plaatsingsgroep | APO26-1A | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [r850](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L850) (het studentkeuzesysteem krijgt van de kernregistratie student, verbintenis en groepen) en [r860](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L860) (het intakesysteem draagt de uitkomst over aan de kernregistratie) |
| stroomt | Leeruitkomst | Al behaald door Jochem: geen | review Niels van Duin op PR 252: de kernregistratie weet welke keuzedelen de student al heeft afgenomen; ontwerpkeuze 6, een voorwaarde vooraf wordt uitgedrukt in behaalde leeruitkomsten; aangescherpt in de sparsessie PR 314, deel 2, 4 november 2026 |

**F4-01 - Onderwijscatalogus stuurt de grofmazige specificaties naar het LMS** (fase 4, Detailleren; [f4-01-onderwijscatalogus-stuurt-de-grofmazige-specificaties-naar-het-lms.svg](img/regels/f4-01-onderwijscatalogus-stuurt-de-grofmazige-specificaties-naar-het-lms.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| stroomt | Onderwijseenheid specificatie | Blok B1-K1 Biedt farmaceutische patiëntenzorg | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [Fase 4](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-4--detailleren-roosteren-en-inschrijven): OC naar LMS (leeronderdeel-specificaties ter detaillering); besluit opdrachtgever, 16 december 2026 (#610), herstelronde 2: eerst gaan de grofmazige specificaties naar het LMS, daarna werkt de onderwijsontwikkelaar ze daar fijnmazig uit |
| stroomt | Leeronderdeel specificatie | Baliegesprekken 101: simulatie in de leerapotheek, theorie ondersteunend, grofmazig | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [Fase 4](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-4--detailleren-roosteren-en-inschrijven): OC naar LMS (leeronderdeel-specificaties ter detaillering); besluit opdrachtgever, 16 december 2026 (#610), herstelronde 2: eerst gaan de grofmazige specificaties naar het LMS, daarna werkt de onderwijsontwikkelaar ze daar fijnmazig uit |
| stroomt | Toetsonderdeel specificatie | Praktijktoets baliegesprek (OSCE), summatief: schaal 1,0 tot 10,0 met een decimaal, afname in de simulatieapotheek, 30 minuten, geen hulpmiddelen, twee pogingen | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [Fase 4](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-4--detailleren-roosteren-en-inschrijven): OC naar LMS (leeronderdeel-specificaties ter detaillering); besluit opdrachtgever, 16 december 2026 (#610), herstelronde 2: eerst gaan de grofmazige specificaties naar het LMS, daarna werkt de onderwijsontwikkelaar ze daar fijnmazig uit |

**F4-02 - Onderwijsontwikkelaar werkt het leeronderdeel fijnmazig uit in het LMS** (fase 4, Detailleren; [f4-02-onderwijsontwikkelaar-werkt-het-leeronderdeel-fijnmazig-uit-in-het-lms.svg](img/regels/f4-02-onderwijsontwikkelaar-werkt-het-leeronderdeel-fijnmazig-uit-in-het-lms.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| bestaat, uit F1-05 | Leeruitkomst | Voert een baliegesprek met triage uit, volgens het triageprotocol en met een onderbouwd advies of doorverwijzing, in de simulatieapotheek (apothekersassistent NLQF 4, werkproces B1-K1-W1) | informatiemodel.json: de relaties tussen specificatie, aanbod en groep; feedback opdrachtgever op #631, 16 december 2026: de eerder ontstane objecten staan verbonden in hun lagen; besluit opdrachtgever, 16 december 2026 (#610), herstelronde 2: eerst gaan de grofmazige specificaties naar het LMS, daarna werkt de onderwijsontwikkelaar ze daar fijnmazig uit |
| bestaat, uit F1-07 | Onderwijseenheid specificatie | Blok B1-K1 Biedt farmaceutische patiëntenzorg | #503: de specificatiestructuur uit fase 1 is de invoer van het fijnmazig uitwerken; besluit opdrachtgever, 16 december 2026 (#610); besluit opdrachtgever, 16 december 2026 (#610), herstelronde 2: eerst gaan de grofmazige specificaties naar het LMS, daarna werkt de onderwijsontwikkelaar ze daar fijnmazig uit |
| bestaat, uit F1-07 | Leeronderdeel specificatie | Baliegesprekken 101: simulatie in de leerapotheek, theorie ondersteunend, grofmazig | #503: de specificatiestructuur uit fase 1 is de invoer van het fijnmazig uitwerken; besluit opdrachtgever, 16 december 2026 (#610); besluit opdrachtgever, 16 december 2026 (#610), herstelronde 2: eerst gaan de grofmazige specificaties naar het LMS, daarna werkt de onderwijsontwikkelaar ze daar fijnmazig uit |
| bestaat, uit F1-09 | Toetsonderdeel specificatie | Praktijktoets baliegesprek (OSCE), summatief: schaal 1,0 tot 10,0 met een decimaal, afname in de simulatieapotheek, 30 minuten, geen hulpmiddelen, twee pogingen | #503: de specificatiestructuur uit fase 1 is de invoer van het fijnmazig uitwerken; besluit opdrachtgever, 16 december 2026 (#610); besluit opdrachtgever, 16 december 2026 (#610), herstelronde 2: eerst gaan de grofmazige specificaties naar het LMS, daarna werkt de onderwijsontwikkelaar ze daar fijnmazig uit |
| verandert | Leeronderdeel specificatie | Baliegesprekken 101, lessenreeks Baliegesprek en triage | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [r1086](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L1086) tot [1110](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L1110): lessenreeks 6 weken x 1 dagdeel; #503: de specificatiestructuur uit fase 1 is de invoer van het fijnmazig uitwerken; besluit opdrachtgever, 16 december 2026 (#610); besluit opdrachtgever, 16 december 2026 (#610), herstelronde 2: eerst gaan de grofmazige specificaties naar het LMS, daarna werkt de onderwijsontwikkelaar ze daar fijnmazig uit |
| ontstaat | Toetsonderdeel specificatie | Formatieve check baliegesprek | informatiemodel.json: Toetsonderdeel specificatie naar Leeruitkomst; leerroute-1-regulier.md, r955; besluit opdrachtgever, 16 december 2026 (#610), herstelronde 1: het toetsonderdeel ontstaat in de catalogus, bij het fijnmazige leeronderdeel; besluit opdrachtgever, 16 december 2026 (#610), herstelronde 2: eerst gaan de grofmazige specificaties naar het LMS, daarna werkt de onderwijsontwikkelaar ze daar fijnmazig uit |
| ontstaat | Les specificatie | Les 1 Introductie WHAM-vragen en triage | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [r1094](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L1094) tot [1100](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L1100): lesspecificatie les 1; besluit opdrachtgever, 16 december 2026 (#610), herstelronde 2: eerst gaan de grofmazige specificaties naar het LMS, daarna werkt de onderwijsontwikkelaar ze daar fijnmazig uit |
| ontstaat (conceptplaat) | (Didactische) Leervorm | Instructie, daarna rollenspel in tweetallen | conceptplaat-onderwijsontwerp.json: Les specificatie / toets specificatie naar (Didactische) Leervorm; besluit opdrachtgever, 16 december 2026 (#610): de onderwijsontwikkelaar werkt in het LMS op basis van het ontwerp uit de catalogus; wat daar ontstaat, staat grijs als buiten scope; besluit opdrachtgever, 16 december 2026 (#610), herstelronde 2: eerst gaan de grofmazige specificaties naar het LMS, daarna werkt de onderwijsontwikkelaar ze daar fijnmazig uit |
| ontstaat (conceptplaat) | Leeropdracht | Vijf baliegesprekken opnemen, inleveren vrijdag week 1 | conceptplaat-onderwijsontwerp.json: Les specificatie / toets specificatie naar Leeropdracht; besluit opdrachtgever, 16 december 2026 (#610): de onderwijsontwikkelaar werkt in het LMS op basis van het ontwerp uit de catalogus; wat daar ontstaat, staat grijs als buiten scope; besluit opdrachtgever, 16 december 2026 (#610), herstelronde 2: eerst gaan de grofmazige specificaties naar het LMS, daarna werkt de onderwijsontwikkelaar ze daar fijnmazig uit |
| ontstaat (conceptplaat) | Lesplanning | Week 1, maandag, 90 minuten in de simulatieruimte | conceptplaat-onderwijsontwerp.json: Les specificatie / toets specificatie naar Lesplanning; besluit opdrachtgever, 16 december 2026 (#610): de onderwijsontwikkelaar werkt in het LMS op basis van het ontwerp uit de catalogus; wat daar ontstaat, staat grijs als buiten scope; besluit opdrachtgever, 16 december 2026 (#610), herstelronde 2: eerst gaan de grofmazige specificaties naar het LMS, daarna werkt de onderwijsontwikkelaar ze daar fijnmazig uit |
| ontstaat (conceptplaat) | Leermiddelgroep | Rolkaarten balie, casusboek WHAM-vragen | conceptplaat-onderwijsontwerp.json: Les specificatie / toets specificatie naar Leermiddelgroep; besluit opdrachtgever, 16 december 2026 (#610): de onderwijsontwikkelaar werkt in het LMS op basis van het ontwerp uit de catalogus; wat daar ontstaat, staat grijs als buiten scope; besluit opdrachtgever, 16 december 2026 (#610), herstelronde 2: eerst gaan de grofmazige specificaties naar het LMS, daarna werkt de onderwijsontwikkelaar ze daar fijnmazig uit |
| ontstaat (conceptplaat) | Toetsvorm | Formatieve check: observatie met rubric | conceptplaat-onderwijsontwerp.json: Les specificatie / toets specificatie naar Toetsvorm; besluit opdrachtgever, 16 december 2026 (#610): de onderwijsontwikkelaar werkt in het LMS op basis van het ontwerp uit de catalogus; wat daar ontstaat, staat grijs als buiten scope; besluit opdrachtgever, 16 december 2026 (#610), herstelronde 2: eerst gaan de grofmazige specificaties naar het LMS, daarna werkt de onderwijsontwikkelaar ze daar fijnmazig uit |
| ontstaat (conceptplaat) | Toetsinstrument | Observatieformulier WHAM-vragen | conceptplaat-onderwijsontwerp.json: Les specificatie / toets specificatie naar Toetsinstrument; besluit opdrachtgever, 16 december 2026 (#610): de onderwijsontwikkelaar werkt in het LMS op basis van het ontwerp uit de catalogus; wat daar ontstaat, staat grijs als buiten scope; besluit opdrachtgever, 16 december 2026 (#610), herstelronde 2: eerst gaan de grofmazige specificaties naar het LMS, daarna werkt de onderwijsontwikkelaar ze daar fijnmazig uit |
| ontstaat | Les specificatie | Les 2 Baliegesprek oefenen met rollenspel | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [r626](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L626) (Leeronderdeel-specificatie 0..* Lesspecificatie) en [r604](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L604) (de lesspecificatie is het kleinste geplande leermoment binnen een leeronderdeel); de les blijft buiten de uitwisseling, ontwerpkeuze 8; besluit opdrachtgever, 16 december 2026 (#610), herstelronde 2: eerst gaan de grofmazige specificaties naar het LMS, daarna werkt de onderwijsontwikkelaar ze daar fijnmazig uit |
| ontstaat (conceptplaat) | Toets | Formatieve check baliegesprek: observatie in les 1, feedback binnen een week | conceptplaat-onderwijsontwerp.json: Toets naar Toetsinstrument; besluit opdrachtgever, 16 december 2026 (#610): de onderwijsontwikkelaar werkt in het LMS op basis van het ontwerp uit de catalogus; wat daar ontstaat, staat grijs als buiten scope; besluit opdrachtgever, 16 december 2026 (#610), herstelronde 2: eerst gaan de grofmazige specificaties naar het LMS, daarna werkt de onderwijsontwikkelaar ze daar fijnmazig uit |
| ontstaat (conceptplaat) | Toetsmoment | Les 1, de laatste twintig minuten | conceptplaat-onderwijsontwerp.json: Toetsinstrument naar Toetsmoment; besluit opdrachtgever, 16 december 2026 (#610): de onderwijsontwikkelaar werkt in het LMS op basis van het ontwerp uit de catalogus; wat daar ontstaat, staat grijs als buiten scope; besluit opdrachtgever, 16 december 2026 (#610), herstelronde 2: eerst gaan de grofmazige specificaties naar het LMS, daarna werkt de onderwijsontwikkelaar ze daar fijnmazig uit |
| ontstaat | Toetsgelegenheid | Formatieve check baliegesprek in les 1, maandag week 1 | informatiemodel.json: Toetsonderdeel specificatie naar Toetsgelegenheid; feedback opdrachtgever op #631, 16 december 2026: het toetsmoment leidt via de lesplanning tot een toetsgelegenheid, die binnen het LMS blijft; besluit opdrachtgever, 16 december 2026 (#610), herstelronde 2: eerst gaan de grofmazige specificaties naar het LMS, daarna werkt de onderwijsontwikkelaar ze daar fijnmazig uit |

**F4-03 - LMS meldt de vindplaats van de uitwerking aan de onderwijscatalogus** (fase 4, Detailleren; [f4-03-lms-meldt-de-vindplaats-van-de-uitwerking-aan-de-onderwijscatalogus.svg](img/regels/f4-03-lms-meldt-de-vindplaats-van-de-uitwerking-aan-de-onderwijscatalogus.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| stroomt | Leeronderdeel specificatie | Baliegesprekken 101, lessenreeks Baliegesprek en triage | besluit opdrachtgever reviewronde 3 op #631, 16 december 2026 (7a): het LMS legt het fijnmazige ontwerp vast en meldt alleen de identificatie terug aan de onderwijscatalogus; hoofdplaat 1.7.2 kent geen lijn van het LMS naar de catalogus |

**F4-04 - Kernregistratie stuurt de plaatsingsgroepen met de geplaatste studenten naar het planningssysteem** (fase 4, Groepen bijwerken; [f4-04-kernregistratie-stuurt-de-plaatsingsgroepen-met-de-geplaatste-studenten-naar-het-planningssysteem.svg](img/regels/f4-04-kernregistratie-stuurt-de-plaatsingsgroepen-met-de-geplaatste-studenten-naar-het-planningssysteem.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| stroomt | Plaatsingsgroep | APO26-1A: Jochem en 23 andere studenten geplaatst | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [Fase 4](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-4--detailleren-roosteren-en-inschrijven): Planning en KRS (groepen en persoon); #506 en Niels van Duin, 1 december 2026: de kernregistratie is formeel de bron; herstelronde 2 (#610): elk object dat een stroom draagt, ontstond eerder, en elk object dat het label van de hoofdplaat noemt, gaat mee |
| stroomt | Student | Jochem, cohort 2026 | informatiemodel.json: Persoon naar Plaatsingsgroep (Worden gegroepeerd via), Student is een Persoon |

**F4-05 - Planner werkt de groepen uit F2-08 bij met de geplaatste studenten** (fase 4, Groepen bijwerken; [f4-05-planner-werkt-de-groepen-uit-f2-08-bij-met-de-geplaatste-studenten.svg](img/regels/f4-05-planner-werkt-de-groepen-uit-f2-08-bij-met-de-geplaatste-studenten.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| bestaat, uit F2-01 | Opleidingsprogramma specificatie | BOL voltijd, planbaar: tijdvensters en capaciteit | informatiemodel.json: de relaties tussen specificatie, aanbod en groep; feedback opdrachtgever op #631, 16 december 2026: de eerder ontstane objecten staan verbonden in hun lagen |
| bestaat, uit F2-08 | Opleidingsprogramma aanbod | Regulier BOL 2026: tot 96 studenten | informatiemodel.json: de relaties tussen specificatie, aanbod en groep; feedback opdrachtgever op #631, 16 december 2026: de eerder ontstane objecten staan verbonden in hun lagen; voorbeeldpayloads.md, aanbodInstanties[1] (8c494250); leerroute-1-regulier.md, r738 (aanbod is minimaal gepland zodra perioden en capaciteit vastliggen) en r1021 (stadium 2a, nog zonder lokalen en docenten); scenario-1.1-regulier-happyflow.md, blok D (maatvoering uit de review van 29 september 2026) |
| bestaat, uit F3-05 | Student | Jochem, cohort 2026 | #506; Niels van Duin, 1 december 2026: de geplaatste studenten komen in de groepen die in F2-08 op de prognose ontstonden |
| bestaat, uit F2-08 | Plaatsingsgroep | APO26-1A: prognose 24 studenten, de eerste van vier plaatsingsgroepen | #506; Niels van Duin, 1 december 2026: de geplaatste studenten komen in de groepen die in F2-08 op de prognose ontstonden |
| verandert | Planningsgroep | Baliegesprekken 101-A: APO26-1A, 24 geplaatste studenten, past in de simulatieruimte | #506; Niels van Duin, 1 december 2026: de geplaatste studenten komen in de groepen die in F2-08 op de prognose ontstonden |
| verandert | Planningsgroep | Medicatiebewaking 1A: APO26-1A, 24 geplaatste studenten, vraagt twee keer twaalf werkplekken | #506; Niels van Duin, 1 december 2026: de geplaatste studenten komen in de groepen die in F2-08 op de prognose ontstonden |

**F4-06 - Planner plant de lesgroepen fijnmazig over alle opleidingen** (fase 4, Fijnmazig plannen; [f4-06-planner-plant-de-lesgroepen-fijnmazig-over-alle-opleidingen.svg](img/regels/f4-06-planner-plant-de-lesgroepen-fijnmazig-over-alle-opleidingen.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| bestaat, uit F2-01 | Onderwijseenheid specificatie | Blok B1-K1, leerjaar 1: plek in de opleidingsduur en groepsgrootte | informatiemodel.json: de relaties tussen specificatie, aanbod en groep; feedback opdrachtgever op #631, 16 december 2026: de eerder ontstane objecten staan verbonden in hun lagen |
| bestaat, uit F2-01 | Leeronderdeel specificatie | Baliegesprekken 101: BOT 50 uur, praktijkruimte, docent farmacie | informatiemodel.json: de relaties tussen specificatie, aanbod en groep; feedback opdrachtgever op #631, 16 december 2026: de eerder ontstane objecten staan verbonden in hun lagen |
| bestaat, uit F2-01 | Leeronderdeel specificatie | Medicatiebewaking in de leerapotheek: BOT 30 uur, praktijkruimte, docent farmacie | informatiemodel.json: de relaties tussen specificatie, aanbod en groep; feedback opdrachtgever op #631, 16 december 2026: de eerder ontstane objecten staan verbonden in hun lagen |
| bestaat, uit F2-01 | Onderwijsvorm | Praktijkles in een praktijkruimte, met rollenspel | informatiemodel.json: Leeronderdeel specificatie beschrijft Onderwijsvorm, en Onderwijsvorm geeft een indicatie voor het gebruik van Onderwijslocatie type; besluit opdrachtgever, 16 december 2026 (#610), herstelronde 1: de onderwijsvorm hoort bij de specificatie in de catalogus, waar de planner haar nodig heeft |
| bestaat, uit F2-01 | Onderwijsvorm | Practicum in de leerapotheek, aan twaalf werkplekken | informatiemodel.json: Leeronderdeel specificatie beschrijft Onderwijsvorm, en Onderwijsvorm geeft een indicatie voor het gebruik van Onderwijslocatie type; besluit opdrachtgever, 16 december 2026 (#610), herstelronde 1: de onderwijsvorm hoort bij de specificatie in de catalogus, waar de planner haar nodig heeft |
| bestaat, uit F2-08 | Onderwijseenheid aanbod | B1-K1, leerjaar 1, periode 1 tot 4 | informatiemodel.json: de relaties tussen specificatie, aanbod en groep; feedback opdrachtgever op #631, 16 december 2026: de eerder ontstane objecten staan verbonden in hun lagen |
| bestaat, uit F2-08 | Leergelegenheid | Baliegesprekken 101, periode 1, vier groepen van 24 | informatiemodel.json: de relaties tussen specificatie, aanbod en groep; feedback opdrachtgever op #631, 16 december 2026: de eerder ontstane objecten staan verbonden in hun lagen |
| bestaat, uit F2-08 | Leergelegenheid | Medicatiebewaking in de leerapotheek, periode 1: twaalf werkplekken | informatiemodel.json: de relaties tussen specificatie, aanbod en groep; feedback opdrachtgever op #631, 16 december 2026: de eerder ontstane objecten staan verbonden in hun lagen |
| bestaat, uit F3-05 | Plaatsingsgroep | APO26-1A: Jochem en 23 andere studenten geplaatst | informatiemodel.json: de relaties tussen specificatie, aanbod en groep; feedback opdrachtgever op #631, 16 december 2026: de eerder ontstane objecten staan verbonden in hun lagen |
| bestaat, uit F4-05 | Planningsgroep | Baliegesprekken 101-A: APO26-1A, 24 geplaatste studenten, past in de simulatieruimte | informatiemodel.json: de relaties tussen specificatie, aanbod en groep; feedback opdrachtgever op #631, 16 december 2026: de eerder ontstane objecten staan verbonden in hun lagen |
| bestaat, uit F4-05 | Planningsgroep | Medicatiebewaking 1A: APO26-1A, 24 geplaatste studenten, vraagt twee keer twaalf werkplekken | informatiemodel.json: de relaties tussen specificatie, aanbod en groep; feedback opdrachtgever op #631, 16 december 2026: de eerder ontstane objecten staan verbonden in hun lagen |
| ontstaat | Expertise of functieprofiel | Docent farmacie met baliepraktijk, drie beschikbaar in periode 1 | aanwijzing van de opdrachtgever, 26 november 2026: fijnmazig plannen legt over alle opleidingen de lesgroepen vast op de capaciteit van het lokaaltype en het aantal docenten per expertise, met de aantallen uit de plaatsingsgroepen en nog zonder namen; roosteren maakt ze daarna concreet; leerroute-1-regulier.md, r726 (gedetailleerd planbaar); drie docenten met baliepraktijk uit F2-05 |
| verandert | Leergelegenheid | Baliegesprekken 101, periode 1: simulatieruimte, docenten farmacie | aanwijzing van de opdrachtgever, 26 november 2026: fijnmazig plannen legt over alle opleidingen de lesgroepen vast op de capaciteit van het lokaaltype en het aantal docenten per expertise, met de aantallen uit de plaatsingsgroepen en nog zonder namen; roosteren maakt ze daarna concreet; leerroute-1-regulier.md, r726 (gedetailleerd planbaar) |
| verandert | Leergelegenheid | Medicatiebewaking in de leerapotheek, periode 1: twaalf werkplekken, docent farmacie | aanwijzing van de opdrachtgever, 26 november 2026: fijnmazig plannen legt over alle opleidingen de lesgroepen vast op de capaciteit van het lokaaltype en het aantal docenten per expertise, met de aantallen uit de plaatsingsgroepen en nog zonder namen; roosteren maakt ze daarna concreet; leerroute-1-regulier.md, r726 (gedetailleerd planbaar) |
| ontstaat | Lesgroep | Baliegesprekken 101-A: de 24 studenten van APO26-1A, nog zonder namen | aanwijzing van de opdrachtgever, 26 november 2026: fijnmazig plannen legt over alle opleidingen de lesgroepen vast op de capaciteit van het lokaaltype en het aantal docenten per expertise, met de aantallen uit de plaatsingsgroepen en nog zonder namen; roosteren maakt ze daarna concreet; leerroute-1-regulier.md, r726 (gedetailleerd planbaar); voor nu ontstaat de lesgroep al bij het plannen en rijpt zij bij het roosteren (keuze b van de opdrachtgever) |
| ontstaat | Lesgroep | Baliegesprekken 101-B tot en met D: drie lesgroepen van 24, uit de planningsgroepen van APO26-1B tot en met 1D | aanwijzing van de opdrachtgever, 26 november 2026: fijnmazig plannen legt over alle opleidingen de lesgroepen vast op de capaciteit van het lokaaltype en het aantal docenten per expertise, met de aantallen uit de plaatsingsgroepen en nog zonder namen; roosteren maakt ze daarna concreet; leerroute-1-regulier.md, r726 (gedetailleerd planbaar); voor nu ontstaat de lesgroep al bij het plannen en rijpt zij bij het roosteren (keuze b van de opdrachtgever) |
| ontstaat | Lesgroep | Medicatiebewaking 1A-1: 12 studenten van APO26-1A, nog zonder namen | aanwijzing van de opdrachtgever, 26 november 2026: fijnmazig plannen legt over alle opleidingen de lesgroepen vast op de capaciteit van het lokaaltype en het aantal docenten per expertise, met de aantallen uit de plaatsingsgroepen en nog zonder namen; roosteren maakt ze daarna concreet; leerroute-1-regulier.md, r726 (gedetailleerd planbaar) |
| ontstaat | Lesgroep | Medicatiebewaking 1A-2: 12 studenten van APO26-1A, nog zonder namen | aanwijzing van de opdrachtgever, 26 november 2026: fijnmazig plannen legt over alle opleidingen de lesgroepen vast op de capaciteit van het lokaaltype en het aantal docenten per expertise, met de aantallen uit de plaatsingsgroepen en nog zonder namen; roosteren maakt ze daarna concreet; leerroute-1-regulier.md, r726 (gedetailleerd planbaar) |
| ontstaat | Lesgroep | Medicatiebewaking 1B-1 tot en met 1D-2: zes lesgroepen van 12, uit de planningsgroepen van APO26-1B tot en met 1D | aanwijzing van de opdrachtgever, 26 november 2026: fijnmazig plannen legt over alle opleidingen de lesgroepen vast op de capaciteit van het lokaaltype en het aantal docenten per expertise, met de aantallen uit de plaatsingsgroepen en nog zonder namen; roosteren maakt ze daarna concreet; leerroute-1-regulier.md, r726 (gedetailleerd planbaar); voor nu ontstaat de lesgroep al bij het plannen en rijpt zij bij het roosteren (keuze b van de opdrachtgever) |
| ontstaat | Onderwijslocatie type | Simulatieruimte apotheekbalie, 24 plaatsen | aanwijzing van de opdrachtgever, 26 november 2026: fijnmazig plannen legt over alle opleidingen de lesgroepen vast op de capaciteit van het lokaaltype en het aantal docenten per expertise, met de aantallen uit de plaatsingsgroepen en nog zonder namen; roosteren maakt ze daarna concreet; leerroute-1-regulier.md, r726 (gedetailleerd planbaar); capaciteit uit leerroute-1-regulier.md, r723 en r736; informatiemodel.json: Onderwijsvorm geeft een indicatie voor het gebruik van Onderwijslocatie type |
| ontstaat | Onderwijslocatie type | Leerapotheek, twaalf werkplekken | aanwijzing van de opdrachtgever, 26 november 2026: fijnmazig plannen legt over alle opleidingen de lesgroepen vast op de capaciteit van het lokaaltype en het aantal docenten per expertise, met de aantallen uit de plaatsingsgroepen en nog zonder namen; roosteren maakt ze daarna concreet; leerroute-1-regulier.md, r726 (gedetailleerd planbaar); informatiemodel.json: Onderwijsvorm geeft een indicatie voor het gebruik van Onderwijslocatie type |

**F4-07 - Planningssysteem stuurt leergelegenheden en geplande lesgroepen naar het roostersysteem** (fase 4, Fijnmazig plannen; [f4-07-planningssysteem-stuurt-leergelegenheden-en-geplande-lesgroepen-naar-het-roostersysteem.svg](img/regels/f4-07-planningssysteem-stuurt-leergelegenheden-en-geplande-lesgroepen-naar-het-roostersysteem.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| stroomt | Leergelegenheid | Baliegesprekken 101, periode 1: simulatieruimte, docenten farmacie | aanwijzing van de opdrachtgever, 26 november 2026: planning geeft het rooster de leergelegenheden met lokaaltype en docentexpertise, de geplande lesgroepen en de plaatsingsgroep met haar studenten; hoofdplaat 1.7.2 noemt op deze lijn 'Ontsluiten van planningsgroepen' |
| stroomt | Onderwijslocatie type | Simulatieruimte apotheekbalie, 24 plaatsen | aanwijzing van de opdrachtgever, 26 november 2026: planning geeft het rooster de leergelegenheden met lokaaltype en docentexpertise, de geplande lesgroepen en de plaatsingsgroep met haar studenten; hoofdplaat 1.7.2 noemt op deze lijn 'Ontsluiten van planningsgroepen' |
| stroomt | Expertise of functieprofiel | Docent farmacie met baliepraktijk, drie beschikbaar in periode 1 | aanwijzing van de opdrachtgever, 26 november 2026: planning geeft het rooster de leergelegenheden met lokaaltype en docentexpertise, de geplande lesgroepen en de plaatsingsgroep met haar studenten; hoofdplaat 1.7.2 noemt op deze lijn 'Ontsluiten van planningsgroepen' |
| stroomt | Lesgroep | Baliegesprekken 101-A: de 24 studenten van APO26-1A, nog zonder namen | aanwijzing van de opdrachtgever, 26 november 2026: planning geeft het rooster de leergelegenheden met lokaaltype en docentexpertise, de geplande lesgroepen en de plaatsingsgroep met haar studenten; hoofdplaat 1.7.2 noemt op deze lijn 'Ontsluiten van planningsgroepen' |
| stroomt | Leergelegenheid | Medicatiebewaking in de leerapotheek, periode 1: twaalf werkplekken, docent farmacie | aanwijzing van de opdrachtgever, 26 november 2026: planning geeft het rooster de leergelegenheden met lokaaltype en docentexpertise, de geplande lesgroepen en de plaatsingsgroep met haar studenten; hoofdplaat 1.7.2 noemt op deze lijn 'Ontsluiten van planningsgroepen' |
| stroomt | Lesgroep | Medicatiebewaking 1A-1: 12 studenten van APO26-1A, nog zonder namen | aanwijzing van de opdrachtgever, 26 november 2026: planning geeft het rooster de leergelegenheden met lokaaltype en docentexpertise, de geplande lesgroepen en de plaatsingsgroep met haar studenten; hoofdplaat 1.7.2 noemt op deze lijn 'Ontsluiten van planningsgroepen' |
| stroomt | Lesgroep | Medicatiebewaking 1A-2: 12 studenten van APO26-1A, nog zonder namen | aanwijzing van de opdrachtgever, 26 november 2026: planning geeft het rooster de leergelegenheden met lokaaltype en docentexpertise, de geplande lesgroepen en de plaatsingsgroep met haar studenten; hoofdplaat 1.7.2 noemt op deze lijn 'Ontsluiten van planningsgroepen' |
| stroomt | Plaatsingsgroep | APO26-1A: Jochem en 23 andere studenten geplaatst | aanwijzing van de opdrachtgever, 26 november 2026: planning geeft het rooster de leergelegenheden met lokaaltype en docentexpertise, de geplande lesgroepen en de plaatsingsgroep met haar studenten; hoofdplaat 1.7.2 noemt op deze lijn 'Ontsluiten van planningsgroepen' |
| stroomt | Planningsgroep | Baliegesprekken 101-A: APO26-1A, 24 geplaatste studenten, past in de simulatieruimte | besluit opdrachtgever reviewronde 3 op #631, 16 december 2026 (B1): het roostersysteem stuurt in F4-11 en F4-12 alleen wat het ontving of zelf maakte; daarom stuurt planning de planningsgroepen met hun studenten mee op 'Ontsluiten van planningsgroepen' |
| stroomt | Planningsgroep | Medicatiebewaking 1A: APO26-1A, 24 geplaatste studenten, vraagt twee keer twaalf werkplekken | besluit opdrachtgever reviewronde 3 op #631, 16 december 2026 (B1): het roostersysteem stuurt in F4-11 en F4-12 alleen wat het ontving of zelf maakte; daarom stuurt planning de planningsgroepen met hun studenten mee op 'Ontsluiten van planningsgroepen' |
| stroomt | Student | Jochem, cohort 2026 | besluit opdrachtgever reviewronde 3 op #631, 16 december 2026 (B1): het roostersysteem stuurt in F4-11 en F4-12 alleen wat het ontving of zelf maakte; daarom stuurt planning de planningsgroepen met hun studenten mee op 'Ontsluiten van planningsgroepen' |
| stroomt | Toetsgelegenheid | Praktijktoets baliegesprek (OSCE), einde periode 1 | aanwijzing van de opdrachtgever, 26 november 2026: planning geeft het rooster de leergelegenheden met lokaaltype en docentexpertise, de geplande lesgroepen en de plaatsingsgroep met haar studenten; hoofdplaat 1.7.2 noemt op deze lijn 'Ontsluiten van planningsgroepen' |
| stroomt | Planningsgroep | OSCE einde periode 1: APO26-1A, 24 studenten | aanwijzing van de opdrachtgever, 26 november 2026: planning geeft het rooster de leergelegenheden met lokaaltype en docentexpertise, de geplande lesgroepen en de plaatsingsgroep met haar studenten; hoofdplaat 1.7.2 noemt op deze lijn 'Ontsluiten van planningsgroepen' |

**F4-08 - Roosteraar toetst de planning in een conceptrooster** (fase 4, Conceptrooster; [f4-08-roosteraar-toetst-de-planning-in-een-conceptrooster.svg](img/regels/f4-08-roosteraar-toetst-de-planning-in-een-conceptrooster.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| bestaat, uit F4-05 | Planningsgroep | Baliegesprekken 101-A: APO26-1A, 24 geplaatste studenten, past in de simulatieruimte | besluit opdrachtgever reviewronde 3 op #631, 16 december 2026 (vraag 9): de docent hangt aan de lesgroep zoals de studenten, in het conceptrooster als prognose, bij roosteren als docent 4711, en reist met de lesgroep mee naar studentkeuzesysteem en LMS |
| bestaat, uit F4-06 | Expertise of functieprofiel | Docent farmacie met baliepraktijk, drie beschikbaar in periode 1 | besluit opdrachtgever reviewronde 3 op #631, 16 december 2026 (vraag 9): de docent hangt aan de lesgroep zoals de studenten, in het conceptrooster als prognose, bij roosteren als docent 4711, en reist met de lesgroep mee naar studentkeuzesysteem en LMS |
| bestaat, uit F4-06 | Lesgroep | Baliegesprekken 101-A: de 24 studenten van APO26-1A, nog zonder namen | aanwijzing van de opdrachtgever, 26 november 2026 |
| bestaat, uit F4-06 | Leergelegenheid | Baliegesprekken 101, periode 1: simulatieruimte, docenten farmacie | aanwijzing van de opdrachtgever, 26 november 2026 |
| verandert | Lesgroep | Baliegesprekken 101-A: past in het conceptrooster, zonder overlap van studenten of docenten | aanwijzing van de opdrachtgever, 26 november 2026: tussen fijnmazig plannen en roosteren draait de roosterautomaat een conceptrooster over alle opleidingen, met geprognosticeerde studenten en docenten, om te zien of de planning in de tijd rond te krijgen is; het conceptrooster blijft in het roostersysteem (ontwerpkeuze) |
| ontstaat | Lesgelegenheid | Les 1, week 1, een simulatieruimte, een docent farmacie (concept) | aanwijzing van de opdrachtgever, 26 november 2026: tussen fijnmazig plannen en roosteren draait de roosterautomaat een conceptrooster over alle opleidingen, met geprognosticeerde studenten en docenten, om te zien of de planning in de tijd rond te krijgen is; het conceptrooster blijft in het roostersysteem (ontwerpkeuze) |

**F4-09 - Roosteraar roostert de lesgroepen met lokaal en tijd** (fase 4, Roosteren; [f4-09-roosteraar-roostert-de-lesgroepen-met-lokaal-en-tijd.svg](img/regels/f4-09-roosteraar-roostert-de-lesgroepen-met-lokaal-en-tijd.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| bestaat, uit F4-06 | Leergelegenheid | Baliegesprekken 101, periode 1: simulatieruimte, docenten farmacie | informatiemodel.json: de relaties tussen specificatie, aanbod en groep; feedback opdrachtgever op #631, 16 december 2026: de eerder ontstane objecten staan verbonden in hun lagen |
| bestaat, uit F4-06 | Leergelegenheid | Medicatiebewaking in de leerapotheek, periode 1: twaalf werkplekken, docent farmacie | informatiemodel.json: de relaties tussen specificatie, aanbod en groep; feedback opdrachtgever op #631, 16 december 2026: de eerder ontstane objecten staan verbonden in hun lagen |
| bestaat, uit F4-05 | Planningsgroep | Baliegesprekken 101-A: APO26-1A, 24 geplaatste studenten, past in de simulatieruimte | informatiemodel.json: de relaties tussen specificatie, aanbod en groep; feedback opdrachtgever op #631, 16 december 2026: de eerder ontstane objecten staan verbonden in hun lagen |
| bestaat, uit F4-05 | Planningsgroep | Medicatiebewaking 1A: APO26-1A, 24 geplaatste studenten, vraagt twee keer twaalf werkplekken | informatiemodel.json: de relaties tussen specificatie, aanbod en groep; feedback opdrachtgever op #631, 16 december 2026: de eerder ontstane objecten staan verbonden in hun lagen |
| bestaat, uit F4-06 | Onderwijslocatie type | Simulatieruimte apotheekbalie, 24 plaatsen | informatiemodel.json: de relaties tussen specificatie, aanbod en groep; feedback opdrachtgever op #631, 16 december 2026: de eerder ontstane objecten staan verbonden in hun lagen |
| bestaat, uit F4-06 | Onderwijslocatie type | Leerapotheek, twaalf werkplekken | informatiemodel.json: de relaties tussen specificatie, aanbod en groep; feedback opdrachtgever op #631, 16 december 2026: de eerder ontstane objecten staan verbonden in hun lagen |
| verandert | Leergelegenheid | Baliegesprekken 101, periode 1: geroosterd in vier lesgroepen | [scenario-1.1-regulier-happyflow.md](../../docs/specificatie/leerroute-uitwerking/doc/scenario-uitwerkingen/scenario-1.1-regulier-happyflow.md), [r80](../../docs/specificatie/leerroute-uitwerking/doc/scenario-uitwerkingen/scenario-1.1-regulier-happyflow.md?plain=1#L80): roosteraar roostert alleen periode 1 |
| verandert | Lesgelegenheid | Les 1, maandag 1 september 09:00, simulatieruimte 2.14 | [scenario-1.1-regulier-happyflow.md](../../docs/specificatie/leerroute-uitwerking/doc/scenario-uitwerkingen/scenario-1.1-regulier-happyflow.md), [r80](../../docs/specificatie/leerroute-uitwerking/doc/scenario-uitwerkingen/scenario-1.1-regulier-happyflow.md?plain=1#L80) en [r86](../../docs/specificatie/leerroute-uitwerking/doc/scenario-uitwerkingen/scenario-1.1-regulier-happyflow.md?plain=1#L86): ma 09:00 tot [11](../../docs/specificatie/leerroute-uitwerking/doc/scenario-uitwerkingen/scenario-1.1-regulier-happyflow.md?plain=1#L11):00, lokaal 2.14 |
| ontstaat | Onderwijslocatie | Lokaal 2.14, simulatieruimte, gebouw C, Campus Zuid (locatie A) | aanwijzing van de opdrachtgever, 26 november 2026: roosteren maakt de geplande lesgroep concreet: het lokaaltype wordt een lokaal, de expertise een docent, het aantal de studenten; tijdens het roosteren ontstaan de verbintenissen tussen personen en aanbod; de locatie volgt het voorstel in OEAPI #635 (campus, gebouw, lokaal) |
| verandert | Lesgroep | Baliegesprekken 101-A: Jochem en 23 andere studenten van APO26-1A, docent 4711 | aanwijzing van de opdrachtgever, 26 november 2026: roosteren maakt de geplande lesgroep concreet: het lokaaltype wordt een lokaal, de expertise een docent, het aantal de studenten; tijdens het roosteren ontstaan de verbintenissen tussen personen en aanbod; antwoord van Niels van Duin op #579, 25 november 2026, vraag 1 |
| verandert | Lesgroep | Baliegesprekken 101-B tot en met D: elk een eigen simulatieruimte, tijd en docent | aanwijzing van de opdrachtgever, 24 en 26 november 2026: roosteren maakt elke geplande lesgroep concreet, ook die van het practicum: een lokaal, een tijd, een locatie en een docent |
| verandert | Leergelegenheid | Medicatiebewaking in de leerapotheek, periode 1: geroosterd in acht lesgroepen van 12 | aanwijzing van de opdrachtgever, 24 en 26 november 2026: roosteren maakt elke geplande lesgroep concreet, ook die van het practicum: een lokaal, een tijd, een locatie en een docent |
| ontstaat | Onderwijslocatie | Lokaal 1.05, leerapotheek, gebouw C, Campus Zuid (locatie A) | aanwijzing van de opdrachtgever, 24 en 26 november 2026: roosteren maakt elke geplande lesgroep concreet, ook die van het practicum: een lokaal, een tijd, een locatie en een docent; de locatie volgt het voorstel in OEAPI #635 (campus, gebouw, lokaal) |
| verandert | Lesgroep | Medicatiebewaking 1A-1: 12 studenten van APO26-1A met Jochem, lokaal 1.05, dinsdag 09:00, docent 4711 | aanwijzing van de opdrachtgever, 24 en 26 november 2026: roosteren maakt elke geplande lesgroep concreet, ook die van het practicum: een lokaal, een tijd, een locatie en een docent |
| verandert | Lesgroep | Medicatiebewaking 1A-2: de andere 12 studenten van APO26-1A, lokaal 1.05, dinsdag 13:00, docent 4711 | aanwijzing van de opdrachtgever, 24 en 26 november 2026: roosteren maakt elke geplande lesgroep concreet, ook die van het practicum: een lokaal, een tijd, een locatie en een docent |
| verandert | Lesgroep | Medicatiebewaking 1B-1 tot en met 1D-2: elk de leerapotheek, een tijd en een docent | aanwijzing van de opdrachtgever, 24 en 26 november 2026: roosteren maakt elke geplande lesgroep concreet, ook die van het practicum: een lokaal, een tijd, een locatie en een docent |

**F4-10 - Roosteraar maakt de verbintenissen van Jochem en docent 4711** (fase 4, Roosteren; [f4-10-roosteraar-maakt-de-verbintenissen-van-jochem-en-docent-4711.svg](img/regels/f4-10-roosteraar-maakt-de-verbintenissen-van-jochem-en-docent-4711.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| bestaat, uit F2-08 | Onderwijseenheid aanbod | B1-K1, leerjaar 1, periode 1 tot 4 | feedback opdrachtgever op #631, 16 december 2026: het roosteren in twee beelden, eerst de gelegenheden, dan de verbintenissen; het beeld toont alleen de eerder ontstane objecten die het gebruikt |
| bestaat, uit F4-09 | Leergelegenheid | Baliegesprekken 101, periode 1: geroosterd in vier lesgroepen | feedback opdrachtgever op #631, 16 december 2026: het roosteren in twee beelden, eerst de gelegenheden, dan de verbintenissen; het beeld toont alleen de eerder ontstane objecten die het gebruikt |
| bestaat, uit F4-09 | Lesgelegenheid | Les 1, maandag 1 september 09:00, simulatieruimte 2.14 | feedback opdrachtgever op #631, 16 december 2026: het roosteren in twee beelden, eerst de gelegenheden, dan de verbintenissen; het beeld toont alleen de eerder ontstane objecten die het gebruikt |
| bestaat, uit F4-09 | Lesgroep | Baliegesprekken 101-A: Jochem en 23 andere studenten van APO26-1A, docent 4711 | feedback opdrachtgever op #631, 16 december 2026: het roosteren in twee beelden, eerst de gelegenheden, dan de verbintenissen; het beeld toont alleen de eerder ontstane objecten die het gebruikt |
| bestaat, uit F3-05 | Student | Jochem, cohort 2026 | aanwijzing van de opdrachtgever, 27 november 2026: de personen hangen aan de lesgroep, zoals aan de plaatsingsgroep (Worden gegroepeerd via); de relatie Groepeert tot vanuit de verbintenis vervalt |
| bestaat, uit F2-05 | Medewerker | Docent 4711, apothekersassistent-docent | aanwijzing van de opdrachtgever, 27 november 2026: de roosteraar wijst een docent toe met de gevraagde expertise; de docent hangt aan de lesgroep en krijgt een eigen verbintenis |
| ontstaat | Onderwijseenheid aanbod verbintenis | Jochem op B1-K1, leerjaar 1 | aanwijzing van de opdrachtgever, 26 november 2026: de verbintenissen ontstaan tijdens het roosteren; besluit opdrachtgever, 16 december 2026 (#610), herstelronde 1 |
| ontstaat | Leergelegenheid verbintenis | Jochem op Baliegesprekken 101, periode 1 | aanwijzing van de opdrachtgever, 26 november 2026: roosteren maakt de geplande lesgroep concreet: het lokaaltype wordt een lokaal, de expertise een docent, het aantal de studenten; tijdens het roosteren ontstaan de verbintenissen tussen personen en aanbod; aanwijzing van de opdrachtgever, 26 november 2026: een aparte verbintenis op de leergelegenheid voor Jochem en voor de docent, elk via de lesgroep aan de leergelegenheid; informatiemodel.json: Leergelegenheid naar Leergelegenheid verbintenis, en Leergelegenheid verbintenis Groepeert tot Lesgroep; feedback opdrachtgever op #631, 16 december 2026: elke verbintenis hangt aan haar aanbod |
| ontstaat | Lesgelegenheid verbintenis | Jochem op les 1, 1 september 09:00 | aanwijzing van de opdrachtgever, 26 november 2026: roosteren maakt de geplande lesgroep concreet: het lokaaltype wordt een lokaal, de expertise een docent, het aantal de studenten; tijdens het roosteren ontstaan de verbintenissen tussen personen en aanbod |
| ontstaat | Leergelegenheid verbintenis | Docent 4711 op Baliegesprekken 101, periode 1, als docent van lesgroep 101-A | aanwijzing van de opdrachtgever, 26 november 2026: een aparte verbintenis op de leergelegenheid voor Jochem en voor de docent, elk via de lesgroep aan de leergelegenheid; informatiemodel.json: Leergelegenheid naar Leergelegenheid verbintenis, en Leergelegenheid verbintenis Groepeert tot Lesgroep; feedback opdrachtgever op #631, 16 december 2026: elke verbintenis hangt aan haar aanbod |
| ontstaat | Lesgelegenheid verbintenis | Docent 4711 op les 1, 1 september 09:00 | aanwijzing van de opdrachtgever, 27 november 2026: ook de docent krijgt een verbintenis op de les, onder zijn verbintenis op de leergelegenheid |

**F4-11 - Roostersysteem stuurt de lesgroep met studenten naar de kernregistratie** (fase 4, Verdelen; [f4-11-roostersysteem-stuurt-de-lesgroep-met-studenten-naar-de-kernregistratie.svg](img/regels/f4-11-roostersysteem-stuurt-de-lesgroep-met-studenten-naar-de-kernregistratie.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| stroomt | Lesgroep | Baliegesprekken 101-A: Jochem en 23 andere studenten van APO26-1A, docent 4711 | aanwijzing van de opdrachtgever, 26 november 2026: de lesgroep met haar studenten en hun verbintenissen gaan van het rooster naar de kernregistratie, langs 'Ontsluiten planningsgroepen met studenten' op hoofdplaat 1.7.2 |
| stroomt | Leergelegenheid verbintenis | Jochem op Baliegesprekken 101, periode 1 | aanwijzing van de opdrachtgever, 26 november 2026: de lesgroep met haar studenten en hun verbintenissen gaan van het rooster naar de kernregistratie, langs 'Ontsluiten planningsgroepen met studenten' op hoofdplaat 1.7.2 |
| stroomt | Lesgelegenheid verbintenis | Jochem op les 1, 1 september 09:00 | aanwijzing van de opdrachtgever, 26 november 2026: de lesgroep met haar studenten en hun verbintenissen gaan van het rooster naar de kernregistratie, langs 'Ontsluiten planningsgroepen met studenten' op hoofdplaat 1.7.2 |
| stroomt | Onderwijseenheid aanbod verbintenis | Jochem op B1-K1, leerjaar 1 | aanwijzing van de opdrachtgever, 26 november 2026: de lesgroep met haar studenten en hun verbintenissen gaan van het rooster naar de kernregistratie, langs 'Ontsluiten planningsgroepen met studenten' op hoofdplaat 1.7.2 |
| stroomt | Planningsgroep | Baliegesprekken 101-A: APO26-1A, 24 geplaatste studenten, past in de simulatieruimte | herstelronde 2 (#610): elk object dat een stroom draagt, ontstond eerder, en elk object dat het label van de hoofdplaat noemt, gaat mee |
| stroomt | Student | Jochem, cohort 2026 | herstelronde 2 (#610): elk object dat een stroom draagt, ontstond eerder, en elk object dat het label van de hoofdplaat noemt, gaat mee |

**F4-12 - Roostersysteem stuurt de verbintenissen met de planningsgroep naar het studentkeuzesysteem** (fase 4, Verdelen; [f4-12-roostersysteem-stuurt-de-verbintenissen-met-de-planningsgroep-naar-het-studentkeuzesysteem.svg](img/regels/f4-12-roostersysteem-stuurt-de-verbintenissen-met-de-planningsgroep-naar-het-studentkeuzesysteem.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| stroomt | Student | Jochem, cohort 2026 | hoofdplaat, stroom Roostersysteem naar Student Keuze Systeem (SKS): Student Opleidingsprogramma- en onderwijseenheid verbintenis (+ planningsgroep); feedback opdrachtgever op #631, 16 december 2026: de verdeling volgt de lijnen van de hoofdplaat |
| stroomt | Onderwijseenheid aanbod verbintenis | Jochem op B1-K1, leerjaar 1 | hoofdplaat, stroom Roostersysteem naar Student Keuze Systeem (SKS): Student Opleidingsprogramma- en onderwijseenheid verbintenis (+ planningsgroep); feedback opdrachtgever op #631, 16 december 2026: de verdeling volgt de lijnen van de hoofdplaat |
| stroomt | Planningsgroep | Baliegesprekken 101-A: APO26-1A, 24 geplaatste studenten, past in de simulatieruimte | hoofdplaat, stroom Roostersysteem naar Student Keuze Systeem (SKS): Student Opleidingsprogramma- en onderwijseenheid verbintenis (+ planningsgroep); feedback opdrachtgever op #631, 16 december 2026: de verdeling volgt de lijnen van de hoofdplaat |
| stroomt | Lesgroep | Baliegesprekken 101-A: Jochem en 23 andere studenten van APO26-1A, docent 4711 | besluit opdrachtgever reviewronde 3 op #631, 16 december 2026 (vraag 9): de docent hangt aan de lesgroep zoals de studenten, in het conceptrooster als prognose, bij roosteren als docent 4711, en reist met de lesgroep mee naar studentkeuzesysteem en LMS |
| stroomt | Leergelegenheid verbintenis | Docent 4711 op Baliegesprekken 101, periode 1, als docent van lesgroep 101-A | besluit opdrachtgever reviewronde 3 op #631, 16 december 2026 (vraag 9): de docent hangt aan de lesgroep zoals de studenten, in het conceptrooster als prognose, bij roosteren als docent 4711, en reist met de lesgroep mee naar studentkeuzesysteem en LMS |
| stroomt | Medewerker | Docent 4711, apothekersassistent-docent | besluit opdrachtgever reviewronde 3 op #631, 16 december 2026 (vraag 9): de docent hangt aan de lesgroep zoals de studenten, in het conceptrooster als prognose, bij roosteren als docent 4711, en reist met de lesgroep mee naar studentkeuzesysteem en LMS |

**F4-13 - Studentkeuzesysteem stuurt de verbintenissen met de planningsgroep naar het LMS** (fase 4, Verdelen; [f4-13-studentkeuzesysteem-stuurt-de-verbintenissen-met-de-planningsgroep-naar-het-lms.svg](img/regels/f4-13-studentkeuzesysteem-stuurt-de-verbintenissen-met-de-planningsgroep-naar-het-lms.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| stroomt | Opleidingsprogramma aanbod verbintenis | Jochem op Regulier BOL 2026 | hoofdplaat, stroom Student Keuze Systeem (SKS) naar Leer management systeem (LMS): Opleidingsprogramma-, onderwijseenheid verbintenis, planningsgroep; feedback opdrachtgever op #631, 16 december 2026: de verdeling volgt de lijnen van de hoofdplaat |
| stroomt | Onderwijseenheid aanbod verbintenis | Jochem op B1-K1, leerjaar 1 | hoofdplaat, stroom Student Keuze Systeem (SKS) naar Leer management systeem (LMS): Opleidingsprogramma-, onderwijseenheid verbintenis, planningsgroep; feedback opdrachtgever op #631, 16 december 2026: de verdeling volgt de lijnen van de hoofdplaat |
| stroomt | Planningsgroep | Baliegesprekken 101-A: APO26-1A, 24 geplaatste studenten, past in de simulatieruimte | hoofdplaat, stroom Student Keuze Systeem (SKS) naar Leer management systeem (LMS): Opleidingsprogramma-, onderwijseenheid verbintenis, planningsgroep; feedback opdrachtgever op #631, 16 december 2026: de verdeling volgt de lijnen van de hoofdplaat |
| stroomt | Lesgroep | Baliegesprekken 101-A: Jochem en 23 andere studenten van APO26-1A, docent 4711 | besluit opdrachtgever reviewronde 3 op #631, 16 december 2026 (vraag 9): de docent hangt aan de lesgroep zoals de studenten, in het conceptrooster als prognose, bij roosteren als docent 4711, en reist met de lesgroep mee naar studentkeuzesysteem en LMS |
| stroomt | Leergelegenheid verbintenis | Docent 4711 op Baliegesprekken 101, periode 1, als docent van lesgroep 101-A | besluit opdrachtgever reviewronde 3 op #631, 16 december 2026 (vraag 9): de docent hangt aan de lesgroep zoals de studenten, in het conceptrooster als prognose, bij roosteren als docent 4711, en reist met de lesgroep mee naar studentkeuzesysteem en LMS |
| stroomt | Medewerker | Docent 4711, apothekersassistent-docent | besluit opdrachtgever reviewronde 3 op #631, 16 december 2026 (vraag 9): de docent hangt aan de lesgroep zoals de studenten, in het conceptrooster als prognose, bij roosteren als docent 4711, en reist met de lesgroep mee naar studentkeuzesysteem en LMS |

**F4-14 - Studentkeuzesysteem stuurt de verbintenissen naar het studentvolgsysteem** (fase 4, Verdelen; [f4-14-studentkeuzesysteem-stuurt-de-verbintenissen-naar-het-studentvolgsysteem.svg](img/regels/f4-14-studentkeuzesysteem-stuurt-de-verbintenissen-naar-het-studentvolgsysteem.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| stroomt | Student | Jochem, cohort 2026 | hoofdplaat, stroom Student Keuze Systeem (SKS) naar Student volg systeem (SVS): Student Opleidingsprogramma- en onderwijseenheid verbintenis; feedback opdrachtgever op #631, 16 december 2026: de verdeling volgt de lijnen van de hoofdplaat |
| stroomt | Opleidingsprogramma aanbod verbintenis | Jochem op Regulier BOL 2026 | hoofdplaat, stroom Student Keuze Systeem (SKS) naar Student volg systeem (SVS): Student Opleidingsprogramma- en onderwijseenheid verbintenis; feedback opdrachtgever op #631, 16 december 2026: de verdeling volgt de lijnen van de hoofdplaat |
| stroomt | Onderwijseenheid aanbod verbintenis | Jochem op B1-K1, leerjaar 1 | hoofdplaat, stroom Student Keuze Systeem (SKS) naar Student volg systeem (SVS): Student Opleidingsprogramma- en onderwijseenheid verbintenis; feedback opdrachtgever op #631, 16 december 2026: de verdeling volgt de lijnen van de hoofdplaat |

**F5-01 - Docent registreert aanwezigheid en lesresultaat** (fase 5, Onderwijs verzorgen; [f5-01-docent-registreert-aanwezigheid-en-lesresultaat.svg](img/regels/f5-01-docent-registreert-aanwezigheid-en-lesresultaat.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| verandert | Lesgelegenheid verbintenis | Jochem op les 1, 1 september 09:00 | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [Fase 5](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-5--onderwijs-uitvoeren-en-voortgang-begeleiden): docenten verzorgen onderwijs |
| ontstaat | Aanwezigheid | Deelname Baliegesprekken 101: 90 procent van de lesgelegenheden bijgewoond | review Niels van Duin op PR 252: aanwezigheidsregistratie ligt buiten de OKx-scope, het afgeleide deelnameresultaat niet |
| ontstaat | Lesgelegenheid resultaat | Les 1 gevolgd | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [Fase 5](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-5--onderwijs-uitvoeren-en-voortgang-begeleiden) |

**F5-02 - Docent plaatst Jochem op een toetsgelegenheid** (fase 5, Toetsmomenten plannen tijdens lessen; [f5-02-docent-plaatst-jochem-op-een-toetsgelegenheid.svg](img/regels/f5-02-docent-plaatst-jochem-op-een-toetsgelegenheid.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| ontstaat | Toetsgelegenheid verbintenis | Jochem op de OSCE, einde periode 1, via zijn plaatsingsgroep | review Niels van Duin op PR 252: toets- en examenlogistiek valt buiten OKx, OKE heeft hier functionaliteit voor |

**F5-03 - Docent houdt de formatieve voortgang bij** (fase 5, Formatieve voortgang bijhouden; [f5-03-docent-houdt-de-formatieve-voortgang-bij.svg](img/regels/f5-03-docent-houdt-de-formatieve-voortgang-bij.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| bestaat, uit F4-10 | Leergelegenheid verbintenis | Jochem op Baliegesprekken 101, periode 1 | besluit opdrachtgever reviewronde 3 op #631, 16 december 2026: het resultaat hangt aan de verbintenis die in F4-10 ontstond |
| bestaat, uit F5-02 | Toetsgelegenheid verbintenis | Jochem op de OSCE, einde periode 1, via zijn plaatsingsgroep | besluit opdrachtgever reviewronde 3 op #631, 16 december 2026: het resultaat hangt aan de verbintenis die eerder ontstond |
| ontstaat | Formatieve resultaat structuur | Voortgang Baliegesprekken 101: quiz WHAM-vragen en rollenspel, schaal 1,0 tot 10,0 met een decimaal | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [r1096](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L1096) tot [1099](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L1099): formatieve controles per les |
| ontstaat | Toetsonderdeel weging | Quiz WHAM-vragen: weging 1 | geen bron, keuze van het voorbeeld |
| ontstaat | Toetsgelegenheid resultaat | OSCE: voldoende | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [r1117](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L1117): schaal onvoldoende, voldoende, goed |
| ontstaat | Formatief resultaat | Quiz WHAM-vragen: 8 | geen bron, keuze van het voorbeeld |
| ontstaat | Formatieve beoordeling | Op koers voor B1-K1-W1 | geen bron, keuze van het voorbeeld |
| ontstaat | Persoonlijke ontwikkeling | Jochems ontwikkeling in periode 1 | geen bron, keuze van het voorbeeld |
| ontstaat | Leergelegenheid resultaat | Baliegesprekken 101 afgerond, periode 1 | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [Fase 5](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-5--onderwijs-uitvoeren-en-voortgang-begeleiden): SLB'ers volgen Jochems studiebeeld in SVS |

**F5-04 - LMS stuurt de formatieve resultaten naar het studentvolgsysteem** (fase 5, Formatieve voortgang bijhouden; [f5-04-lms-stuurt-de-formatieve-resultaten-naar-het-studentvolgsysteem.svg](img/regels/f5-04-lms-stuurt-de-formatieve-resultaten-naar-het-studentvolgsysteem.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| stroomt | Toetsgelegenheid resultaat | OSCE: voldoende | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [Fase 5](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-5--onderwijs-uitvoeren-en-voortgang-begeleiden): LMS naar SVS (toetsgelegenheid-verbintenis resultaten, formatief); ingekort in de sparsessie PR 314, deel 2, 4 november 2026 |
| stroomt | Formatief resultaat | Quiz WHAM-vragen: 8 | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [Fase 5](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-5--onderwijs-uitvoeren-en-voortgang-begeleiden): LMS naar SVS, formatief |

**F5-05 - SLB'er volgt het studiebeeld van Jochem** (fase 5, Studiebeeld volgen in het studentvolgsysteem; [f5-05-slb-er-volgt-het-studiebeeld-van-jochem.svg](img/regels/f5-05-slb-er-volgt-het-studiebeeld-van-jochem.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| bestaat, uit F4-10 | Onderwijseenheid aanbod verbintenis | Jochem op B1-K1, leerjaar 1 | besluit opdrachtgever reviewronde 3 op #631, 16 december 2026: het resultaat hangt aan de verbintenis die in F4-10 ontstond |
| ontstaat | Onderwijseenheid resultaat | B1-K1: in uitvoering, twee van vier leeronderdelen afgerond | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [Fase 5](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-5--onderwijs-uitvoeren-en-voortgang-begeleiden) en 7: onderwijseenheid-verbintenis resultaten |
| ontstaat | Onderwijseenheid aanbod | B1-K1, leerjaar 1, periode 1 tot 4: de nominale route | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [r868](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L868) (het studentvolgsysteem legt onderwijsresultaten per onderwijsverbintenis vast en houdt de studiepadadministratie bij tot kwalificering) en [r870](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L870) (resultaten worden bijgehouden tegen de specificatie uit de catalogus) |
| ontstaat | Summatieve resultaat structuur | Resultaatstructuur Apothekersassistent, cohort 2026 | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [r868](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L868) (het studentvolgsysteem legt onderwijsresultaten per onderwijsverbintenis vast en houdt de studiepadadministratie bij tot kwalificering) en [r870](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L870) (resultaten worden bijgehouden tegen de specificatie uit de catalogus) |

**F6-01 - Planner maakt het keuzedeelaanbod per laag** (fase 6, Keuzedeel kiesbaar maken in het studentkeuzesysteem; [f6-01-planner-maakt-het-keuzedeelaanbod-per-laag.svg](img/regels/f6-01-planner-maakt-het-keuzedeelaanbod-per-laag.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| bestaat, uit F1-08 | Keuzedeel specificatie | K0037 Farmaceutische Patientenzorg (480 SBU, aard verdiepend), beroepsspecifiek keuzedeel | K0037-farmaceutische-patientenzorg.md (keuzedeel mbo K0037, 480 SBU, aard verdiepend, gevalideerd 26-11-2015) |
| bestaat, uit F1-08 | Onderwijseenheid specificatie | D1-K1 Voert farmaceutische patientenzorg uit | K0037-farmaceutische-patientenzorg.md (keuzedeel mbo K0037, 480 SBU, aard verdiepend, gevalideerd 26-11-2015) |
| bestaat, uit F1-08 | Leeronderdeel specificatie | Het medicatieoverzicht opstellen | K0037-farmaceutische-patientenzorg.md (keuzedeel mbo K0037, 480 SBU, aard verdiepend, gevalideerd 26-11-2015) |
| bestaat, uit F1-08 | Leeronderdeel specificatie | Zorg aan specifieke doelgroepen | K0037-farmaceutische-patientenzorg.md (keuzedeel mbo K0037, 480 SBU, aard verdiepend, gevalideerd 26-11-2015) |
| verandert | Keuzedeel aanbod | K0037 Farmaceutische Patientenzorg, periode 7, locatie A: per laag uitgewerkt, 1 onderwijseenheid en 2 leergelegenheden | sessie OKx-werkverdeling en leerrouteontwerp, 10 november 2026 (Niels van Duin, Niek Derksen, Garik Hakopian); besluit van de opdrachtgever, 24 november 2026: het keuzedeelaanbod ontstaat in de jaarplanning (F2-08), en wordt in fase 6 per laag uitgewerkt |
| ontstaat | Onderwijseenheid aanbod | D1-K1, periode 7, locatie A: tot 24 plaatsen | sessie Keuzedeelmodel en informatiemodel, 17 november 2026 (Niels van Duin, Niek Derksen); geen bron, keuze van het voorbeeld: maatvoering |
| ontstaat | Leergelegenheid | Het medicatieoverzicht opstellen, periode 7: lokaaltype leerapotheek, docentexpertise farmacie met baliepraktijk | sessie Keuzedeelmodel en informatiemodel, 17 november 2026 (Niels van Duin, Niek Derksen); geen bron, keuze van het voorbeeld |
| ontstaat | Leergelegenheid | Zorg aan specifieke doelgroepen, periode 7: lokaaltype leerapotheek, docentexpertise farmacie met baliepraktijk | sessie Keuzedeelmodel en informatiemodel, 17 november 2026 (Niels van Duin, Niek Derksen); geen bron, keuze van het voorbeeld |

**F6-02 - Onderwijscatalogus ontsluit specificatie en keuzeregels naar het studentkeuzesysteem** (fase 6, Keuzedeel kiesbaar maken in het studentkeuzesysteem; [f6-02-onderwijscatalogus-ontsluit-specificatie-en-keuzeregels-naar-het-studentkeuzesysteem.svg](img/regels/f6-02-onderwijscatalogus-ontsluit-specificatie-en-keuzeregels-naar-het-studentkeuzesysteem.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| stroomt | Keuzedeel specificatie | K0037 Farmaceutische Patientenzorg (480 SBU, aard verdiepend), beroepsspecifiek keuzedeel | sessie Keuzedeelmodel en informatiemodel, 17 november 2026 (Niels van Duin, Niek Derksen): F6-02 ontsluit de specificatiestructuur met de studentkeuzeregels, niet het aanbod; K0037-farmaceutische-patientenzorg.md (keuzedeel mbo K0037, 480 SBU, aard verdiepend, gevalideerd 26-11-2015); antwoord van Niels van Duin op #579, 25 november 2026, vraag 7: ja, de naam van de lijn gaat mee met wat erover gaat (specificatie en studentkeuzeregels); een voorstel voor de modelronde |
| stroomt | Onderwijseenheid specificatie | D1-K1 Voert farmaceutische patientenzorg uit | K0037-farmaceutische-patientenzorg.md (keuzedeel mbo K0037, 480 SBU, aard verdiepend, gevalideerd 26-11-2015); antwoord van Niels van Duin op #579, 25 november 2026, vraag 7: ja, de naam van de lijn gaat mee met wat erover gaat (specificatie en studentkeuzeregels); een voorstel voor de modelronde |
| stroomt | Leeronderdeel specificatie | Het medicatieoverzicht opstellen | K0037-farmaceutische-patientenzorg.md (keuzedeel mbo K0037, 480 SBU, aard verdiepend, gevalideerd 26-11-2015); antwoord van Niels van Duin op #579, 25 november 2026, vraag 7: ja, de naam van de lijn gaat mee met wat erover gaat (specificatie en studentkeuzeregels); een voorstel voor de modelronde |
| stroomt | Leeronderdeel specificatie | Zorg aan specifieke doelgroepen | K0037-farmaceutische-patientenzorg.md (keuzedeel mbo K0037, 480 SBU, aard verdiepend, gevalideerd 26-11-2015); antwoord van Niels van Duin op #579, 25 november 2026, vraag 7: ja, de naam van de lijn gaat mee met wat erover gaat (specificatie en studentkeuzeregels); een voorstel voor de modelronde |
| stroomt | Student keuze regelset | Twee blokken: 480 SBU beroepsspecifiek (K0037), 240 SBU generiek (K0262 of Duurzaam ondernemen) | [voorbeeldpayloads.md](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/Datamodelschema's/voorbeeldpayloads.md), regelsets[0] (e4037953); keuze-requirements.md; sessie Keuzedeelmodel en informatiemodel, 17 november 2026 (Niels van Duin, Niek Derksen); antwoord van Niels van Duin op #579, 25 november 2026, vraag 7: ja, de naam van de lijn gaat mee met wat erover gaat (specificatie en studentkeuzeregels); een voorstel voor de modelronde |
| stroomt | Keuzedeel specificatie | K0262 ARBO, kwaliteitszorg en hulpverlening geschikt voor niveau 3 (240 SBU), generiek keuzedeel | K0262-arbo-kwaliteitszorg-en-hulpverlening-niveau-3.md; sessie 10 november 2026: het kenmerk generiek keuzedeel gaat mee in de uitwisseling; antwoord van Niels van Duin op #579, 25 november 2026, vraag 7: ja, de naam van de lijn gaat mee met wat erover gaat (specificatie en studentkeuzeregels); een voorstel voor de modelronde |

**F6-03 - Planningssysteem ontsluit het geplande aanbod naar het studentkeuzesysteem** (fase 6, Keuzedeel kiesbaar maken in het studentkeuzesysteem; [f6-03-planningssysteem-ontsluit-het-geplande-aanbod-naar-het-studentkeuzesysteem.svg](img/regels/f6-03-planningssysteem-ontsluit-het-geplande-aanbod-naar-het-studentkeuzesysteem.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| stroomt | Keuzedeel aanbod | K0037 Farmaceutische Patientenzorg, periode 7, locatie A | sessie Keuzedeelmodel en informatiemodel, 17 november 2026 (Niels van Duin, Niek Derksen): het studentkeuzesysteem haalt op basis van de specificatie het geplande aanbod en de beschikbare capaciteit op bij planning; antwoord van Niels van Duin op #579, 25 november 2026, vraag 7: ja, geplande leergelegenheden zijn een stap verder in de rijping; de lijn wordt verrijkt met programma en onderwijseenheid, een voorstel voor de modelronde |
| stroomt | Onderwijseenheid aanbod | D1-K1, periode 7, locatie A: tot 24 plaatsen | sessie Keuzedeelmodel en informatiemodel, 17 november 2026 (Niels van Duin, Niek Derksen); antwoord van Niels van Duin op #579, 25 november 2026, vraag 7: ja, geplande leergelegenheden zijn een stap verder in de rijping; de lijn wordt verrijkt met programma en onderwijseenheid, een voorstel voor de modelronde |

**F6-04 - Jochem en medestudenten kiezen keuzedeel K0037** (fase 6, Keuzedeel kiezen in het studentkeuzesysteem; [f6-04-jochem-en-medestudenten-kiezen-keuzedeel-k0037.svg](img/regels/f6-04-jochem-en-medestudenten-kiezen-keuzedeel-k0037.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| bestaat, uit F6-01 | Keuzedeel aanbod | K0037 Farmaceutische Patientenzorg, periode 7, locatie A: per laag uitgewerkt, 1 onderwijseenheid en 2 leergelegenheden | sessie Keuzedeelmodel en informatiemodel, 17 november 2026 (Niels van Duin, Niek Derksen) |
| bestaat, uit F6-01 | Onderwijseenheid aanbod | D1-K1, periode 7, locatie A: tot 24 plaatsen | sessie Keuzedeelmodel en informatiemodel, 17 november 2026 (Niels van Duin, Niek Derksen) |
| ontstaat | Aanmelding | Keuze: K0037 Farmaceutische Patientenzorg, periode 7, locatie A | sessie Keuzedeelmodel en informatiemodel, 17 november 2026 (Niels van Duin, Niek Derksen): direct kiezen op het keuzemoment is de regel, de voorkeurslijst de uitzondering; leerroute-1-regulier.md, r850 (het studentkeuzesysteem is bron voor de aanmelding keuzedeel) |
| ontstaat | Keuzedeel aanbod verbintenis | Jochem op K0037 Farmaceutische Patientenzorg, periode 7 | sessie Keuzedeelmodel en informatiemodel, 17 november 2026 (Niels van Duin, Niek Derksen) |
| ontstaat | Keuzedeel aanbod verbintenis | Sanne op K0037 Farmaceutische Patientenzorg, periode 7 | geen bron, keuze van het voorbeeld: aanwijzing van de opdrachtgever, 25 november 2026 (meer studenten kiezen hetzelfde keuzedeel) |
| ontstaat | Keuzedeel aanbod verbintenis | Mohammed op K0037 Farmaceutische Patientenzorg, periode 7 | geen bron, keuze van het voorbeeld: aanwijzing van de opdrachtgever, 25 november 2026 (meer studenten kiezen hetzelfde keuzedeel) |
| ontstaat | Keuzedeel aanbod verbintenis | Lotte en 14 anderen op K0037 Farmaceutische Patientenzorg, periode 7 | geen bron, keuze van het voorbeeld: aanwijzing van de opdrachtgever, 25 november 2026 (meer studenten kiezen hetzelfde keuzedeel) |
| ontstaat | Onderwijseenheid aanbod verbintenis | Jochem op D1-K1, periode 7 | sessie Keuzedeelmodel en informatiemodel, 17 november 2026 (Niels van Duin, Niek Derksen) |

**F6-05 - Studentkeuzesysteem stuurt Jochems verbintenissen op K0037 naar het planningssysteem** (fase 6, Keuzedeel kiezen in het studentkeuzesysteem; [f6-05-studentkeuzesysteem-stuurt-jochems-verbintenissen-op-k0037-naar-het-planningssysteem.svg](img/regels/f6-05-studentkeuzesysteem-stuurt-jochems-verbintenissen-op-k0037-naar-het-planningssysteem.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| stroomt | Keuzedeel aanbod verbintenis | Jochem op K0037 Farmaceutische Patientenzorg, periode 7 | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [Fase 6](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-6--organiseren-van-keuzemomenten): SKS naar Planning (opleidingsprogramma-verbintenis op gekozen aanbod) |
| stroomt | Onderwijseenheid aanbod verbintenis | Jochem op D1-K1, periode 7 | sessie Keuzedeelmodel en informatiemodel, 17 november 2026 (Niels van Duin, Niek Derksen) |

**F6-06 - Planner deelt de keuzes in de capaciteitsgroep van K0037 in** (fase 6, Definitieve keuzes verwerken naar groepen en capaciteit; [f6-06-planner-deelt-de-keuzes-in-de-capaciteitsgroep-van-k0037-in.svg](img/regels/f6-06-planner-deelt-de-keuzes-in-de-capaciteitsgroep-van-k0037-in.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| bestaat, uit F1-08 | Keuzedeel specificatie | K0037 Farmaceutische Patientenzorg (480 SBU, aard verdiepend), beroepsspecifiek keuzedeel | aanwijzing van de opdrachtgever, 25 november 2026: links alleen de specificatie van het keuzedeel waarop het aanbod gepland is |
| bestaat, uit F1-08 | Onderwijseenheid specificatie | D1-K1 Voert farmaceutische patientenzorg uit | aanwijzing van de opdrachtgever, 25 november 2026: links alleen de specificatie van het keuzedeel waarop het aanbod gepland is |
| bestaat, uit F1-08 | Leeronderdeel specificatie | Het medicatieoverzicht opstellen | aanwijzing van de opdrachtgever, 25 november 2026: links alleen de specificatie van het keuzedeel waarop het aanbod gepland is |
| bestaat, uit F1-08 | Leeronderdeel specificatie | Zorg aan specifieke doelgroepen | aanwijzing van de opdrachtgever, 25 november 2026: links alleen de specificatie van het keuzedeel waarop het aanbod gepland is |
| verandert | Keuzedeel aanbod | K0037 Farmaceutische Patientenzorg, periode 7, locatie A: 1 groep tot 24, 18 ingedeeld | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [Fase 6](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-6--organiseren-van-keuzemomenten): de planner verwerkt definitieve keuzes periodiek naar groepen en capaciteit; scenario-1.1-regulier-happyflow.md, blok D (maatvoering uit de review van 29 september 2026) |
| verandert | Onderwijseenheid aanbod | D1-K1, periode 7, locatie A: 1 groep tot 24, 18 ingedeeld | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [Fase 6](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-6--organiseren-van-keuzemomenten): de planner verwerkt definitieve keuzes periodiek naar groepen en capaciteit; scenario-1.1-regulier-happyflow.md, blok D (maatvoering uit de review van 29 september 2026) |
| verandert | Leergelegenheid | Het medicatieoverzicht opstellen, periode 7: 1 groep tot 24, 18 ingedeeld | aanwijzing van de opdrachtgever, 24 november 2026; leerroute-1-regulier.md, r726 (gedetailleerd planbaar: leergelegenheden met expertise- en faciliteitkoppelingen) |
| verandert | Leergelegenheid | Zorg aan specifieke doelgroepen, periode 7: 1 groep tot 24, 18 ingedeeld | aanwijzing van de opdrachtgever, 24 november 2026; leerroute-1-regulier.md, r726 (gedetailleerd planbaar: leergelegenheden met expertise- en faciliteitkoppelingen) |
| verandert | Planningsgroep | K0037-P7-1: capaciteitsgroep tot 24, 18 studenten ingedeeld | aanwijzing van de opdrachtgever, 24 en 25 november 2026: na de keuzes heroverweegt de planner de groep uit de jaarplanning, en de verbintenissen van de studenten die kozen komen erin; antwoord van Niels van Duin op #579, 25 november 2026, vraag 1: de planningsgroep van een keuzedeel is een capaciteitsgroep; er komt geen groep voor alle studenten met dezelfde verbintenis, maar groepen met een maximum, zo nodig meer per keuzedeel, en tijdens plannen of roosteren wordt bepaald wie erin zit; capaciteit uit leerroute-1-regulier.md, r723 en r736 (simulatieruimte apotheekbalie, max. 24 studenten) |
| bestaat, uit F6-04 | Keuzedeel aanbod verbintenis | Jochem op K0037 Farmaceutische Patientenzorg, periode 7 | aanwijzing van de opdrachtgever, 25 november 2026 |
| bestaat, uit F6-04 | Keuzedeel aanbod verbintenis | Sanne op K0037 Farmaceutische Patientenzorg, periode 7 | aanwijzing van de opdrachtgever, 25 november 2026 |
| bestaat, uit F6-04 | Keuzedeel aanbod verbintenis | Mohammed op K0037 Farmaceutische Patientenzorg, periode 7 | aanwijzing van de opdrachtgever, 25 november 2026 |
| bestaat, uit F6-04 | Keuzedeel aanbod verbintenis | Lotte en 14 anderen op K0037 Farmaceutische Patientenzorg, periode 7 | aanwijzing van de opdrachtgever, 25 november 2026 |

**F6-07 - Planningssysteem stuurt het bijgewerkte keuzedeelaanbod naar de onderwijscatalogus** (fase 6, Planbaar aanbod actualiseren; [f6-07-planningssysteem-stuurt-het-bijgewerkte-keuzedeelaanbod-naar-de-onderwijscatalogus.svg](img/regels/f6-07-planningssysteem-stuurt-het-bijgewerkte-keuzedeelaanbod-naar-de-onderwijscatalogus.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| stroomt | Keuzedeel aanbod | K0037 Farmaceutische Patientenzorg, periode 7, locatie A: 1 groep tot 24, 18 ingedeeld | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [Fase 6](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-6--organiseren-van-keuzemomenten): actualiseert het planbare aanbod in OC en het rooster volgt; Planning naar OC (geactualiseerd planbaar aanbod); betekenis aangescherpt in de sparsessie PR 314, deel 2, 4 november 2026 |
| stroomt | Onderwijseenheid aanbod | D1-K1, periode 7, locatie A: 1 groep tot 24, 18 ingedeeld | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [Fase 6](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-6--organiseren-van-keuzemomenten): actualiseert het planbare aanbod in OC en het rooster volgt; Planning naar OC (geactualiseerd planbaar aanbod); betekenis aangescherpt in de sparsessie PR 314, deel 2, 4 november 2026 |

**F6-08 - Studentkeuzesysteem stuurt Jochems verbintenissen op K0037 naar de kernregistratie** (fase 6, Keuzedeel formeel inschrijven; [f6-08-studentkeuzesysteem-stuurt-jochems-verbintenissen-op-k0037-naar-de-kernregistratie.svg](img/regels/f6-08-studentkeuzesysteem-stuurt-jochems-verbintenissen-op-k0037-naar-de-kernregistratie.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| stroomt | Keuzedeel aanbod verbintenis | Jochem op K0037 Farmaceutische Patientenzorg, periode 7, aangemeld | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [Fase 6](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-6--organiseren-van-keuzemomenten): Planning naar KRS (formele inschrijving keuzedeel); hoofdplaat kent alleen SKS naar KRS; sessie Keuzedeelmodel en informatiemodel, 17 november 2026 (Niels van Duin, Niek Derksen); antwoord van Niels van Duin op #579, 25 november 2026, vraag 3: de kernregistratie formaliseert de inschrijving, nadat het studentkeuzesysteem de verbintenis heeft doorgegeven |
| stroomt | Onderwijseenheid aanbod verbintenis | Jochem op D1-K1, periode 7, aangemeld | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [Fase 6](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-6--organiseren-van-keuzemomenten): Planning naar KRS (formele inschrijving keuzedeel); hoofdplaat kent alleen SKS naar KRS; sessie Keuzedeelmodel en informatiemodel, 17 november 2026 (Niels van Duin, Niek Derksen); antwoord van Niels van Duin op #579, 25 november 2026, vraag 3: de kernregistratie formaliseert de inschrijving, nadat het studentkeuzesysteem de verbintenis heeft doorgegeven |

**F6-09 - Studentadministratie schrijft Jochem in op het keuzedeel** (fase 6, Keuzedeel formeel inschrijven; [f6-09-studentadministratie-schrijft-jochem-in-op-het-keuzedeel.svg](img/regels/f6-09-studentadministratie-schrijft-jochem-in-op-het-keuzedeel.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| ontstaat | Inschrijving | Inschrijving op K0037 Farmaceutische Patientenzorg, periode 7 | antwoord van Niels van Duin op #579, 25 november 2026, vraag 3: de kernregistratie formaliseert de inschrijving na de verbintenis uit het studentkeuzesysteem (F6-08); leerroute-1-regulier.md, r87 (past het niet, dan orienteert de student zich opnieuw) |
| verandert | Keuzedeel aanbod verbintenis | Jochem op K0037 Farmaceutische Patientenzorg, periode 7 | antwoord van Niels van Duin op #579, 25 november 2026, vraag 3: de kernregistratie formaliseert de inschrijving na de verbintenis uit het studentkeuzesysteem (F6-08); leerroute-1-regulier.md, r87 (past het niet, dan orienteert de student zich opnieuw) |
| verandert | Onderwijseenheid aanbod verbintenis | Jochem op D1-K1, periode 7 | antwoord van Niels van Duin op #579, 25 november 2026, vraag 3: de kernregistratie formaliseert de inschrijving na de verbintenis uit het studentkeuzesysteem (F6-08); leerroute-1-regulier.md, r87 (past het niet, dan orienteert de student zich opnieuw) |

**F6-10 - Kernregistratie stuurt de verbintenissen op K0037 naar het studentvolgsysteem** (fase 6, Keuzedeel formeel inschrijven; [f6-10-kernregistratie-stuurt-de-verbintenissen-op-k0037-naar-het-studentvolgsysteem.svg](img/regels/f6-10-kernregistratie-stuurt-de-verbintenissen-op-k0037-naar-het-studentvolgsysteem.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| stroomt | Keuzedeel aanbod verbintenis | Jochem op K0037 Farmaceutische Patientenzorg, periode 7, ingeschreven | sessie Keuzedeelmodel en informatiemodel, 17 november 2026 (Niels van Duin, Niek Derksen): de kernregistratie meldt het studentvolgsysteem dat er op deze verbintenis resultaten en voortgang verwacht worden; antwoord van Niels van Duin op #579, 25 november 2026, vraag 5: het studentkeuzesysteem, maar als de kernregistratie formaliseert (vraag 3) is de route via de kernregistratie de juiste; het voorbeeld volgt die, de lijn is een voorstel voor de modelronde |
| stroomt | Onderwijseenheid aanbod verbintenis | Jochem op D1-K1, periode 7, ingeschreven | sessie Keuzedeelmodel en informatiemodel, 17 november 2026 (Niels van Duin, Niek Derksen); antwoord van Niels van Duin op #579, 25 november 2026, vraag 5: het studentkeuzesysteem, maar als de kernregistratie formaliseert (vraag 3) is de route via de kernregistratie de juiste; het voorbeeld volgt die, de lijn is een voorstel voor de modelronde |

**F6-11 - Kernregistratie meldt de inschrijving op K0037 terug aan het studentkeuzesysteem** (fase 6, Keuzedeel formeel inschrijven; [f6-11-kernregistratie-meldt-de-inschrijving-op-k0037-terug-aan-het-studentkeuzesysteem.svg](img/regels/f6-11-kernregistratie-meldt-de-inschrijving-op-k0037-terug-aan-het-studentkeuzesysteem.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| stroomt | Keuzedeel aanbod verbintenis | Jochem op K0037 Farmaceutische Patientenzorg, periode 7, ingeschreven | keuze van de opdrachtgever, 25 november 2026: na de formalisatie meldt de kernregistratie de inschrijving terug aan het studentkeuzesysteem, langs de lijn die de hoofdplaat kent (Student, opleidingsprogramma verbintenis, relevante groepen); antwoord van Niels van Duin op #579, 25 november 2026, vraag 4: kon hij niet plaatsen, en met de formalisatie in de kernregistratie vervalt een bevestiging vanuit planning |
| stroomt | Onderwijseenheid aanbod verbintenis | Jochem op D1-K1, periode 7, ingeschreven | keuze van de opdrachtgever, 25 november 2026: na de formalisatie meldt de kernregistratie de inschrijving terug aan het studentkeuzesysteem, langs de lijn die de hoofdplaat kent (Student, opleidingsprogramma verbintenis, relevante groepen); antwoord van Niels van Duin op #579, 25 november 2026, vraag 4: kon hij niet plaatsen, en met de formalisatie in de kernregistratie vervalt een bevestiging vanuit planning |

**F6-12 - Planningssysteem stuurt de leergelegenheden van K0037 naar het roostersysteem** (fase 6, Gekozen keuzedeel roosteren en deelnemers delen; [f6-12-planningssysteem-stuurt-de-leergelegenheden-van-k0037-naar-het-roostersysteem.svg](img/regels/f6-12-planningssysteem-stuurt-de-leergelegenheden-van-k0037-naar-het-roostersysteem.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| stroomt | Leergelegenheid | Het medicatieoverzicht opstellen, periode 7: 1 groep tot 24, 18 ingedeeld | sessie Keuzedeelmodel en informatiemodel, 17 november 2026 (Niels van Duin, Niek Derksen): richting rooster stuurt planning het aanbod op de lager gelegen eenheden door, en daar komt de verbintenis op |
| stroomt | Leergelegenheid | Zorg aan specifieke doelgroepen, periode 7: 1 groep tot 24, 18 ingedeeld | sessie Keuzedeelmodel en informatiemodel, 17 november 2026 (Niels van Duin, Niek Derksen): richting rooster stuurt planning het aanbod op de lager gelegen eenheden door, en daar komt de verbintenis op |
| stroomt | Planningsgroep | K0037-P7-1: capaciteitsgroep tot 24, 18 studenten ingedeeld | sessie Keuzedeelmodel en informatiemodel, 17 november 2026 (Niels van Duin, Niek Derksen): richting rooster stuurt planning het aanbod op de lager gelegen eenheden door, en daar komt de verbintenis op; antwoord van Niels van Duin op #579, 25 november 2026, vraag 1: de planningsgroep gaat naar het rooster, en de lesgroep is de definitieve planningsgroep die terugkomt |

**F6-13 - Roosteraar roostert K0037 voor Jochem** (fase 6, Gekozen keuzedeel roosteren en deelnemers delen; [f6-13-roosteraar-roostert-k0037-voor-jochem.svg](img/regels/f6-13-roosteraar-roostert-k0037-voor-jochem.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| bestaat, uit F6-06 | Planningsgroep | K0037-P7-1: capaciteitsgroep tot 24, 18 studenten ingedeeld | aanwijzing van de opdrachtgever, 24 november 2026 |
| bestaat, uit F6-09 | Onderwijseenheid aanbod verbintenis | Jochem op D1-K1, periode 7 | sessie Keuzedeelmodel en informatiemodel, 17 november 2026 (Niels van Duin, Niek Derksen) |
| verandert | Leergelegenheid | Het medicatieoverzicht opstellen, periode 7: elke donderdag 13:00 tot 16:00, docent 4711 | sessie Keuzedeelmodel en informatiemodel, 17 november 2026 (Niels van Duin, Niek Derksen); geen bron, keuze van het voorbeeld: dag, lokaal en docent |
| ontstaat | Lesgelegenheid | Les 1, donderdag 13:00 tot 16:00, week 1 van periode 7 | aanwijzing van de opdrachtgever, 24 november 2026; voorstel locatie in OEAPI, open-education-api/specification#635: een soort per locatie (campus, gebouw, lokaal), de vleugel als kenmerk van het lokaal |
| ontstaat | Lesgroep | K0037-P7-A: 18 studenten uit drie plaatsingsgroepen | aanwijzing van de opdrachtgever, 24 november 2026: de roosteraar groepeert de studenten tot lesgroepen en koppelt ze aan locatie en docent; antwoord van Niels van Duin op #579, 25 november 2026, vraag 1: een lesgroep is in feite een definitieve planningsgroep met studenten, ingezet voor een of meer leergelegenheden |
| ontstaat | Leergelegenheid verbintenis | Jochem op Het medicatieoverzicht opstellen, periode 7 | sessie Keuzedeelmodel en informatiemodel, 17 november 2026 (Niels van Duin, Niek Derksen); geen bron, keuze van het voorbeeld: dag, lokaal en docent |

**F6-14 - Roostersysteem ontsluit de geroosterde leergelegenheid naar het studentkeuzesysteem** (fase 6, Gekozen keuzedeel roosteren en deelnemers delen; [f6-14-roostersysteem-ontsluit-de-geroosterde-leergelegenheid-naar-het-studentkeuzesysteem.svg](img/regels/f6-14-roostersysteem-ontsluit-de-geroosterde-leergelegenheid-naar-het-studentkeuzesysteem.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| stroomt | Leergelegenheid | Het medicatieoverzicht opstellen, periode 7: donderdagmiddag, leerapotheek, docent 4711 | sessie Keuzedeelmodel en informatiemodel, 17 november 2026 (Niels van Duin, Niek Derksen): het rooster geeft het studentkeuzesysteem terug welke leergelegenheden het worden; antwoord van Niels van Duin op #579, 25 november 2026, vraag 7: deze lijn ontsluit de geroosterde leergelegenheden en wordt net als die van planning verrijkt met programma en onderwijseenheid; de verbintenis gaat over de bevestigingslijn (F6-15) |

**F6-15 - Roostersysteem stuurt Jochems verbintenis en lesgroep naar het studentkeuzesysteem** (fase 6, Gekozen keuzedeel roosteren en deelnemers delen; [f6-15-roostersysteem-stuurt-jochems-verbintenis-en-lesgroep-naar-het-studentkeuzesysteem.svg](img/regels/f6-15-roostersysteem-stuurt-jochems-verbintenis-en-lesgroep-naar-het-studentkeuzesysteem.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| stroomt | Onderwijseenheid aanbod verbintenis | Jochem op D1-K1, periode 7, ingeschreven | aanwijzing van de opdrachtgever, 24 november 2026: het roostersysteem meldt het studentkeuzesysteem met wie en in welke groep de student is ingeroosterd, en het studentkeuzesysteem geeft dat door aan het LMS |
| stroomt | Leergelegenheid verbintenis | Jochem op Het medicatieoverzicht opstellen, periode 7 | aanwijzing van de opdrachtgever, 24 november 2026: het roostersysteem meldt het studentkeuzesysteem met wie en in welke groep de student is ingeroosterd, en het studentkeuzesysteem geeft dat door aan het LMS |
| stroomt | Lesgroep | K0037-P7-A: 18 studenten uit drie plaatsingsgroepen | aanwijzing van de opdrachtgever, 24 november 2026: het roostersysteem meldt het studentkeuzesysteem met wie en in welke groep de student is ingeroosterd, en het studentkeuzesysteem geeft dat door aan het LMS; antwoord van Niels van Duin op #579, 25 november 2026, vraag 1: de planningsgroep gaat naar het rooster, en de lesgroep is de definitieve planningsgroep die terugkomt; vraag 7: van de twee lijnen van het rooster naar het studentkeuzesysteem draagt deze, de bevestiging, de verbintenis |

**F6-16 - Studentkeuzesysteem stuurt verbintenis en lesgroep naar het LMS** (fase 6, Gekozen keuzedeel roosteren en deelnemers delen; [f6-16-studentkeuzesysteem-stuurt-verbintenis-en-lesgroep-naar-het-lms.svg](img/regels/f6-16-studentkeuzesysteem-stuurt-verbintenis-en-lesgroep-naar-het-lms.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| stroomt | Student | Jochem, cohort 2026 | aanwijzing van de opdrachtgever, 24 november 2026: het roostersysteem meldt het studentkeuzesysteem met wie en in welke groep de student is ingeroosterd, en het studentkeuzesysteem geeft dat door aan het LMS; antwoord van Niels van Duin op #579, 25 november 2026, vraag 2: voor een keuzedeel heeft het LMS de planningsgroep met de verbintenis als geheel nodig, en dat komt zuiverder uit het studentkeuzesysteem; groepen die niet aan een keuze hangen gaan rechtstreeks van het roostersysteem naar het LMS (fase 4 volgt sinds 16 december 2026 de hoofdplaat: via het studentkeuzesysteem, F4-12 en F4-13) |
| stroomt | Onderwijseenheid aanbod verbintenis | Jochem op D1-K1, periode 7, ingeschreven | aanwijzing van de opdrachtgever, 24 november 2026: het roostersysteem meldt het studentkeuzesysteem met wie en in welke groep de student is ingeroosterd, en het studentkeuzesysteem geeft dat door aan het LMS |
| stroomt | Leergelegenheid verbintenis | Jochem op Het medicatieoverzicht opstellen, periode 7 | aanwijzing van de opdrachtgever, 24 november 2026: het roostersysteem meldt het studentkeuzesysteem met wie en in welke groep de student is ingeroosterd, en het studentkeuzesysteem geeft dat door aan het LMS |
| stroomt | Lesgroep | K0037-P7-A: 18 studenten uit drie plaatsingsgroepen | aanwijzing van de opdrachtgever, 24 november 2026: het roostersysteem meldt het studentkeuzesysteem met wie en in welke groep de student is ingeroosterd, en het studentkeuzesysteem geeft dat door aan het LMS |

**F7-01 - Planner verzamelt afwijkingen in een plaatsingsgroep** (fase 7, Afwijkingen verzamelen in een planningsgroep; [f7-01-planner-verzamelt-afwijkingen-in-een-plaatsingsgroep.svg](img/regels/f7-01-planner-verzamelt-afwijkingen-in-een-plaatsingsgroep.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| verandert | Plaatsingsgroep | Plaatsingsgroep temporiseren B1-K2, periode 5 | review Niels van Duin op PR 252: periode 4 gemist en toetsen niet gehaald; groepen uit de kernregistratie zijn plaatsingsgroepen |

**F7-02 - Planner annuleert de verbintenis op de onderwijseenheid** (fase 7, Bestaande verbintenissen annuleren; [f7-02-planner-annuleert-de-verbintenis-op-de-onderwijseenheid.svg](img/regels/f7-02-planner-annuleert-de-verbintenis-op-de-onderwijseenheid.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| verandert | Onderwijseenheid aanbod verbintenis | Jochem op B1-K2, periode 3 | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [Fase 7](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-7--bijsturen-planning-en-aanbod): bestaande onderwijseenheid-verbintenissen worden via KRS geannuleerd |

**F7-03 - Kernregistratie stuurt de plaatsingsgroep naar het planningssysteem** (fase 7, Bestaande verbintenissen annuleren; [f7-03-kernregistratie-stuurt-de-plaatsingsgroep-naar-het-planningssysteem.svg](img/regels/f7-03-kernregistratie-stuurt-de-plaatsingsgroep-naar-het-planningssysteem.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| stroomt | Plaatsingsgroep | Plaatsingsgroep temporiseren B1-K2, periode 5 | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [Fase 7](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-7--bijsturen-planning-en-aanbod): KRS naar Planning (gewijzigde populatie en plangroepen) |

**F7-04 - Planner maakt nieuw aanbod voor de plaatsingsgroep** (fase 7, Nieuw aanbod maken en publiceren; [f7-04-planner-maakt-nieuw-aanbod-voor-de-plaatsingsgroep.svg](img/regels/f7-04-planner-maakt-nieuw-aanbod-voor-de-plaatsingsgroep.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| verandert | Onderwijseenheid aanbod | B1-K2, periode 5, plaatsingsgroep temporiseren | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [Fase 7](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-7--bijsturen-planning-en-aanbod): nieuw onderwijsaanbod op basis van dezelfde opleidingsprogramma-specificatie |

**F7-05 - Planningssysteem stuurt het bijgestuurde aanbod naar de onderwijscatalogus** (fase 7, Nieuw aanbod maken en publiceren; [f7-05-planningssysteem-stuurt-het-bijgestuurde-aanbod-naar-de-onderwijscatalogus.svg](img/regels/f7-05-planningssysteem-stuurt-het-bijgestuurde-aanbod-naar-de-onderwijscatalogus.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| stroomt | Onderwijseenheid aanbod | B1-K2, periode 5, bijgestuurd | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [Fase 7](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-7--bijsturen-planning-en-aanbod): Planning naar OC (mutaties planbaar aanbod) |

**F7-06 - Planningssysteem stuurt de nieuwe leergelegenheden naar het roostersysteem** (fase 7, Nieuw aanbod maken en publiceren; [f7-06-planningssysteem-stuurt-de-nieuwe-leergelegenheden-naar-het-roostersysteem.svg](img/regels/f7-06-planningssysteem-stuurt-de-nieuwe-leergelegenheden-naar-het-roostersysteem.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| stroomt | Leergelegenheid | Receptverwerking in de praktijk, periode 5: lokaaltype leerapotheek, docentexpertise farmacie met baliepraktijk, een groep van 18 | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [Fase 7](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-7--bijsturen-planning-en-aanbod): Planning naar Rooster (nieuw rooster); de vaste kenmerken naar analogie van F4-07, want roosteren heeft ze hier net zo nodig (review 29 september 2026) |

**F8-01 - Examinator maakt examengelegenheden uit de examenspecificatie** (fase 8, Examenspecificaties omzetten in examengelegenheden; [f8-01-examinator-maakt-examengelegenheden-uit-de-examenspecificatie.svg](img/regels/f8-01-examinator-maakt-examengelegenheden-uit-de-examenspecificatie.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| ontstaat | Examengelegenheid | Proeve van bekwaamheid B1-K1, periode 12 | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [Fase 8](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-8--examineren-vaststellen-en-diplomeren): examenspecificaties getransformeerd tot examengelegenheden |

**F8-02 - SLB'er zet Jochem op de kandidatenlijst** (fase 8, Kandidatenlijsten samenstellen; [f8-02-slb-er-zet-jochem-op-de-kandidatenlijst.svg](img/regels/f8-02-slb-er-zet-jochem-op-de-kandidatenlijst.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| ontstaat | Examengelegenheid verbintenis | Jochem op de proeve, periode 12 | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [Fase 8](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-8--examineren-vaststellen-en-diplomeren): toets- en examenplanning stelt kandidatenlijsten samen |

**F8-03 - Examinator, beoordelaar en surveillant nemen het examen af en beoordelen het** (fase 8, Zitting uitvoeren en resultaten doorgeven; [f8-03-examinator-beoordelaar-en-surveillant-nemen-het-examen-af-en-beoordelen-het.svg](img/regels/f8-03-examinator-beoordelaar-en-surveillant-nemen-het-examen-af-en-beoordelen-het.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| ontstaat | Examengelegenheid resultaat | Proeve B1-K1: voldoende | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [Fase 8](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-8--examineren-vaststellen-en-diplomeren): afname levert examengelegenheid-verbintenis resultaten aan SVS |
| ontstaat | Zitting | Centraal examen Nederlands 3F, zitting januari 2029 | review 29 september 2026 (bevindingen B34, B35 en B37); het objecttype staat niet op de informatiemodelplaat en is hier getoond om de uitbreiding bespreekbaar te maken |
| ontstaat | Zittingsrapport | Aanwezigheid en onregelmatigheden bij de zitting | review 29 september 2026 (bevindingen B34, B35 en B37); het objecttype staat niet op de informatiemodelplaat en is hier getoond om de uitbreiding bespreekbaar te maken |
| ontstaat | Examengelegenheid resultaat | Centraal examen Nederlands 3F: 7,2 | review 29 september 2026 (bevindingen B34, B35 en B37); het objecttype staat niet op de informatiemodelplaat en is hier getoond om de uitbreiding bespreekbaar te maken |

**F8-04 - Afnamesysteem stuurt het examenresultaat naar het studentvolgsysteem** (fase 8, Zitting uitvoeren en resultaten doorgeven; [f8-04-afnamesysteem-stuurt-het-examenresultaat-naar-het-studentvolgsysteem.svg](img/regels/f8-04-afnamesysteem-stuurt-het-examenresultaat-naar-het-studentvolgsysteem.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| stroomt | Examengelegenheid resultaat | Proeve B1-K1: voldoende | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [Fase 8](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-8--examineren-vaststellen-en-diplomeren): Toets-/examenafname naar SVS; niet op de view zonder context van hoofdplaat v1.7 |

**F8-05 - Examencommissie stelt het resultaat summatief vast** (fase 8, Summatief vaststellen; [f8-05-examencommissie-stelt-het-resultaat-summatief-vast.svg](img/regels/f8-05-examencommissie-stelt-het-resultaat-summatief-vast.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| ontstaat | Examendossier | Jochem, Apothekersassistent 2026: afnames, zittingsrapporten en beoordelingen | review 29 september 2026 (bevindingen B34, B35 en B37); het objecttype staat niet op de informatiemodelplaat en is hier getoond om de uitbreiding bespreekbaar te maken |
| ontstaat | Summatief resultaat | B1-K1: voldoende, vastgesteld | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [Fase 8](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-8--examineren-vaststellen-en-diplomeren): de examencommissie stelt summatief vast |
| ontstaat | Summatieve beoordeling | Examencommissie, juni 2029 | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [Fase 8](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-8--examineren-vaststellen-en-diplomeren): binnen SVS |
| ontstaat | Opleidingsprogramma resultaat | Regulier BOL 2026: alle kerntaken en keuzedelen voldoende | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [Fase 8](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-8--examineren-vaststellen-en-diplomeren): kwalificering |
| ontstaat | Keuzedeel resultaat | K0037 Farmaceutische Patientenzorg: voldoende | [voorbeeldpayloads.md](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/Datamodelschema's/voorbeeldpayloads.md), resultaatstructuur: aggregatie allenVoldoende over kerntaken en keuzedelen; leerroute-1-regulier.md, Fase 8 |

**F8-06 - Studentvolgsysteem stuurt de vaststelling naar de kernregistratie** (fase 8, Summatief vaststellen; [f8-06-studentvolgsysteem-stuurt-de-vaststelling-naar-de-kernregistratie.svg](img/regels/f8-06-studentvolgsysteem-stuurt-de-vaststelling-naar-de-kernregistratie.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| stroomt | Summatief resultaat | B1-K1: voldoende, vastgesteld | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [Fase 8](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-8--examineren-vaststellen-en-diplomeren): de examencommissie stelt summatief vast; SVS en KRS |
| stroomt | Opleidingsprogramma resultaat | Regulier BOL 2026: alle kerntaken en keuzedelen voldoende | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [Fase 8](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-8--examineren-vaststellen-en-diplomeren): SVS en KRS (kwalificering en diplomering) |
| stroomt | Keuzedeel resultaat | K0037 Farmaceutische Patientenzorg: voldoende | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [Fase 8](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-8--examineren-vaststellen-en-diplomeren): SVS en KRS (kwalificering en diplomering) |

**F8-07 - Examencommissie registreert kwalificering en diploma** (fase 8, Kwalificering en diplomering registreren; [f8-07-examencommissie-registreert-kwalificering-en-diploma.svg](img/regels/f8-07-examencommissie-registreert-kwalificering-en-diploma.svg))

| Soort | Objecttype | Instantie | Bron |
|---|---|---|---|
| ontstaat | Opleiding resultaat | Apothekersassistent 2026: gediplomeerd | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [Fase 8](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-8--examineren-vaststellen-en-diplomeren): KRS registreert kwalificering en diplomering |
| ontstaat | Waarde document (diploma / certificaat) | Diploma Apothekersassistent, juli 2029 | [leerroute-1-regulier.md](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md), [r58](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md?plain=1#L58) en [Fase 8](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-8--examineren-vaststellen-en-diplomeren): diplomering |

