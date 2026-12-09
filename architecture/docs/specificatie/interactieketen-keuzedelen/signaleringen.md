# Signaleringen en openstaande punten

Elke rij zegt wat er is aangetroffen en welk besluit dat vraagt; de interactiespecificatie waar zij valt staat in de kolom ernaast. Een signalering richting een standaard laat de eis staan: het verschil gaat als signalering naar de standaard, en de kerngroep techniek legt een bewuste afwijking vast. Een signalering opent het gesprek met het traject dat erover gaat.

## Besluiten

| Nr | Signalering | Valt in | Besluit |
|---|---|---|---|
| S1 | Beeld F6-03 tekent het planningssysteem als bron van het kiesbare aanbod naar het studentkeuzesysteem. Besloten op 1 december 2026: planning voert het geplande aanbod met IS-OA-04 terug aan de catalogus, en vanaf daar is de catalogus de bron in de reguliere flow | IS-KD-02 | De regeltabel van de voorbeelduitwerking gelijktrekken: F6-03 met de catalogus als bron, en de terugvoer als eigen beeld. De regeltabel wijzigt in een eigen issue |
| S2 | Twee vormen voor de regelset: de getypeerde vorm van besluit B2 in [typed-rule-set.json](schemas/typed-rule-set.json), en [student-choice-rule.json](../interactieketen-onderwijsaanbod/schemas/student-choice-rule.json) in de keten onderwijsaanbod, met andere regeltypen (`kiesbaar`, `minimaleStudielast`, `resultaatEis`) en andere sleutels | IS-KD-01 | De keten onderwijsaanbod trekt gelijk naar de getypeerde vorm, in een kleine iteratie na deze keten. Tot dan staan beide vormen als signalering in beide ketens |
| S3 | `GET /kiesbaarheid` zou het eerste endpoint in het pakket zijn met een studentsleutel. De claim die de opvraag toestaat, het sleuteltype en de plaats van de sleutel (een sleutel in een query parameter belandt in logbestanden) staan open | IS-KD-01, hoofdstuk 4 | Of de kiesbaarheid een operatie wordt, met welke autorisatieclaim en in welke vorm; tot dan blijft het oordeel bij het studentkeuzesysteem |
| S4 | De herkomst van de behaald-status voor de regel `deelnamevoorwaarde`. De status is een afleiding via de `Summatieve resultaat structuur`; welk component haar levert raakt [ADR 0009](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/adr/0009-sks-svs-rollenverdeling-keuze-vs-resultaat-voortgang.md) | IS-KD-01 | Het component dat de behaalde leeruitkomsten aan het studentkeuzesysteem levert; besloten op 30 november 2026: geen eigen interactiespecificatie in deze keten |
| S5 | Het keuzemoment, de keuzecontext, het peilmoment en de kiesbaarheidsuitkomst hebben geen objecttype en geen definitie. Het keuzemoment krijgt in deze keten identiteit en toestand bij het studentkeuzesysteem (U3) | IS-KD-01 | Een objecttype voor het keuzemoment, en een definitie voor de vier begrippen, gelegd naast ROSA en MORA |
| S6 | Zes entiteiten uit deze keten zijn nieuw als begrip: manifest-item, bereik, regel, kiesbaarheidsuitkomst, specificatie-uitkomst en reden. `Student keuze regelset`, `Keuzedeel aanbod` en `Onderwijslocatie` missen een definitie in de [begrippenlijst](../begrippen/begrippenlijst.md) | IS-KD-01, IS-KD-02 | Een definitie per begrip, ook voor de relatiewaarde `keuzeoptie`; de eerdere uitwerking draagt de voorstellen |
| S7 | De verwijzingsrichting: `ruleSetReferences` op de specificatie is leidend (besluit B4), terwijl het informatiemodel de relatie van `Student keuze regelset` naar de specificatietypen legt (ontwerpkeuze 6) | IS-KD-01 | De richting in het model, en of de regelset in de familie Onderwijsspecificatie thuishoort |
| S8 | Twee routes naar de leden van een selectie-bereik: de keuzeopties komen mee in O2, of de afnemer zoekt met de termen als parameter op O4 | IS-KD-01 | Een route, door de kerngroep techniek |
| S9 | Locatie en periode staan op twee plekken, als veld op het aanbod en als parameter van de regel `beschikbaarheid`. Deze keten laat het aanbod voorgaan: de regel kadert, het aanbod is de feitelijke bron, en lopen zij uiteen dan gaat reden `buitenLocatieOfPeriode` mee | IS-KD-01, IS-KD-02 | Bekrachtiging van die voorrang |
| S10 | De wijzigingsklasse draagt vijf waarden bij een specificatie (`specification-changed.json`) en twee bij een regelset (`rule-set-changed.json`). Welk gevolg elke waarde voor een lopend keuzemoment heeft is een voorstel | IS-KD-01 | Dezelfde lijst voor beide meldingen of niet, en het gevolg per waarde |
| S11 | `rule-set.json` in Public eist `appliesTo`; besluit B4 maakt het veld optioneel. `typed-rule-set.json` loopt daarop vooruit | IS-KD-01 | Het veld optioneel maken met W1 |
| S12 | `manifest-item.json` draagt de relatie als gesloten lijst zonder `keuzeoptie`, en `subscription.json` draagt `events` als gesloten lijst zonder de soorten van deze keten. Een payload volgt de vastgelegde waarden; de nieuwe staan als werkbrief | IS-KD-01, IS-KD-02 | Of die lijsten opengaan; elke waarde erbij is MAJOR voor wie erop valideert |
| S13 | Twee vormen voor een aanbodverwijzing: `offering-reference.json` in de keten onderwijsaanbod draagt alleen sleutel en versie en sluit verdere sleutels uit, `offering-search-result.json` hier draagt status, locatie, periode en groepen | IS-KD-02 | Een schema, met de kenmerken optioneel |
| S14 | `Plaatsingsgroep` tegenover de groep op het aanbod: het logisch model kent een naam met capaciteit, het informatiemodel een verzameling personen met verbintenissen. De capaciteitsgroep op het keuzedeelaanbod is in het model een `Planningsgroep`; de ERD's van IS-KD-02 en IS-KD-04 tonen `groups` toch bij `Plaatsingsgroep`, omdat de binding van `education-offering.json` dat doet | IS-KD-02 | Het objecttype achter `groups`, gelijk met W5 van [IS-OA-04](../interactieketen-onderwijsaanbod/is-oa-04.md) |
| S15 | De landelijke aard van een keuzedeel, Verdiepend of Generiek, staat op het keuzedeelblad als `natureOfElective`; de payload draagt de instellingseigen klasse `electiveUnitClass`, en een selectie kan niet op de aard selecteren | IS-KD-01 | De brug van het keuzedeelblad naar de onderwijsspecificatie |
| S16 | De stories spreken van kiesbaarheidsklasse, het schema van `keuzedeelKlasse` (`electiveUnitClass`) | IS-KD-01 | Een naam en een beheerroute voor een nieuwe klasse |
| S17 | Dat een keuzedeel met een examen of een certificaat afsluit heeft geen veld. Het keuzedeelblad draagt het als `certificateFrom`, bij K0023 vanaf 1 oktober 2016 | IS-KD-01 | Een drager, waarna het kandidaat-regeltype `examenEis` een vorm krijgt |
| S18 | De Npuls-leerroute heeft geen veld in een payload. `learningPathway` draagt de leerweg (BOL of BBL), iets anders; `presortedFor.learningRoute` is het voorstel | IS-KD-01 | De codering van de leerroute, en de naam naast `learningPathway` |
| S19 | Een aanwijzer in JSON Patch adresseert een element van een platte array op zijn index, en die arrays dragen geen vastgelegde ordening | IS-KD-01, O3 | Een ordening die de aanbieder garandeert, of een adressering op sleutel |
| S20 | Het opruimen van een abonnement is niet belegd, en een filter per specificatie ontbreekt: een afnemer ontvangt elke melding uit de catalogus | IS-KD-01, IS-KD-02 | Een pad om af te melden, en een filter op het abonnement |
| S21 | De `Minor ruimte` en de `Minor` staan in het model zonder definitie, en `specificationType` kent geen waarde voor de ruimte. Een regelset grijpt er wel op aan (besluit B3) | IS-KD-01 | Een definitie, en W13 |
| S22 | De lijstopvragen leveren een lijst zonder paginering. Bij een landelijk assortiment is paginering nodig | IS-KD-01, IS-KD-02 | Paginering bij de overlay op OEAPI, of eerder |
| S23 | R6 vraagt dezelfde uitkomst bij elk systeem. Een conformiteitstoets op de regelevaluatie ontbreekt | IS-KD-01 | De toets, bij de vaststelling van de getypeerde vorm |
| S24 | Het pakket schrijft webhook, deze keten melding met de vakterm erbij | alle | Een term in beide teksten |
| S25 | Hoe een regelset het maatwerkpad op een goede onderbouwing uitdrukt, en wie die onderbouwing beoordeelt, is niet belegd | IS-KD-01 | Inbrengen bij de kerngroep techniek, als kandidaat-regeltype |
| S26 | Ontwerpeis 0015 vraagt dat keuzemoment en roostering op dezelfde voorwaarde-regel rusten; het planningssysteem claimt daarvoor keuzeregelset-afnemer | IS-KD-01 | Inbrengen bij de kerngroep techniek |
| S27 | Het leveranciersbelang staat in de leerroute-uitwerking; in het kaderscenario in Public komt het woord leverancier niet voor. Fase 6 is in meta en in Public anders geformuleerd | alle | Gelijktrekken in de volgende ronde van het kaderscenario |
| S28 | Wie de verbintenis op het keuzedeel bezit tussen de keuze en de inschrijving. Beeld F6-04 laat haar bij het studentkeuzesysteem ontstaan, F6-09 schrijft in bij de kernregistratie. Deze keten laat het studentkeuzesysteem `/verbintenissen` bouwen tot de inschrijving, en de kernregistratie daarna | IS-KD-03, IS-KD-05 | Besloten op 9 december 2026: elk component houdt zijn eigen verbintenissen, met overlap. Het studentkeuzesysteem houdt de keuzeverbintenis, de kernregistratie na de inschrijving de bekostigde verbintenis op het keuzedeel |
| S29 | De keuze reist naar planning als verbintenis die het studentkeuzesysteem ontsluit (IS-KD-03), en naar de kernregistratie als aanmelding (IS-KD-05). Beide volgen het plan; een keuze is in het model een `Aanmelding` met verbintenissen erop | IS-KD-03, IS-KD-05 | Een vorm voor de keuze, voor beide afnemers |
| S30 | `application.json` eist een persoon met geboortedatum. Bij een keuze kent de kernregistratie de student al, en een geboortedatum hoort niet in een keuze | IS-KD-05 | `studentId` als alternatief voor `person`, W2 van IS-KD-05 |
| S31 | Het aantal ingedeelden in een groep, 18 van 24, heeft geen veld, en `status` kent geen waarde voor fijnmazig gepland | IS-KD-04 | W1 en W2 van IS-KD-04 |
| S32 | IS-KD-03 en IS-KD-05 tot en met IS-KD-09 voeren contracten uit van de keten student-instroom, die nog in [PR 387](https://github.com/Npuls-OKx/meta/pull/387) staat. De links staan vastgepind op commit `c00187a` | IS-KD-03, IS-KD-05 tot en met IS-KD-09 | De links naar `dev` omzetten na de merge van PR 387 |
| S33 | De roosteropdracht noemt haar groepen plaatsingsgroepen, het keuzedeel levert een planningsgroep aan, en de les draagt een lesgroep in hetzelfde veld `groupId`. Het contract draagt de `Lesgroep` daarmee alleen onder de naam van een plaatsingsgroep. De relatie van `Planningsgroep` naar `Lesgroep` staat als vraag bij F6-13 | IS-KD-07, IS-KD-08, IS-KD-09 | Besloten op 9 december 2026: `groupType` naast elke groep (`plaatsingsgroep`, `planningsgroep`, `lesgroep`). Open blijft de relatie tussen de drie groepen in het model |
| S34 | Wie de verbintenis op de gelegenheid en de lesgroep aan de leeromgeving levert: beeld F6-16 laat het studentkeuzesysteem leveren, beeld F4-10 het roostersysteem. De kernregistratie levert in IS-SI-06 alleen de bekostigde verbintenissen (besluit 9 december 2026). Deze keten volgt het beeld, op hetzelfde contract | IS-KD-09 | Een leverancier in beide ketens: vraag 4 in #609 |
| S35 | In de variant capaciteitsgestuurd kiest de student een plek in een groep (F6-C02). De aanmelding van IS-SI-01 draagt geen groep | variant capaciteitsgestuurd | Een groep op de aanmelding, zodra de variant een stroom krijgt |
| S36 | De plaat gegevens per component leidt de bezitter af uit de regels `stroomt`. Daardoor staan `Lesgroep`, `Leergelegenheid verbintenis` en `Onderwijseenheid aanbod verbintenis` bij het roostersysteem en bij het studentkeuzesysteem, terwijl het studentkeuzesysteem ze in F6-16 alleen doorgeeft; `Leergelegenheid` staat bij planning en bij het roostersysteem | README hoofdstuk 3 | Een bezitter per objecttype op de plaat, met een markering voor wie doorgeeft |
| S37 | De toestand `geroosterd` op een verbintenis (`scheduled-enrolment.json`) is een afgeleide stand: zij volgt uit het bestaan van een `Lesgelegenheid verbintenis` of een `Lesgroep`. In de voorbeelduitwerking is `geroosterd` een stand van het aanbod | IS-KD-08 | Of de stand afgeleid wordt in plaats van als eigen toestand bijgehouden: vraag 1 in #609 |
| S38 | `Inschrijving` is in het model een eigen objecttype, waaruit de verbintenissen volgen. De berichten dragen haar als toestand `ingeschreven` op de verbintenis, zonder veld voor het object, terwijl de casus het een uuid geeft | IS-KD-05 | Een veld voor de inschrijving, of de vaststelling dat de toestand volstaat |
| S39 | Drie diensten die deze keten claimt staan niet in de dienstenlijst van Public: aanmelding-inname, roosteropdracht-inname en plaatsingsgroep. Ze komen uit de keten student-instroom | IS-KD-05, IS-KD-07, IS-KD-09 | Opname in de dienstenlijst, samen met de keten student-instroom |
| S40 | De roosteropdracht staat als `Verzoek tot Aanbod / Intekening op specificatie`, maar zij levert bestaande leergelegenheden aan en geen specificaties, zoals de definitie in de begrippenlijst zegt | IS-KD-07 | Of de roosteropdracht onder dat objecttype valt, of een eigen begrip vraagt |

## Buiten deze keten

| Onderwerp | Waar het hoort |
|---|---|
| De animo-uitvraag vooraf | Een eigen snede tussen studentkeuze en planning; de variant capaciteitsgestuurd gebruikt de keuze als animo |
| De vraag om nog ongepland aanbod, en het afleiden van aanbod uit de keuze (R11) | [ADR 0015](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/adr/0015-request-for-offering-haalbaarheidstoets-tussen-sks-en-planning.md), tussen studentkeuzesysteem en planning |
| De volgorde die tijdige plaatsing bepaalt (R9) | Planning leidt haar af uit dezelfde regel; kandidaat-regeltype `volgorde` |
| De leslaag onder de lesgelegenheid | Bij de instelling, ontwerpkeuze 8 van het informatiemodel |
| De resultaatstructuur en het examenplan van de keuzedelen | De keten student-instroom (IS-SI-07) en de ketens rond resultaat; kandidaat-regeltypen `resultaateis` en `examenEis` |
| De herkomst van de behaald-status | S4 |
| Keuzedelen bij een andere instelling, een praktijklocatie of een hub | De federatiefase, [ADR 0008](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/adr/0008-scope-planning-eerst-intra-instelling.md) |
| Leerroute 2 tot en met 9, en het hoger onderwijs met de `Minor ruimte` | Latere ketens, als delta; de regelvorm grijpt al op elke specificatiesleutel aan (besluit B3) |
| Het product waarin een component landt, en het afleverkanaal van een melding | Bij instelling en leverancier (U1, U5) |

## Dekking van de keuze-requirements

| Eis | Stand in deze keten |
|---|---|
| R1 kiesbaarheid bepalen, R2 regels los van items, R3 locatie en periode, R5 vrijere keuzevormen | Waargemaakt in IS-KD-01 en IS-KD-02 |
| R4 herkenbare groep | Waargemaakt: het aanbod draagt de groep, IS-KD-03 tot en met IS-KD-09 het groepslidmaatschap |
| R6 zelfde uitkomst bij elk systeem | Deels: de uitkomst draagt bereikleden en peilmoment; de conformiteitstoets is S23 |
| R7 voorwaarde in behaalde leeruitkomsten, R14 leeruitkomst als sleutel, R15 evalueerbaar met sleutel en status | Waargemaakt in de vorm; de herkomst van de status is S4 |
| R8 zelfde regel, twee gebruikers | Waargemaakt: keuzeregelset-afnemer bij studentkeuzesysteem en planning (IS-KD-01, IS-KD-04) |
| R9 voorwaarde bepaalt tijdige plaatsing, R11 aanbod is afleidbaar | Buiten deze keten |
| R10 open set kiesbaarheidsklassen, R12 ontworpen voor flexibilisering | Waargemaakt: open lijst en selectieterm |
| R13 bottom-up en top-down samenstellen, R16 regels op elk niveau | Deels: een bereik met leeruitkomsten ontbreekt (W1 van IS-KD-01) |
| R17 herleidbare regelversie | Deels: eigen versie en pinnen met `versie` en `geldigOp`; de versie bij de verwijzing is W3 van IS-KD-01 |

## Kandidaat-regeltypen

Besluit B2 maakt het regeltype een uitbreidbare lijst. Deze kandidaten volgen uit de eisen en hebben nog geen vorm. Een regeltype erbij is MINOR op het schema en gaat langs de kerngroep techniek; een regelset krijgt een nieuwe versie zodra zij het type gebruikt.

| Kandidaat | Parameters die eruit volgen | Drager van het gegeven vandaag |
|---|---|---|
| `minimaleStudielast` | `volume` met een ondergrens, plus de ruimte die zij vult | `studyLoad` op de ruimte; de ondergrens is met `keuzeomvang` al uit te drukken |
| `resultaateis` | `scopeId` plus de vereiste resultaatwaarde | de resultaatstructuur, buiten deze keten |
| `examenEis` | `scopeId` plus `count` over de specificaties die met een examen afsluiten | geen, zie S17 |
| `volgorde` | `precedingSpecificationId` en `followingSpecificationId` (R9) | de specificatiestructuur; vandaag alleen als `deelnamevoorwaarde` |
| `plaatscapaciteit` | `scopeId`, met het getal uit `capacity` op de groep (R4) | `capacity` op de groep en `maxStudentCount` op het aanbod |
| `verplichtingNaKeuze` | de specificatie die de keuze activeert, en wat daarna verplicht wordt | geen |
| Alternatieven tussen regels | een groepering boven de regels, met alle of een ervan | geen; een structuurwijziging, MAJOR |
| `voorsorteringPerLeerroute` | `scopeId` plus de leerroute | W4 legt de drager op het manifest-item, wat beter bij ontwerpeis 0013 past |

## Keuzes waar twee lezingen naast elkaar stonden

Deze keuzes houden de specificatie consistent; de kerngroep techniek bekrachtigt ze of wijst ze af.

| Punt | De twee lezingen | Keuze in deze keten |
|---|---|---|
| De locatieparameter van `beschikbaarheid` | `locatieId` met een lijst, of `locationIds` | `locationIds`; als query parameter blijft `locatieId` staan, herhaald |
| De vorm van `ruleType` | een gesloten opsomming, of een open lijst | een open lijst, zodat een afnemer reden `onbekendRegeltype` kan geven |
| Enkelvoud of meervoud in de reden | `betrokkenRegelId`, of `involvedRuleIds` | meervoud: de afwijzing van K0023 volgt uit drie regels samen |
| Het aantal redencodes | acht, negen of tien | tien, met `keuzeomvangOnhaalbaar` en `regelsetversieOnbeschikbaar` als voorstel |
| De veldnaam in een wijzigingsmelding | `previousVersion`, of `oldVersion` | `oldVersion`, gelijk aan `specification-changed.json` |
| Het moment waarop een ondergrens wordt getoetst | een vooruitblik op het moment van kiezen, of pas bij het sluiten van de ruimte | de vooruitblik: K0023 valt af omdat de restopgave daarna niet meer te vullen is |
| De dekking van `outcomes` | alleen de leden waarover een regel iets zegt, of elk opgelost lid | elk lid dat niet in `alreadyChosen` staat, zodat een afnemer geen stilte hoeft te lezen |
| De plaats van een reden zonder specificatie | alleen op de specificatie-uitkomst, of ook op de uitkomst | ook op de uitkomst, voor `geenPassendAanbod` en `nietUitvoerbaar` |
| Hoe een ontvanger meldingen op een adres uit elkaar houdt | een pad per soort, of een soortveld | `eventType` in de omhulling (W10 van IS-KD-01) |
| De naam van het oordeel per specificatie | uitkomstregel, of specificatie-uitkomst | specificatie-uitkomst, omdat regel hier de keuzeregel is |
| Het woord voor de ruimte waarbinnen gekozen wordt | keuzecontext, keuzeruimte of keuzedeelruimte | keuzecontext als generieke term, met `Keuzedeelruimte` en `Minor ruimte` als de objecttypen die haar vullen |
| Een bovenliggende verwijzing die leeg kan zijn | 0..1, of verplicht met `null` | verplicht, met `null`, zoals de schema's het typeren |

Op elf punten wijkt de regelset van de normatieve [regelsetvorm](../student-keuze/regelset-payload.md) paragraaf 8 af.

| Punt | In paragraaf 8 | In deze keten | Grond |
|---|---|---|---|
| De sleutel van een bereik en een regel | `bereikId`, `regelId` | `id` | het eigen sleutelveld heet `id`, een verwijzend veld zegt waarheen (U7) |
| Het typeveld van een regel | `type` | `ruleType` | `type` is elders een gegevensgroepveld |
| De vorm van een selectie | een term | `selection.terms[]` met EN tussen en OF binnen de termen | de casus vraagt drie termen samen |
| De locatieparameter | `locatieId` | `locationIds` | een keuzedeel kan op meer locaties toegestaan zijn |
| De namen van de bereiken | Algemene groep, Specialisatiegroep | de naam noemt het criterium | houdt de landelijke aard en de instellingsklasse uit elkaar |
| De versie van de regelset | `0.2.0` | `0.1.0`, na de wijziging `0.2.0` | de pin van de keten onderwijsaanbod |
| De omvanggrens van regel 3 | alleen `max` | `min` en `max` van 720 SBU | zonder ondergrens bestaat `keuzeomvangOnhaalbaar` niet |
| De leden van bereik 2 | vijf sleutels | K0037 en het tweede lid | de overige drie dragen geen studielast |
| `vanToepassingOp` in het antwoord | verplicht | weggelaten, en optioneel | besluit B4 |

## Uitvraag aan instellingen

Met deze gegevens wordt de keten demonstreerbaar.

| Wat ontbreekt | Gevolg |
|---|---|
| Periode, locatie en het aantal plaatsen per keuzedeelaanbod buiten K0037 | `beschikbaarheid` en `plaatscapaciteit` zijn te specificeren en niet te demonstreren |
| Het volledige assortiment per opleiding, met de aantallen per kiesbaarheidsklasse | de voorsortering is niet te meten |
| De sleutels die een instelling aan de keuzedelen geeft | de payloads rekenen met sleutels uit de casus |
| Welk keuzedeel, welke leeruitkomst en welke vestiging achter `7dfef831`, `f46bc824` en `1b1ff964` zitten | de regels 6 en 7 dragen een voorbeeld zonder inhoud |
| De codering van de Npuls-leerroute | `leerroute-1` is een voorstel |
| Een filter op overlap in plaats van omvatting op de periode | de zoekvraag levert het aanbod binnen het venster |
| De plaats en de bewaartermijn van de studentsleutel | S3 |
| De cijfers voor de businesscase van de eerdere uitwerking: investering, aantallen regelsets en keuzemomenten per jaar | de businesscase blijft zonder bedrag |

## Verhouding tot OEAPI

OKx bouwt voort op de [Open Education API](https://github.com/open-education-api/specification), via een submodule op een vastgezet versielabel met een overlay erover. Die submodule is nog niet gezet; de rijen die een operatie raken zijn te verifieren tegen dat label zodra het vastligt.

| Nr | Wat OEAPI vandaag draagt | Wat deze keten vraagt | Raakt |
|---|---|---|---|
| O-1 | Geen attribuut voor een kiesbaarheidsklasse, en geen eigenschap op de relatie tussen keuzecontext en keuzedeel | een open klasse en een drager voor de voorsortering | IS-KD-01, O2 |
| O-2 | Geen object voor de regelset en geen keuze- of plaatsingsobject | een regelset als eigen resource, en een kiesbaarheidsuitkomst met redenen | IS-KD-01, O5, O6, hoofdstuk 4 |
| O-3 | Toelatingsvoorwaarden als vrije tekst in `admissionRequirements` | een voorwaarde als evalueerbare regel in behaalde leeruitkomsten | IS-KD-01, O6 |
| O-4 | `ProgrammeOffering` draagt meerdere OKx-aanbodtypen | keuzedeelaanbod als eigen aanbodtype | IS-KD-02 |
| O-5 | Een offering hangt aan `AcademicSession`, de plek loopt via `Building` of `Room` | filteren op locatie en periode als query parameter | IS-KD-02, O1 |
| O-6 | Geen delta-operatie naast de volledige structuur aangetroffen | beide vormen op dezelfde resource (U11) | IS-KD-01, O3 |
| O-7 | Verzamelingen gepagineerd, teksten meertalig | een platte lijst en eentalig Nederlands | alle lijstopvragen |
| O-8 | Geen genormeerd foutobject of redenmodel | een reden met een codelijst | IS-KD-01 |
| O-9 | Geen meldmechanisme en geen abonnementsresource aangetroffen | meldingen plus een registratie, met het kanaal vrij (U5) | alle meldingen |
| O-10 | Een vraag om nog ongepland aanbod, `RequestForOffering`, ontbreekt in de kern | buiten deze keten, [ADR 0015](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/adr/0015-request-for-offering-haalbaarheidstoets-tussen-sks-en-planning.md) | IS-KD-02 |
| O-11 | Een codelijst voor externe identificatie per entiteit | de crebocode en de keuzedeelcode in het bericht | IS-KD-01, W5 |
| O-12 | Geen conditionele opvraag en geen hernieuwregime aangetroffen | `ETag` met `If-None-Match`, en `Retry-After` bij 503 | IS-KD-01, O2, O6 |
