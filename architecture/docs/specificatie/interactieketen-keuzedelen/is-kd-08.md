# IS-KD-08 Rooster en lesgroep naar het studentkeuzesysteem

| | |
|---|---|
| **Document doel** | Zet uiteen hoe het roostersysteem het rooster van een gekozen keuzedeel en de geroosterde verbintenis van een student aan het studentkeuzesysteem levert, ten behoeve van de bouw of de verificatie van een implementatie volgens deze specificatie |
| **Doelgroep** | De implementatiespecialist en de tester bij een instelling of een leverancier, en wie een profiel of consumer bouwt |
| **Dient als input voor** | De bouw van het koppelvlak, de testgevallen erbij, en de acceptatie van een opgeleverde koppeling |
| **Kaderstelling** | De [interactieketen keuzedelen](README.md), het [informatiemodel OKx](../../../model/informatiemodel/informatiemodel.md), beeld F6-14 en F6-15 van de [voorbeelduitwerking](../../../model/informatiemodel/leerroute-uitwerking-model-lr1-jochem.md#f6-14---roostersysteem-ontsluit-de-geroosterde-leergelegenheid-naar-het-studentkeuzesysteem), en het contract van [IS-SI-05](https://github.com/Npuls-OKx/meta/blob/c00187a8b97f6cbd20b5a9623a15244ad2ca3405/architecture/docs/specificatie/interactieketen-student-instroom/is-si-05.md) |
| **Inhoud** | Zes operaties, elk met een link naar het contract dat haar draagt, drie berichten met de keuzedeelpayload, en drie voorbeeldpayloads die valideren |
| **Status** | Voorstel: het contract staat in IS-SI-05 van de keten student-instroom ([PR 387](https://github.com/Npuls-OKx/meta/pull/387)), als voorstel |

De lading: het rooster van K0037 met les 1 op donderdagmiddag, en de verbintenis van Jochem op de leergelegenheid in de toestand `geroosterd`. De uuid's komen uit [casus.md](casus.md).

## 1. Interactie

| Bronsysteem | Doelsysteem | Koppeling | Beeld | Status | Applicatiedienst |
|---|---|---|---|---|---|
| Roostersysteem, bezitter van het rooster en de lesgroep | Student Keuze Systeem (SKS) | rooster naar SKS, twee lijnen op de hoofdplaat, zonder koppelingspecificatie | F6-14 en F6-15 | Voorstel | Het [roostersysteem](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/Applicatiecomponenten/roostersysteem.md) meldt en ontsluit; het [studentkeuzesysteem](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/Applicatiecomponenten/studentkeuzesysteem.md) haalt op |

![Beeld F6-14: de geroosterde leergelegenheid Het medicatieoverzicht opstellen, donderdagmiddag in de leerapotheek met docent 4711, naar het studentkeuzesysteem](../../../model/informatiemodel/img/regels/f6-14-roostersysteem-ontsluit-de-geroosterde-leergelegenheid-naar-het-studentkeuzesysteem.svg)

Het studentkeuzesysteem toont Jochem wanneer en waar zijn keuzedeel draait. Het rooster komt van het roostersysteem.

![Beeld F6-15: Jochems verbintenis op D1-K1 en op de leergelegenheid, met de lesgroep K0037-P7-A, naar het studentkeuzesysteem](../../../model/informatiemodel/img/regels/f6-15-roostersysteem-stuurt-jochems-verbintenis-en-lesgroep-naar-het-studentkeuzesysteem.svg)

De verbintenis op de leergelegenheid en de lesgroep ontstaan bij het roosteren. Het studentkeuzesysteem geeft ze door aan de leeromgeving in IS-KD-09.

Het rooster ontstaat in [F6-13](../../../model/informatiemodel/leerroute-uitwerking-model-lr1-jochem.md#f6-13---roosteraar-roostert-k0037-voor-jochem). De stromen staan op de [hoofdplaat van deze keten](img/hoofdplaat-keuzedelen.svg) als IS-KD-08.

| Applicatiecomponent | Functie in deze interactie |
|---|---|
| Roostersysteem | Meldt het vastgestelde rooster en de geroosterde verbintenis, en ontsluit beide |
| Student Keuze Systeem (SKS) | Legt zijn afleveradres vast, haalt het rooster en de verbintenis op, en toont ze aan de student |

| Product van de solutionlaag | Waar het staat |
|---|---|
| Interactie | Deze tabel en de [hoofdplaat](img/hoofdplaat-keuzedelen.svg) |
| Applicatiecomponenten | [roostersysteem](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/Applicatiecomponenten/roostersysteem.md) en [studentkeuzesysteem](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/Applicatiecomponenten/studentkeuzesysteem.md) in Public |
| Interactiepatroon | [event notification](https://github.com/Npuls-OKx/Public/blob/d0c20d99b110b29ccf6b0e50109f7d54ffd88d7a/Koppelvlakspecificaties/Interactiepatronen/event-notification.md) voor O3 en O5, [request-reply](https://github.com/Npuls-OKx/Public/blob/d0c20d99b110b29ccf6b0e50109f7d54ffd88d7a/Koppelvlakspecificaties/Interactiepatronen/request-reply.md) voor O1, O2 en O4, [subscription registration](https://github.com/Npuls-OKx/Public/blob/d0c20d99b110b29ccf6b0e50109f7d54ffd88d7a/Koppelvlakspecificaties/Interactiepatronen/subscription-registration.md) voor O6 |
| Koppelvlakdiensten | [Hoofdstuk 2](#2-interactiespecificatie), en de [dienstenmatrix](README.md#4-koppelvlakdiensten) van de keten |
| Operaties | [Hoofdstuk 3](#3-operaties-en-berichtspecificatie), per dienst, met de link naar het contract |
| JSON-schema's | Per bericht, met de voorbeeldpayload in [voorbeeldpayloads/](voorbeeldpayloads/is-kd-08.payloads.json) |
| Logisch gegevensmodel | De ERD per bericht, naast het [logisch gegevensmodel](https://github.com/Npuls-OKx/Public/blob/dev/Informatie-en-gegevensmodellen/logisch-gegevensmodel.md) in Public |
| Uitgangspunten en auth-standaard | [Uitgangspunten](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/uitgangspunten.md) en [auth-standaard](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/auth-standaard.md), met wat hier geldt in [README hoofdstuk 5](README.md#5-afspraken-die-elke-dienst-nakomt) |
| Architectuurbesluiten | [ADR 0008](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/adr/0008-scope-planning-eerst-intra-instelling.md), [ADR 0018](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/adr/0018-enterprise-messaging-patronen-voor-betrouwbare-koppelvlakken.md) |

## 2. Interactiespecificatie

![De koppelvlakdiensten over deze koppeling, de aanbiedersdiensten links en de afnemersdiensten rechts](img/diensten-is-kd-08.svg)

Het roostersysteem biedt elke dienst aan en het studentkeuzesysteem neemt af, zoals in IS-SI-05.

```mermaid
sequenceDiagram
    autonumber
    participant RS as Roostersysteem
    participant SKS as Studentkeuzesysteem

    SKS->>RS: O6 [POST /abonnementen]* rooster-vastgesteld, verbintenis-geroosterd
    RS-->>SKS: 201 abonnement-id
    RS-)SKS: O3 [rooster-vastgesteld]* K0037, periode 7
    SKS->>RS: O1 [GET /geroosterd-aanbod]* aanbod K0037
    RS-->>SKS: 200 rooster met de lessen
    RS-)SKS: O5 [verbintenis-geroosterd]*
    SKS->>RS: O4 [GET /verbintenissen]*
    RS-->>SKS: 200 verbintenis op de leergelegenheid
```

## 3. Operaties en berichtspecificatie

Elke operatie hier voert het contract van [IS-SI-05](https://github.com/Npuls-OKx/meta/blob/c00187a8b97f6cbd20b5a9623a15244ad2ca3405/architecture/docs/specificatie/interactieketen-student-instroom/is-si-05.md) uit, met de nummers van dat contract. Het roostersysteem bouwt `/verbintenissen` voor de verbintenissen die bij het roosteren ontstaan, zoals in IS-SI-05. De foutafhandeling staat daar, de objecttypen in het [informatiemodel](../../../model/informatiemodel/informatiemodel.md).

#### geroosterd-onderwijsaanbod-aanbieder, bij het roostersysteem

![De dienst geroosterd-onderwijsaanbod-aanbieder bij het roostersysteem](img/dienst-roostersysteem-geroosterd-onderwijsaanbod-aanbieder.svg)

| Id | Operatie | Contract | Wat het keuzedeel toevoegt |
|---|---|---|---|
| O1 | `GET /geroosterd-aanbod` · ophalen | [IS-SI-05, O1](https://github.com/Npuls-OKx/meta/blob/c00187a8b97f6cbd20b5a9623a15244ad2ca3405/architecture/docs/specificatie/interactieketen-student-instroom/is-si-05.md#o1--get-geroosterd-aanbod--ophalen) | Het rooster op het keuzedeelaanbod K0037 |
| O2 | `GET /geroosterd-aanbod/{id}` · ophalen | [IS-SI-05, O2](https://github.com/Npuls-OKx/meta/blob/c00187a8b97f6cbd20b5a9623a15244ad2ca3405/architecture/docs/specificatie/interactieketen-student-instroom/is-si-05.md#o2--get-geroosterd-aanbodid--ophalen) | niets |
| O3 | webhook `rooster-vastgesteld` · melden | [IS-SI-05, O3](https://github.com/Npuls-OKx/meta/blob/c00187a8b97f6cbd20b5a9623a15244ad2ca3405/architecture/docs/specificatie/interactieketen-student-instroom/is-si-05.md#o3--webhook-rooster-vastgesteld--melden) | `programmeOfferingId` wijst het keuzedeelaanbod aan |

**Bericht: rooster vastgesteld**

Schema `schedule-notification.json` uit de keten student-instroom ([vastgepind](https://github.com/Npuls-OKx/meta/blob/c00187a8b97f6cbd20b5a9623a15244ad2ca3405/architecture/docs/specificatie/interactieketen-student-instroom/schemas/schedule-notification.json)) · voorbeeldpayload [`is-kd-08-rooster-vastgesteld.json`](voorbeeldpayloads/is-kd-08-rooster-vastgesteld.json)

<!-- erd -->
```mermaid
erDiagram
    "Keuzedeel aanbod" {
        uuid programmeOfferingId FK "1, verplicht"
    }
```

<!-- /erd -->

| Veld | Nederlandse naam | Type | Kardinaliteit | Verplicht | Objecttype | Status |
|---|---|---|---|---|---|---|
| `eventId`, `eventType`, `occurredAt` | `eventId`, `soort`, `tijdstip` | uuid, enum, date-time | 1 | ja | kanaaleigenschappen | voorstel |
| `programmeOfferingId` | `opleidingsprogrammaAanbodId` | uuid | 1 | ja | `Keuzedeel aanbod` | voorstel |
| `period` | `periode` | object | 0..1 | nee | periode 7 | voorstel |

**Bericht: het rooster van het keuzedeel**

Schema `timetable.json` uit de keten student-instroom ([vastgepind](https://github.com/Npuls-OKx/meta/blob/c00187a8b97f6cbd20b5a9623a15244ad2ca3405/architecture/docs/specificatie/interactieketen-student-instroom/schemas/timetable.json)) · voorbeeldpayload [`is-kd-08-rooster.json`](voorbeeldpayloads/is-kd-08-rooster.json)

<!-- erd -->
```mermaid
erDiagram
    "Leergelegenheid" ||--o{ "Lesgelegenheid" : "bestaat uit"
    "Onderwijseenheid aanbod" ||--o{ "Leergelegenheid" : "bestaat uit"
    "Leergelegenheid" }o--o{ "Onderwijslocatie" : "wordt gegeven op"
    "Lesgelegenheid" }o--o{ "Onderwijslocatie" : "wordt gegeven op"
    "Onderwijseenheid aanbod" }o--o{ "Onderwijslocatie" : "wordt gegeven op"
    "Keuzedeel aanbod" {
        uuid programmeOfferingId FK "1, verplicht"
    }
    "Leergelegenheid" {
        array learningOpportunities "1..n, verplicht"
    }
    "Onderwijseenheid aanbod" {
        array learningOpportunities "1..n, verplicht"
    }
    "Lesgelegenheid" {
        array sessions "1..n, verplicht"
    }
    "Lesgroep" {
        array sessions "1..n, verplicht"
    }
    "Onderwijslocatie" {
        array sessions "1..n, verplicht"
        array locations "0..n"
    }
    "Medewerker" {
        array sessions "1..n, verplicht"
        array locations "0..n"
    }
```

| Lijn | Betekenis |
|---|---|
| `\|\|--o{` | het eerste bestaat uit nul of meer van het tweede |
| `}o--o{` | de twee hangen samen, met het opschrift erbij |
| `PK` en `FK` | de sleutel van het object, en een verwijzing naar een ander object |
| tekst achter een attribuut | de multipliciteit in dit bericht, en of het veld verplicht is |

<!-- /erd -->

| Veld | Nederlandse naam | Type | Kardinaliteit | Verplicht | Objecttype | Status |
|---|---|---|---|---|---|---|
| `programmeOfferingId`, `programmeOfferingVersion` | `opleidingsprogrammaAanbodId`, `-Versie` | uuid, semver | 1 | ja | `Keuzedeel aanbod` | voorstel |
| `period`, `determinedAt` | `periode`, `vastgesteldOp` | object, date-time | 1 | ja | het rooster | voorstel |
| `learningOpportunities[]` | `leergelegenheden[]` | array van `id`, `courseOfferingId`, `name`, `status` | 1..n | ja | `Leergelegenheid`, onder `Onderwijseenheid aanbod` | voorstel |
| `sessions[]` | `lessen[]` | array van `id`, `learningOpportunityId`, `groupId`, `groupType`, `start`, `end`, `locationId`, `staffIds` | 1..n | ja | `Lesgelegenheid`, met `Lesgroep`, `Onderwijslocatie` en `Medewerker` | voorstel |
| `locations[]`, `staff[]` | `locaties[]`, `medewerkers[]` | array | 0..n | nee | `Onderwijslocatie`, `Medewerker` | voorstel |

#### geroosterd-onderwijsaanbod-afnemer, bij het studentkeuzesysteem

![De dienst geroosterd-onderwijsaanbod-afnemer bij het studentkeuzesysteem](img/dienst-student-keuze-systeem-sks-geroosterd-onderwijsaanbod-afnemer.svg)

Deze dienst host de `callbackUrl` voor O3 en roept O1 en O2 aan.

#### verbintenistoestand-aanbieder, bij het roostersysteem

![De dienst verbintenistoestand-aanbieder bij het roostersysteem](img/dienst-roostersysteem-verbintenistoestand-aanbieder.svg)

| Id | Operatie | Contract | Wat het keuzedeel toevoegt |
|---|---|---|---|
| O4 | `GET /verbintenissen` · ophalen | [IS-SI-05, O4](https://github.com/Npuls-OKx/meta/blob/c00187a8b97f6cbd20b5a9623a15244ad2ca3405/architecture/docs/specificatie/interactieketen-student-instroom/is-si-05.md#o4--get-verbintenissen--ophalen) | De verbintenis van Jochem op de leergelegenheid van K0037 |
| O5 | webhook `verbintenis-geroosterd` · melden | [IS-SI-05, O5](https://github.com/Npuls-OKx/meta/blob/c00187a8b97f6cbd20b5a9623a15244ad2ca3405/architecture/docs/specificatie/interactieketen-student-instroom/is-si-05.md#o5--webhook-verbintenis-geroosterd--melden) | niets |

**Bericht: de geroosterde verbintenis**

Schema `scheduled-enrolment.json` uit de keten student-instroom ([vastgepind](https://github.com/Npuls-OKx/meta/blob/c00187a8b97f6cbd20b5a9623a15244ad2ca3405/architecture/docs/specificatie/interactieketen-student-instroom/schemas/scheduled-enrolment.json)) · voorbeeldpayload [`is-kd-08-verbintenis-geroosterd.json`](voorbeeldpayloads/is-kd-08-verbintenis-geroosterd.json)

<!-- erd -->
```mermaid
erDiagram
    "Leergelegenheid" ||--o{ "Lesgelegenheid" : "bestaat uit"
    "Leergelegenheid verbintenis" ||--o{ "Lesgelegenheid verbintenis" : "bestaat uit"
    "Onderwijseenheid aanbod verbintenis" ||--o{ "Leergelegenheid verbintenis" : "bestaat uit"
    "Leergelegenheid" }o--o{ "Leergelegenheid verbintenis" : "hangt samen met"
    "Lesgelegenheid" }o--o{ "Lesgelegenheid verbintenis" : "hangt samen met"
    "Plaatsingsgroep" }o--o{ "Leergelegenheid verbintenis" : "hangt samen met"
    "Plaatsingsgroep" }o--o{ "Lesgelegenheid verbintenis" : "hangt samen met"
    "Plaatsingsgroep" }o--o{ "Onderwijseenheid aanbod verbintenis" : "hangt samen met"
    "Plaatsingsgroep" ||--o{ "Planningsgroep" : "bestaat uit"
    "Leergelegenheid verbintenis" {
        uuid id PK "1, verplicht"
    }
    "Onderwijseenheid aanbod verbintenis" {
        uuid parentAssociationId FK "0..1"
    }
    "Student" {
        uuid studentId FK "1, verplicht"
    }
    "Leergelegenheid" {
        uuid studentId FK "1, verplicht"
    }
    "Plaatsingsgroep" {
        array placementGroupIds FK "0..n"
    }
    "Lesgelegenheid verbintenis" { }
    "Lesgelegenheid" { }
    "Planningsgroep" { }
```

| Lijn | Betekenis |
|---|---|
| `\|\|--o{` | het eerste bestaat uit nul of meer van het tweede |
| `}o--o{` | de twee hangen samen, met het opschrift erbij |
| `PK` en `FK` | de sleutel van het object, en een verwijzing naar een ander object |
| tekst achter een attribuut | de multipliciteit in dit bericht, en of het veld verplicht is |

<!-- /erd -->

| Veld | Nederlandse naam | Type | Kardinaliteit | Verplicht | Objecttype | Status |
|---|---|---|---|---|---|---|
| `id`, `level` | `id`, `niveau` | uuid, enum, hier `leergelegenheid` | 1 | ja | `Leergelegenheid verbintenis` | voorstel |
| `parentAssociationId` | `bovenliggendVerbintenisId` | uuid | 0..1 | nee | `Onderwijseenheid aanbod verbintenis` | voorstel |
| `state`, `stateChangedAt` | `toestand`, `toestandGewijzigdOp` | enum, hier `geroosterd`, date-time | 1 | ja | de toestand van de verbintenis; een afgeleide stand, zie S37 | voorstel |
| `studentId`, `offeringId` | `studentId`, `aanbodId` | uuid | 1 | ja | `Student`, `Leergelegenheid` | voorstel |
| `placementGroupIds` | `plaatsingsgroepIds` | array van uuid | 0..n | nee | `Plaatsingsgroep` | voorstel; de lesgroep heeft geen veld, zie W1 |
| `temporary` | `voorlopig` | boolean | 0..1 | nee | de verbintenis | voorstel |

#### verbintenistoestand-afnemer, bij het studentkeuzesysteem

![De dienst verbintenistoestand-afnemer bij het studentkeuzesysteem](img/dienst-student-keuze-systeem-sks-verbintenistoestand-afnemer.svg)

Deze dienst host de `callbackUrl` voor O5 en roept O4 aan.

#### afleverabonnement-aanbieder, bij het roostersysteem

![De dienst afleverabonnement-aanbieder bij het roostersysteem](img/dienst-roostersysteem-afleverabonnement-aanbieder.svg)

| Id | Operatie | Contract | Wat het keuzedeel toevoegt |
|---|---|---|---|
| O6 | `POST /abonnementen` · aanleveren | [IS-SI-05, O6](https://github.com/Npuls-OKx/meta/blob/c00187a8b97f6cbd20b5a9623a15244ad2ca3405/architecture/docs/specificatie/interactieketen-student-instroom/is-si-05.md#o6--post-abonnementen--aanleveren) | niets |

#### afleverabonnement-afnemer, bij het studentkeuzesysteem

![De dienst afleverabonnement-afnemer bij het studentkeuzesysteem](img/dienst-student-keuze-systeem-sks-afleverabonnement-afnemer.svg)

Deze dienst registreert de `callbackUrl` van het studentkeuzesysteem met O6.

## 4. Werkbrieven: de issueset die hieruit volgt

| Nr | Wat erbij moet | In welk schema of document | Versie-impact |
|---|---|---|---|
| W1 | Een veld voor de lesgroep op de geroosterde verbintenis, naast `placementGroupIds`; beeld F6-15 levert verbintenis en lesgroep samen | `scheduled-enrolment.json` | Optioneel additief |

## 5. Wat open blijft

| Punt | Stand |
|---|---|
| Waarom het rooster langs het studentkeuzesysteem naar de leeromgeving gaat, waar IS-SI-06 de kernregistratie de verbintenis aan de leeromgeving laat leveren | S34 in [signaleringen.md](signaleringen.md) |
