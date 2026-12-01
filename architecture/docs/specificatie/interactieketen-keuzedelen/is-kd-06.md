# IS-KD-06 Verbintenissen naar het studentvolgsysteem

| | |
|---|---|
| **Document doel** | Zet uiteen hoe de kernregistratie de verbintenissen op een keuzedeel na de inschrijving aan het studentvolgsysteem levert, ten behoeve van de bouw of de verificatie van een implementatie volgens deze specificatie |
| **Doelgroep** | De implementatiespecialist en de tester bij een instelling of een leverancier, en wie een profiel of consumer bouwt |
| **Dient als input voor** | De bouw van het koppelvlak, de testgevallen erbij, en de acceptatie van een opgeleverde koppeling |
| **Kaderstelling** | De [interactieketen keuzedelen](README.md), het [informatiemodel OKx](../../../model/informatiemodel/informatiemodel.md), beeld F6-10 van de [voorbeelduitwerking](../../../model/informatiemodel/leerroute-uitwerking-model-lr1-jochem.md#f6-10---kernregistratie-stuurt-de-verbintenissen-op-k0037-naar-het-studentvolgsysteem), en het contract van [IS-SI-02](https://github.com/Npuls-OKx/meta/blob/aeed361ba98a7072a104e8bd1de4581eb18ab10a/architecture/docs/specificatie/interactieketen-student-instroom/is-si-02.md) |
| **Inhoud** | Drie operaties, elk met een link naar het contract dat haar draagt, een bericht met de keuzedeelpayload, en een voorbeeldpayload die valideert |
| **Status** | Voorstel: de lijn staat nog niet op de hoofdplaat, en het contract staat in de keten student-instroom ([PR 387](https://github.com/Npuls-OKx/meta/pull/387)) |

De lading: de verbintenissen van Jochem op het keuzedeelaanbod K0037 en op de eenheid D1-K1, in de toestand `ingeschreven`, zodat het studentvolgsysteem de voortgang en de resultaten op het keuzedeel kan volgen. De uuid's komen uit [casus.md](casus.md).

## 1. Interactie

| Bronsysteem | Doelsysteem | Koppeling | Beeld | Status | Applicatiedienst |
|---|---|---|---|---|---|
| Kernregistratie systeem studenten (KRS), bezitter van de verbintenis | Student volg systeem (SVS) | KRS naar SVS, nog geen pijl op de hoofdplaat | F6-10 | Voorstel | De kernregistratie meldt en ontsluit de verbintenis; het studentvolgsysteem, beide in het [studentinformatiesysteem](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/Applicatiecomponenten/studentinformatiesysteem.md), haalt op |

![Beeld F6-10: Jochems verbintenissen op K0037 en D1-K1, ingeschreven, van de kernregistratie naar het studentvolgsysteem](../../../model/informatiemodel/img/regels/f6-10-kernregistratie-stuurt-de-verbintenissen-op-k0037-naar-het-studentvolgsysteem.svg)

Het studentvolgsysteem volgt Jochem op het keuzedeel vanaf de inschrijving. De lijn staat gestippeld, omdat de hoofdplaat haar nog niet kent.

De inschrijving ontstaat in [F6-09](../../../model/informatiemodel/leerroute-uitwerking-model-lr1-jochem.md#f6-09---studentadministratie-schrijft-jochem-in-op-het-keuzedeel). De stroom staat op de [hoofdplaat van deze keten](img/hoofdplaat-keuzedelen.svg) als IS-KD-06.

| Applicatiecomponent | Functie in deze interactie |
|---|---|
| Kernregistratie systeem studenten (KRS) | Meldt de nieuwe toestand en ontsluit de verbintenissen per aanbod |
| Student volg systeem (SVS) | Legt zijn afleveradres vast, neemt de melding aan en haalt de verbintenissen op |

| Product van de solutionlaag | Waar het staat |
|---|---|
| Interactie | Deze tabel en de [hoofdplaat](img/hoofdplaat-keuzedelen.svg) |
| Applicatiecomponenten | [studentinformatiesysteem](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/Applicatiecomponenten/studentinformatiesysteem.md) in Public, met kernregistratie en studentvolgsysteem |
| Interactiepatroon | [event notification](https://github.com/Npuls-OKx/Public/blob/d0c20d99b110b29ccf6b0e50109f7d54ffd88d7a/Koppelvlakspecificaties/Interactiepatronen/event-notification.md) voor O2, [request-reply](https://github.com/Npuls-OKx/Public/blob/d0c20d99b110b29ccf6b0e50109f7d54ffd88d7a/Koppelvlakspecificaties/Interactiepatronen/request-reply.md) voor O1, [subscription registration](https://github.com/Npuls-OKx/Public/blob/d0c20d99b110b29ccf6b0e50109f7d54ffd88d7a/Koppelvlakspecificaties/Interactiepatronen/subscription-registration.md) voor O3 |
| Koppelvlakdiensten | [Hoofdstuk 2](#2-interactiespecificatie), en de [dienstenmatrix](README.md#4-koppelvlakdiensten) van de keten |
| Operaties | [Hoofdstuk 3](#3-operaties-en-berichtspecificatie), per dienst, met de link naar het contract |
| JSON-schema's | Het bericht, met de voorbeeldpayload in [voorbeeldpayloads/](voorbeeldpayloads/is-kd-06.payloads.json) |
| Logisch gegevensmodel | De ERD bij het bericht, naast het [logisch gegevensmodel](https://github.com/Npuls-OKx/Public/blob/dev/Informatie-en-gegevensmodellen/logisch-gegevensmodel.md) in Public |
| Uitgangspunten en auth-standaard | [Uitgangspunten](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/uitgangspunten.md) en [auth-standaard](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/auth-standaard.md), met wat hier geldt in [README hoofdstuk 5](README.md#5-afspraken-die-elke-dienst-nakomt) |
| Architectuurbesluiten | [ADR 0009](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/adr/0009-sks-svs-rollenverdeling-keuze-vs-resultaat-voortgang.md), die de voortgang bij het studentvolgsysteem legt, en [ADR 0018](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/adr/0018-enterprise-messaging-patronen-voor-betrouwbare-koppelvlakken.md) |

## 2. Interactiespecificatie

![De koppelvlakdiensten over deze koppeling, de aanbiedersdiensten links en de afnemersdiensten rechts](img/diensten-is-kd-06.svg)

De kernregistratie biedt aan, het studentvolgsysteem neemt af. Het is dezelfde dienst als in IS-KD-05, met een andere afnemer.

```mermaid
sequenceDiagram
    autonumber
    participant KRS as Kernregistratie
    participant SVS as Studentvolgsysteem

    SVS->>KRS: O3 [POST /abonnementen]* verbintenistoestand-gewijzigd
    KRS-->>SVS: 201 abonnement-id
    KRS-)SVS: O2 [verbintenistoestand-gewijzigd]* ingeschreven
    SVS->>KRS: O1 [GET /verbintenissen]* aanbodId K0037, toestand ingeschreven
    KRS-->>SVS: 200 verbintenissen op K0037 en D1-K1
```

## 3. Operaties en berichtspecificatie

Elke operatie hier voert het contract van IS-SI-02 uit, met het studentvolgsysteem als afnemer in plaats van het studentkeuzesysteem. De foutafhandeling staat in dat contract, de objecttypen in het [informatiemodel](../../../model/informatiemodel/informatiemodel.md).

#### verbintenistoestand-aanbieder, bij de kernregistratie

![De dienst verbintenistoestand-aanbieder bij de kernregistratie](img/dienst-kernregistratie-systeem-studenten-krs-verbintenistoestand-aanbieder.svg)

| Id | Operatie | Contract | Wat het keuzedeel toevoegt |
|---|---|---|---|
| O1 | `GET /verbintenissen` · ophalen | [IS-SI-02, O1](https://github.com/Npuls-OKx/meta/blob/aeed361ba98a7072a104e8bd1de4581eb18ab10a/architecture/docs/specificatie/interactieketen-student-instroom/is-si-02.md#o1--get-verbintenissen--ophalen) | `aanbodId` wijst het keuzedeelaanbod aan, `toestand` is `ingeschreven` |
| O2 | webhook `verbintenistoestand-gewijzigd` · melden | [IS-SI-02, O2](https://github.com/Npuls-OKx/meta/blob/aeed361ba98a7072a104e8bd1de4581eb18ab10a/architecture/docs/specificatie/interactieketen-student-instroom/is-si-02.md#o2--webhook-verbintenistoestand-gewijzigd--melden) | dezelfde melding als in IS-KD-05; het bericht staat [daar](is-kd-05.md#3-operaties-en-berichtspecificatie) |

**Bericht: de verbintenissen na de inschrijving**

Schema `offering-association.json` uit de keten student-instroom ([vastgepind](https://github.com/Npuls-OKx/meta/blob/aeed361ba98a7072a104e8bd1de4581eb18ab10a/architecture/docs/specificatie/interactieketen-student-instroom/schemas/offering-association.json)) · voorbeeldpayload [`is-kd-06-verbintenissen-ingeschreven.json`](voorbeeldpayloads/is-kd-06-verbintenissen-ingeschreven.json)

<!-- erd -->
```mermaid
erDiagram
    "Leergelegenheid" ||--o{ "Lesgelegenheid" : "bestaat uit"
    "Leergelegenheid verbintenis" ||--o{ "Lesgelegenheid verbintenis" : "bestaat uit"
    "Onderwijseenheid aanbod" ||--o{ "Leergelegenheid" : "bestaat uit"
    "Onderwijseenheid aanbod verbintenis" ||--o{ "Leergelegenheid verbintenis" : "bestaat uit"
    "Keuzedeel aanbod" }o--o{ "Keuzedeel aanbod verbintenis" : "hangt samen met"
    "Leergelegenheid" }o--o{ "Leergelegenheid verbintenis" : "hangt samen met"
    "Lesgelegenheid" }o--o{ "Lesgelegenheid verbintenis" : "hangt samen met"
    "Onderwijseenheid aanbod" }o--o{ "Onderwijseenheid aanbod verbintenis" : "hangt samen met"
    "Keuzedeel aanbod" {
        uuid programmeOfferingId FK "1, verplicht"
        uuid associations_parentAssociationId FK "0..1, 1"
    }
    "Student" {
        array students "1..n, verplicht"
    }
    "Keuzedeel aanbod verbintenis" {
        uuid associations_id PK "1, verplicht"
    }
    "Onderwijseenheid aanbod verbintenis" {
        uuid associations_id PK "1, verplicht"
    }
    "Onderwijseenheid aanbod" {
        uuid associations_parentAssociationId FK "0..1, 1"
    }
    "Leergelegenheid verbintenis" { }
    "Leergelegenheid" { }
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
| `programmeOfferingId`, `programmeOfferingVersion` | `opleidingsprogrammaAanbodId`, `-Versie` | uuid, semver, hier `0.2.0` na de indeling | 1 | ja | `Keuzedeel aanbod` | voorstel |
| `students[]` | `studenten[]` | array | 1..n | ja | `Student` | voorstel |
| `associations[].id`, `associationType` | `verbintenissen[].id`, `verbintenisType` | uuid, enum | 1 | ja | `Keuzedeel aanbod verbintenis`, `Onderwijseenheid aanbod verbintenis` | voorstel |
| `associations[].parentAssociationId`, `offeringId` | `bovenliggendVerbintenisId`, `aanbodId` | uuid | 0..1, 1 | nee, ja | de verbintenis op het keuzedeel boven die op de eenheid; `Keuzedeel aanbod`, `Onderwijseenheid aanbod` | voorstel |
| `associations[].state`, `stateChangedAt` | `toestand`, `toestandGewijzigdOp` | enum, hier `ingeschreven`, date-time | 1 | ja | de toestand van de verbintenis | voorstel |

#### verbintenistoestand-afnemer, bij het studentvolgsysteem

![De dienst verbintenistoestand-afnemer bij het studentvolgsysteem](img/dienst-student-volg-systeem-svs-verbintenistoestand-afnemer.svg)

Deze dienst host de `callbackUrl` voor O2 en roept O1 aan.

#### afleverabonnement-aanbieder, bij de kernregistratie

![De dienst afleverabonnement-aanbieder bij de kernregistratie](img/dienst-kernregistratie-systeem-studenten-krs-afleverabonnement-aanbieder.svg)

| Id | Operatie | Contract | Wat het keuzedeel toevoegt |
|---|---|---|---|
| O3 | `POST /abonnementen` · aanleveren | [IS-SI-02, O5](https://github.com/Npuls-OKx/meta/blob/aeed361ba98a7072a104e8bd1de4581eb18ab10a/architecture/docs/specificatie/interactieketen-student-instroom/is-si-02.md#o5--post-abonnementen--aanleveren) | het studentvolgsysteem registreert zich voor `verbintenistoestand-gewijzigd` |

#### afleverabonnement-afnemer, bij het studentvolgsysteem

![De dienst afleverabonnement-afnemer bij het studentvolgsysteem](img/dienst-student-volg-systeem-svs-afleverabonnement-afnemer.svg)

Deze dienst registreert de `callbackUrl` van het studentvolgsysteem bij de kernregistratie met O3.

## 4. Werkbrieven: de issueset die hieruit volgt

| Nr | Wat erbij moet | In welk schema of document | Versie-impact |
|---|---|---|---|
| W1 | De lijn KRS naar SVS op de hoofdplaat | het ArchiMate-model, als voorstel op de plaat | Geen schemagevolg |
| W2 | Het studentvolgsysteem als afnemer van verbintenistoestand | de dienstpagina van verbintenistoestand | Een claim erbij |

## 5. Wat open blijft

| Punt | Stand |
|---|---|
| Of het studentvolgsysteem de verbintenis zelf afneemt of via de groep Student Informatie Systeem al kent | S24 van de [keten onderwijsaanbod](../interactieketen-onderwijsaanbod/signaleringen.md) vraagt hetzelfde voor het aanbod |
| De resultaatstructuur van het keuzedeel naar het studentvolgsysteem | IS-SI-07 van de keten student-instroom, voor de opleiding; het keuzedeel volgt dezelfde weg |
