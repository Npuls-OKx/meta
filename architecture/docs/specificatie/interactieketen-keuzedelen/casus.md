# Casus: de identificaties van de interactieketen keuzedelen

De vaste identificaties onder de [interactieketen keuzedelen](README.md). Per object staat hier welk objecttype uit het [informatiemodel OKx](../../../model/informatiemodel/informatiemodel.md) het draagt, welke uuid en versie het houdt, en onder welke naam het in een payload verschijnt. Casus Apothekersassistent, crebo 23450, cohort 2026, leerroute 1 met [persona Jochem](../leerroute-uitwerking/doc/persona_jochem.md), fase 6 van de [voorbeelduitwerking](../../../model/informatiemodel/leerroute-uitwerking-model-lr1-jochem.md#fase-6-organiseren-van-keuzemomenten). Relateert aan: #594.

De kolom Bron zegt waar de identificatie vandaan komt.

| Bron | Betekenis |
|---|---|
| Onderwijsaanbod | De [casus van de keten onderwijsaanbod](../interactieketen-onderwijsaanbod/casus.md) draagt dit object al; uuid en versie staan hier onveranderd |
| Student-instroom | De casus van de keten student-instroom ([PR 387](https://github.com/Npuls-OKx/meta/pull/387), op commit [`c00187a`](https://github.com/Npuls-OKx/meta/blob/c00187a8b97f6cbd20b5a9623a15244ad2ca3405/architecture/docs/specificatie/interactieketen-student-instroom/casus.md)) draagt dit object al |
| Eerdere uitwerking | De [eerdere uitwerking keuzedelen kiesbaar maken](https://github.com/Npuls-OKx/meta/blob/fb15800/architecture/docs/specificatie/koppelvlak-keuzedeel-kiesbaar/README.md) gaf het object deze uuid; zij blijft staan |
| Deze keten | Het object krijgt hier zijn eerste uuid |

## De versie per object

Elk object draagt versie `0.1.0`, de pin die de voorbeeldpayloads in Public en de keten onderwijsaanbod aanhouden. Twee soorten objecten krijgen in deze keten een tweede versie. De regelset en de keuzedeelruimte gaan van `0.1.0` naar `0.2.0`, omdat de casus een wijziging tijdens een open keuzemoment laat zien. Het keuzedeelaanbod met zijn eenheid en leergelegenheden gaat naar `0.2.0` na de indeling in F6-06, die IS-KD-04 terugmeldt.

## De opleiding en de keuzedeelruimte

| Wat het is | Objecttype | Identificatie | Versie | Naam in de payload | Bron |
|---|---|---|---|---|---|
| Opleidingsspecificatie | `Opleiding specificatie` | `79736830-1c5c-470f-b2c2-005029c96733` | `0.1.0` | Apothekersassistent | Onderwijsaanbod |
| Programmaspecificatie, doelgroeplaag | `Opleidingsprogramma specificatie` | `7ae25c1e-ee27-43a2-a001-761ee39ea5c7` | `0.1.0` | Regulier BOL 2026 | Onderwijsaanbod |
| Keuzedeelruimte, 720 SBU | `Keuzedeelruimte` | `fb5be5ae-faa0-4b4b-8085-474fce9aae08` | `0.1.0`, na de wijziging `0.2.0` | Keuzedeelruimte | Onderwijsaanbod |
| Regelset op de keuzedeelruimte | `Student keuze regelset` | `e4037953-17d6-40a4-9e59-92ec1f9c19a8` | `0.1.0`, na de wijziging `0.2.0` | Kiesbare keuzedelen voor Apothekersassistent | Onderwijsaanbod |

De eerdere uitwerking gaf de keuzedeelruimte `c1664aa8` en de regelset `bd7902da` op versie `1.0.0`. Deze keten neemt de uuid en de versie van de keten onderwijsaanbod over, zodat dezelfde ruimte door beide ketens dezelfde sleutel draagt.

## De drie keuzedelen

| Code | Objecttype | Identificatie | Versie | Naam in de payload | SBU | Aard op het keuzedeelblad | Kiesbaarheidsklasse | Bron |
|---|---|---|---|---|---|---|---|---|
| [K0037](../../kwalificatiedossier/K0037-farmaceutische-patientenzorg.md) | `Keuzedeel specificatie` | `beaaaf4c-b267-41f7-9b8d-ac9a19a7dfe1` | `0.1.0` | K0037 Farmaceutische Patientenzorg | 480 | Verdiepend | `beroepsspecifiek-verdiepend` | Onderwijsaanbod |
| [K0262](../../kwalificatiedossier/K0262-arbo-kwaliteitszorg-en-hulpverlening-niveau-3.md) | `Keuzedeel specificatie` | `afcf61eb-4dd4-4451-adec-2fb741ab2984` | `0.1.0` | K0262 ARBO, kwaliteitszorg en hulpverlening geschikt voor niveau 3 | 240 | Generiek | `algemeen-verbredend` | Eerdere uitwerking |
| [K0023](../../kwalificatiedossier/K0023-digitale-vaardigheden-gevorderd.md) | `Keuzedeel specificatie` | `8a65a727-c407-45eb-ae7e-5c022d427a5f` | `0.1.0` | K0023 Digitale vaardigheden gevorderd | 240 | Generiek, met certificaat | `algemeen-verbredend` | Eerdere uitwerking |
| Tweede lid van het opgesomde bereik | `Keuzedeel specificatie` | `7dfef831-5552-459b-b00e-a59541d0eb03` | `0.1.0` | zonder naam, uitvraag | 480 | uitvraag | `beroepsspecifiek-verdiepend` | Eerdere uitwerking |

Met 480, 240 en 240 SBU ontstaan twee geldige vullingen van de ruimte en een die tekortschiet.

```text
ruimte 720 SBU

  K0037  480  +  K0262  240   =  720   geldig
  K0037  480  +  K0023  240   =  720   geldig
  K0262  240  +  K0023  240   =  480   240 SBU tekort
```

Zonder de derde is de ruimte met K0037 en K0262 precies vol en valt er niets te kiezen. Het tweede lid van het opgesomde bereik komt uit de normatieve [regelsetvorm](../student-keuze/regelset-payload.md), waar het een illustratief keuzedeel aanduidt; welk keuzedeel een instelling daar plaatst is een uitvraag.

### De specificatie onder K0037

De structuur die beeld F6-01 toont en F6-02 naar het studentkeuzesysteem brengt.

| Wat het is | Objecttype | Identificatie | Versie | Naam in de payload | Bron |
|---|---|---|---|---|---|
| Eenheid onder het keuzedeel | `Onderwijseenheid specificatie` | `3e1a6db0-4c7f-48c7-bf24-7625ea3e79a2` | `0.1.0` | D1-K1 Voert farmaceutische patientenzorg uit | Deze keten |
| Leeronderdeel, werkproces W1 | `Leeronderdeel specificatie` | `2e1490d9-9b04-41f2-b687-82a6b9b4ba30` | `0.1.0` | Het medicatieoverzicht opstellen | Deze keten |
| Leeronderdeel, werkproces W2 | `Leeronderdeel specificatie` | `7994912f-c858-4ef2-b861-e2b45e91a8b9` | `0.1.0` | Zorg aan specifieke doelgroepen | Deze keten |

### De regelset in sleutels

De regelset volgt besluit B5: twee benoemde bereiken en zeven regels, op de keuzedelen hierboven. De sleutels komen uit de eerdere uitwerking.

| Onderdeel | Identificatie | Wat het zegt |
|---|---|---|
| Bereik 1, selectie | `7ebd6409-6d9b-43a8-a7da-bf8b0344d542` | Keuzedelen met klasse `algemeen-verbredend`: K0262 en K0023 in deze casus |
| Bereik 2, opsomming | `9aef757f-a035-45cc-a05f-fcce6f944919` | K0037 en het tweede lid |
| Regel 1, `kiesbaarheid` | `7f972c76-b001-41d8-a7b8-938564aaaf7f` | Bereik 1 is kiesbaar |
| Regel 2, `keuzeomvang` | `4e09f11f-cf7c-4843-9d18-41defa0c5b44` | Hoogstens 2 uit bereik 1 |
| Regel 3, `keuzeomvang` | `af41e88a-2dc6-4122-81d7-cce89c330732` | De keuze samen op 720 SBU, als ondergrens en als bovengrens |
| Regel 4, `kiesbaarheid` | `839e49c8-b49d-4fa5-b8c8-44b6cb57043e` | Bereik 2 is kiesbaar |
| Regel 5, `keuzeomvang` | `2fdd9b2e-a6af-40f1-8bfc-a6b51aa74e83` | Precies 1 uit bereik 2 |
| Regel 6, `deelnamevoorwaarde` | `2839cce6-8c64-4ee6-9dc2-30300c9e11f5` | Het tweede lid vraagt leeruitkomst `f46bc824-8ff5-4a3d-bb21-47ebbba0942b` met status `behaald` |
| Regel 7, `beschikbaarheid` | `43764a77-8148-4173-832a-6ccf6c8bcb8f` | Het tweede lid alleen op de locatie Amersfoort, in periode 7 |

## Het geplande keuzedeelaanbod

De lagen die beeld F6-01 plant, die het planningssysteem met [IS-OA-04](../interactieketen-onderwijsaanbod/is-oa-04.md) aan de catalogus terugvoert, en die de catalogus met [IS-KD-02](is-kd-02.md) aan het studentkeuzesysteem ontsluit. Periode 7 is periode 3 van leerjaar 2: 7 februari tot en met 14 april 2028.

| Wat het is | Objecttype | Identificatie | Versie | Naam in de payload | Bron |
|---|---|---|---|---|---|
| Keuzedeelaanbod K0037 als eigen wortel | `Keuzedeel aanbod` | `daffa71f-d6dc-470e-9914-4477ea15075f` | `0.1.0` | K0037 Farmaceutische Patientenzorg, periode 7 | Onderwijsaanbod |
| Eenheid-aanbod, tot 24 plaatsen | `Onderwijseenheid aanbod` | `bcc133dd-8e0b-4745-8324-68e0e852d514` | `0.1.0` | D1-K1, periode 7, locatie Utrecht | Deze keten |
| Leergelegenheid, lokaaltype leerapotheek | `Leergelegenheid` | `6d7a7201-eea3-4655-a3a7-dc8807b95a74` | `0.1.0` | Het medicatieoverzicht opstellen, periode 7 | Deze keten |
| Leergelegenheid, lokaaltype leerapotheek | `Leergelegenheid` | `952e6680-42fc-490b-97ca-a2364d246117` | `0.1.0` | Zorg aan specifieke doelgroepen, periode 7 | Deze keten |
| Keuzedeelaanbod K0262 | `Keuzedeel aanbod` | `2e8c6b95-0a4f-4de6-9c1b-7f0a5d3e1b62` | `0.1.0` | K0262 ARBO, kwaliteitszorg en hulpverlening, periode 7 | Eerdere uitwerking |
| Keuzedeelaanbod K0023 | `Keuzedeel aanbod` | `9b1d4f73-6c28-4a90-bf15-3e7c8a2d5094` | `0.1.0` | K0023 Digitale vaardigheden gevorderd, periode 7 | Eerdere uitwerking |

### De groepen en de locaties

| Wat het is | Objecttype | Identificatie | Naam in de payload | Bron |
|---|---|---|---|---|
| Capaciteitsgroep bij K0037, tot 24, na de keuze 18 ingedeeld | `Planningsgroep` | `55169145-f993-4bfe-8b89-888807820d8d` | KD-K0037-28-P7 | Onderwijsaanbod |
| Groep bij K0262, capaciteit 30 | `Planningsgroep` | `c3f71a28-9d64-4b17-8e05-2a6f4c9b7d31` | KD-K0262-28-P7 | Eerdere uitwerking |
| Groep bij K0023, capaciteit 28 | `Planningsgroep` | `7a0e5c81-4b39-42fd-9c76-1d8b3f6a2e54` | KD-K0023-28-P7 | Eerdere uitwerking |
| De plaatsingsgroep van Jochem | `Plaatsingsgroep` | `a3d9e6c5-2f18-4970-8b43-6d1c5e92a748` | APO26-1A | Student-instroom |
| De lesgroep op K0037 | `Lesgroep` | `72c85a81-c42c-4e75-b79d-19b1768dc25d` | K0037-P7-A, 18 studenten uit drie plaatsingsgroepen | Deze keten |
| Vestiging van Jochem | `Onderwijslocatie` | `59807057-a6f1-473b-9084-114644557a68` | Hoofdlocatie Utrecht | Onderwijsaanbod |
| Vestiging uit regel 7 | `Onderwijslocatie` | `1b1ff964-2d82-4405-8bad-9f537ddd3150` | Locatie Amersfoort, naam als uitvraag | Deze keten |

Beeld F6-06 noemt de capaciteitsgroep K0037-P7-1; de payload houdt de naam die IS-OA-04 haar gaf. De eerdere uitwerking gebruikte `59807057` voor de locatie uit regel 7 en `4221d212` voor de vestiging van Jochem. Omdat `59807057` in de keten onderwijsaanbod de hoofdlocatie Utrecht is, draagt Jochem die locatie, en krijgt regel 7 een eigen vestiging.

## De keuze en de verbintenissen

| Wat het is | Objecttype | Identificatie | Toestand | Bron |
|---|---|---|---|---|
| Jochem als persoon, de `personIdentifier` in een verbintenis en de `identifier` in een aanmelding | `Persoon` | `b1f0c7d2-5a84-4e3b-9f61-2c7d8e45a013` | | Student-instroom |
| Jochem als student | `Student` | `c4a2e918-7b36-4d50-8e29-1f6b3a97d824` | | Student-instroom |
| Het keuzemoment bij het studentkeuzesysteem | geen objecttype, signalering | `8145f9f4-f6d1-473b-90c5-77e258e94b26` | | Eerdere uitwerking |
| De keuze voor K0037 | `Aanmelding` | `c3ab5ab3-1bcc-4f3d-986f-6cbab9d9179a` | | Deze keten |
| Jochem op K0037, periode 7 | `Keuzedeel aanbod verbintenis` | `2175f89c-8564-400a-bff3-8bf641ff2c94` | `aangemeld`, na F6-09 `ingeschreven` | Deze keten |
| Jochem op D1-K1, periode 7 | `Onderwijseenheid aanbod verbintenis` | `94929546-836e-4447-8e63-7270206c5855` | `aangemeld`, na F6-09 `ingeschreven` | Deze keten |
| De inschrijving op K0037 | `Inschrijving` | `ab3e7da8-7261-4fb2-a4b6-3a05e105d393` | | Deze keten |
| Jochem op Het medicatieoverzicht opstellen | `Leergelegenheid verbintenis` | `91c7831c-8509-4c0e-8489-de6d48bd36ef` | | Deze keten |
| Les 1, donderdag 13:00 tot 16:00, week 1 van periode 7 | `Lesgelegenheid` | `9f68eae2-dc43-4ae6-817f-a468fea168b1` | | Deze keten |
| De docent op die les | `Medewerker` | `4a2d7f63-1b95-4e80-9c37-5d81a6f29e04` | personeelsnummer 4711 | Student-instroom |
| Het lokaal van die les | `Onderwijslocatie` | `cfe4ae31-d8d1-40f8-9d62-eda917fefbd3` | Praktijklokaal farmacie 2.14, de leerapotheek | Onderwijsaanbod |
| De roosteropdracht voor periode 7 | `Verzoek tot Aanbod / Intekening op specificatie` | `5d3f7a2e-9c41-4b8a-a6e0-1f2b3c4d5e60` | aangevraagd op 1 december 2027, lokaaltype `leerapotheek` | Deze keten |

De medestudenten Sanne, Mohammed, Lotte en veertien anderen staan in beeld F6-04 en dragen in de payloads geen eigen uuid: de payloads tonen Jochem, en de lesgroep telt er achttien.

## Het peilmoment en de contractsleutels

| Wat het is | Rol in het contract | Identificatie | Bron |
|---|---|---|---|
| Peilmoment van de kiesbaarheid | `referenceMoment` in de kiesbaarheidsuitkomst | `2027-11-01T09:00:00+01:00` | Deze keten |
| Abonnement van het studentkeuzesysteem bij de catalogus | `id` in het abonnement | `0d5f6a71-8c42-4e90-b3a7-1f5c8d2e6b04` | Eerdere uitwerking |
| Abonnement van de catalogus bij het studentkeuzesysteem | `id` in het abonnement | `246ee1e3-f287-481b-ada2-cce068c4668a` | Deze keten |
| Melding op deze keten | `eventId` | `78920c58-697d-4749-ad27-0730eb1218a4` | Deze keten |
| Regel die het studentkeuzesysteem niet kent, in het voorbeeld van `onbekendRegeltype` | `involvedRuleIds` | `c0a21d58-4f1e-4a2c-9f16-2f9f5c6d7b80` | Eerdere uitwerking |

Het peilmoment ligt een kwartaal voor periode 7, zodat het keuzemoment voor de planning valt. De eerdere uitwerking rekende met `2026-11-02` en een periode in 2027; deze keten volgt de periode die IS-OA-04 aan het keuzedeelaanbod gaf.

## Wat deze casus openlaat

| Punt | Stand |
|---|---|
| Welk keuzedeel, welke leeruitkomst en welke vestiging achter `7dfef831`, `f46bc824` en `1b1ff964` zitten | Uitvraag aan instellingen, [signaleringen.md](signaleringen.md) |
| Het aantal plaatsen per keuzedeelaanbod buiten K0037 | De capaciteit 30 en 28 komt uit de eerdere uitwerking en is illustratief |
| Het volledige assortiment per opleiding | Uitvraag; de casus draagt drie keuzedelen en het tweede lid |
| De landelijke aard Verdiepend of Generiek | Het keuzedeelblad draagt haar, de payload de instellingseigen klasse; de brug is een signalering |
