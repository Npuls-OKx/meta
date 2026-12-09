# IS-KD-09 Verbintenis en lesgroep naar het leermanagementsysteem

| | |
|---|---|
| **Document doel** | Zet uiteen hoe het studentkeuzesysteem de verbintenissen van een student op een gekozen keuzedeel en zijn lesgroep aan het leermanagementsysteem levert, ten behoeve van de bouw of de verificatie van een implementatie volgens deze specificatie |
| **Doelgroep** | De implementatiespecialist en de tester bij een instelling of een leverancier, en wie een profiel of consumer bouwt |
| **Dient als input voor** | De bouw van het koppelvlak, de testgevallen erbij, en de acceptatie van een opgeleverde koppeling |
| **Kaderstelling** | De [interactieketen keuzedelen](README.md), het [informatiemodel OKx](../../../model/informatiemodel/informatiemodel.md), beeld F6-16 van de [voorbeelduitwerking](../../../model/informatiemodel/leerroute-uitwerking-model-lr1-jochem.md#f6-16---studentkeuzesysteem-stuurt-verbintenis-en-lesgroep-naar-het-lms), en het contract van [IS-SI-06](https://github.com/Npuls-OKx/meta/blob/c00187a8b97f6cbd20b5a9623a15244ad2ca3405/architecture/docs/specificatie/interactieketen-student-instroom/is-si-06.md) |
| **Inhoud** | Vijf operaties, elk met een link naar het contract dat haar draagt, twee berichten met de keuzedeelpayload, en twee voorbeeldpayloads die valideren |
| **Status** | Voorstel: het studentkeuzesysteem claimt verbintenistoestand-aanbieder en plaatsingsgroep-aanbieder op het contract van IS-SI-06 van de keten student-instroom ([PR 387](https://github.com/Npuls-OKx/meta/pull/387)), waar de kernregistratie dezelfde diensten aan de leeromgeving levert |

De lading: Jochem als student, zijn verbintenissen op de eenheid D1-K1 en op de leergelegenheid, en de lesgroep K0037-P7-A, zodat de leeromgeving het keuzedeel voor hem inricht. De uuid's komen uit [casus.md](casus.md).

## 1. Interactie

| Bronsysteem | Doelsysteem | Koppeling | Beeld | Status | Applicatiedienst |
|---|---|---|---|---|---|
| Student Keuze Systeem (SKS) | Leer management systeem (LMS) | SKS naar LMS, op de hoofdplaat met het opschrift Opleidingsprogramma-, onderwijseenheid verbintenis, planningsgroep, zonder koppelingspecificatie | F6-16 | Voorstel | Het [studentkeuzesysteem](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/Applicatiecomponenten/studentkeuzesysteem.md) meldt en ontsluit; het [leermanagementsysteem](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/Applicatiecomponenten/leermanagementsysteem.md) haalt op en richt in |

![Beeld F6-16: Jochem, zijn verbintenis op D1-K1 en op de leergelegenheid, en de lesgroep K0037-P7-A, van het studentkeuzesysteem naar het leermanagementsysteem](../../../model/informatiemodel/img/regels/f6-16-studentkeuzesysteem-stuurt-verbintenis-en-lesgroep-naar-het-lms.svg)

De leeromgeving weet daarmee wie zij in het keuzedeel verwacht, en in welke groep. Het studentkeuzesysteem geeft door wat het in IS-KD-05 en IS-KD-08 ontving.

De verbintenissen ontstaan in [F6-09](../../../model/informatiemodel/leerroute-uitwerking-model-lr1-jochem.md#f6-09---studentadministratie-schrijft-jochem-in-op-het-keuzedeel) en [F6-13](../../../model/informatiemodel/leerroute-uitwerking-model-lr1-jochem.md#f6-13---roosteraar-roostert-k0037-voor-jochem). De stroom staat op de [hoofdplaat van deze keten](img/hoofdplaat-keuzedelen.svg) als IS-KD-09.

| Applicatiecomponent | Functie in deze interactie |
|---|---|
| Student Keuze Systeem (SKS) | Meldt een gewijzigde verbintenis of lesgroep, en ontsluit beide per aanbod |
| Leer management systeem (LMS) | Legt zijn afleveradres vast, haalt verbintenissen en lesgroep op, en richt het keuzedeel in |

| Product van de solutionlaag | Waar het staat |
|---|---|
| Interactie | Deze tabel en de [hoofdplaat](img/hoofdplaat-keuzedelen.svg) |
| Applicatiecomponenten | [studentkeuzesysteem](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/Applicatiecomponenten/studentkeuzesysteem.md) en [leermanagementsysteem](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/Applicatiecomponenten/leermanagementsysteem.md) in Public |
| Interactiepatroon | [event notification](https://github.com/Npuls-OKx/Public/blob/d0c20d99b110b29ccf6b0e50109f7d54ffd88d7a/Koppelvlakspecificaties/Interactiepatronen/event-notification.md) voor O2 en O4, [request-reply](https://github.com/Npuls-OKx/Public/blob/d0c20d99b110b29ccf6b0e50109f7d54ffd88d7a/Koppelvlakspecificaties/Interactiepatronen/request-reply.md) voor O1 en O3, [subscription registration](https://github.com/Npuls-OKx/Public/blob/d0c20d99b110b29ccf6b0e50109f7d54ffd88d7a/Koppelvlakspecificaties/Interactiepatronen/subscription-registration.md) voor O5 |
| Koppelvlakdiensten | [Hoofdstuk 2](#2-interactiespecificatie), en de [dienstenmatrix](README.md#4-koppelvlakdiensten) van de keten |
| Operaties | [Hoofdstuk 3](#3-operaties-en-berichtspecificatie), per dienst, met de link naar het contract |
| JSON-schema's | Per bericht, met de voorbeeldpayload in [voorbeeldpayloads/](voorbeeldpayloads/is-kd-09.payloads.json) |
| Logisch gegevensmodel | De ERD per bericht, naast het [logisch gegevensmodel](https://github.com/Npuls-OKx/Public/blob/dev/Informatie-en-gegevensmodellen/logisch-gegevensmodel.md) in Public |
| Uitgangspunten en auth-standaard | [Uitgangspunten](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/uitgangspunten.md) en [auth-standaard](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/auth-standaard.md), met wat hier geldt in [README hoofdstuk 5](README.md#5-afspraken-die-elke-dienst-nakomt) |
| Architectuurbesluiten | [ADR 0009](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/adr/0009-sks-svs-rollenverdeling-keuze-vs-resultaat-voortgang.md), [ADR 0018](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/adr/0018-enterprise-messaging-patronen-voor-betrouwbare-koppelvlakken.md) |

## 2. Interactiespecificatie

![De koppelvlakdiensten over deze koppeling, de aanbiedersdiensten links en de afnemersdiensten rechts](img/diensten-is-kd-09.svg)

Het studentkeuzesysteem biedt elke dienst aan en de leeromgeving neemt af. Het contract is dat van IS-SI-06, met het studentkeuzesysteem als bezitter in plaats van de kernregistratie.

```mermaid
sequenceDiagram
    autonumber
    participant SKS as Studentkeuzesysteem
    participant LMS as Leeromgeving

    LMS->>SKS: O5 [POST /abonnementen]* verbintenistoestand-gewijzigd, plaatsingsgroep-gewijzigd
    SKS-->>LMS: 201 abonnement-id
    SKS-)LMS: O2 [verbintenistoestand-gewijzigd]*
    LMS->>SKS: O1 [GET /verbintenissen]* aanbod K0037
    SKS-->>LMS: 200 verbintenissen op D1-K1 en de leergelegenheid
    SKS-)LMS: O4 [plaatsingsgroep-gewijzigd]*
    LMS->>SKS: O3 [GET /plaatsingsgroepen]*
    SKS-->>LMS: 200 lesgroep K0037-P7-A
```

## 3. Operaties en berichtspecificatie

Elke operatie hier voert het contract van [IS-SI-06](https://github.com/Npuls-OKx/meta/blob/c00187a8b97f6cbd20b5a9623a15244ad2ca3405/architecture/docs/specificatie/interactieketen-student-instroom/is-si-06.md) uit, met de nummers van dat contract. Een leverancier bouwt `/verbintenissen` en `/plaatsingsgroepen` per bezitter. De foutafhandeling staat daar, de objecttypen in het [informatiemodel](../../../model/informatiemodel/informatiemodel.md).

#### verbintenistoestand-aanbieder, bij het studentkeuzesysteem

![De dienst verbintenistoestand-aanbieder bij het studentkeuzesysteem](img/dienst-student-keuze-systeem-sks-verbintenistoestand-aanbieder.svg)

| Id | Operatie | Contract | Wat het keuzedeel toevoegt |
|---|---|---|---|
| O1 | `GET /verbintenissen` · ophalen | [IS-SI-06, O1](https://github.com/Npuls-OKx/meta/blob/c00187a8b97f6cbd20b5a9623a15244ad2ca3405/architecture/docs/specificatie/interactieketen-student-instroom/is-si-06.md#o1--get-verbintenissen--ophalen) | `aanbodId` wijst het keuzedeelaanbod aan; het antwoord draagt de verbintenis op de eenheid en op de leergelegenheid |
| O2 | webhook `verbintenistoestand-gewijzigd` · melden | [IS-SI-06, O2](https://github.com/Npuls-OKx/meta/blob/c00187a8b97f6cbd20b5a9623a15244ad2ca3405/architecture/docs/specificatie/interactieketen-student-instroom/is-si-06.md#o2--webhook-verbintenistoestand-gewijzigd--melden) | niets |

**Bericht: de verbintenissen voor de leeromgeving**

Schema `offering-association.json` uit de keten student-instroom ([vastgepind](https://github.com/Npuls-OKx/meta/blob/c00187a8b97f6cbd20b5a9623a15244ad2ca3405/architecture/docs/specificatie/interactieketen-student-instroom/schemas/offering-association.json)) · voorbeeldpayload [`is-kd-09-verbintenissen.json`](voorbeeldpayloads/is-kd-09-verbintenissen.json)

<!-- erd -->
```mermaid
erDiagram
    "Leergelegenheid" ||--o{ "Lesgelegenheid" : "bestaat uit"
    "Leergelegenheid verbintenis" ||--o{ "Lesgelegenheid verbintenis" : "bestaat uit"
    "Onderwijseenheid aanbod" ||--o{ "Leergelegenheid" : "bestaat uit"
    "Onderwijseenheid aanbod verbintenis" ||--o{ "Leergelegenheid verbintenis" : "bestaat uit"
    "Leergelegenheid" }o--o{ "Leergelegenheid verbintenis" : "hangt samen met"
    "Leergelegenheid verbintenis" }o--o{ "Lesgroep" : "Groepeert tot"
    "Lesgelegenheid" }o--o{ "Lesgelegenheid verbintenis" : "hangt samen met"
    "Onderwijseenheid aanbod" }o--o{ "Onderwijseenheid aanbod verbintenis" : "hangt samen met"
    "Keuzedeel aanbod" {
        uuid programmeOfferingId FK "1, verplicht"
    }
    "Student" {
        array students "1..n, verplicht"
    }
    "Onderwijseenheid aanbod verbintenis" {
        uuid associations_id PK "1, verplicht"
    }
    "Leergelegenheid verbintenis" {
        uuid associations_id PK "1, verplicht"
    }
    "Onderwijseenheid aanbod" {
        uuid associations_parentAssociationId FK "0..1, 1"
    }
    "Leergelegenheid" {
        uuid associations_parentAssociationId FK "0..1, 1"
    }
    "Lesgroep" {
        array associations_placementGroupIds FK "0..n"
    }
    "Lesgelegenheid verbintenis" { }
    "Lesgelegenheid" { }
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
| `students[]` | `studenten[]` | array | 1..n | ja | `Student` | voorstel |
| `associations[].id`, `associationType` | `verbintenissen[].id`, `verbintenisType` | uuid, enum | 1 | ja | `Onderwijseenheid aanbod verbintenis`, `Leergelegenheid verbintenis` | voorstel |
| `associations[].parentAssociationId`, `offeringId` | `bovenliggendVerbintenisId`, `aanbodId` | uuid | 0..1, 1 | nee, ja | `Onderwijseenheid aanbod`, `Leergelegenheid` | voorstel |
| `associations[].state`, `stateChangedAt` | `toestand`, `toestandGewijzigdOp` | enum, hier `ingeschreven`, date-time | 1 | ja | de toestand; `geroosterd` kent deze lijst niet | voorstel; zie W1 |
| `associations[].placementGroupIds` | `plaatsingsgroepIds` | array van uuid | 0..n | nee | `Lesgroep`, in een veld voor een plaatsingsgroep | voorstel; zie W2 |

#### verbintenistoestand-afnemer, bij het leermanagementsysteem

![De dienst verbintenistoestand-afnemer bij het leermanagementsysteem](img/dienst-leer-management-systeem-lms-verbintenistoestand-afnemer.svg)

Deze dienst host de `callbackUrl` voor O2 en roept O1 aan.

#### plaatsingsgroep-aanbieder, bij het studentkeuzesysteem

![De dienst plaatsingsgroep-aanbieder bij het studentkeuzesysteem](img/dienst-student-keuze-systeem-sks-plaatsingsgroep-aanbieder.svg)

| Id | Operatie | Contract | Wat het keuzedeel toevoegt |
|---|---|---|---|
| O3 | `GET /plaatsingsgroepen` · ophalen | [IS-SI-06, O3](https://github.com/Npuls-OKx/meta/blob/c00187a8b97f6cbd20b5a9623a15244ad2ca3405/architecture/docs/specificatie/interactieketen-student-instroom/is-si-06.md#o3--get-plaatsingsgroepen--ophalen) | De lesgroep K0037-P7-A op de leergelegenheid |
| O4 | webhook `plaatsingsgroep-gewijzigd` · melden | [IS-SI-06, O4](https://github.com/Npuls-OKx/meta/blob/c00187a8b97f6cbd20b5a9623a15244ad2ca3405/architecture/docs/specificatie/interactieketen-student-instroom/is-si-06.md#o4--webhook-plaatsingsgroep-gewijzigd--melden) | niets |

**Bericht: de lesgroep**

Schema `placement-group.json` uit de keten student-instroom ([vastgepind](https://github.com/Npuls-OKx/meta/blob/c00187a8b97f6cbd20b5a9623a15244ad2ca3405/architecture/docs/specificatie/interactieketen-student-instroom/schemas/placement-group.json)) · voorbeeldpayload [`is-kd-09-lesgroep.json`](voorbeeldpayloads/is-kd-09-lesgroep.json)

<!-- erd -->
```mermaid
erDiagram
    "Leergelegenheid" ||--o{ "Lesgelegenheid" : "bestaat uit"
    "Leergelegenheid verbintenis" ||--o{ "Lesgelegenheid verbintenis" : "bestaat uit"
    "Leergelegenheid" }o--o{ "Leergelegenheid verbintenis" : "hangt samen met"
    "Leergelegenheid verbintenis" }o--o{ "Lesgroep" : "Groepeert tot"
    "Lesgelegenheid" }o--o{ "Lesgelegenheid verbintenis" : "hangt samen met"
    "Lesgroep" {
        uuid id PK "1, verplicht"
        integer memberCount "0..1"
    }
    "Leergelegenheid" {
        uuid offeringId FK "1, verplicht"
    }
    "Student" {
        array members "1..n, verplicht"
    }
    "Leergelegenheid verbintenis" {
        array members "1..n, verplicht"
    }
    "Lesgelegenheid" { }
    "Lesgelegenheid verbintenis" { }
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
| `id`, `name` | `id`, `naam` | uuid, string | 1 | ja | `Lesgroep` | voorstel; zie W2 |
| `offeringId`, `offeringVersion` | `aanbodId`, `aanbodVersie` | uuid, semver | 1 | ja | `Leergelegenheid` | voorstel |
| `memberCount` | `aantalLeden` | integer, hier 18 | 0..1 | nee | `Lesgroep` | voorstel |
| `members[]` | `leden[]` | array van `studentId`, `associationId`, `placedOn` | 1..n | ja | `Student`, `Leergelegenheid verbintenis` | voorstel |

De lijstopvraag levert dit bericht in de omhulling `placementGroups` van IS-SI-03; het voorbeeld toont de groep zelf.

#### plaatsingsgroep-afnemer, bij het leermanagementsysteem

![De dienst plaatsingsgroep-afnemer bij het leermanagementsysteem](img/dienst-leer-management-systeem-lms-plaatsingsgroep-afnemer.svg)

Deze dienst host de `callbackUrl` voor O4 en roept O3 aan.

#### afleverabonnement-aanbieder, bij het studentkeuzesysteem

![De dienst afleverabonnement-aanbieder bij het studentkeuzesysteem](img/dienst-student-keuze-systeem-sks-afleverabonnement-aanbieder.svg)

| Id | Operatie | Contract | Wat het keuzedeel toevoegt |
|---|---|---|---|
| O5 | `POST /abonnementen` · aanleveren | [IS-SI-06, O5](https://github.com/Npuls-OKx/meta/blob/c00187a8b97f6cbd20b5a9623a15244ad2ca3405/architecture/docs/specificatie/interactieketen-student-instroom/is-si-06.md#o5--post-abonnementen--aanleveren) | niets |

#### afleverabonnement-afnemer, bij het leermanagementsysteem

![De dienst afleverabonnement-afnemer bij het leermanagementsysteem](img/dienst-leer-management-systeem-lms-afleverabonnement-afnemer.svg)

Deze dienst registreert de `callbackUrl` van de leeromgeving met O5.

## 4. Werkbrieven: de issueset die hieruit volgt

| Nr | Wat erbij moet | In welk schema of document | Versie-impact |
|---|---|---|---|
| W1 | De toestand `geroosterd` in de lijst van `offering-association.json`, gelijk met `scheduled-enrolment.json` | `offering-association.json` | Additief; MAJOR voor wie op de gesloten lijst valideert |
| W2 | Een groepssoort, zodat een lesgroep niet als plaatsingsgroep reist | `placement-group.json` en `placementGroupIds`, of een eigen schema voor de lesgroep | Additief als optioneel veld |
| W3 | Het studentkeuzesysteem als aanbieder van verbintenistoestand en plaatsingsgroep naast de kernregistratie | de componentpagina van het studentkeuzesysteem | Nieuwe endpoints |

## 5. Wat open blijft

| Punt | Stand |
|---|---|
| Wie de verbintenis op de gelegenheid en de lesgroep aan de leeromgeving levert: het studentkeuzesysteem hier, het roostersysteem in beeld F4-10; de kernregistratie levert in IS-SI-06 alleen de bekostigde | S34 in [signaleringen.md](signaleringen.md) |
| Of de leeromgeving de student als persoon van het identiteitsbeheer krijgt, zoals F4-10 zegt | IS-SI-06, hoofdstuk 1 |
