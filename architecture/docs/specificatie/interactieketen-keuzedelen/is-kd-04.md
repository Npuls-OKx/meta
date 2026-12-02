# IS-KD-04 Bijgewerkt keuzedeelaanbod naar de catalogus

| | |
|---|---|
| **Document doel** | Zet uiteen hoe het planningssysteem het keuzedeelaanbod na de indeling van de keuzes aan de onderwijscatalogus terugmeldt, en hoe het planningssysteem dezelfde regelset leest als het studentkeuzesysteem, ten behoeve van de bouw of de verificatie van een implementatie volgens deze specificatie |
| **Doelgroep** | De implementatiespecialist en de tester bij een instelling of een leverancier, en wie een profiel of consumer bouwt |
| **Dient als input voor** | De bouw van het koppelvlak, de testgevallen erbij, en de acceptatie van een opgeleverde koppeling |
| **Kaderstelling** | De [interactieketen keuzedelen](README.md), het [informatiemodel OKx](../../../model/informatiemodel/informatiemodel.md), beeld F6-07 van de [voorbeelduitwerking](../../../model/informatiemodel/leerroute-uitwerking-model-lr1-jochem.md#f6-07---planningssysteem-stuurt-het-bijgewerkte-keuzedeelaanbod-naar-de-onderwijscatalogus), het [interactiepatroon OC-P&R](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/Interactiepatronen/onderwijscatalogus-planning-en-roostering.md), en de contracten van [IS-OA-04](../interactieketen-onderwijsaanbod/is-oa-04.md) en [IS-KD-01](is-kd-01.md) |
| **Inhoud** | Zeven operaties, elk met een link naar het contract dat haar draagt, twee berichten met de keuzedeelpayload, en twee voorbeeldpayloads die valideren |
| **Status** | Vastgelegd: de terugmelding loopt langs IS-OA-04, dat in Public staat. De regelset naar planning volgt IS-KD-01, en is voorstel |

De lading: het keuzedeelaanbod K0037 na de indeling, met de capaciteitsgroep van 24 en de eenheid en de leergelegenheden op versie `0.2.0`. Deze interactie draagt geen eigen contract; zij hergebruikt de terugvoer van [IS-KD-02](is-kd-02.md#3-operaties-en-berichtspecificatie) en de regelset van IS-KD-01.

## 1. Interactie

| Bronsysteem | Doelsysteem | Koppeling | Beeld | Status | Applicatiedienst |
|---|---|---|---|---|---|
| Planningssysteem, bezitter van het aanbod | Onderwijscatalogus | OC-P&R, interactie I3, I5, I7 en I8 | F6-07 | Vastgelegd, in IS-OA-04 | Het [planningssysteem](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/Applicatiecomponenten/planningssysteem.md) meldt en ontsluit; de [onderwijscatalogus](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/Applicatiecomponenten/onderwijscatalogus.md) haalt op |
| Onderwijscatalogus, bezitter van de regelset | Planningssysteem | dezelfde koppeling, in omgekeerde richting | geen eigen beeld; F6-06 deelt in volgens de regel | Voorstel, in IS-KD-01 | De catalogus ontsluit de regelset; het planningssysteem leest haar |

![Beeld F6-07: het keuzedeelaanbod K0037 en het onderwijseenheid-aanbod D1-K1, nu met een groep tot 24 en 18 ingedeeld, van het planningssysteem naar de onderwijscatalogus](../../../model/informatiemodel/img/regels/f6-07-planningssysteem-stuurt-het-bijgewerkte-keuzedeelaanbod-naar-de-onderwijscatalogus.svg)

Het aanbod is na de keuzes fijnmazig gepland: een capaciteitsgroep tot 24 met 18 studenten. De catalogus is daarna weer de bron voor wie het keuzedeelaanbod nodig heeft.

De indeling ontstaat in [F6-06](../../../model/informatiemodel/leerroute-uitwerking-model-lr1-jochem.md#f6-06---planner-deelt-de-keuzes-in-de-capaciteitsgroep-van-k0037-in), en de stroom staat op de [hoofdplaat van deze keten](img/hoofdplaat-keuzedelen.svg) als IS-KD-04.

De taak van deze interactie in het proces: na de indeling verandert het aanbod, en de catalogus moet het actuele aanbod dragen voordat het rooster erop volgt. Het planningssysteem deelt in volgens dezelfde regelset als het keuzemoment (ontwerpeis 0015, story-0015).

| Applicatiecomponent | Functie in deze interactie |
|---|---|
| Planningssysteem | Leest de regelset, deelt de keuzes in, meldt het bijgewerkte aanbod en ontsluit het voor opvraag |
| Onderwijscatalogus | Ontsluit de regelset, neemt de melding aan en haalt het bijgewerkte aanbod op |

| Product van de solutionlaag | Waar het staat |
|---|---|
| Interactie | Deze tabel en de [hoofdplaat](img/hoofdplaat-keuzedelen.svg) |
| Applicatiecomponenten | [planningssysteem](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/Applicatiecomponenten/planningssysteem.md) en [onderwijscatalogus](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/Applicatiecomponenten/onderwijscatalogus.md) in Public |
| Interactiepatroon | [event notification](https://github.com/Npuls-OKx/Public/blob/d0c20d99b110b29ccf6b0e50109f7d54ffd88d7a/Koppelvlakspecificaties/Interactiepatronen/event-notification.md), [request-reply](https://github.com/Npuls-OKx/Public/blob/d0c20d99b110b29ccf6b0e50109f7d54ffd88d7a/Koppelvlakspecificaties/Interactiepatronen/request-reply.md) en [subscription registration](https://github.com/Npuls-OKx/Public/blob/d0c20d99b110b29ccf6b0e50109f7d54ffd88d7a/Koppelvlakspecificaties/Interactiepatronen/subscription-registration.md), en het [interactiepatroon OC-P&R](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/Interactiepatronen/onderwijscatalogus-planning-en-roostering.md) |
| Koppelvlakdiensten | [Hoofdstuk 2](#2-interactiespecificatie), en de [dienstenmatrix](README.md#4-koppelvlakdiensten) van de keten |
| Operaties | [Hoofdstuk 3](#3-operaties-en-berichtspecificatie), per dienst, met de link naar het contract |
| JSON-schema's | Per bericht, met de voorbeeldpayload in [voorbeeldpayloads/](voorbeeldpayloads/is-kd-04.payloads.json) |
| Logisch gegevensmodel | De ERD per bericht, gebonden via [schema-binding.json](../../../model/informatiemodel/bron/schema-binding.json), naast het [logisch gegevensmodel](https://github.com/Npuls-OKx/Public/blob/dev/Informatie-en-gegevensmodellen/logisch-gegevensmodel.md) |
| Uitgangspunten en auth-standaard | [Uitgangspunten](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/uitgangspunten.md) en [auth-standaard](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/auth-standaard.md), met wat hier geldt in [README hoofdstuk 5](README.md#5-afspraken-die-elke-dienst-nakomt) |
| Architectuurbesluiten | [ADR 0018](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/adr/0018-enterprise-messaging-patronen-voor-betrouwbare-koppelvlakken.md), [ADR 0026](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/adr/0026-leeruitkomst-als-verbindende-sleutel.md) |

## 2. Interactiespecificatie

![De koppelvlakdiensten over deze koppeling, de aanbiedersdiensten links en de afnemersdiensten rechts](img/diensten-is-kd-04.svg)

Het planningssysteem biedt het aanbod en de verwerkingsuitkomst aan, de catalogus de regelset; daarom staan beide componenten aan beide kanten.

```mermaid
sequenceDiagram
    autonumber
    participant OC as Onderwijscatalogus
    participant PL as Planningssysteem

    PL->>OC: IS-KD-01 O6 [GET /regelsets/{id}]* gepinde versie
    OC-->>PL: 200 regelset
    Note over PL: Keuzes indelen in de capaciteitsgroep
    PL-)OC: O3 [verwerkingsstatus] gelukt, K0037
    OC->>PL: O1 [GET /onderwijsaanbod/{id}]
    PL-->>OC: 200 keuzedeelaanbod, versie 0.2.0
    opt Melding gemist
        OC->>PL: O2 [GET /onderwijsaanbod] specificatieId K0037
    end
```

## 3. Operaties en berichtspecificatie

Elke operatie hier voert een contract uit dat al staat: de terugmelding in [IS-OA-04](../interactieketen-onderwijsaanbod/is-oa-04.md), de regelset in [IS-KD-01](is-kd-01.md). De nummers zijn die van het contract. Een developer bouwt beide een keer; deze interactie zegt wat het keuzedeel aan de berichten toevoegt.

#### planbaar-onderwijsaanbod-aanbieder, bij het planningssysteem

![De dienst planbaar-onderwijsaanbod-aanbieder bij het planningssysteem](img/dienst-planningssysteem-planbaar-onderwijsaanbod-aanbieder.svg)

| Id | Operatie | Contract | Wat het keuzedeel toevoegt |
|---|---|---|---|
| O1 | `GET /onderwijsaanbod/{id}` · ophalen | [IS-OA-04, O1](../interactieketen-onderwijsaanbod/is-oa-04.md#o1--get-onderwijsaanbodid--ophalen) | Het keuzedeelaanbod met zijn eenheid en leergelegenheden op versie `0.2.0`, met de capaciteitsgroep |
| O2 | `GET /onderwijsaanbod` · ophalen | [IS-OA-04, O2](../interactieketen-onderwijsaanbod/is-oa-04.md#o2--get-onderwijsaanbod--ophalen) | Met `specificatieId` van K0037 |

**Bericht: het bijgewerkte keuzedeelaanbod**

Schema [education-offering.json](https://github.com/Npuls-OKx/Public/blob/dev/Informatie-en-gegevensmodellen/schemas/education-offering.json) · voorbeeldpayload [`is-kd-04-bijgewerkt-keuzedeelaanbod.json`](voorbeeldpayloads/is-kd-04-bijgewerkt-keuzedeelaanbod.json)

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
    "Keuzedeel aanbod" {
        string version
    }
    "Onderwijseenheid aanbod" {
        string version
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
    }
    "Leergelegenheid" {
        string version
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
    }
    "Planningsgroep" {
        string groups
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
```

| Lijn | Betekenis |
|---|---|
| `\|\|--o{` | het eerste bestaat uit nul of meer van het tweede |
| `\|\|--\|\|` | het tweede is een soort van het eerste |
| `}o--o{` | de twee hangen samen, met het opschrift erbij |
| `PK` en `FK` | de sleutel van het object, en een verwijzing naar een ander object |
| tekst achter een attribuut | de multipliciteit in dit bericht, en of het veld verplicht is |

<!-- /erd -->

Het bericht volgt de veldtabel van [IS-OA-04, O1](../interactieketen-onderwijsaanbod/is-oa-04.md#o1--get-onderwijsaanbodid--ophalen). Ten opzichte van de terugvoer in IS-KD-02 verandert dit:

| Veld | Voor de keuzes | Na de indeling | Objecttype |
|---|---|---|---|
| `version` | `0.1.0` | `0.2.0`, op elke laag | `Keuzedeel aanbod`, `Onderwijseenheid aanbod`, `Leergelegenheid` |
| `groups` op het eenheid-aanbod | geen | de capaciteitsgroep KD-K0037-28-P7 met `capacity` 24 | `Planningsgroep` |
| het aantal ingedeelden, 18 | geen | geen veld; zie W1 | `Planningsgroep` |
| `status` | `gepland` | `gepland`; F6-06 noemt het fijnmazig gepland, en die waarde kent de lijst niet | de toestand van het aanbod |

#### planbaar-onderwijsaanbod-afnemer, bij de onderwijscatalogus

![De dienst planbaar-onderwijsaanbod-afnemer bij de onderwijscatalogus](img/dienst-onderwijscatalogus-planbaar-onderwijsaanbod-afnemer.svg)

Deze dienst roept O1 en O2 aan, zoals in IS-OA-04.

#### verwerkingsuitkomst-aanbieder, bij het planningssysteem

![De dienst verwerkingsuitkomst-aanbieder bij het planningssysteem](img/dienst-planningssysteem-verwerkingsuitkomst-aanbieder.svg)

| Id | Operatie | Contract | Wat het keuzedeel toevoegt |
|---|---|---|---|
| O3 | webhook `verwerkingsstatus` · melden | [IS-OA-04, O3](../interactieketen-onderwijsaanbod/is-oa-04.md#o3--webhook-verwerkingsstatus--melden) | `gelukt` met het keuzedeelaanbod als `programmeOfferingId` |

**Bericht: de verwerkingsstatus van de indeling**

Schema [processing-status.json](https://github.com/Npuls-OKx/Public/blob/dev/Informatie-en-gegevensmodellen/schemas/processing-status.json) · voorbeeldpayload [`is-kd-04-verwerkingsstatus-gelukt.json`](voorbeeldpayloads/is-kd-04-verwerkingsstatus-gelukt.json)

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
```

| Lijn | Betekenis |
|---|---|
| `}o--o{` | de twee hangen samen, met het opschrift erbij |
| `PK` en `FK` | de sleutel van het object, en een verwijzing naar een ander object |
| tekst achter een attribuut | de multipliciteit in dit bericht, en of het veld verplicht is |

<!-- /erd -->

| Veld | Nederlandse naam | Type | Kardinaliteit | Verplicht | Objecttype | Status |
|---|---|---|---|---|---|---|
| `status` | `status` | enum, hier `gelukt` | 1 | ja | de planpoging op het aanbod | vastgelegd |
| `programmeOfferingId` | `opleidingsaanbodId` | uuid | 0..1 | nee | `Keuzedeel aanbod` | vastgelegd |
| `specificationReference` | `specificatieVerwijzing` | object | 1 | ja | `Keuzedeel specificatie` | vastgelegd |

#### verwerkingsuitkomst-afnemer, bij de onderwijscatalogus

![De dienst verwerkingsuitkomst-afnemer bij de onderwijscatalogus](img/dienst-onderwijscatalogus-verwerkingsuitkomst-afnemer.svg)

Deze dienst host de `callbackUrl` voor O3, zoals in IS-OA-04.

#### keuzeregelset-aanbieder, bij de onderwijscatalogus

![De dienst keuzeregelset-aanbieder bij de onderwijscatalogus](img/dienst-onderwijscatalogus-keuzeregelset-aanbieder.svg)

| Id | Operatie | Contract | Wat het planningssysteem ermee doet |
|---|---|---|---|
| O5 | `GET /regelsets` · ophalen | [IS-KD-01, O5](is-kd-01.md#o5--get-regelsets--ophalen) | De regelset bij de keuzedeelruimte vinden |
| O6 | `GET /regelsets/{id}` · ophalen | [IS-KD-01, O6](is-kd-01.md#o6--get-regelsetsid--ophalen) | De regelset lezen in de versie die bij het keuzemoment hoort |
| O7 | webhook `regelset-gewijzigd` · melden | [IS-KD-01, O7](is-kd-01.md#o7--webhook-regelset-gewijzigd--melden) | Een nieuwe versie oppakken bij de volgende indeling |

Het bericht is dat van IS-KD-01, met dezelfde payload. Zo deelt de planner in volgens dezelfde regel als waarop Jochem koos.

#### keuzeregelset-afnemer, bij het planningssysteem

![De dienst keuzeregelset-afnemer bij het planningssysteem](img/dienst-planningssysteem-keuzeregelset-afnemer.svg)

Deze dienst roept O5 en O6 aan en host de `callbackUrl` voor O7.

#### afleverabonnement-aanbieder, bij het planningssysteem en bij de onderwijscatalogus

![De dienst afleverabonnement-aanbieder bij het planningssysteem](img/dienst-planningssysteem-afleverabonnement-aanbieder.svg)

![De dienst afleverabonnement-aanbieder bij de onderwijscatalogus](img/dienst-onderwijscatalogus-afleverabonnement-aanbieder.svg)

| Id | Operatie | Contract | Wat het keuzedeel toevoegt |
|---|---|---|---|
| O4 | `POST /abonnementen` · aanleveren, bij het planningssysteem | [IS-OA-04, O4](../interactieketen-onderwijsaanbod/is-oa-04.md#o4--post-abonnementen--aanleveren) | niets; de catalogus registreert zich voor `verwerkingsstatus` |
| O9 | `POST /abonnementen` · aanleveren, bij de catalogus | [IS-KD-01, O9](is-kd-01.md#o9--post-abonnementen--aanleveren) | Het planningssysteem registreert zich voor `regelset-gewijzigd` |

#### afleverabonnement-afnemer, bij de onderwijscatalogus en bij het planningssysteem

![De dienst afleverabonnement-afnemer bij de onderwijscatalogus](img/dienst-onderwijscatalogus-afleverabonnement-afnemer.svg)

![De dienst afleverabonnement-afnemer bij het planningssysteem](img/dienst-planningssysteem-afleverabonnement-afnemer.svg)

Deze dienst registreert het eigen afleveradres bij de ander met O4 of O9.

## 4. Werkbrieven: de issueset die hieruit volgt

| Nr | Wat erbij moet | In welk schema of document | Versie-impact |
|---|---|---|---|
| W1 | Het aantal ingedeelden per groep, naast `capacity` | `group.json` | Optioneel additief (MINOR) |
| W2 | Een statuswaarde voor fijnmazig gepland, of de vaststelling dat `gepland` beide treden dekt | `education-offering.json`, enum `status` | Additief, MAJOR voor wie op de gesloten lijst valideert |

## 5. Wat open blijft

| Punt | Stand |
|---|---|
| Of de capaciteitsgroep op het aanbod een `Planningsgroep` of een `Plaatsingsgroep` is | S14 in [signaleringen.md](signaleringen.md), gelijk met W5 van IS-OA-04 |
| Of keuzemoment en planning op dezelfde voorwaarde-regel rusten | S26 in [signaleringen.md](signaleringen.md); deze interactie claimt daarvoor keuzeregelset-afnemer bij het planningssysteem |
