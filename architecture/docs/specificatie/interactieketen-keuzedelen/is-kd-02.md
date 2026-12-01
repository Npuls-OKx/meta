# IS-KD-02 Kiesbaar keuzedeelaanbod naar het studentkeuzesysteem

| | |
|---|---|
| **Document doel** | Zet uiteen hoe de onderwijscatalogus het geplande keuzedeelaanbod, dat zij van het planningssysteem terugkreeg, doorzoekbaar op locatie en periode aan het studentkeuzesysteem ontsluit, ten behoeve van de bouw of de verificatie van een implementatie volgens deze specificatie |
| **Doelgroep** | De implementatiespecialist en de tester bij een instelling of een leverancier, en wie een profiel of consumer bouwt |
| **Dient als input voor** | De bouw van het koppelvlak, de testgevallen erbij, en de acceptatie van een opgeleverde koppeling |
| **Kaderstelling** | De [interactieketen keuzedelen](README.md), het [informatiemodel OKx](../../../model/informatiemodel/informatiemodel.md), beeld F6-03 van de [voorbeelduitwerking](../../../model/informatiemodel/leerroute-uitwerking-model-lr1-jochem.md#f6-03---planningssysteem-ontsluit-het-geplande-aanbod-naar-het-studentkeuzesysteem), [ADR 0007](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/adr/0007-student-keuze-criteria-als-query-parameters-onderwijs-aanbod.md) en [IS-OA-04](../interactieketen-onderwijsaanbod/is-oa-04.md) voor de terugvoer |
| **Inhoud** | De terugvoer van planning naar de catalogus met een link naar haar contract, vier operaties met hun statuscodes, vier berichten met hun velden, en vier voorbeeldpayloads die valideren |
| **Status** | Voorstel: de zoekvraag op het aanbod bij de catalogus, de opvraag op een los aanbod en de melding van een gewijzigd aanbod zijn nieuwe paden. De terugvoer is vastgelegd in [IS-OA-04](../interactieketen-onderwijsaanbod/is-oa-04.md) |

De lading: per keuzedeel het geplande aanbod met periode, locatie en groepen, zodat het studentkeuzesysteem weet waar en wanneer een keuzedeel draait. De uuid's, de versies en de namen komen uit [casus.md](casus.md); het keuzedeelaanbod K0037 draagt dezelfde sleutel als in de payload van [IS-OA-04](../interactieketen-onderwijsaanbod/is-oa-04.md).

## 1. Interactie

| Bronsysteem | Doelsysteem | Koppeling | Beeld | Status | Applicatiedienst |
|---|---|---|---|---|---|
| Onderwijscatalogus, die het geplande aanbod van het planningssysteem heeft ingenomen | Student Keuze Systeem (SKS) | OC naar SKS, dezelfde lijn als [IS-KD-01](is-kd-01.md), zonder koppelingspecificatie | F6-03, met het planningssysteem als bron in de voorbeelduitwerking | Voorstel | De [onderwijscatalogus](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/Applicatiecomponenten/onderwijscatalogus.md) ontsluit het kiesbare aanbod; het [studentkeuzesysteem](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/Applicatiecomponenten/studentkeuzesysteem.md) zoekt erin |
| Planningssysteem, bezitter van het aanbod ([U3](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/uitgangspunten.md#u3-resource-eigenaarschap)) | Onderwijscatalogus | OC-P&R, de terugvoer die deze interactie voorafgaat | F6-01, de planning van het keuzedeelaanbod | Vastgelegd, met het contract in [IS-OA-04](../interactieketen-onderwijsaanbod/is-oa-04.md) | Het [planningssysteem](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/Applicatiecomponenten/planningssysteem.md) meldt en ontsluit; de catalogus haalt op |

![Beeld F6-03: het keuzedeelaanbod K0037 in periode 7 op locatie A, met het onderwijseenheid-aanbod D1-K1 tot 24 plaatsen, naar het studentkeuzesysteem](../../../model/informatiemodel/img/regels/f6-03-planningssysteem-ontsluit-het-geplande-aanbod-naar-het-studentkeuzesysteem.svg)

Het beeld tekent het planningssysteem als bron. Deze keten laat het planningssysteem het geplande aanbod eerst aan de catalogus terugvoeren, waarna de catalogus de bron is voor de rest van de keten; het verschil staat als signalering voor de regeltabel.

Het aanbod ontstaat in [F6-01](../../../model/informatiemodel/leerroute-uitwerking-model-lr1-jochem.md#f6-01---planner-maakt-het-keuzedeelaanbod-per-laag), waar de planner het keuzedeelaanbod per laag maakt, en de stroom staat op de [hoofdplaat van deze keten](img/hoofdplaat-keuzedelen.svg) als IS-KD-02.

De taak van deze interactie in het proces: het studentkeuzesysteem toont Jochem alleen wat binnen zijn locatie en periode haalbaar is, en zet bij een kiesbaar keuzedeel het aanbod waarop hij kiest ([ontwerpeis 0014](../student-keuze/keuze-requirements.md)). Zij staat in [fase 6](../../../model/informatiemodel/leerroute-uitwerking-model-lr1-jochem.md#fase-6-organiseren-van-keuzemomenten), tussen het plannen van het keuzedeelaanbod en het kiezen.

| Applicatiecomponent | Functie in deze interactie |
|---|---|
| Planningssysteem | Plant het keuzedeelaanbod en voert het met de operaties van IS-OA-04 aan de catalogus terug; het aanbod blijft bij planning in bezit |
| Onderwijscatalogus | Neemt het geplande aanbod in, ontsluit het met criteria voor locatie en periode, ontsluit een los aanbod op id, en meldt een aanbod dat tijdens een open keuzemoment vervalt |
| Student Keuze Systeem (SKS) | Legt zijn afleveradres vast, zoekt het aanbod bij de leden van de opgeloste bereiken, en zet de aanbodverwijzing in de kiesbaarheidsuitkomst van [IS-KD-01](is-kd-01.md#4-kiesbaarheid-bepalen) |

| Product van de solutionlaag | Waar het staat |
|---|---|
| Interactie | Deze tabel en de [hoofdplaat](img/hoofdplaat-keuzedelen.svg) |
| Applicatiecomponenten | [onderwijscatalogus](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/Applicatiecomponenten/onderwijscatalogus.md), [studentkeuzesysteem](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/Applicatiecomponenten/studentkeuzesysteem.md) en, voor de terugvoer, [planningssysteem](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/Applicatiecomponenten/planningssysteem.md) in Public |
| Interactiepatroon | [request-reply](https://github.com/Npuls-OKx/Public/blob/d0c20d99b110b29ccf6b0e50109f7d54ffd88d7a/Koppelvlakspecificaties/Interactiepatronen/request-reply.md) voor O1 en O2, [event notification](https://github.com/Npuls-OKx/Public/blob/d0c20d99b110b29ccf6b0e50109f7d54ffd88d7a/Koppelvlakspecificaties/Interactiepatronen/event-notification.md) voor O3, [subscription registration](https://github.com/Npuls-OKx/Public/blob/d0c20d99b110b29ccf6b0e50109f7d54ffd88d7a/Koppelvlakspecificaties/Interactiepatronen/subscription-registration.md) voor O4 |
| Koppelvlakdiensten | [Hoofdstuk 2](#2-interactiespecificatie), en de [dienstenmatrix](README.md#4-koppelvlakdiensten) van de keten |
| Operaties | [Hoofdstuk 3](#3-operaties-en-berichtspecificatie), per dienst, met de terugvoer als link naar IS-OA-04 |
| JSON-schema's | Per bericht, met de voorbeeldpayload in [voorbeeldpayloads/](voorbeeldpayloads/is-kd-02.payloads.json) en de stand in [schemas/](schemas/README.md) |
| Logisch gegevensmodel | De ERD per bericht, gebonden via [schema-binding.json](../../../model/informatiemodel/bron/schema-binding.json), naast het [logisch gegevensmodel](https://github.com/Npuls-OKx/Public/blob/dev/Informatie-en-gegevensmodellen/logisch-gegevensmodel.md) in Public |
| Uitgangspunten en auth-standaard | [Uitgangspunten](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/uitgangspunten.md) en [auth-standaard](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/auth-standaard.md), met wat hier geldt in [README hoofdstuk 5](README.md#5-afspraken-die-elke-dienst-nakomt) |
| Architectuurbesluiten | [ADR 0007](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/adr/0007-student-keuze-criteria-als-query-parameters-onderwijs-aanbod.md), [ADR 0008](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/adr/0008-scope-planning-eerst-intra-instelling.md), [ADR 0015](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/adr/0015-request-for-offering-haalbaarheidstoets-tussen-sks-en-planning.md), [ADR 0018](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/adr/0018-enterprise-messaging-patronen-voor-betrouwbare-koppelvlakken.md); de open keuzes staan in [signaleringen.md](signaleringen.md) |

## 2. Interactiespecificatie

![De koppelvlakdiensten over deze koppeling, de aanbiedersdiensten links en de afnemersdiensten rechts](img/diensten-is-kd-02.svg)

De catalogus biedt aan en het studentkeuzesysteem neemt af. De terugvoer van planning staat in het sequentiediagram eronder als eerste kader, met haar operaties uit IS-OA-04.

```mermaid
sequenceDiagram
    autonumber
    participant PL as Planningssysteem
    participant OC as Onderwijscatalogus
    participant SKS as Studentkeuzesysteem

    rect rgba(168, 85, 247, 0.14)
        Note over PL,OC: Terugvoer, contract in IS-OA-04
        PL-)OC: IS-OA-04 O3 [verwerkingsstatus] gelukt
        OC->>PL: IS-OA-04 O1 [GET /onderwijsaanbod/{id}]
        PL-->>OC: 200 keuzedeelaanbod in zijn lagen
    end
    SKS->>OC: O4 [POST /abonnementen] events aanbod-gewijzigd*
    OC-->>SKS: 201 abonnement-id
    SKS->>OC: O1 [GET /onderwijsaanbod]* specificatieId, locatieId, periode
    OC-->>SKS: 200 aanbodverwijzingen, of een lege lijst
    opt Meer nodig dan de verwijzing
        SKS->>OC: O2 [GET /onderwijsaanbod/{id}]*
        OC-->>SKS: 200 aanbod met locatie
    end
    opt Aanbod vervalt tijdens een open keuzemoment
        OC-)SKS: O3 [aanbod-gewijzigd]* geannuleerd
        SKS->>OC: O1 opnieuw
    end
```

Een `*` markeert een pad of melding die voorstel is.

## 3. Operaties en berichtspecificatie

Een operatie is een pad met een methode erop, of een melding, met een nummer dat terugkomt in het sequentiediagram hierboven. `OC` is de onderwijscatalogus, `SKS` het studentkeuzesysteem, `PL` het planningssysteem. Het contract staat bij de dienst die het endpoint bouwt; de foutafhandeling met het foutbericht staat in [IS-KD-01](is-kd-01.md#3-operaties-en-berichtspecificatie) en geldt hier ongewijzigd. De afspraken die voor elke dienst gelden staan in de [interactieketen](README.md#5-afspraken-die-elke-dienst-nakomt), en de objecttypen met hun attributen in het [informatiemodel](../../../model/informatiemodel/informatiemodel.md) en het [logisch gegevensmodel](https://github.com/Npuls-OKx/Public/blob/dev/Informatie-en-gegevensmodellen/logisch-gegevensmodel.md).

Het pad `/onderwijsaanbod` bestaat ook bij het planningssysteem, in IS-OA-04. Dat is hetzelfde pad op een ander component en daarmee een ander koppelvlak: het planningssysteem ontsluit zijn eigen aanbod per specificatie, de catalogus ontsluit het ingenomen aanbod met criteria voor de keuze.

**Terugvoer van planning naar de catalogus**

| Operatie in IS-OA-04 | Wat zij in deze keten doet | Contract |
|---|---|---|
| O3 · webhook `verwerkingsstatus` | Planning meldt dat het keuzedeelaanbod van F6-01 gepland is | [IS-OA-04, O3](../interactieketen-onderwijsaanbod/is-oa-04.md#o3--webhook-verwerkingsstatus--melden) |
| O1 · `GET /onderwijsaanbod/{id}` | De catalogus haalt het keuzedeelaanbod in zijn lagen op | [IS-OA-04, O1](../interactieketen-onderwijsaanbod/is-oa-04.md#o1--get-onderwijsaanbodid--ophalen) |
| O2 · `GET /onderwijsaanbod` | De catalogus haalt het aanbod op de keuzedeelspecificatie alsnog op na een gemiste melding | [IS-OA-04, O2](../interactieketen-onderwijsaanbod/is-oa-04.md#o2--get-onderwijsaanbod--ophalen) |
| O4 · `POST /abonnementen` | De catalogus legt haar afleveradres bij het planningssysteem vast | [IS-OA-04, O4](../interactieketen-onderwijsaanbod/is-oa-04.md#o4--post-abonnementen--aanleveren) |

Deze keten voegt geen operatie toe aan die dienst, en daarom claimt zij hem hier niet: een developer bouwt de terugvoer een keer, tegen het contract in IS-OA-04. Wat het keuzedeel aan dat bericht toevoegt, staat hieronder met de payload.

**Bericht: het geplande keuzedeelaanbod**

Schema [education-offering.json](https://github.com/Npuls-OKx/Public/blob/dev/Informatie-en-gegevensmodellen/schemas/education-offering.json) · voorbeeldpayload [`is-kd-02-gepland-keuzedeelaanbod.json`](voorbeeldpayloads/is-kd-02-gepland-keuzedeelaanbod.json)

<!-- erd -->
```mermaid
erDiagram
    "Leergelegenheid" ||--o{ "Lesgelegenheid" : "bestaat uit"
    "Onderwijseenheid aanbod" ||--o{ "Leergelegenheid" : "bestaat uit"
    "Opleidingsprogramma aanbod" ||--o{ "Onderwijseenheid aanbod" : "bestaat uit"
    "Leergelegenheid" }o--o{ "Onderwijslocatie" : "wordt gegeven op"
    "Lesgelegenheid" }o--o{ "Onderwijslocatie" : "wordt gegeven op"
    "Onderwijseenheid aanbod" }o--o{ "Onderwijslocatie" : "wordt gegeven op"
    "Opleiding aanbod" }o--o{ "Onderwijslocatie" : "Wordt gegeven op"
    "Opleidingsprogramma aanbod" }o--o{ "Onderwijslocatie" : "wordt gegeven op"
    "Opleiding aanbod" ||--o{ "Opleidingsprogramma aanbod" : "Minimaal 1"
    "Plaatsingsgroep" ||--o{ "Planningsgroep" : "bestaat uit"
    "Keuzedeel aanbod" ||--|| "Opleidingsprogramma aanbod" : "is een"
    "Keuzedeel aanbod" { }
    "Onderwijseenheid aanbod" {
        array bottlenecks "0..n"
        string cohort FK "0..1"
        string executingTeamId FK "0..1"
        array groups FK "0..n"
        string id PK "1..1"
        string locationId FK "0..1"
        integer maxStudentCount "0..1"
        integer minStudentCount "0..1"
        string name "1..1"
        enum offeringType "1..1"
        string parentOfferingId FK "1..1"
        object period "0..1"
        enum status "1..1"
        string version "1..1"
    }
    "Leergelegenheid" {
        array bottlenecks "0..n"
        string cohort FK "0..1"
        string executingTeamId FK "0..1"
        array groups FK "0..n"
        string id PK "1..1"
        string locationId FK "0..1"
        integer maxStudentCount "0..1"
        integer minStudentCount "0..1"
        string name "1..1"
        enum offeringType "1..1"
        string parentOfferingId FK "1..1"
        object period "0..1"
        date period.start "0..1"
        enum status "1..1"
        string version "1..1"
    }
    "Opleiding aanbod" {
        array bottlenecks "0..n"
        string cohort FK "0..1"
        string executingTeamId FK "0..1"
        array groups FK "0..n"
        string id PK "1..1"
        string locationId FK "0..1"
        integer maxStudentCount "0..1"
        integer minStudentCount "0..1"
        string name "1..1"
        enum offeringType "1..1"
        string parentOfferingId FK "1..1"
        object period "0..1"
        enum status "1..1"
        string version "1..1"
    }
    "Opleidingsprogramma aanbod" {
        array bottlenecks "0..n"
        string cohort FK "0..1"
        string executingTeamId FK "0..1"
        array groups FK "0..n"
        string id PK "1..1"
        string locationId FK "0..1"
        integer maxStudentCount "0..1"
        integer minStudentCount "0..1"
        string name "1..1"
        enum offeringType "1..1"
        string parentOfferingId FK "1..1"
        object period "0..1"
        date period.start "0..1"
        enum status "1..1"
        string version "1..1"
    }
    "Onderwijslocatie" { }
    "Organisatie-eenheid" { }
    "Plaatsingsgroep" {
        uuid groups[].id PK "0..n"
    }
    "Lesgelegenheid" { }
    "Planningsgroep" { }
```

| Lijn | Betekenis |
|---|---|
| `\|\|--o{` | het eerste bestaat uit nul of meer van het tweede |
| `\|\|--\|\|` | het tweede is een soort van het eerste |
| `}o--o{` | de twee hangen samen, met het opschrift erbij |
| `PK` en `FK` | de sleutel van het object, en een verwijzing naar een ander object |
| tekst achter een attribuut | de multipliciteit in dit bericht, en of het veld verplicht is |

<!-- /erd -->

Het bericht volgt de veldtabel van [IS-OA-04, O1](../interactieketen-onderwijsaanbod/is-oa-04.md#o1--get-onderwijsaanbodid--ophalen). Voor het keuzedeel draagt het vier lagen:

| Laag | `offeringType` | `parentOfferingId` | Wat het keuzedeel toevoegt | Objecttype |
|---|---|---|---|---|
| K0037 Farmaceutische Patientenzorg, periode 7 | `opleidingsprogramma-aanbod` | `null`, een eigen wortel | `groups` met de capaciteitsgroep van 24, en `maxStudentCount` | `Keuzedeel aanbod` |
| D1-K1, periode 7, locatie Utrecht | `onderwijseenheid-aanbod` | het keuzedeelaanbod | `locationId` en `period`, het venster van periode 7 | `Onderwijseenheid aanbod` |
| Het medicatieoverzicht opstellen | `leergelegenheid` | het eenheid-aanbod | dezelfde groep als het keuzedeelaanbod | `Leergelegenheid` |
| Zorg aan specifieke doelgroepen | `leergelegenheid` | het eenheid-aanbod | idem | `Leergelegenheid` |

`offeringType` kent geen eigen waarde voor een keuzedeelaanbod, en daarom draagt het hier `opleidingsprogramma-aanbod`, zoals het model `Keuzedeel aanbod` een specialisatie van `Opleidingsprogramma aanbod` maakt. W3 van IS-OA-04 en W2 hieronder vragen de eigen waarde.

#### onderwijsaanbod-zoekvraag-aanbieder, bij de onderwijscatalogus

![De dienst onderwijsaanbod-zoekvraag-aanbieder bij de onderwijscatalogus](img/dienst-onderwijscatalogus-onderwijsaanbod-zoekvraag-aanbieder.svg)

Deze dienst ontsluit het geplande aanbod dat de catalogus van het planningssysteem innam, doorzoekbaar op specificatie, locatie en periode ([ADR 0007](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/adr/0007-student-keuze-criteria-als-query-parameters-onderwijs-aanbod.md)), en meldt een aanbod dat vervalt.

##### O1 · `GET /onderwijsaanbod` · ophalen

| | |
|---|---|
| Query parameters | `specificatieId`, verplicht, meervoudig: de leden van de opgeloste bereiken. `locatieId`, optioneel, meervoudig. `periodeStart` en `periodeEind`, optioneel, datum. `status`, optioneel, standaard `gepland` |
| `200 OK` | `application/json`, de aanbodverwijzingen met hun kenmerken ([het bericht](#o1--get-onderwijsaanbod--ophalen)); een lege lijst als geen aanbod past |
| `400 Bad Request` | `specificatieId` ontbreekt (`parameterOntbreekt`), of `periodeStart` ligt na `periodeEind` (`parametersSluitenUit`) |
| Vergelijking | omvatting: het antwoord draagt het aanbod waarvan de periode binnen het venster valt, zodat de student het keuzedeel binnen zijn eigen periode afrondt |
| Idempotentie | alleen-lezen |
| Stand | voorstel: een nieuw pad bij de catalogus en een nieuw schema (W1, W4) |

**Bericht: het zoekresultaat**

Schema [offering-search-result.json](schemas/offering-search-result.json) · voorbeeldpayload [`is-kd-02-zoekresultaat.json`](voorbeeldpayloads/is-kd-02-zoekresultaat.json)

```mermaid
sequenceDiagram
    participant OC as Onderwijscatalogus
    participant SKS as Studentkeuzesysteem
    SKS->>OC: O1 GET /onderwijsaanbod?specificatieId=...&locatieId=...
    OC-->>SKS: 200 dit bericht
```

<!-- erd -->
```mermaid
erDiagram
    "Keuzedeel specificatie" }o--o{ "Keuzedeel aanbod" : "wordt aangeboden als"
    "Keuzedeel aanbod" {
        uuid offeringReferences_offeringId FK "1, verplicht"
    }
    "Keuzedeel specificatie" {
        object offeringReferences_specificationReference "0..1"
    }
    "Onderwijslocatie" {
        uuid offeringReferences_locationId FK "0..1"
    }
    "Planningsgroep" {
        array offeringReferences_groups "0..n"
    }
```

| Lijn | Betekenis |
|---|---|
| `}o--o{` | de twee hangen samen, met het opschrift erbij |
| `PK` en `FK` | de sleutel van het object, en een verwijzing naar een ander object |
| tekst achter een attribuut | de multipliciteit in dit bericht, en of het veld verplicht is |

<!-- /erd -->

| Veld | Nederlandse naam | Type | Kardinaliteit | Verplicht | Objecttype | Status |
|---|---|---|---|---|---|---|
| `offeringReferences[].offeringId`, `version` | `aanbodVerwijzingen[].aanbodId`, `versie` | uuid, semver | 1 | ja | `Keuzedeel aanbod` | voorstel (W1) |
| `offeringReferences[].specificationReference` | `aanbodVerwijzingen[].specificatieVerwijzing` | object: `specificationId` plus `version` | 0..1 | nee | `Keuzedeel specificatie` | voorstel (W1) |
| `offeringReferences[].status` | `aanbodVerwijzingen[].status` | enum: `inPlanning`, `gepland`, `nietRealiseerbaar`, `geannuleerd` | 1 | ja | de toestand van het aanbod | voorstel (W1) |
| `offeringReferences[].locationId` | `aanbodVerwijzingen[].locatieId` | uuid | 0..1 | nee | `Onderwijslocatie` | voorstel (W1) |
| `offeringReferences[].period` | `aanbodVerwijzingen[].periode` | object: `start` plus `end` | 0..1 | nee | de geldigheid van het aanbod | voorstel (W1) |
| `offeringReferences[].groups` | `aanbodVerwijzingen[].groepen` | array van `id`, `name`, `capacity` | 0..n | nee | `Planningsgroep`, met haar capaciteit | voorstel (W1) |

Het voorbeeld draagt de drie keuzedelen van de casus in periode 7 op de hoofdlocatie Utrecht. De capaciteit van K0262 en K0023 is illustratief en staat als uitvraag.

| Situatie | Code | Antwoord |
|---|---|---|
| Geen aanbod binnen locatie en periode | 200 | `{"offeringReferences": []}`; het inrichten meldt O8 van IS-KD-01 met `geenPassendAanbod`, en de uitkomst draagt die reden per specificatie |
| Een aanbod gaat naar `nietRealiseerbaar` of `geannuleerd` tijdens een open keuzemoment | 200 | O3 kondigt het aan, en het studentkeuzesysteem stelt de zoekvraag opnieuw |
| De regelset wijzigt locatie of periode | 200 | Het aanbod volgt de regelset niet: de regel kadert, het aanbod is de feitelijke bron. Lopen zij uiteen, dan draagt de uitkomst `buitenLocatieOfPeriode` |

##### O2 · `GET /onderwijsaanbod/{id}` · ophalen

| | |
|---|---|
| Query parameters | `versie`, optioneel, standaard de laatste |
| `200 OK` | `application/json`, het aanbod met zijn locatie ([het bericht](#o2--get-onderwijsaanbodid--ophalen)) |
| `404 Not Found` | onbekend aanbod-id: `onbekendeSleutel` |
| Idempotentie | alleen-lezen |
| Bedoeld voor | een afnemer die meer nodig heeft dan de verwijzing, zoals de naam van de locatie om aan de student te tonen |
| Stand | voorstel: een nieuw pad bij de catalogus, op het vastgelegde schema (W4) |

**Bericht: een keuzedeelaanbod**

Schema [education-offering.json](https://github.com/Npuls-OKx/Public/blob/dev/Informatie-en-gegevensmodellen/schemas/education-offering.json) · voorbeeldpayload [`is-kd-02-keuzedeelaanbod.json`](voorbeeldpayloads/is-kd-02-keuzedeelaanbod.json)

<!-- erd -->
```mermaid
erDiagram
    "Leergelegenheid" ||--o{ "Lesgelegenheid" : "bestaat uit"
    "Onderwijseenheid aanbod" ||--o{ "Leergelegenheid" : "bestaat uit"
    "Opleidingsprogramma aanbod" ||--o{ "Onderwijseenheid aanbod" : "bestaat uit"
    "Keuzedeel specificatie" }o--o{ "Keuzedeel aanbod" : "wordt aangeboden als"
    "Leergelegenheid" }o--o{ "Onderwijslocatie" : "wordt gegeven op"
    "Lesgelegenheid" }o--o{ "Onderwijslocatie" : "wordt gegeven op"
    "Onderwijseenheid aanbod" }o--o{ "Onderwijslocatie" : "wordt gegeven op"
    "Opleiding aanbod" }o--o{ "Onderwijslocatie" : "Wordt gegeven op"
    "Opleidingsprogramma aanbod" }o--o{ "Onderwijslocatie" : "wordt gegeven op"
    "Opleiding aanbod" ||--o{ "Opleidingsprogramma aanbod" : "Minimaal 1"
    "Plaatsingsgroep" ||--o{ "Planningsgroep" : "bestaat uit"
    "Keuzedeel aanbod" ||--|| "Opleidingsprogramma aanbod" : "is een"
    "Keuzedeel aanbod" {
        uuid id PK "1, verplicht"
        enum offeringType "1, verplicht"
        string name "1, 1, 0..1, 0..1, verplicht"
    }
    "Opleidingsprogramma aanbod" {
        enum offeringType "1, verplicht"
        array bottlenecks "0..n"
        string cohort FK "0..1"
        string executingTeamId FK "0..1"
        array groups FK "0..n"
        string id PK "1..1"
        string locationId FK "0..1"
        integer maxStudentCount "0..1"
        integer minStudentCount "0..1"
        string name "1..1"
        string parentOfferingId FK "1..1"
        object period "0..1"
        date period.start "0..1"
        enum status "1..1"
        string version "1..1"
    }
    "Keuzedeel specificatie" {
        object specificationReference "1, verplicht"
    }
    "Onderwijslocatie" {
        uuid locationId FK "0..1"
        array locations "0..n"
    }
    "Planningsgroep" {
        array groups "0..n"
    }
    "Opleiding aanbod" {
        array bottlenecks "0..n"
        string cohort FK "0..1"
        string executingTeamId FK "0..1"
        array groups FK "0..n"
        string id PK "1..1"
        string locationId FK "0..1"
        integer maxStudentCount "0..1"
        integer minStudentCount "0..1"
        string name "1..1"
        enum offeringType "1..1"
        string parentOfferingId FK "1..1"
        object period "0..1"
        enum status "1..1"
        string version "1..1"
    }
    "Onderwijseenheid aanbod" {
        array bottlenecks "0..n"
        string cohort FK "0..1"
        string executingTeamId FK "0..1"
        array groups FK "0..n"
        string id PK "1..1"
        string locationId FK "0..1"
        integer maxStudentCount "0..1"
        integer minStudentCount "0..1"
        string name "1..1"
        enum offeringType "1..1"
        string parentOfferingId FK "1..1"
        object period "0..1"
        enum status "1..1"
        string version "1..1"
    }
    "Leergelegenheid" {
        array bottlenecks "0..n"
        string cohort FK "0..1"
        string executingTeamId FK "0..1"
        array groups FK "0..n"
        string id PK "1..1"
        string locationId FK "0..1"
        integer maxStudentCount "0..1"
        integer minStudentCount "0..1"
        string name "1..1"
        enum offeringType "1..1"
        string parentOfferingId FK "1..1"
        object period "0..1"
        date period.start "0..1"
        enum status "1..1"
        string version "1..1"
    }
    "Organisatie-eenheid" { }
    "Plaatsingsgroep" {
        uuid groups[].id PK "0..n"
    }
    "Lesgelegenheid" { }
```

| Lijn | Betekenis |
|---|---|
| `\|\|--o{` | het eerste bestaat uit nul of meer van het tweede |
| `\|\|--\|\|` | het tweede is een soort van het eerste |
| `}o--o{` | de twee hangen samen, met het opschrift erbij |
| `PK` en `FK` | de sleutel van het object, en een verwijzing naar een ander object |
| tekst achter een attribuut | de multipliciteit in dit bericht, en of het veld verplicht is |

<!-- /erd -->

| Veld | Nederlandse naam | Type | Kardinaliteit | Verplicht | Objecttype | Status |
|---|---|---|---|---|---|---|
| `id`, `version` | `id`, `versie` | uuid, semver | 1 | ja | `Keuzedeel aanbod` | vastgelegd |
| `offeringType` | `aanbodType` | enum, hier `opleidingsprogramma-aanbod` | 1 | ja | `Keuzedeel aanbod` als specialisatie van `Opleidingsprogramma aanbod` | vastgelegd; een eigen waarde is voorstel (W2) |
| `parentOfferingId` | `bovenliggendAanbodId` | uuid of null | 1 | ja | `null`: een keuzedeelaanbod staat als eigen wortel | vastgelegd |
| `specificationReference` | `specificatieVerwijzing` | object | 1 | ja | `Keuzedeel specificatie` | vastgelegd |
| `name`, `status`, `cohort`, `period` | `naam`, `status`, `cohort`, `periode` | string, enum, string, object | 1, 1, 0..1, 0..1 | ja, ja, nee, nee | `Keuzedeel aanbod` | vastgelegd |
| `minStudentCount`, `maxStudentCount` | `minAantalStudenten`, `maxAantalStudenten` | integer | 0..1 | nee | de capaciteit van het aanbod | vastgelegd |
| `locationId` | `locatieId` | uuid | 0..1 | nee | `Onderwijslocatie` | vastgelegd |
| `groups` | `groepen` | array van `id`, `name`, `capacity` | 0..n | nee | `Planningsgroep` | vastgelegd |
| `locations[]` | `locaties[]` | array, de vorm van `location.json` | 0..n | nee | `Onderwijslocatie` | vastgelegd |

##### O3 · webhook `aanbod-gewijzigd` · melden

| | |
|---|---|
| Transport | HTTP POST naar de `callbackUrl` die het studentkeuzesysteem met O4 registreerde |
| Request body | [offering-status-changed.json](../interactieketen-onderwijsaanbod/schemas/offering-status-changed.json) uit de keten onderwijsaanbod ([het bericht](#o3--webhook-aanbod-gewijzigd--melden)) |
| `200 OK` | geen response body; het studentkeuzesysteem stelt de zoekvraag opnieuw met O1 |
| Idempotentie | op `eventId`, of op `offeringId` plus `newStatus` |
| Stand | voorstel: de meldingssoort `aanbod-gewijzigd` bij deze koppeling (W3); het schema hergebruikt het voorstel van [IS-OA-05](../interactieketen-onderwijsaanbod/is-oa-05.md) |

**Bericht: aanbod gewijzigd**

Schema [offering-status-changed.json](../interactieketen-onderwijsaanbod/schemas/offering-status-changed.json) · voorbeeldpayload [`is-kd-02-melding-aanbod-gewijzigd.json`](voorbeeldpayloads/is-kd-02-melding-aanbod-gewijzigd.json)

<!-- erd -->
```mermaid
erDiagram
    "Keuzedeel specificatie" }o--o{ "Keuzedeel aanbod" : "wordt aangeboden als"
    "Keuzedeel aanbod" {
        uuid offeringId FK "1, verplicht"
    }
    "Keuzedeel specificatie" {
        object specificationReference "1, verplicht"
    }
```

| Lijn | Betekenis |
|---|---|
| `}o--o{` | de twee hangen samen, met het opschrift erbij |
| `PK` en `FK` | de sleutel van het object, en een verwijzing naar een ander object |
| tekst achter een attribuut | de multipliciteit in dit bericht, en of het veld verplicht is |

<!-- /erd -->

| Veld | Nederlandse naam | Type | Kardinaliteit | Verplicht | Objecttype | Status |
|---|---|---|---|---|---|---|
| `offeringId`, `version` | `aanbodId`, `versie` | uuid, semver | 1 | ja | `Keuzedeel aanbod` | voorstel |
| `offeringType` | `aanbodType` | enum | 1 | ja | de laag die de melding betreft | voorstel |
| `specificationReference` | `specificatieVerwijzing` | object | 1 | ja | `Keuzedeel specificatie` | voorstel |
| `oldStatus`, `newStatus` | `oudeStatus`, `nieuweStatus` | enum | 1 | ja | de toestand van het aanbod | voorstel |
| `cohort`, `eventId` | `cohort`, `eventId` | string, uuid | 0..1 | nee | het cohort, en een kanaaleigenschap | voorstel |

In het voorbeeld vervalt het aanbod van K0023 in periode 7. Het studentkeuzesysteem stelt de zoekvraag opnieuw, en K0023 krijgt in de uitkomst reden `geenPassendAanbod` tot er nieuw aanbod is.

#### onderwijsaanbod-zoekvraag-afnemer, bij het studentkeuzesysteem

![De dienst onderwijsaanbod-zoekvraag-afnemer bij het studentkeuzesysteem](img/dienst-student-keuze-systeem-sks-onderwijsaanbod-zoekvraag-afnemer.svg)

Deze dienst drukt de leervraag in criteria uit, roept O1 en O2 aan bij de aanbieder hierboven, en host de `callbackUrl` voor O3. De parameters en de responses staan daar.

#### afleverabonnement-aanbieder, bij de onderwijscatalogus

![De dienst afleverabonnement-aanbieder bij de onderwijscatalogus](img/dienst-onderwijscatalogus-afleverabonnement-aanbieder.svg)

Deze dienst neemt het abonnement op de melding O3 aan, op hetzelfde pad als O9 van IS-KD-01.

##### O4 · `POST /abonnementen` · aanleveren

| | |
|---|---|
| Request body | [subscription.json](https://github.com/Npuls-OKx/Public/blob/dev/Informatie-en-gegevensmodellen/schemas/subscription.json): `callbackUrl` en de `events` |
| `201 Created` | het abonnement met zijn `id` |
| `400 Bad Request` | onbekende soort of een onbruikbare `callbackUrl` |
| Idempotentie | op `callbackUrl` plus soort |
| Stand | vastgelegd als pad; de soort `aanbod-gewijzigd` is voorstel (W3) |

Het bericht is dat van [IS-KD-01, O9](is-kd-01.md#o9--post-abonnementen--aanleveren), met `aanbod-gewijzigd` in `events` zodra W3 die soort toevoegt.

#### afleverabonnement-afnemer, bij het studentkeuzesysteem

![De dienst afleverabonnement-afnemer bij het studentkeuzesysteem](img/dienst-student-keuze-systeem-sks-afleverabonnement-afnemer.svg)

Deze dienst registreert de `callbackUrl` van het studentkeuzesysteem bij de catalogus met O4, en ontvangt daarna O3.

## 4. Werkbrieven: de issueset die hieruit volgt

Deze regels horen niet in de koppelvlakspecificatie zelf. Elk van hen wordt een issue in Npuls-OKx/Public of in meta, en blijft hier staan tot dat issue er is. Het nummer tussen haakjes is de werkbrief in PR 364.

| Nr | Wat erbij moet | In welk schema of document | Versie-impact |
|---|---|---|---|
| W1 | De aanbodverwijzing met status, locatie, periode en groepen, als antwoord van de zoekvraag (3) | `offering-search-result.json`; naast `offering-reference.json` van de keten onderwijsaanbod, dat alleen sleutel en versie draagt | Nieuw schema |
| W2 | Een eigen `offeringType` voor het keuzedeelaanbod, dezelfde vraag als W3 van [IS-OA-04](../interactieketen-onderwijsaanbod/is-oa-04.md) (7) | `education-offering.json` | MINOR; een consument die de enum streng valideert weigert de waarde tot hij de nieuwe versie overneemt |
| W3 | De meldingssoort `aanbod-gewijzigd` en het schema `offering-status-changed.json` op deze koppeling (12) | `subscription.json`, en het schema uit IS-OA-05 | MAJOR voor wie op de gesloten lijst `events` valideert |
| W4 | De paden `/onderwijsaanbod` en `/onderwijsaanbod/{id}` bij de catalogus, met `specificatieId`, `locatieId`, `periodeStart`, `periodeEind` en `status` als parameter | de componentpagina van de onderwijscatalogus | Nieuwe endpoints |

## 5. Wat open blijft

| Punt | Stand |
|---|---|
| Beeld F6-03 tekent het planningssysteem als bron van het kiesbare aanbod; deze keten de catalogus, na de terugvoer | Signalering voor de regeltabel, in [signaleringen.md](signaleringen.md) |
| Periode, locatie en het aantal plaatsen per keuzedeelaanbod | Uitvraag aan instellingen; de casus draagt K0037 uit IS-OA-04 en de rest illustratief |
| Een filter op overlap in plaats van omvatting op de periode | Uitvraag, met een eigen parameter als voorstel |
| Het moment waarop de locatie vaststaat: de ruimte komt vaak pas bij het roosteren, de keuze valt eerder | `locationId` is optioneel op het aanbod; het lokaal volgt in [IS-KD-07 en IS-KD-08](README.md#7-de-interactiespecificaties) |
| Paginering bij een landelijk assortiment | De zoekvraag levert een lijst zonder paginering, zoals de lijstopvragen in de keten onderwijsaanbod |
