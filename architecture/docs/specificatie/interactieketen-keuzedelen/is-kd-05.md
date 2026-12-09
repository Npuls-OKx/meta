# IS-KD-05 Keuzes naar de kernregistratie en inschrijving terug

| | |
|---|---|
| **Document doel** | Zet uiteen hoe het studentkeuzesysteem de keuze van een student op een keuzedeel aan de kernregistratie aanlevert, en hoe de kernregistratie de inschrijving op dat keuzedeel terugmeldt, ten behoeve van de bouw of de verificatie van een implementatie volgens deze specificatie |
| **Doelgroep** | De implementatiespecialist en de tester bij een instelling of een leverancier, en wie een profiel of consumer bouwt |
| **Dient als input voor** | De bouw van het koppelvlak, de testgevallen erbij, en de acceptatie van een opgeleverde koppeling |
| **Kaderstelling** | De [interactieketen keuzedelen](README.md), het [informatiemodel OKx](../../../model/informatiemodel/informatiemodel.md), beeld F6-08 en F6-11 van de [voorbeelduitwerking](../../../model/informatiemodel/leerroute-uitwerking-model-lr1-jochem.md#f6-08---studentkeuzesysteem-stuurt-jochems-verbintenissen-op-k0037-naar-de-kernregistratie), en de contracten van [IS-SI-01](https://github.com/Npuls-OKx/meta/blob/c00187a8b97f6cbd20b5a9623a15244ad2ca3405/architecture/docs/specificatie/interactieketen-student-instroom/is-si-01.md) en [IS-SI-02](https://github.com/Npuls-OKx/meta/blob/c00187a8b97f6cbd20b5a9623a15244ad2ca3405/architecture/docs/specificatie/interactieketen-student-instroom/is-si-02.md) |
| **Inhoud** | Zeven operaties, elk met een link naar het contract dat haar draagt, twee berichten met de keuzedeelpayload, en twee voorbeeldpayloads die valideren |
| **Status** | Voorstel: de contracten staan in de keten student-instroom ([PR 387](https://github.com/Npuls-OKx/meta/pull/387)), als voorstel |

De lading: de keuze van Jochem voor K0037 als aanmelding op het keuzedeelaanbod, en terug de verbintenis in de toestand `ingeschreven`. De uuid's komen uit [casus.md](casus.md).

## 1. Interactie

| Bronsysteem | Doelsysteem | Koppeling | Beeld | Status | Applicatiedienst |
|---|---|---|---|---|---|
| Student Keuze Systeem (SKS) | Kernregistratie systeem studenten (KRS) | SKS naar KRS, op de hoofdplaat met het opschrift Student opleidingsprogramma verbintenis (type: keuzedeel/credential) | F6-08 | Voorstel | Het [studentkeuzesysteem](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/Applicatiecomponenten/studentkeuzesysteem.md) levert de keuze aan; de kernregistratie in het [studentinformatiesysteem](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/Applicatiecomponenten/studentinformatiesysteem.md) neemt in |
| Kernregistratie systeem studenten (KRS), bezitter van de verbintenis vanaf de inschrijving | Student Keuze Systeem (SKS) | KRS naar SKS, op de hoofdplaat met het opschrift Student, opleidingsprogramma verbintenis, relevante groepen | F6-11 | Voorstel | De kernregistratie meldt en ontsluit de verbintenis; het studentkeuzesysteem haalt op |

![Beeld F6-08: Jochems verbintenissen op K0037 en op D1-K1, in de toestand aangemeld, van het studentkeuzesysteem naar de kernregistratie](../../../model/informatiemodel/img/regels/f6-08-studentkeuzesysteem-stuurt-jochems-verbintenissen-op-k0037-naar-de-kernregistratie.svg)

De keuze gaat als aanmelding naar de kernregistratie, die haar formeel vastlegt. Tot de inschrijving bezit het studentkeuzesysteem de verbintenis, daarna de kernregistratie.

![Beeld F6-11: dezelfde verbintenissen, nu ingeschreven, van de kernregistratie terug naar het studentkeuzesysteem](../../../model/informatiemodel/img/regels/f6-11-kernregistratie-meldt-de-inschrijving-op-k0037-terug-aan-het-studentkeuzesysteem.svg)

De terugmelding sluit de keuze af: het studentkeuzesysteem toont Jochem dat hij is ingeschreven. Of deze lijn de terugmelding draagt, staat als vraag bij de regel (#579).

De inschrijving ontstaat in [F6-09](../../../model/informatiemodel/leerroute-uitwerking-model-lr1-jochem.md#f6-09---studentadministratie-schrijft-jochem-in-op-het-keuzedeel), waar de studentadministratie Jochem inschrijft. De stromen staan op de [hoofdplaat van deze keten](img/hoofdplaat-keuzedelen.svg) als IS-KD-05.

| Applicatiecomponent | Functie in deze interactie |
|---|---|
| Student Keuze Systeem (SKS) | Levert de keuze aan, neemt de verwerkingsuitkomst aan, en haalt de verbintenis na de inschrijving op |
| Kernregistratie systeem studenten (KRS) | Neemt de keuze in, schrijft in, meldt de uitkomst en de nieuwe toestand, en ontsluit de verbintenis |

| Product van de solutionlaag | Waar het staat |
|---|---|
| Interactie | Deze tabel en de [hoofdplaat](img/hoofdplaat-keuzedelen.svg) |
| Applicatiecomponenten | [studentkeuzesysteem](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/Applicatiecomponenten/studentkeuzesysteem.md) en [studentinformatiesysteem](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/Applicatiecomponenten/studentinformatiesysteem.md) in Public |
| Interactiepatroon | [asynchronous request-reply](https://github.com/Npuls-OKx/Public/blob/d0c20d99b110b29ccf6b0e50109f7d54ffd88d7a/Koppelvlakspecificaties/Interactiepatronen/asynchronous-request-reply.md) voor O1 tot en met O3, [event notification](https://github.com/Npuls-OKx/Public/blob/d0c20d99b110b29ccf6b0e50109f7d54ffd88d7a/Koppelvlakspecificaties/Interactiepatronen/event-notification.md) en [request-reply](https://github.com/Npuls-OKx/Public/blob/d0c20d99b110b29ccf6b0e50109f7d54ffd88d7a/Koppelvlakspecificaties/Interactiepatronen/request-reply.md) voor de terugmelding, [subscription registration](https://github.com/Npuls-OKx/Public/blob/d0c20d99b110b29ccf6b0e50109f7d54ffd88d7a/Koppelvlakspecificaties/Interactiepatronen/subscription-registration.md) voor O4 |
| Koppelvlakdiensten | [Hoofdstuk 2](#2-interactiespecificatie), en de [dienstenmatrix](README.md#4-koppelvlakdiensten) van de keten |
| Operaties | [Hoofdstuk 3](#3-operaties-en-berichtspecificatie), per dienst, met de link naar het contract |
| JSON-schema's | Per bericht, met de voorbeeldpayload in [voorbeeldpayloads/](voorbeeldpayloads/is-kd-05.payloads.json) |
| Logisch gegevensmodel | De ERD per bericht, naast het [logisch gegevensmodel](https://github.com/Npuls-OKx/Public/blob/dev/Informatie-en-gegevensmodellen/logisch-gegevensmodel.md) in Public |
| Uitgangspunten en auth-standaard | [Uitgangspunten](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/uitgangspunten.md) en [auth-standaard](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/auth-standaard.md), met wat hier geldt in [README hoofdstuk 5](README.md#5-afspraken-die-elke-dienst-nakomt) |
| Architectuurbesluiten | [ADR 0008](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/adr/0008-scope-planning-eerst-intra-instelling.md), [ADR 0009](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/adr/0009-sks-svs-rollenverdeling-keuze-vs-resultaat-voortgang.md), [ADR 0018](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/adr/0018-enterprise-messaging-patronen-voor-betrouwbare-koppelvlakken.md) |

## 2. Interactiespecificatie

![De koppelvlakdiensten over deze koppeling, de aanbiedersdiensten links en de afnemersdiensten rechts](img/diensten-is-kd-05.svg)

De kernregistratie biedt elke dienst aan en het studentkeuzesysteem neemt af: de inname, de verwerkingsuitkomst en de verbintenistoestand.

```mermaid
sequenceDiagram
    autonumber
    participant SKS as Studentkeuzesysteem
    participant KRS as Kernregistratie

    SKS->>KRS: O4 [POST /abonnementen]* aanmelding-verwerkt, verbintenistoestand-gewijzigd
    KRS-->>SKS: 201 abonnement-id
    SKS->>KRS: O1 [POST /aanmeldingen]* keuze K0037
    KRS-->>SKS: 202 aanmelding-id
    Note over KRS: Studentadministratie schrijft in
    KRS-)SKS: O3 [aanmelding-verwerkt]* ingeschreven
    KRS-)SKS: O6 [verbintenistoestand-gewijzigd]* aangemeld naar ingeschreven
    SKS->>KRS: O5 [GET /verbintenissen]* aanbodId K0037
    KRS-->>SKS: 200 verbintenissen, ingeschreven
```

De nummers zijn die van deze interactie; de tabel per dienst zegt welke operatie van IS-SI-01 of IS-SI-02 erachter zit. Een `*` markeert wat voorstel is.

## 3. Operaties en berichtspecificatie

Elke operatie hier voert een contract uit dat in de keten student-instroom staat: de inname van de aanmelding in IS-SI-01, en de verbintenistoestand in IS-SI-02. Een keuze voor een keuzedeel is een aanmelding op het keuzedeelaanbod (F6-04), en daarom loopt zij langs dezelfde inname als de aanmelding voor een opleiding. De foutafhandeling staat in de contracten, de objecttypen in het [informatiemodel](../../../model/informatiemodel/informatiemodel.md).

#### aanmelding-inname-aanbieder, bij de kernregistratie

![De dienst aanmelding-inname-aanbieder bij de kernregistratie](img/dienst-kernregistratie-systeem-studenten-krs-aanmelding-inname-aanbieder.svg)

| Id | Operatie | Contract | Wat het keuzedeel toevoegt |
|---|---|---|---|
| O1 | `POST /aanmeldingen` · aanleveren | [IS-SI-01, O1](https://github.com/Npuls-OKx/meta/blob/c00187a8b97f6cbd20b5a9623a15244ad2ca3405/architecture/docs/specificatie/interactieketen-student-instroom/is-si-01.md#o1--post-aanmeldingen--aanleveren) | `offeringId` wijst het keuzedeelaanbod aan; het studentkeuzesysteem levert aan in plaats van de voorziening voor centraal aanmelden |
| O2 | `GET /aanmeldingen/{id}` · ophalen | [IS-SI-01, O2](https://github.com/Npuls-OKx/meta/blob/c00187a8b97f6cbd20b5a9623a15244ad2ca3405/architecture/docs/specificatie/interactieketen-student-instroom/is-si-01.md#o2--get-aanmeldingenid--ophalen) | niets |

**Bericht: de keuze als aanmelding**

Schema `application.json` uit de keten student-instroom ([vastgepind](https://github.com/Npuls-OKx/meta/blob/c00187a8b97f6cbd20b5a9623a15244ad2ca3405/architecture/docs/specificatie/interactieketen-student-instroom/schemas/application.json)) · voorbeeldpayload [`is-kd-05-keuze.json`](voorbeeldpayloads/is-kd-05-keuze.json)

<!-- erd -->
```mermaid
erDiagram
    "Keuzedeel aanbod" }o--o{ "Aanmelding" : "Op basis van"
    "Aanmelding" {
        uuid id PK "0..1"
        string externalId FK "1, verplicht"
    }
    "Student" {
        object person "1, verplicht"
    }
    "Keuzedeel aanbod" {
        uuid offeringId FK "1, verplicht"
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
| `id` | `id` | uuid | 0..1 | nee | `Aanmelding` | voorstel |
| `externalId`, `submittedAt` | `externeId`, `ingediendOp` | string, date-time | 1 | ja | `Aanmelding`, met de sleutel bij het studentkeuzesysteem | voorstel |
| `person` | `persoon` | object: `identifier`, `givenName`, `familyName`, `dateOfBirth` | 1 | ja | `Student`, als persoon | voorstel; zie W2 |
| `offeringId`, `offeringVersion` | `aanbodId`, `aanbodVersie` | uuid, semver | 1 | ja | `Keuzedeel aanbod` | voorstel |
| `state` | `toestand` | enum, hier `aangemeld` | 0..1 | nee | de toestand van de verbintenis die op de aanmelding volgt | voorstel |

#### aanmelding-inname-afnemer, bij het studentkeuzesysteem

![De dienst aanmelding-inname-afnemer bij het studentkeuzesysteem](img/dienst-student-keuze-systeem-sks-aanmelding-inname-afnemer.svg)

Deze dienst roept O1 en O2 aan bij de kernregistratie.

#### verwerkingsuitkomst-aanbieder, bij de kernregistratie

![De dienst verwerkingsuitkomst-aanbieder bij de kernregistratie](img/dienst-kernregistratie-systeem-studenten-krs-verwerkingsuitkomst-aanbieder.svg)

| Id | Operatie | Contract | Wat het keuzedeel toevoegt |
|---|---|---|---|
| O3 | webhook `aanmelding-verwerkt` · melden | [IS-SI-01, O3](https://github.com/Npuls-OKx/meta/blob/c00187a8b97f6cbd20b5a9623a15244ad2ca3405/architecture/docs/specificatie/interactieketen-student-instroom/is-si-01.md#o3--webhook-aanmelding-verwerkt--melden) | niets; de uitkomst van de inname van de keuze |

#### verwerkingsuitkomst-afnemer, bij het studentkeuzesysteem

![De dienst verwerkingsuitkomst-afnemer bij het studentkeuzesysteem](img/dienst-student-keuze-systeem-sks-verwerkingsuitkomst-afnemer.svg)

Deze dienst host de `callbackUrl` voor O3.

#### verbintenistoestand-aanbieder, bij de kernregistratie

![De dienst verbintenistoestand-aanbieder bij de kernregistratie](img/dienst-kernregistratie-systeem-studenten-krs-verbintenistoestand-aanbieder.svg)

| Id | Operatie | Contract | Wat het keuzedeel toevoegt |
|---|---|---|---|
| O5 | `GET /verbintenissen` · ophalen | [IS-SI-02, O1](https://github.com/Npuls-OKx/meta/blob/c00187a8b97f6cbd20b5a9623a15244ad2ca3405/architecture/docs/specificatie/interactieketen-student-instroom/is-si-02.md#o1--get-verbintenissen--ophalen) | `aanbodId` wijst het keuzedeelaanbod aan; het bericht staat in [IS-KD-06](is-kd-06.md#3-operaties-en-berichtspecificatie) |
| O6 | webhook `verbintenistoestand-gewijzigd` · melden | [IS-SI-02, O2](https://github.com/Npuls-OKx/meta/blob/c00187a8b97f6cbd20b5a9623a15244ad2ca3405/architecture/docs/specificatie/interactieketen-student-instroom/is-si-02.md#o2--webhook-verbintenistoestand-gewijzigd--melden) | De overgang van `aangemeld` naar `ingeschreven` op de verbintenis op het keuzedeel |

**Bericht: de inschrijving gemeld**

Schema `offering-association-changed.json` uit de keten student-instroom ([vastgepind](https://github.com/Npuls-OKx/meta/blob/c00187a8b97f6cbd20b5a9623a15244ad2ca3405/architecture/docs/specificatie/interactieketen-student-instroom/schemas/offering-association-changed.json)) · voorbeeldpayload [`is-kd-05-melding-ingeschreven.json`](voorbeeldpayloads/is-kd-05-melding-ingeschreven.json)

<!-- erd -->
```mermaid
erDiagram
    "Keuzedeel aanbod" }o--o{ "Keuzedeel aanbod verbintenis" : "hangt samen met"
    "Keuzedeel aanbod verbintenis" {
        uuid associationId FK "1, verplicht"
        enum associationType "1, verplicht"
    }
    "Student" {
        uuid studentId FK "1, 0..1, verplicht"
    }
    "Keuzedeel aanbod" {
        uuid studentId FK "1, 0..1, verplicht"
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
| `associationId` | `verbintenisId` | uuid | 1 | ja | `Keuzedeel aanbod verbintenis` | voorstel |
| `associationType` | `verbintenisType` | enum, hier `opleidingsprogramma-aanbod-verbintenis` | 1 | ja | `Keuzedeel aanbod verbintenis` als specialisatie | voorstel; W1 van [IS-KD-03](is-kd-03.md#4-werkbrieven-de-issueset-die-hieruit-volgt) |
| `studentId`, `programmeOfferingId` | `studentId`, `opleidingsprogrammaAanbodId` | uuid | 1, 0..1 | ja, nee | `Student`, `Keuzedeel aanbod` | voorstel |
| `oldState`, `newState` | `oudeToestand`, `nieuweToestand` | enum, hier `aangemeld` naar `ingeschreven` | 0..1, 1 | nee, ja | de toestand van de verbintenis | voorstel |
| `eventId`, `occurredAt` | `eventId`, `tijdstip` | uuid, date-time | 1 | ja | kanaaleigenschappen | voorstel |

#### verbintenistoestand-afnemer, bij het studentkeuzesysteem

![De dienst verbintenistoestand-afnemer bij het studentkeuzesysteem](img/dienst-student-keuze-systeem-sks-verbintenistoestand-afnemer.svg)

Deze dienst host de `callbackUrl` voor O6 en roept O5 aan, zoals in IS-SI-02.

#### afleverabonnement-aanbieder, bij de kernregistratie

![De dienst afleverabonnement-aanbieder bij de kernregistratie](img/dienst-kernregistratie-systeem-studenten-krs-afleverabonnement-aanbieder.svg)

| Id | Operatie | Contract | Wat het keuzedeel toevoegt |
|---|---|---|---|
| O4 | `POST /abonnementen` · aanleveren | [IS-SI-02, O5](https://github.com/Npuls-OKx/meta/blob/c00187a8b97f6cbd20b5a9623a15244ad2ca3405/architecture/docs/specificatie/interactieketen-student-instroom/is-si-02.md#o5--post-abonnementen--aanleveren) | het studentkeuzesysteem registreert zich voor `aanmelding-verwerkt` en `verbintenistoestand-gewijzigd` |

#### afleverabonnement-afnemer, bij het studentkeuzesysteem

![De dienst afleverabonnement-afnemer bij het studentkeuzesysteem](img/dienst-student-keuze-systeem-sks-afleverabonnement-afnemer.svg)

Deze dienst registreert de `callbackUrl` van het studentkeuzesysteem bij de kernregistratie met O4.

## 4. Werkbrieven: de issueset die hieruit volgt

| Nr | Wat erbij moet | In welk schema of document | Versie-impact |
|---|---|---|---|
| W1 | Het studentkeuzesysteem als afnemer van de inname, naast de voorziening voor centraal aanmelden | de dienstpagina van aanmelding-inname | Een claim erbij, zonder schemagevolg |
| W2 | Een aanmelding door een student die al ingeschreven is, met `studentId` in plaats van `person`: de kernregistratie kent hem al, en een geboortedatum hoort niet in een keuze | `application.json` van de keten student-instroom, met `person` voorwaardelijk | Optioneel additief, MAJOR als `person` voorwaardelijk wordt |

## 5. Wat open blijft

| Punt | Stand |
|---|---|
| Of de lijn KRS naar SKS de terugmelding van de inschrijving draagt | de vraag bij F6-11 in de voorbeelduitwerking (#579) |
| Of de keuze een aanmelding is, of een verbintenis die het studentkeuzesysteem ontsluit zoals in IS-KD-03 | [signaleringen.md](signaleringen.md); deze interactie volgt het plan: de keuze als aanmelding |
| De herkomst van de inschrijving op het keuzedeel als `Inschrijving`-object, dat geen veld in het bericht heeft | de inschrijving staat als toestand op de verbintenis |
