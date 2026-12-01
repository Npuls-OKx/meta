# IS-KD-03 Keuzes naar planning

| | |
|---|---|
| **Document doel** | Zet uiteen hoe het studentkeuzesysteem de verbintenissen van de studenten op een keuzedeelaanbod aan het planningssysteem ontsluit, en hoe het planningssysteem meldt dat het de keuzes in een capaciteitsgroep heeft ingedeeld, ten behoeve van de bouw of de verificatie van een implementatie volgens deze specificatie |
| **Doelgroep** | De implementatiespecialist en de tester bij een instelling of een leverancier, en wie een profiel of consumer bouwt |
| **Dient als input voor** | De bouw van het koppelvlak, de testgevallen erbij, en de acceptatie van een opgeleverde koppeling |
| **Kaderstelling** | De [interactieketen keuzedelen](README.md), het [informatiemodel OKx](../../../model/informatiemodel/informatiemodel.md), beeld F6-05 van de [voorbeelduitwerking](../../../model/informatiemodel/leerroute-uitwerking-model-lr1-jochem.md#f6-05---studentkeuzesysteem-stuurt-jochems-verbintenissen-op-k0037-naar-het-planningssysteem), en de contracten van [IS-SI-02](https://github.com/Npuls-OKx/meta/blob/aeed361ba98a7072a104e8bd1de4581eb18ab10a/architecture/docs/specificatie/interactieketen-student-instroom/is-si-02.md) en [IS-OA-04](../interactieketen-onderwijsaanbod/is-oa-04.md) |
| **Inhoud** | Vier operaties, elk met een link naar het contract dat haar draagt, drie berichten met de keuzedeelpayload, en drie voorbeeldpayloads die valideren |
| **Status** | Voorstel: het studentkeuzesysteem claimt verbintenistoestand-aanbieder als bezitter van de verbintenis in de toestand `aangemeld`. Het contract staat in IS-SI-02 van de keten student-instroom ([PR 387](https://github.com/Npuls-OKx/meta/pull/387)), en de verwerkingsuitkomst in IS-OA-04 |

De lading: de verbintenissen van Jochem op het keuzedeelaanbod K0037 en op de eenheid D1-K1, in de toestand `aangemeld`, en terug de capaciteitsgroep waarin de planner de keuzes indeelde. De uuid's komen uit [casus.md](casus.md).

## 1. Interactie

| Bronsysteem | Doelsysteem | Koppeling | Beeld | Status | Applicatiedienst |
|---|---|---|---|---|---|
| Student Keuze Systeem (SKS), bezitter van de verbintenis tot de inschrijving | Planningssysteem | SKS naar planning, op de hoofdplaat, zonder koppelingspecificatie | F6-05 | Voorstel | Het [studentkeuzesysteem](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/Applicatiecomponenten/studentkeuzesysteem.md) meldt en ontsluit de verbintenissen; het [planningssysteem](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/Applicatiecomponenten/planningssysteem.md) haalt op en meldt de indeling terug |

![Beeld F6-05: Jochems verbintenis op K0037 en zijn verbintenis op de eenheid D1-K1, van het studentkeuzesysteem naar het planningssysteem](../../../model/informatiemodel/img/regels/f6-05-studentkeuzesysteem-stuurt-jochems-verbintenissen-op-k0037-naar-het-planningssysteem.svg)

Links staat de keuze als verbintenis, rechts de planner die de keuzes in groepen en capaciteit verwerkt. De keuze valt op de eenheid, en daarom reist de verbintenis op D1-K1 mee.

De verbintenissen ontstaan in [F6-04](../../../model/informatiemodel/leerroute-uitwerking-model-lr1-jochem.md#f6-04---jochem-en-medestudenten-kiezen-keuzedeel-k0037), en de indeling in [F6-06](../../../model/informatiemodel/leerroute-uitwerking-model-lr1-jochem.md#f6-06---planner-deelt-de-keuzes-in-de-capaciteitsgroep-van-k0037-in). De stroom staat op de [hoofdplaat van deze keten](img/hoofdplaat-keuzedelen.svg) als IS-KD-03.

De taak van deze interactie in het proces: de planner deelt de keuzes periodiek in de capaciteitsgroep van het keuzedeel in, en daarvoor moet hij weten wie op welk aanbod koos.

| Applicatiecomponent | Functie in deze interactie |
|---|---|
| Student Keuze Systeem (SKS) | Meldt een nieuwe of gewijzigde verbintenis, en ontsluit de verbintenissen per keuzedeelaanbod |
| Planningssysteem | Legt zijn afleveradres vast, haalt de verbintenissen op, deelt in, en meldt de uitkomst met de capaciteitsgroep terug |

| Product van de solutionlaag | Waar het staat |
|---|---|
| Interactie | Deze tabel en de [hoofdplaat](img/hoofdplaat-keuzedelen.svg) |
| Applicatiecomponenten | [studentkeuzesysteem](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/Applicatiecomponenten/studentkeuzesysteem.md) en [planningssysteem](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/Applicatiecomponenten/planningssysteem.md) in Public |
| Interactiepatroon | [event notification](https://github.com/Npuls-OKx/Public/blob/d0c20d99b110b29ccf6b0e50109f7d54ffd88d7a/Koppelvlakspecificaties/Interactiepatronen/event-notification.md) voor O1 en O3, [request-reply](https://github.com/Npuls-OKx/Public/blob/d0c20d99b110b29ccf6b0e50109f7d54ffd88d7a/Koppelvlakspecificaties/Interactiepatronen/request-reply.md) voor O2, [subscription registration](https://github.com/Npuls-OKx/Public/blob/d0c20d99b110b29ccf6b0e50109f7d54ffd88d7a/Koppelvlakspecificaties/Interactiepatronen/subscription-registration.md) voor O4 |
| Koppelvlakdiensten | [Hoofdstuk 2](#2-interactiespecificatie), en de [dienstenmatrix](README.md#4-koppelvlakdiensten) van de keten |
| Operaties | [Hoofdstuk 3](#3-operaties-en-berichtspecificatie), per dienst, met de link naar het contract |
| JSON-schema's | Per bericht, met de voorbeeldpayload in [voorbeeldpayloads/](voorbeeldpayloads/is-kd-03.payloads.json) |
| Logisch gegevensmodel | De ERD per bericht, naast het [logisch gegevensmodel](https://github.com/Npuls-OKx/Public/blob/dev/Informatie-en-gegevensmodellen/logisch-gegevensmodel.md) in Public |
| Uitgangspunten en auth-standaard | [Uitgangspunten](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/uitgangspunten.md) en [auth-standaard](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/auth-standaard.md), met wat hier geldt in [README hoofdstuk 5](README.md#5-afspraken-die-elke-dienst-nakomt) |
| Architectuurbesluiten | [ADR 0008](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/adr/0008-scope-planning-eerst-intra-instelling.md), [ADR 0015](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/adr/0015-request-for-offering-haalbaarheidstoets-tussen-sks-en-planning.md), die de vraag om nog ongepland aanbod naast deze stroom legt, en [ADR 0018](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/adr/0018-enterprise-messaging-patronen-voor-betrouwbare-koppelvlakken.md) |

## 2. Interactiespecificatie

![De koppelvlakdiensten over deze koppeling, de aanbiedersdiensten links en de afnemersdiensten rechts](img/diensten-is-kd-03.svg)

Het studentkeuzesysteem biedt de verbintenissen aan, het planningssysteem de verwerkingsuitkomst; daarom staan beide componenten aan beide kanten.

```mermaid
sequenceDiagram
    autonumber
    participant SKS as Studentkeuzesysteem
    participant PL as Planningssysteem

    PL->>SKS: O4 [POST /abonnementen]* events verbintenistoestand-gewijzigd
    SKS-->>PL: 201 abonnement-id
    Note over SKS: Jochem kiest K0037
    SKS-)PL: O1 [verbintenistoestand-gewijzigd]* aangemeld
    PL->>SKS: O2 [GET /verbintenissen]* aanbodId K0037, toestand aangemeld
    SKS-->>PL: 200 verbintenissen op K0037 en D1-K1
    Note over PL: Periodiek indelen in de capaciteitsgroep
    PL-)SKS: O3 [verwerkingsstatus] gelukt, capaciteitsgroep
```

Een `*` markeert een pad of melding die op deze koppeling voorstel is.

## 3. Operaties en berichtspecificatie

Elke operatie hier voert een contract uit dat al in een andere keten staat; deze keten voegt geen operatie aan die diensten toe. Het studentkeuzesysteem bouwt `/verbintenissen` als bezitter van de verbintenis tot de inschrijving, met dezelfde parameters en statuscodes als de kernregistratie in IS-SI-02: een leverancier bouwt de resource per bezitter. Per operatie staat de link naar het contract, en daaronder wat het keuzedeel aan het bericht toevoegt. De foutafhandeling staat in [IS-KD-01](is-kd-01.md#3-operaties-en-berichtspecificatie), de objecttypen in het [informatiemodel](../../../model/informatiemodel/informatiemodel.md).

#### verbintenistoestand-aanbieder, bij het studentkeuzesysteem

![De dienst verbintenistoestand-aanbieder bij het studentkeuzesysteem](img/dienst-student-keuze-systeem-sks-verbintenistoestand-aanbieder.svg)

| Id | Operatie | Contract | Wat het keuzedeel toevoegt |
|---|---|---|---|
| O1 | webhook `verbintenistoestand-gewijzigd` · melden | [IS-SI-02, O2](https://github.com/Npuls-OKx/meta/blob/aeed361ba98a7072a104e8bd1de4581eb18ab10a/architecture/docs/specificatie/interactieketen-student-instroom/is-si-02.md#o2--webhook-verbintenistoestand-gewijzigd--melden) | De melding bij een nieuwe keuze, met `oldState` leeg en `newState` `aangemeld` |
| O2 | `GET /verbintenissen` · ophalen | [IS-SI-02, O1](https://github.com/Npuls-OKx/meta/blob/aeed361ba98a7072a104e8bd1de4581eb18ab10a/architecture/docs/specificatie/interactieketen-student-instroom/is-si-02.md#o1--get-verbintenissen--ophalen) | `aanbodId` wijst het keuzedeelaanbod aan; het antwoord draagt de verbintenis op het keuzedeel en die op de eenheid |

**Bericht: de keuze gemeld**

Schema `offering-association-changed.json` uit de keten student-instroom ([vastgepind](https://github.com/Npuls-OKx/meta/blob/aeed361ba98a7072a104e8bd1de4581eb18ab10a/architecture/docs/specificatie/interactieketen-student-instroom/schemas/offering-association-changed.json)) · voorbeeldpayload [`is-kd-03-melding-verbintenis-aangemeld.json`](voorbeeldpayloads/is-kd-03-melding-verbintenis-aangemeld.json)

<!-- erd -->
```mermaid
erDiagram
    "Leergelegenheid verbintenis" ||--o{ "Lesgelegenheid verbintenis" : "bestaat uit"
    "Onderwijseenheid aanbod verbintenis" ||--o{ "Leergelegenheid verbintenis" : "bestaat uit"
    "Opleidingsprogramma aanbod verbintenis" ||--o{ "Onderwijseenheid aanbod verbintenis" : "bestaat uit"
    "Keuzedeel aanbod" }o--o{ "Keuzedeel aanbod verbintenis" : "hangt samen met"
    "Keuzedeel aanbod verbintenis" ||--|| "Opleidingsprogramma aanbod verbintenis" : "is een"
    "Keuzedeel aanbod verbintenis" {
        uuid associationId FK "1, verplicht"
        enum associationType "1, verplicht"
    }
    "Opleidingsprogramma aanbod verbintenis" {
        enum associationType "1, verplicht"
    }
    "Student" {
        uuid studentId FK "1, verplicht"
    }
    "Keuzedeel aanbod" {
        uuid programmeOfferingId FK "0..1"
    }
    "Onderwijseenheid aanbod verbintenis" { }
    "Leergelegenheid verbintenis" { }
    "Lesgelegenheid verbintenis" { }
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
| `associationId` | `verbintenisId` | uuid | 1 | ja | `Keuzedeel aanbod verbintenis` | voorstel |
| `associationType` | `verbintenisType` | enum, hier `opleidingsprogramma-aanbod-verbintenis` | 1 | ja | `Keuzedeel aanbod verbintenis` als specialisatie van `Opleidingsprogramma aanbod verbintenis` | voorstel; een eigen waarde is W1 |
| `studentId` | `studentId` | uuid | 1 | ja | `Student` | voorstel |
| `programmeOfferingId` | `opleidingsprogrammaAanbodId` | uuid | 0..1 | nee | `Keuzedeel aanbod` | voorstel |
| `newState` | `nieuweToestand` | enum, hier `aangemeld` | 1 | ja | de toestand van de verbintenis | voorstel |
| `eventId`, `occurredAt` | `eventId`, `tijdstip` | uuid, date-time | 1 | ja | kanaaleigenschappen | voorstel |

**Bericht: de verbintenissen op het keuzedeelaanbod**

Schema `offering-association.json` uit de keten student-instroom ([vastgepind](https://github.com/Npuls-OKx/meta/blob/aeed361ba98a7072a104e8bd1de4581eb18ab10a/architecture/docs/specificatie/interactieketen-student-instroom/schemas/offering-association.json)) · voorbeeldpayload [`is-kd-03-verbintenissen-aangemeld.json`](voorbeeldpayloads/is-kd-03-verbintenissen-aangemeld.json)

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
        uuid associations_offeringId FK "1, verplicht"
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
        uuid associations_offeringId FK "1, verplicht"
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
| `programmeOfferingId`, `programmeOfferingVersion` | `opleidingsprogrammaAanbodId`, `-Versie` | uuid, semver | 1 | ja | `Keuzedeel aanbod` | voorstel |
| `students[]` | `studenten[]` | array van `id`, `personIdentifier`, `givenName`, `familyName` | 1..n | ja | `Student` | voorstel |
| `associations[].id` | `verbintenissen[].id` | uuid | 1 | ja | `Keuzedeel aanbod verbintenis`, `Onderwijseenheid aanbod verbintenis` | voorstel |
| `associations[].associationType` | `verbintenissen[].verbintenisType` | enum | 1 | ja | wijst het objecttype aan | voorstel |
| `associations[].parentAssociationId` | `verbintenissen[].bovenliggendVerbintenisId` | uuid of null | 0..1 | nee | de verbintenis op het keuzedeel boven die op de eenheid | voorstel |
| `associations[].offeringId` | `verbintenissen[].aanbodId` | uuid | 1 | ja | `Keuzedeel aanbod`, `Onderwijseenheid aanbod` | voorstel |
| `associations[].state`, `stateChangedAt` | `toestand`, `toestandGewijzigdOp` | enum, date-time | 1 | ja | de toestand, hier `aangemeld` | voorstel |

De payload toont Jochem; zijn zeventien medestudenten op K0037 staan in hetzelfde bericht met elk hun eigen verbintenissen. De verbintenis op het keuzedeel hangt zonder bovenliggende verbintenis, omdat het keuzedeelaanbod een eigen wortel is.

#### verbintenistoestand-afnemer, bij het planningssysteem

![De dienst verbintenistoestand-afnemer bij het planningssysteem](img/dienst-planningssysteem-verbintenistoestand-afnemer.svg)

Deze dienst host de `callbackUrl` voor O1 en roept O2 aan. De parameters en de responses staan in IS-SI-02.

#### verwerkingsuitkomst-aanbieder, bij het planningssysteem

![De dienst verwerkingsuitkomst-aanbieder bij het planningssysteem](img/dienst-planningssysteem-verwerkingsuitkomst-aanbieder.svg)

| Id | Operatie | Contract | Wat het keuzedeel toevoegt |
|---|---|---|---|
| O3 | webhook `verwerkingsstatus` · melden | [IS-OA-04, O3](../interactieketen-onderwijsaanbod/is-oa-04.md#o3--webhook-verwerkingsstatus--melden) | De uitkomst van de indeling, met de capaciteitsgroep als `createdReference` uit de overlay van [IS-KD-01](is-kd-01.md#o8--webhook-verwerkingsuitkomst--melden) |

**Bericht: de keuzes ingedeeld**

Schema [processing-status.json](https://github.com/Npuls-OKx/Public/blob/dev/Informatie-en-gegevensmodellen/schemas/processing-status.json) met [choice-processing-outcome.json](schemas/choice-processing-outcome.json) · voorbeeldpayload [`is-kd-03-verwerkingsuitkomst-ingedeeld.json`](voorbeeldpayloads/is-kd-03-verwerkingsuitkomst-ingedeeld.json)

<!-- erd -->
```mermaid
erDiagram
    "Keuzedeel specificatie" }o--o{ "Keuzedeel aanbod" : "wordt aangeboden als"
    "Keuzedeel aanbod" {
        uuid programmeOfferingId FK "0..1"
    }
    "Keuzedeel specificatie" {
        object specificationReference "1, verplicht"
    }
    "Planningsgroep" {
        object createdReference "0..1"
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
| `status` | `status` | enum, hier `gelukt` | 1 | ja | de indeling | vastgelegd |
| `programmeOfferingId` | `opleidingsaanbodId` | uuid | 0..1 | nee | `Keuzedeel aanbod` | vastgelegd |
| `specificationReference` | `specificatieVerwijzing` | object | 1 | ja | `Keuzedeel specificatie` | vastgelegd |
| `createdReference` | `gemaakteVerwijzing` | object: `type` plus `id`, hier `planningsgroep` | 0..1 | nee | `Planningsgroep` | voorstel (W9 van IS-KD-01) |

Het studentkeuzesysteem weet daarmee dat de keuzes verwerkt zijn, en in welke groep. Zijn er meer keuzes dan plaatsen, dan meldt de planner `nietGelukt`; het vervolg daarop valt onder [ADR 0015](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/adr/0015-request-for-offering-haalbaarheidstoets-tussen-sks-en-planning.md) en de capaciteitsgestuurde variant.

#### verwerkingsuitkomst-afnemer, bij het studentkeuzesysteem

![De dienst verwerkingsuitkomst-afnemer bij het studentkeuzesysteem](img/dienst-student-keuze-systeem-sks-verwerkingsuitkomst-afnemer.svg)

Deze dienst host de `callbackUrl` voor O3 en antwoordt met `200 OK`.

#### afleverabonnement-aanbieder, bij het studentkeuzesysteem en bij het planningssysteem

![De dienst afleverabonnement-aanbieder bij het studentkeuzesysteem](img/dienst-student-keuze-systeem-sks-afleverabonnement-aanbieder.svg)

![De dienst afleverabonnement-aanbieder bij het planningssysteem](img/dienst-planningssysteem-afleverabonnement-aanbieder.svg)

| Id | Operatie | Contract | Wat het keuzedeel toevoegt |
|---|---|---|---|
| O4 | `POST /abonnementen` · aanleveren | [IS-OA-04, O4](../interactieketen-onderwijsaanbod/is-oa-04.md#o4--post-abonnementen--aanleveren) | Het planningssysteem registreert zich bij het studentkeuzesysteem voor `verbintenistoestand-gewijzigd`, en het studentkeuzesysteem bij het planningssysteem voor `verwerkingsstatus` |

#### afleverabonnement-afnemer, bij het planningssysteem en bij het studentkeuzesysteem

![De dienst afleverabonnement-afnemer bij het planningssysteem](img/dienst-planningssysteem-afleverabonnement-afnemer.svg)

![De dienst afleverabonnement-afnemer bij het studentkeuzesysteem](img/dienst-student-keuze-systeem-sks-afleverabonnement-afnemer.svg)

Deze dienst registreert het eigen afleveradres bij de ander met O4.

## 4. Werkbrieven: de issueset die hieruit volgt

| Nr | Wat erbij moet | In welk schema of document | Versie-impact |
|---|---|---|---|
| W1 | Een `associationType` voor de verbintenis op het keuzedeelaanbod, nu `opleidingsprogramma-aanbod-verbintenis` | `offering-association.json` en `offering-association-changed.json` van de keten student-instroom | Additief; streng valideren breekt tot de afnemer meeloopt |
| W2 | `/verbintenissen` en de melding `verbintenistoestand-gewijzigd` op het studentkeuzesysteem, naast die op de kernregistratie | de componentpagina van het studentkeuzesysteem | Nieuwe endpoints |
| W3 | De waarde `planningsgroep` voor `createdReference.type` in de verwerkingsuitkomst van het planningssysteem | W9 van IS-KD-01 | Valt onder W9 |

## 5. Wat open blijft

| Punt | Stand |
|---|---|
| Wie de verbintenis bezit tussen de keuze en de inschrijving: het studentkeuzesysteem hier, de kernregistratie vanaf F6-09 | [signaleringen.md](signaleringen.md) |
| Het aantal ingedeelden in de capaciteitsgroep, 18 van 24, heeft geen veld | signalering bij IS-KD-04 |
| Een keuze waarvoor geen plaats is: de vraag om nog ongepland aanbod | [ADR 0015](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/adr/0015-request-for-offering-haalbaarheidstoets-tussen-sks-en-planning.md), en de variant capaciteitsgestuurd in de README |
