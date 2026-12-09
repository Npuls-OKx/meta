# IS-KD-07 Leergelegenheden naar het roostersysteem

| | |
|---|---|
| **Document doel** | Zet uiteen hoe het planningssysteem de leergelegenheden van een gekozen keuzedeel met hun capaciteitsgroep als roosteropdracht aan het roostersysteem levert, en hoe het roostersysteem de uitkomst meldt, ten behoeve van de bouw of de verificatie van een implementatie volgens deze specificatie |
| **Doelgroep** | De implementatiespecialist en de tester bij een instelling of een leverancier, en wie een profiel of consumer bouwt |
| **Dient als input voor** | De bouw van het koppelvlak, de testgevallen erbij, en de acceptatie van een opgeleverde koppeling |
| **Kaderstelling** | De [interactieketen keuzedelen](README.md), het [informatiemodel OKx](../../../model/informatiemodel/informatiemodel.md), beeld F6-12 van de [voorbeelduitwerking](../../../model/informatiemodel/leerroute-uitwerking-model-lr1-jochem.md#f6-12---planningssysteem-stuurt-de-leergelegenheden-van-k0037-naar-het-roostersysteem), en het contract van [IS-SI-04](https://github.com/Npuls-OKx/meta/blob/c00187a8b97f6cbd20b5a9623a15244ad2ca3405/architecture/docs/specificatie/interactieketen-student-instroom/is-si-04.md) |
| **Inhoud** | Vier operaties, elk met een link naar het contract dat haar draagt, twee berichten met de keuzedeelpayload, en twee voorbeeldpayloads die valideren |
| **Status** | Voorstel: het contract staat in IS-SI-04 van de keten student-instroom ([PR 387](https://github.com/Npuls-OKx/meta/pull/387)), als voorstel |

De lading: de twee leergelegenheden van K0037 in periode 7, met het lokaaltype leerapotheek, het aantal lessen en de capaciteitsgroep van 24. De uuid's komen uit [casus.md](casus.md).

## 1. Interactie

| Bronsysteem | Doelsysteem | Koppeling | Beeld | Status | Applicatiedienst |
|---|---|---|---|---|---|
| Planningssysteem, bezitter van de leergelegenheid | Roostersysteem | planning naar rooster, op de hoofdplaat met het opschrift Verzoek tot roosteren leergelegenheid, zonder koppelingspecificatie | F6-12 | Voorstel | Het [planningssysteem](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/Applicatiecomponenten/planningssysteem.md) levert de roosteropdracht aan; het [roostersysteem](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/Applicatiecomponenten/roostersysteem.md) neemt in en meldt de uitkomst |

![Beeld F6-12: de twee leergelegenheden van K0037 en de capaciteitsgroep van 24 met 18 ingedeeld, van het planningssysteem naar het roostersysteem](../../../model/informatiemodel/img/regels/f6-12-planningssysteem-stuurt-de-leergelegenheden-van-k0037-naar-het-roostersysteem.svg)

De planner levert de vensters en de groep, de roosteraar zet er lesmomenten in. Dezelfde roosteropdracht als voor de opleiding in IS-SI-04, nu voor het keuzedeel.

De leergelegenheden ontstaan in [F6-01](../../../model/informatiemodel/leerroute-uitwerking-model-lr1-jochem.md#f6-01---planner-maakt-het-keuzedeelaanbod-per-laag) en krijgen hun groep in [F6-06](../../../model/informatiemodel/leerroute-uitwerking-model-lr1-jochem.md#f6-06---planner-deelt-de-keuzes-in-de-capaciteitsgroep-van-k0037-in). Het rooster ontstaat in [F6-13](../../../model/informatiemodel/leerroute-uitwerking-model-lr1-jochem.md#f6-13---roosteraar-roostert-k0037-voor-jochem). De stroom staat op de [hoofdplaat van deze keten](img/hoofdplaat-keuzedelen.svg) als IS-KD-07.

| Applicatiecomponent | Functie in deze interactie |
|---|---|
| Planningssysteem | Legt zijn afleveradres vast, levert de roosteropdracht aan, en neemt de uitkomst aan |
| Roostersysteem | Neemt de opdracht in, roostert, vormt de lesgroep, en meldt de uitkomst |

| Product van de solutionlaag | Waar het staat |
|---|---|
| Interactie | Deze tabel en de [hoofdplaat](img/hoofdplaat-keuzedelen.svg) |
| Applicatiecomponenten | [planningssysteem](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/Applicatiecomponenten/planningssysteem.md) en [roostersysteem](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/Applicatiecomponenten/roostersysteem.md) in Public |
| Interactiepatroon | [asynchronous request-reply](https://github.com/Npuls-OKx/Public/blob/d0c20d99b110b29ccf6b0e50109f7d54ffd88d7a/Koppelvlakspecificaties/Interactiepatronen/asynchronous-request-reply.md) voor O1 tot en met O3, [subscription registration](https://github.com/Npuls-OKx/Public/blob/d0c20d99b110b29ccf6b0e50109f7d54ffd88d7a/Koppelvlakspecificaties/Interactiepatronen/subscription-registration.md) voor O4 |
| Koppelvlakdiensten | [Hoofdstuk 2](#2-interactiespecificatie), en de [dienstenmatrix](README.md#4-koppelvlakdiensten) van de keten |
| Operaties | [Hoofdstuk 3](#3-operaties-en-berichtspecificatie), per dienst, met de link naar het contract |
| JSON-schema's | Per bericht, met de voorbeeldpayload in [voorbeeldpayloads/](voorbeeldpayloads/is-kd-07.payloads.json) |
| Logisch gegevensmodel | De ERD per bericht, naast het [logisch gegevensmodel](https://github.com/Npuls-OKx/Public/blob/dev/Informatie-en-gegevensmodellen/logisch-gegevensmodel.md) in Public |
| Uitgangspunten en auth-standaard | [Uitgangspunten](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/uitgangspunten.md) en [auth-standaard](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/auth-standaard.md), met wat hier geldt in [README hoofdstuk 5](README.md#5-afspraken-die-elke-dienst-nakomt) |
| Architectuurbesluiten | [ADR 0008](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/adr/0008-scope-planning-eerst-intra-instelling.md), [ADR 0018](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/adr/0018-enterprise-messaging-patronen-voor-betrouwbare-koppelvlakken.md) |

## 2. Interactiespecificatie

![De koppelvlakdiensten over deze koppeling, de aanbiedersdiensten links en de afnemersdiensten rechts](img/diensten-is-kd-07.svg)

Het roostersysteem biedt elke dienst aan en het planningssysteem neemt af, zoals in IS-SI-04.

```mermaid
sequenceDiagram
    autonumber
    participant PL as Planningssysteem
    participant RS as Roostersysteem

    PL->>RS: O4 [POST /abonnementen]* roosteropdracht-verwerkt
    RS-->>PL: 201 abonnement-id
    PL->>RS: O1 [POST /roosteropdrachten]* leergelegenheden van K0037
    RS-->>PL: 202 opdracht-id
    Note over RS: Roosteraar roostert en vormt de lesgroep
    RS-)PL: O3 [roosteropdracht-verwerkt]* geroosterd
    PL->>RS: O2 [GET /roosteropdrachten/{id}]*
    RS-->>PL: 200 uitkomst met de lessen
```

## 3. Operaties en berichtspecificatie

Elke operatie hier voert het contract van [IS-SI-04](https://github.com/Npuls-OKx/meta/blob/c00187a8b97f6cbd20b5a9623a15244ad2ca3405/architecture/docs/specificatie/interactieketen-student-instroom/is-si-04.md) uit, met de nummers van dat contract. De foutafhandeling staat daar, de objecttypen in het [informatiemodel](../../../model/informatiemodel/informatiemodel.md).

#### roosteropdracht-inname-aanbieder, bij het roostersysteem

![De dienst roosteropdracht-inname-aanbieder bij het roostersysteem](img/dienst-roostersysteem-roosteropdracht-inname-aanbieder.svg)

| Id | Operatie | Contract | Wat het keuzedeel toevoegt |
|---|---|---|---|
| O1 | `POST /roosteropdrachten` · aanleveren | [IS-SI-04, O1](https://github.com/Npuls-OKx/meta/blob/c00187a8b97f6cbd20b5a9623a15244ad2ca3405/architecture/docs/specificatie/interactieketen-student-instroom/is-si-04.md#o1--post-roosteropdrachten--aanleveren) | De twee leergelegenheden van K0037, met `unitOfferingId` op het eenheid-aanbod D1-K1 en de capaciteitsgroep in `groups` |
| O2 | `GET /roosteropdrachten/{id}` · ophalen | [IS-SI-04, O2](https://github.com/Npuls-OKx/meta/blob/c00187a8b97f6cbd20b5a9623a15244ad2ca3405/architecture/docs/specificatie/interactieketen-student-instroom/is-si-04.md#o2--get-roosteropdrachtenid--ophalen) | niets |

**Bericht: de roosteropdracht voor het keuzedeel**

Schema `scheduling-request.json` uit de keten student-instroom ([vastgepind](https://github.com/Npuls-OKx/meta/blob/c00187a8b97f6cbd20b5a9623a15244ad2ca3405/architecture/docs/specificatie/interactieketen-student-instroom/schemas/scheduling-request.json)) · voorbeeldpayload [`is-kd-07-roosteropdracht.json`](voorbeeldpayloads/is-kd-07-roosteropdracht.json)

<!-- erd -->
```mermaid
erDiagram
    "Leergelegenheid" ||--o{ "Lesgelegenheid" : "bestaat uit"
    "Onderwijseenheid aanbod" ||--o{ "Leergelegenheid" : "bestaat uit"
    "Verzoek tot Aanbod / Intekening op specificatie" }o--o{ "Leergelegenheid" : "Leidt tot"
    "Verzoek tot Aanbod / Intekening op specificatie" }o--o{ "Lesgelegenheid" : "Leidt tot"
    "Verzoek tot Aanbod / Intekening op specificatie" }o--o{ "Onderwijseenheid aanbod" : "Leidt tot"
    "Verzoek tot Aanbod / Intekening op specificatie" {
        uuid requestId FK "1, verplicht"
    }
    "Leergelegenheid" {
        uuid learningOpportunities_id PK "1, verplicht"
        integer learningOpportunities_sessionCount "1, verplicht"
    }
    "Onderwijseenheid aanbod" {
        uuid learningOpportunities_unitOfferingId FK "1, verplicht"
    }
    "Onderwijslocatie type" {
        string learningOpportunities_roomType "1, verplicht"
    }
    "Planningsgroep" {
        array learningOpportunities_groupIds FK "1..n, verplicht"
        enum learningOpportunities_groupType "1, verplicht"
    }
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
| `requestId`, `requestedAt` | `opdrachtId`, `aangevraagdOp` | uuid, date-time | 1 | ja | `Verzoek tot Aanbod / Intekening op specificatie` | voorstel |
| `period` | `periode` | object: `start` plus `end` | 1 | ja | periode 7 | voorstel |
| `learningOpportunities[].id`, `name` | `leergelegenheden[].id`, `naam` | uuid, string | 1 | ja | `Leergelegenheid` | voorstel |
| `learningOpportunities[].unitOfferingId` | `leergelegenheden[].onderwijseenheidAanbodId` | uuid | 1 | ja | `Onderwijseenheid aanbod` | voorstel |
| `learningOpportunities[].roomType` | `leergelegenheden[].lokaaltype` | string, hier `leerapotheek` | 1 | ja | `Onderwijslocatie type` | voorstel |
| `learningOpportunities[].sessionCount`, `sessionDuration` | `aantalLessen`, `lesduur` | integer | 1 | ja | `Leergelegenheid` | voorstel |
| `learningOpportunities[].groupIds`, `groups[]` | `groepIds`, `groepen[]` | array | 1..n | ja | `Planningsgroep` | voorstel |
| `learningOpportunities[].groupType` | `leergelegenheden[].groepssoort` | enum, hier `planningsgroep` | 1 | ja | `Planningsgroep` | besluit 9 december 2026, zie W1 |

#### roosteropdracht-inname-afnemer, bij het planningssysteem

![De dienst roosteropdracht-inname-afnemer bij het planningssysteem](img/dienst-planningssysteem-roosteropdracht-inname-afnemer.svg)

Deze dienst roept O1 en O2 aan bij het roostersysteem.

#### verwerkingsuitkomst-aanbieder, bij het roostersysteem

![De dienst verwerkingsuitkomst-aanbieder bij het roostersysteem](img/dienst-roostersysteem-verwerkingsuitkomst-aanbieder.svg)

| Id | Operatie | Contract | Wat het keuzedeel toevoegt |
|---|---|---|---|
| O3 | webhook `roosteropdracht-verwerkt` · melden | [IS-SI-04, O3](https://github.com/Npuls-OKx/meta/blob/c00187a8b97f6cbd20b5a9623a15244ad2ca3405/architecture/docs/specificatie/interactieketen-student-instroom/is-si-04.md#o3--webhook-roosteropdracht-verwerkt--melden) | De lessen met de lesgroep in `groupId` |

**Bericht: de uitkomst van het roosteren**

Schema `scheduling-result.json` uit de keten student-instroom ([vastgepind](https://github.com/Npuls-OKx/meta/blob/c00187a8b97f6cbd20b5a9623a15244ad2ca3405/architecture/docs/specificatie/interactieketen-student-instroom/schemas/scheduling-result.json)) · voorbeeldpayload [`is-kd-07-roosteruitkomst.json`](voorbeeldpayloads/is-kd-07-roosteruitkomst.json)

<!-- erd -->
```mermaid
erDiagram
    "Leergelegenheid" ||--o{ "Lesgelegenheid" : "bestaat uit"
    "Leergelegenheid" }o--o{ "Onderwijslocatie" : "wordt gegeven op"
    "Lesgelegenheid" }o--o{ "Onderwijslocatie" : "wordt gegeven op"
    "Leergelegenheid" {
        uuid learningOpportunities_id PK "1, verplicht"
    }
    "Lesgelegenheid" {
        uuid sessions_id PK "1, verplicht"
    }
    "Lesgroep" {
        uuid sessions_groupId FK "1, verplicht"
        enum sessions_groupType "1, verplicht"
    }
    "Onderwijslocatie" {
        uuid sessions_locationId FK "1, 0..n, verplicht"
    }
    "Medewerker" {
        uuid sessions_locationId FK "1, 0..n, verplicht"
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
| `requestId`, `status` | `opdrachtId`, `status` | uuid, enum, hier `geroosterd` | 1 | ja | de roosteropdracht | voorstel |
| `learningOpportunities[].id`, `status` | `leergelegenheden[].id`, `status` | uuid, enum | 1 | ja | `Leergelegenheid` | voorstel |
| `sessions[].id`, `start`, `end` | `lessen[].id`, `begin`, `eind` | uuid, date-time | 1 | ja | `Lesgelegenheid` | voorstel |
| `sessions[].groupId` | `lessen[].groepId` | uuid | 1 | ja | `Lesgroep` | voorstel |
| `sessions[].groupType` | `lessen[].groepssoort` | enum, hier `lesgroep` | 1 | ja | `Lesgroep` | besluit 9 december 2026, zie W1 |
| `sessions[].locationId`, `staffIds` | `lessen[].locatieId`, `medewerkerIds` | uuid | 1, 0..n | ja, nee | `Onderwijslocatie`, `Medewerker` | voorstel |

Les 1 staat op donderdag 10 februari 2028 van 13:00 tot 16:00 in het praktijklokaal farmacie, met docent 4711, voor de lesgroep K0037-P7-A van achttien studenten uit drie plaatsingsgroepen.

#### verwerkingsuitkomst-afnemer, bij het planningssysteem

![De dienst verwerkingsuitkomst-afnemer bij het planningssysteem](img/dienst-planningssysteem-verwerkingsuitkomst-afnemer.svg)

Deze dienst host de `callbackUrl` voor O3.

#### afleverabonnement-aanbieder, bij het roostersysteem

![De dienst afleverabonnement-aanbieder bij het roostersysteem](img/dienst-roostersysteem-afleverabonnement-aanbieder.svg)

| Id | Operatie | Contract | Wat het keuzedeel toevoegt |
|---|---|---|---|
| O4 | `POST /abonnementen` · aanleveren | [IS-SI-04, O4](https://github.com/Npuls-OKx/meta/blob/c00187a8b97f6cbd20b5a9623a15244ad2ca3405/architecture/docs/specificatie/interactieketen-student-instroom/is-si-04.md#o4--post-abonnementen--aanleveren) | niets |

#### afleverabonnement-afnemer, bij het planningssysteem

![De dienst afleverabonnement-afnemer bij het planningssysteem](img/dienst-planningssysteem-afleverabonnement-afnemer.svg)

Deze dienst registreert de `callbackUrl` van het planningssysteem met O4.

## 4. Werkbrieven: de issueset die hieruit volgt

| Nr | Wat erbij moet | In welk schema of document | Versie-impact |
|---|---|---|---|
| W1 | De groepssoort `groupType` naast de groep, besloten op 9 december 2026: het keuzedeel levert een planningsgroep aan en krijgt een lesgroep terug. De keten student-instroom draagt het veld al | `scheduling-request.json` en `scheduling-result.json` | Verplicht veld, in PR 387 opgenomen |
| W2 | Het lokaaltype `leerapotheek` als waarde naast `skillslab` | `room-type.json` van de keten onderwijsaanbod | Een codewaarde erbij |

## 5. Wat open blijft

| Punt | Stand |
|---|---|
| De relatie tussen `Planningsgroep` en `Lesgroep` | de vraag bij F6-13 in de voorbeelduitwerking; S33 in [signaleringen.md](signaleringen.md) |
| Of `Medewerker` aan de lesgelegenheid hangt of via de verbintenis | de vraag bij F6-13 |
