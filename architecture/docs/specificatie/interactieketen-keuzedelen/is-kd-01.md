# IS-KD-01 Specificatie en keuzeregels naar het studentkeuzesysteem

| | |
|---|---|
| **Document doel** | Zet uiteen hoe de onderwijscatalogus de keuzedeelruimte met haar keuzedelen en de regelset die de keuze begrenst aan het studentkeuzesysteem levert, en hoe het studentkeuzesysteem de uitkomst van het inrichten terugmeldt, ten behoeve van de bouw of de verificatie van een implementatie volgens deze specificatie |
| **Doelgroep** | De implementatiespecialist en de tester bij een instelling of een leverancier, en wie een profiel of consumer bouwt |
| **Dient als input voor** | De bouw van het koppelvlak, de testgevallen erbij, en de acceptatie van een opgeleverde koppeling |
| **Kaderstelling** | De [interactieketen keuzedelen](README.md), het [informatiemodel OKx](../../../model/informatiemodel/informatiemodel.md), beeld F6-02 van de [voorbeelduitwerking](../../../model/informatiemodel/leerroute-uitwerking-model-lr1-jochem.md#f6-02---onderwijscatalogus-ontsluit-specificatie-en-keuzeregels-naar-het-studentkeuzesysteem), de [keuze-requirements](../student-keuze/keuze-requirements.md) en de [getypeerde regelsetvorm](../student-keuze/regelset-payload.md) |
| **Inhoud** | Negen operaties met hun statuscodes, twaalf berichten met hun velden, de kiesbaarheidsuitkomst als evaluatie, en zeventien voorbeeldpayloads die valideren |
| **Status** | Deels vastgelegd: de opvraag van de specificatie, haar delta en haar lijst, de drie meldingen over een specificatie en het abonnement staan op de componentpagina van de [onderwijscatalogus](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/Applicatiecomponenten/onderwijscatalogus.md). De regelset als eigen resource, de verwerkingsuitkomst van het keuzemoment en de kiesbaarheidsuitkomst zijn voorstel |

De lading: de keuzedeelruimte van 720 SBU met haar keuzedelen als keuzeopties, elk met studielast en kiesbaarheidsklasse, en de regelset in de getypeerde vorm uit besluit B2. De uuid's, de versies en de namen komen uit [casus.md](casus.md); de keuzedeelruimte en de regelset dragen dezelfde sleutel als in de [keten onderwijsaanbod](../interactieketen-onderwijsaanbod/README.md), waar [IS-OA-01](../interactieketen-onderwijsaanbod/is-oa-01.md) ze aan de catalogus levert.

## 1. Interactie

| Bronsysteem | Doelsysteem | Koppeling | Beeld | Status | Applicatiedienst |
|---|---|---|---|---|---|
| Onderwijscatalogus (bezitter van de specificaties en de regelsets, [U3](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/uitgangspunten.md#u3-resource-eigenaarschap)) | Student Keuze Systeem (SKS) | OC naar SKS, op de hoofdplaat met het opschrift Onderwijsprogramma aanbod, zonder koppelingspecificatie | F6-02, met de regels in [leerroute-uitwerking-model-lr1.json](../../../model/informatiemodel/leerroute-uitwerking-model-lr1.json) | De lijn staat op de hoofdplaat; het contract is deels vastgelegd | De [onderwijscatalogus](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/Applicatiecomponenten/onderwijscatalogus.md) ontsluit specificaties en regelsets; het [studentkeuzesysteem](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/Applicatiecomponenten/studentkeuzesysteem.md) neemt af en meldt de verwerkingsuitkomst terug |

![Beeld F6-02: de keuzedeelspecificatie K0037 met haar eenheid en leeronderdelen, K0262, en de student keuze regelset met twee blokken, van de onderwijscatalogus naar het studentkeuzesysteem](../../../model/informatiemodel/img/regels/f6-02-onderwijscatalogus-ontsluit-specificatie-en-keuzeregels-naar-het-studentkeuzesysteem.svg)

Links staat wat de catalogus bezit, rechts het studentkeuzesysteem dat het keuzemoment inricht. De regelset reist als eigen object mee: het studentkeuzesysteem leidt de kiesbare lijst zelf af, en het planningssysteem leest dezelfde regel.

De specificaties ontstaan in [F1-08](../../../model/informatiemodel/leerroute-uitwerking-model-lr1-jochem.md#f1-08---onderwijsontwerper-geeft-keuzedelen-en-minor-een-eigen-specificatie), en de stroom staat op de [hoofdplaat van deze keten](img/hoofdplaat-keuzedelen.svg) als IS-KD-01.

De taak van deze interactie in het proces: voordat Jochem kan kiezen, moet het studentkeuzesysteem weten welke keuzedelen in zijn keuzedeelruimte passen en welke regels die keuze begrenzen. Zij staat aan het begin van [fase 6](../../../model/informatiemodel/leerroute-uitwerking-model-lr1-jochem.md#fase-6-organiseren-van-keuzemomenten).

| Applicatiecomponent | Functie in deze interactie |
|---|---|
| Onderwijscatalogus | Meldt dat een specificatie beschikbaar of gewijzigd is, ontsluit de structuur, haar delta en haar lijst, ontsluit de regelsets met hun versies, en neemt de verwerkingsuitkomst van het keuzemoment aan |
| Student Keuze Systeem (SKS) | Legt zijn afleveradres vast, haalt de keuzedeelruimte en de regelset op, richt het keuzemoment in, meldt de uitkomst daarvan terug, en bepaalt per student de kiesbaarheid |

| Product van de solutionlaag | Waar het staat |
|---|---|
| Interactie | Deze tabel en de [hoofdplaat](img/hoofdplaat-keuzedelen.svg) |
| Applicatiecomponenten | [onderwijscatalogus](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/Applicatiecomponenten/onderwijscatalogus.md) en [studentkeuzesysteem](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/Applicatiecomponenten/studentkeuzesysteem.md) in Public |
| Interactiepatroon | [event notification](https://github.com/Npuls-OKx/Public/blob/d0c20d99b110b29ccf6b0e50109f7d54ffd88d7a/Koppelvlakspecificaties/Interactiepatronen/event-notification.md) voor O1 en O7, [request-reply](https://github.com/Npuls-OKx/Public/blob/d0c20d99b110b29ccf6b0e50109f7d54ffd88d7a/Koppelvlakspecificaties/Interactiepatronen/request-reply.md) voor O2 tot en met O6, [asynchronous request-reply](https://github.com/Npuls-OKx/Public/blob/d0c20d99b110b29ccf6b0e50109f7d54ffd88d7a/Koppelvlakspecificaties/Interactiepatronen/asynchronous-request-reply.md) voor O8, [subscription registration](https://github.com/Npuls-OKx/Public/blob/d0c20d99b110b29ccf6b0e50109f7d54ffd88d7a/Koppelvlakspecificaties/Interactiepatronen/subscription-registration.md) voor O9 |
| Koppelvlakdiensten | [Hoofdstuk 2](#2-interactiespecificatie), en de [dienstenmatrix](README.md#4-koppelvlakdiensten) van de keten |
| Operaties | [Hoofdstuk 3](#3-operaties-en-berichtspecificatie), per dienst |
| JSON-schema's | Per bericht, met de voorbeeldpayload in [voorbeeldpayloads/](voorbeeldpayloads/is-kd-01.payloads.json) en de stand in [schemas/](schemas/README.md) |
| Logisch gegevensmodel | De ERD per bericht, gebonden aan het informatiemodel via [schema-binding.json](../../../model/informatiemodel/bron/schema-binding.json), naast het [logisch gegevensmodel](https://github.com/Npuls-OKx/Public/blob/dev/Informatie-en-gegevensmodellen/logisch-gegevensmodel.md) in Public |
| Uitgangspunten en auth-standaard | [Uitgangspunten](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/uitgangspunten.md) en [auth-standaard](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/auth-standaard.md), met wat hier geldt in [README hoofdstuk 5](README.md#5-afspraken-die-elke-dienst-nakomt) |
| Architectuurbesluiten | [ADR 0003](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/adr/0003-student-kiest-leeruitkomsten-domeinprincipes.md), [ADR 0008](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/adr/0008-scope-planning-eerst-intra-instelling.md), [ADR 0009](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/adr/0009-sks-svs-rollenverdeling-keuze-vs-resultaat-voortgang.md), [ADR 0018](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/adr/0018-enterprise-messaging-patronen-voor-betrouwbare-koppelvlakken.md), [ADR 0020](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/adr/0020-curriculumontwerp-onderwijscatalogus-happy-flow-synchronisatie-en-federatie-adopt-klonen.md), [ADR 0026](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/adr/0026-leeruitkomst-als-verbindende-sleutel.md); de open keuzes staan in [signaleringen.md](signaleringen.md) |

De status per regel hieronder zegt waar een artefact staat.

| Status | Waar het artefact staat |
|---|---|
| `vastgelegd` | [Npuls-OKx/Public](https://github.com/Npuls-OKx/Public/tree/dev/Koppelvlakspecificaties) draagt hem: een pad op een componentpagina, een enumwaarde in een melding of een schema in [Informatie-en-gegevensmodellen](https://github.com/Npuls-OKx/Public/tree/dev/Informatie-en-gegevensmodellen/schemas) |
| `voorstel` | Deze specificatie stelt hem voor, onderbouwd uit [de casus](casus.md) en het [informatiemodel](../../../model/informatiemodel/informatiemodel.md), met de werkbrief erbij. Een voorgesteld schema draagt een `$id` die eindigt op `/voorstel` |

## 2. Interactiespecificatie

![De koppelvlakdiensten over deze koppeling, de aanbiedersdiensten links en de afnemersdiensten rechts](img/diensten-is-kd-01.svg)

De aanbiedersdienst en de afnemersdienst staan als twee eigen blokken tegenover elkaar. Bij de verwerkingsuitkomst levert het studentkeuzesysteem en neemt de catalogus af, en daarom staan beide componenten aan beide kanten.

```mermaid
sequenceDiagram
    autonumber
    participant OC as Onderwijscatalogus
    participant SKS as Studentkeuzesysteem

    SKS->>OC: O9 [POST /abonnementen] callbackUrl, events
    OC-->>SKS: 201 abonnement-id
    OC->>SKS: O9 [POST /abonnementen] bij het SKS, events verwerkingsuitkomst*
    SKS-->>OC: 201 abonnement-id
    OC-)SKS: O1 [specificatie-beschikbaar] keuzedeelruimte, versie
    SKS->>OC: O2 [GET /onderwijsspecificaties/{id}] versie
    OC-->>SKS: 200 keuzedeelruimte met keuzeopties en regelsetverwijzing
    SKS->>OC: O6 [GET /regelsets/{id}]* versie
    OC-->>SKS: 200 regelset met bereiken en regels
    Note over SKS: Keuzemoment inrichten
    alt Ingericht
        SKS-)OC: O8 [verwerkingsuitkomst]* gelukt, keuzemoment
    else Regelset niet te evalueren
        SKS-)OC: O8 [verwerkingsuitkomst]* nietGelukt, onbekendRegeltype
    end
    opt Wijziging tijdens een open keuzemoment
        OC-)SKS: O1 [specificatie-gewijzigd] of O7 [regelset-gewijzigd]*
        SKS->>OC: O3 [GET /onderwijsspecificaties/{id}/delta] of O6
    end
    opt Melding gemist
        SKS->>OC: O4 [GET /onderwijsspecificaties] en O5 [GET /regelsets]*
    end
```

Een `*` markeert een pad of melding die voorstel is.

## 3. Operaties en berichtspecificatie

Een operatie is een pad met een methode erop, of een melding. Zij draagt een nummer dat terugkomt in het sequentiediagram hierboven. `OC` is de onderwijscatalogus, `SKS` het studentkeuzesysteem.

Een leverancier claimt een dienst. Hier staat per dienst wat die claim kost: welke operaties erbij horen, met hun parameters, hun request body en hun responses.

| Patroon | Wie levert het gegeven | Wie bouwt het endpoint | Wie roept aan |
|---|---|---|---|
| Ophalen | de aanbieder | de aanbieder | de afnemer |
| Aanleveren | de afnemer | de aanbieder | de afnemer |
| Melden | de aanbieder | de afnemer, op haar `callbackUrl` | de aanbieder |

Een query parameter verandert het endpoint niet. Het contract staat bij de dienst die het endpoint bouwt; de tegenhanger wijst ernaar. De afspraken die voor elke dienst in deze keten gelden, staan in de [interactieketen](README.md#5-afspraken-die-elke-dienst-nakomt); elk verzoek en elke aflevering draagt `Authorization: Bearer <token>` volgens de [auth-standaard](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/auth-standaard.md).

Elk veld in een berichttabel komt uit een schema in [Informatie-en-gegevensmodellen/schemas](https://github.com/Npuls-OKx/Public/tree/dev/Informatie-en-gegevensmodellen/schemas) of uit [schemas/](schemas/README.md) van deze keten. De sleutel in de payload draagt de Engelse naam uit het schema, met de Nederlandse naam uit `DutchName` ernaast; enumwaarden blijven Nederlands. De objecten staan plat met verwijzingen ([U7](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/uitgangspunten.md#u7-payload-plat-met-verwijzingen-en-de-sleutelconventie)). De objecttypen komen uit het [informatiemodel OKx](../../../model/informatiemodel/informatiemodel.md), en het [logisch gegevensmodel](https://github.com/Npuls-OKx/Public/blob/dev/Informatie-en-gegevensmodellen/logisch-gegevensmodel.md) in Public draagt hun attributen.

**Foutafhandeling**

| Code | Wanneer | Lichaam |
|---|---|---|
| `200 OK` | De opvraag is uitgevoerd, of een melding is aangenomen. Een afwijzend oordeel en een lege lijst zijn ook een 200 | De respons, of leeg bij een melding |
| `201 Created` | Een abonnement is vastgelegd | Het abonnement met zijn `id` |
| `304 Not Modified` | De opgevraagde versie is ongewijzigd ten opzichte van `If-None-Match` | Geen |
| `400 Bad Request` | Een verplichte parameter ontbreekt, een waarde is niet te lezen, of twee parameters sluiten elkaar uit | Het foutbericht |
| `401 Unauthorized` en `403 Forbidden` | Het token ontbreekt, is verlopen, of mist de claim voor deze operatie | Het foutbericht |
| `404 Not Found` | De sleutel in het pad bestaat niet, of de gevraagde versie bestaat niet | Het foutbericht |
| `503 Service Unavailable` | De aanbieder neemt tijdelijk geen verzoeken aan | Het foutbericht, met `Retry-After` |

**Bericht: het foutbericht**

Schema [request-error.json](schemas/request-error.json) · voorbeeldpayload [`is-kd-01-foutbericht.json`](voorbeeldpayloads/is-kd-01-foutbericht.json)

<!-- erd -->
Dit bericht draagt geen objecttype uit het informatiemodel: de velden zijn eigenschappen van het contract.
<!-- /erd -->

| Veld | Nederlandse naam | Type | Kardinaliteit | Verplicht | Objecttype | Status |
|---|---|---|---|---|---|---|
| `error.code` | `fout.code` | enum: `parameterOntbreekt`, `parameterNietTeLezen`, `parametersSluitenUit`, `onbekendeSleutel`, `onbekendeVersie`, `geenToegang` | 1 | ja | contracteigenschap | voorstel (W11) |
| `error.description` | `fout.omschrijving` | string | 1 | ja | contracteigenschap | voorstel (W11) |
| `error.involvedParameters` | `fout.betrokkenParameters` | array van string | 0..n | nee | contracteigenschap | voorstel (W11) |

Een oordeel dat afwijst blijft een 200: de kiesbaarheidsuitkomst draagt de afwijzing als inhoud met haar reden. Een foutcode is er voor het verzoek dat de aanbieder niet kan uitvoeren.

#### onderwijsspecificatiestructuur-aanbieder, bij de onderwijscatalogus

![De dienst onderwijsspecificatiestructuur-aanbieder bij de onderwijscatalogus](img/dienst-onderwijscatalogus-onderwijsspecificatiestructuur-aanbieder.svg)

Deze dienst meldt dat een specificatie beschikbaar of gewijzigd is, en ontsluit de structuur in haar volledige vorm, als delta en als lijst ([U11](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/uitgangspunten.md#u11-toekomstvaste-endpoints-volledige-structuur-en-delta)).

##### O1 · webhook `specificatie-beschikbaar`, `specificatie-gewijzigd`, `specificatie-status-gewijzigd` · melden

| | |
|---|---|
| Transport | HTTP POST naar de `callbackUrl` die het studentkeuzesysteem met O9 registreerde |
| Request body | per soort een eigen lichaam, met de omhulling van [notification-envelope.json](schemas/notification-envelope.json) eromheen ([de berichten](#o1--webhook-specificatie-beschikbaar-specificatie-gewijzigd-specificatie-status-gewijzigd--melden)) |
| `200 OK` | geen response body; het studentkeuzesysteem haalt daarna op met O2 of O3 |
| `400 Bad Request` | het lichaam is niet te lezen; de afzender herhaalt, en na de laatste poging belandt de melding in de wachtrij voor onbestelbare berichten (dead letter queue) |
| Idempotentie | op `eventId`; zonder `eventId` op de natuurlijke sleutel: `specificationId` plus `version`, `objectId` plus `newVersion`, of `objectId` plus `newStatus` |
| Bij uitblijven | het studentkeuzesysteem stelt met O4 en O5 vast wat het mist |
| Stand | vastgelegd op de componentpagina; de soort `specificatie-beschikbaar` en de omhulling zijn voorstel (W10, W12) |

**Bericht: specificatie beschikbaar**

Schema [specification-reference.json](https://github.com/Npuls-OKx/Public/blob/dev/Informatie-en-gegevensmodellen/schemas/specification-reference.json) met [notification-envelope.json](schemas/notification-envelope.json) · voorbeeldpayload [`is-kd-01-melding-specificatie-beschikbaar.json`](voorbeeldpayloads/is-kd-01-melding-specificatie-beschikbaar.json)

```mermaid
sequenceDiagram
    participant OC as Onderwijscatalogus
    participant SKS as Studentkeuzesysteem
    OC-)SKS: O1 specificatie-beschikbaar, dit bericht
    SKS-->>OC: 200 bevestigd
```

<!-- erd -->
```mermaid
erDiagram
    "Keuzedeelruimte" {
        uuid specificationId FK "1, verplicht"
        string version "1, verplicht"
    }
```

<!-- /erd -->

| Veld | Nederlandse naam | Type | Kardinaliteit | Verplicht | Objecttype | Status |
|---|---|---|---|---|---|---|
| `eventType` | `soort` | string, een waarde uit `events` | 1 | ja | kanaaleigenschap | voorstel (W10) |
| `eventId` | `eventId` | uuid | 0..1 | nee | kanaaleigenschap | voorstel (W10) |
| `occurredAt` | `tijdstip` | date-time | 0..1 | nee | kanaaleigenschap | voorstel (W10) |
| `specificationId` | `specificatieId` | uuid | 1 | ja | `Keuzedeelruimte` | vastgelegd |
| `version` | `versie` | string, semver | 1 | ja | `Keuzedeelruimte` | vastgelegd |

**Bericht: specificatie gewijzigd**

Schema [specification-changed.json](https://github.com/Npuls-OKx/Public/blob/dev/Informatie-en-gegevensmodellen/schemas/specification-changed.json) met [notification-envelope.json](schemas/notification-envelope.json) · voorbeeldpayload [`is-kd-01-melding-specificatie-gewijzigd.json`](voorbeeldpayloads/is-kd-01-melding-specificatie-gewijzigd.json)

<!-- erd -->
```mermaid
erDiagram
    "Keuzedeelruimte" {
        uuid objectId FK "1, verplicht"
        string oldVersion "1, verplicht"
    }
```

<!-- /erd -->

| Veld | Nederlandse naam | Type | Kardinaliteit | Verplicht | Objecttype | Status |
|---|---|---|---|---|---|---|
| `objectId` | `objectId` | uuid | 1 | ja | `Keuzedeelruimte` | vastgelegd |
| `oldVersion`, `newVersion` | `oudeVersie`, `nieuweVersie` | string, semver | 1 | ja | `Keuzedeelruimte` | vastgelegd |
| `changeClass` | `wijzigingsklasse` | enum: `fundamenteel`, `examenplan`, `onderdeel`, `niet-brekend`, `na-planning-of-roostering` | 1 | ja | de wijziging van de specificatie | vastgelegd |

De wijzigingsklasse is op de planning geijkt. Wat zij voor een open keuzemoment betekent is een voorstel ter bekrachtiging door de kerngroep techniek:

| Wijzigingsklasse | Gedrag voor een lopend keuzemoment |
|---|---|
| `niet-brekend` | Het keuzemoment blijft open op de gepinde versie, en de kiesbaarheid wordt opnieuw bepaald |
| `onderdeel` | Idem, en het studentkeuzesysteem haalt met O3 de delta op om te zien of een keuzeoptie verdween |
| `fundamenteel` | De keuzecontext zelf verschuift; het studentkeuzesysteem meldt O8, en de instelling beslist over heropenen |
| `examenplan` | Raakt de resultaatstructuur, buiten deze interactie |
| `na-planning-of-roostering` | Het aanbod verschuift; het studentkeuzesysteem stelt de zoekvraag van [IS-KD-02](is-kd-02.md) opnieuw |

**Bericht: specificatiestatus gewijzigd**

Schema [specification-status-changed.json](https://github.com/Npuls-OKx/Public/blob/dev/Informatie-en-gegevensmodellen/schemas/specification-status-changed.json) met [notification-envelope.json](schemas/notification-envelope.json) · voorbeeldpayload [`is-kd-01-melding-specificatie-status-gewijzigd.json`](voorbeeldpayloads/is-kd-01-melding-specificatie-status-gewijzigd.json)

<!-- erd -->
```mermaid
erDiagram
    "Keuzedeel specificatie" {
        uuid objectId FK "1, verplicht"
    }
```

<!-- /erd -->

| Veld | Nederlandse naam | Type | Kardinaliteit | Verplicht | Objecttype | Status |
|---|---|---|---|---|---|---|
| `objectId` | `objectId` | uuid | 1 | ja | `Keuzedeel specificatie` | vastgelegd |
| `oldStatus`, `newStatus` | `oudeStatus`, `nieuweStatus` | enum: `concept`, `vastgesteld`, `gepubliceerd`, `gedeactiveerd`, `gearchiveerd`, `vervallen` | 1 | ja | de toestand van de specificatie | vastgelegd |

In het voorbeeld gaat K0023 naar `gedeactiveerd`. Het studentkeuzesysteem haalt het keuzedeel dan uit de kiesbare set, met reden `specificatieNietMeerKiesbaar`.

##### O2 · `GET /onderwijsspecificaties/{id}` · ophalen

| | |
|---|---|
| Query parameters | `versie`, optioneel, standaard de laatst gepubliceerde versie; pint de structuur voor een lopend keuzemoment |
| `200 OK` | `application/json`, de keuzedeelruimte met haar keuzeopties en regelsetverwijzingen ([het bericht](#o2--get-onderwijsspecificatiesid--ophalen)) |
| `304 Not Modified` | bij `If-None-Match` op dezelfde versie; voorstel |
| `400 Bad Request` | `versie` is niet te lezen als semver: `parameterNietTeLezen` |
| `404 Not Found` | onbekende sleutel (`onbekendeSleutel`) of onbekende versie (`onbekendeVersie`) |
| Idempotentie | alleen-lezen: herhalen levert hetzelfde resultaat |
| Stand | vastgelegd; de code op de specificatie, de voorsortering en de versie bij de regelsetverwijzing zijn voorstel (W3, W4, W5) |

**Bericht: de keuzedeelruimte met haar keuzeopties**

Schema [education-specification.json](https://github.com/Npuls-OKx/Public/blob/dev/Informatie-en-gegevensmodellen/schemas/education-specification.json) met de overlay [elective-space-overlay.json](schemas/elective-space-overlay.json) · voorbeeldpayload [`is-kd-01-keuzedeelruimte.json`](voorbeeldpayloads/is-kd-01-keuzedeelruimte.json)

```mermaid
sequenceDiagram
    participant OC as Onderwijscatalogus
    participant SKS as Studentkeuzesysteem
    SKS->>OC: O2 GET /onderwijsspecificaties/{id}
    OC-->>SKS: 200 dit bericht
```

<!-- erd -->
```mermaid
erDiagram
    "Leeronderdeel specificatie" ||--o{ "Les specificatie" : "bestaat uit"
    "Onderwijseenheid specificatie" ||--o{ "Leeronderdeel specificatie" : "bestaat uit"
    "Opleidingsprogramma specificatie" ||--o{ "Onderwijseenheid specificatie" : "bestaat uit"
    "Summatieve resultaat structuur" ||--o{ "Examenonderdeel weging" : "bestaat uit"
    "Summatieve resultaat structuur" ||--o{ "Toetsonderdeel specificatie" : "bestaat uit"
    "Cohort" }o--o{ "Summatieve resultaat structuur" : "Groepeert Studenten op toepasbare"
    "Keuzedeel" }o--o{ "Leeruitkomst" : "wordt vertaald naar"
    "Keuzedeel specificatie" }o--o{ "Keuzedeelruimte" : "hangt samen met"
    "Leeronderdeel specificatie" }o--o{ "Leeruitkomst" : "hangt samen met"
    "Leeruitkomst" }o--o{ "Student keuze regelset" : "voorwaarde op"
    "Les specificatie" }o--o{ "Leeruitkomst" : "hangt samen met"
    "Onderwijseenheid specificatie" }o--o{ "Leeruitkomst" : "hangt samen met"
    "Opleiding specificatie" }o--o{ "Leeruitkomst" : "hangt samen met"
    "Opleidingsprogramma specificatie" }o--o{ "Leeruitkomst" : "hangt samen met"
    "Organisatie-eenheid" }o--o{ "Leeronderdeel specificatie" : "Voert uit"
    "Organisatie-eenheid" }o--o{ "Les specificatie" : "Voert uit"
    "Organisatie-eenheid" }o--o{ "Onderwijseenheid specificatie" : "Voert uit"
    "Organisatie-eenheid" }o--o{ "Opleiding specificatie" : "Voert uit"
    "Organisatie-eenheid" }o--o{ "Opleidingsprogramma specificatie" : "Voert uit"
    "Organisatie-eenheid" }o--o{ "Toetsonderdeel specificatie" : "Voert uit"
    "Student keuze regelset" }o--o{ "Keuzedeel specificatie" : "hangt samen met"
    "Student keuze regelset" }o--o{ "Keuzedeelruimte" : "hangt samen met"
    "Student keuze regelset" }o--o{ "Leeronderdeel specificatie" : "hangt samen met"
    "Student keuze regelset" }o--o{ "Les specificatie" : "hangt samen met"
    "Student keuze regelset" }o--o{ "Onderwijseenheid specificatie" : "hangt samen met"
    "Student keuze regelset" }o--o{ "Opleiding specificatie" : "hangt samen met"
    "Student keuze regelset" }o--o{ "Opleidingsprogramma specificatie" : "hangt samen met"
    "Summatieve resultaat structuur" }o--o{ "Leeruitkomst" : "hangt samen met"
    "Toetsonderdeel specificatie" }o--o{ "Leeruitkomst" : "hangt samen met"
    "Opleiding specificatie" ||--o{ "Opleidingsprogramma specificatie" : "minimaal 1"
    "Keuzedeel specificatie" ||--|| "Opleidingsprogramma specificatie" : "is een"
    "Keuzedeelruimte" ||--|| "Opleidingsprogramma specificatie" : "is een"
    "Keuzedeelruimte" {
        uuid id PK "1, verplicht"
        string description "0..1"
        string name "1..1"
        uuid parentSpecificationId FK "1..1"
        array ruleSetReferences FK "0..n"
        enum specificationType "1..1"
        enum status "0..1"
        object studyLoad "1..1"
        number studyLoad.value "1..1"
        string version "1..1"
    }
    "Keuzedeel specificatie" {
        uuid id PK "1, verplicht"
        string programmeType "0..1"
        string electiveUnitClass "0..1"
        uuid manifest_specificationId FK "1, verplicht"
    }
    "Onderwijseenheid specificatie" {
        uuid id PK "1, verplicht"
        string description "0..1"
        string explanation "0..1"
        uuid learningOutcomeId FK "0..1"
        uuid manifest[].specificationId FK "0..n"
        string manifest[].version "0..n"
        string name "1..1"
        uuid parentSpecificationId FK "1..1"
        enum specificationType "1..1"
        enum status "0..1"
        object studyLoad "1..1"
        number studyLoad.value "1..1"
        string version "1..1"
    }
    "Leeronderdeel specificatie" {
        uuid id PK "1, verplicht"
        string description "0..1"
        string explanation "0..1"
        uuid learningOutcomeId FK "0..1"
        string name "1..1"
        uuid parentSpecificationId FK "1..1"
        enum specificationType "1..1"
        enum status "0..1"
        object studyLoad "1..1"
        number studyLoad.value "1..1"
        string timeDistribution "0..1"
        string version "1..1"
    }
    "Opleidingsprogramma specificatie" {
        uuid parentSpecificationId FK "1, verplicht"
        string cohort FK "0..1"
        enum curriculumType "0..1"
        string description "0..1"
        uuid id PK "1..1"
        uuid learningOutcomeId FK "0..1"
        enum learningPathway "0..1"
        array manifest FK "0..n"
        uuid manifest[].specificationId FK "0..n"
        string manifest[].version "0..n"
        string name "1..1"
        object organisation FK "0..1"
        enum programmeLayer "0..1"
        string programmeType "0..1"
        array ruleSetReferences FK "0..n"
        enum specificationType "1..1"
        date startDate "0..1"
        enum status "0..1"
        object studyLoad "1..1"
        number studyLoad.value "1..1"
        string targetGroup "0..1"
        date validFrom "0..1"
        date validUntil "0..1"
        string version "1..1"
    }
    "Student keuze regelset" {
        array ruleSetReferences "0..n"
        array ruleSets "0..n"
    }
    "Opleiding specificatie" {
        enum curriculumType "0..1"
        string description "0..1"
        uuid id PK "1..1"
        uuid learningOutcomeId FK "0..1"
        array manifest FK "0..n"
        uuid manifest[].specificationId FK "0..n"
        string manifest[].version "0..n"
        string name "1..1"
        uuid parentSpecificationId FK "1..1"
        array ruleSetReferences FK "0..n"
        enum specificationType "1..1"
        enum status "0..1"
        object studyLoad "1..1"
        number studyLoad.value "1..1"
        date validFrom "0..1"
        date validUntil "0..1"
        string version "1..1"
    }
    "Keuzedeel" {
        string description "0..1"
        string electiveUnitClass "0..1"
        uuid id PK "1..1"
        uuid learningOutcomeId FK "0..1"
        string name "1..1"
        string programmeType "0..1"
        enum specificationType "1..1"
        enum status "0..1"
        object studyLoad "1..1"
        number studyLoad.value "1..1"
        string version "1..1"
    }
    "Toetsonderdeel specificatie" { }
    "Summatieve resultaat structuur" { }
    "Leeruitkomst" {
        array learningOutcomes "0..n"
    }
    "Cohort" { }
    "Organisatie-eenheid" { }
    "Les specificatie" { }
    "Examenonderdeel weging" { }
```

| Lijn | Betekenis |
|---|---|
| `\|\|--o{` | het eerste bestaat uit nul of meer van het tweede |
| `\|\|--\|\|` | het tweede is een soort van het eerste |
| `}o--o{` | de twee hangen samen, met het opschrift erbij |
| `PK` en `FK` | de sleutel van het object, en een verwijzing naar een ander object |
| tekst achter een attribuut | de multipliciteit in dit bericht, en of het veld verplicht is |

<!-- /erd -->

Volgt [education-specification.json](https://github.com/Npuls-OKx/Public/blob/dev/Informatie-en-gegevensmodellen/schemas/education-specification.json). Per item in `educationSpecifications`:

| Veld | Nederlandse naam | Type | Kardinaliteit | Verplicht | Objecttype | Status |
|---|---|---|---|---|---|---|
| `id` | `id` | uuid | 1 | ja | `Keuzedeelruimte`, `Keuzedeel specificatie`, `Onderwijseenheid specificatie`, `Leeronderdeel specificatie` | vastgelegd |
| `specificationType` | `specificatieType` | enum, hier `keuzedeelruimtespecificatie`, `opleidingsprogrammaspecificatie`, `onderwijseenheidspecificatie`, `leeronderdeelspecificatie` | 1 | ja | wijst het objecttype aan | vastgelegd |
| `version` | `versie` | string, semver | 1 | ja | de lifecycle van de specificatie | vastgelegd |
| `parentSpecificationId` | `bovenliggendSpecificatieId` | uuid of null | 1 | ja | `Opleidingsprogramma specificatie` boven de keuzedeelruimte; `null` bij een keuzedeel, dat als eigen wortel staat | vastgelegd |
| `name`, `description` | `naam`, `omschrijving` | string | 1, 0..1 | ja, nee | de specificatie zelf | vastgelegd |
| `status` | `status` | enum: `concept`, `vastgesteld`, `gepubliceerd`, `gedeactiveerd`, `vervallen`, `gearchiveerd` | 0..1 | nee | de toestand van de specificatie | vastgelegd |
| `studyLoad` | `studielast` | object: `value` plus `unit` | 1 | ja | de omvang, waarmee de regel `keuzeomvang` rekent | vastgelegd |
| `programmeType` | `programmatype` | string, open lijst, hier `keuzedeelprogramma` | 0..1 | nee | `Keuzedeel specificatie`; een term van een selectie-bereik | vastgelegd |
| `electiveUnitClass` | `keuzedeelKlasse` | string, open lijst | 0..1 | nee | `Keuzedeel specificatie`; de instellingseigen kiesbaarheidsklasse (ontwerpeis 0016) | vastgelegd |
| `cohort`, `validFrom`, `validUntil` | `cohort`, `geldigVanaf`, `geldigTot` | string, date, date of null | 0..1 | nee | de geldigheid op het peilmoment | vastgelegd |
| `ruleSetReferences` | `regelsetVerwijzingen` | array van uuid | 0..n | nee | `Student keuze regelset`; leidend volgens besluit B4 | vastgelegd; een verwijzing met versie is voorstel (W3) |
| `manifest[].specificationId`, `manifest[].version` | `manifest[].specificatieId`, `manifest[].versie` | uuid, semver | 1 | ja | `Keuzedeel specificatie`, de keuzeoptie | vastgelegd |
| `manifest[].relation` | `manifest[].relatie` | enum: `onderdeel`, `variant`, `referentie` | 1 | ja | de relatie tussen keuzedeelruimte en keuzedeel; hier `referentie` | vastgelegd; de waarde `keuzeoptie` is voorstel (W4) |
| `manifest[].presortedFor` | `manifest[].voorgesorteerdVoor` | object: `learningRoute` plus `targetGroup` | 0..1 | nee | de voorsortering op de relatie (ontwerpeis 0013) | voorstel (W4) |
| `codes` | `codes` | array van `codeType` plus `code` | 0..n | nee | de landelijke keuzedeelcode, zoals K0037 | voorstel (W5) |

De keuzedelen staan als wortel in dezelfde payload, met `parentSpecificationId` op `null`: een keuzedeel is herbruikbaar over opleidingen heen en hangt daarom niet onder een opleiding. Onder K0037 staan de eenheid D1-K1 en haar twee leeronderdelen, zoals beeld F6-02 ze toont. Het studentkeuzesysteem haalt de regelset op met O6.

| Situatie | Code | Antwoord |
|---|---|---|
| De ruimte draagt geen keuzeoptie | 200 | De keuzedeelruimte met een leeg `manifest`; het inrichten meldt O8 met reden `geenPassendAanbod` |
| De regelset wijzigt terwijl het keuzemoment open staat | 200 | De structuur blijft op de gepinde versie, en O6 haalt de regelset op met de versie die daarbij hoort |

##### O3 · `GET /onderwijsspecificaties/{id}/delta` · ophalen

| | |
|---|---|
| Query parameters | `van` en `naar`, beide verplicht, semver |
| `200 OK` | `application/json-patch+json`, het verschil als JSON Patch (RFC 6902) ([het bericht](#o3--get-onderwijsspecificatiesiddelta--ophalen)) |
| `400 Bad Request` | `van` of `naar` ontbreekt: `parameterOntbreekt` |
| `404 Not Found` | een van beide versies bestaat niet: `onbekendeVersie` |
| Idempotentie | alleen-lezen |
| Stand | vastgelegd |

**Bericht: het verschil tussen twee versies**

Schema [education-specification-delta.json](https://github.com/Npuls-OKx/Public/blob/dev/Informatie-en-gegevensmodellen/schemas/education-specification-delta.json) · voorbeeldpayload [`is-kd-01-delta.json`](voorbeeldpayloads/is-kd-01-delta.json)

<!-- erd -->
Dit bericht draagt geen objecttype uit het informatiemodel: de velden zijn eigenschappen van het contract.
<!-- /erd -->

Volgt [education-specification-delta.json](https://github.com/Npuls-OKx/Public/blob/dev/Informatie-en-gegevensmodellen/schemas/education-specification-delta.json): per operatie `op`, `path` en waar nodig `value` of `from`, zoals RFC 6902 ze definieert. In de casus gaat de keuzedeelruimte van `0.1.0` naar `0.2.0` wanneer de instelling de regelset aanscherpt. Twee versies zonder verschil leveren een lege lijst. Kan de afnemer de delta niet toepassen, dan haalt hij de volledige structuur op met O2.

##### O4 · `GET /onderwijsspecificaties` · ophalen

| | |
|---|---|
| Query parameters | `status`, optioneel, standaard `gepubliceerd`. `gewijzigdSinds`, optioneel. `specificatieType`, `programmatype` en `keuzedeelKlasse`, optioneel en meervoudig: een term van een selectie-bereik als parameter, voorstel (W6) |
| `200 OK` | `application/json`, een lijst specificatieverwijzingen ([het bericht](#o4--get-onderwijsspecificaties--ophalen)); een lege lijst als geen specificatie past |
| `400 Bad Request` | een parameterwaarde is niet te lezen: `parameterNietTeLezen` |
| Bedoeld voor | herstel na een gemiste melding, en het oplossen van een selectie-bereik |
| Stand | vastgelegd; de selectieparameters en de kenmerken in de verwijzing zijn voorstel (W6) |

**Bericht: een specificatieverwijzing met kenmerken**

Schema [specification-reference.json](https://github.com/Npuls-OKx/Public/blob/dev/Informatie-en-gegevensmodellen/schemas/specification-reference.json) met de overlay [specification-summary.json](schemas/specification-summary.json) · voorbeeldpayload [`is-kd-01-specificatieverwijzing.json`](voorbeeldpayloads/is-kd-01-specificatieverwijzing.json)

<!-- erd -->
```mermaid
erDiagram
    "Keuzedeel specificatie" {
        uuid specificationId FK "1, verplicht"
        string name "0..1"
        object studyLoad "0..1"
    }
```

<!-- /erd -->

| Veld | Nederlandse naam | Type | Kardinaliteit | Verplicht | Objecttype | Status |
|---|---|---|---|---|---|---|
| `specificationId`, `version` | `specificatieId`, `versie` | uuid, semver | 1 | ja | `Keuzedeel specificatie` | vastgelegd |
| `name`, `specificationType`, `programmeType`, `electiveUnitClass`, `status` | `naam`, `specificatieType`, `programmatype`, `keuzedeelKlasse`, `status` | string | 0..1 | nee | `Keuzedeel specificatie`, de velden waarop een selectie matcht | voorstel (W6) |
| `studyLoad` | `studielast` | object: `value` plus `unit` | 0..1 | nee | `Keuzedeel specificatie`, de omvang voor `keuzeomvang` | voorstel (W6) |

De lijst draagt een element per specificatie; het voorbeeld toont K0023. Met de kenmerken erbij lost het studentkeuzesysteem het selectie-bereik op zonder elke specificatie apart op te halen. De andere route is dat O2 de keuzeopties al meelevert, zoals het voorbeeld van O2 doet; de keuze ertussen staat als signalering.

#### onderwijsspecificatiestructuur-afnemer, bij het studentkeuzesysteem

![De dienst onderwijsspecificatiestructuur-afnemer bij het studentkeuzesysteem](img/dienst-student-keuze-systeem-sks-onderwijsspecificatiestructuur-afnemer.svg)

Deze dienst host de `callbackUrl` voor O1 en antwoordt met `200 OK`, en roept daarna O2, O3 en O4 aan bij de aanbieder hierboven. De parameters en de responses staan daar.

#### keuzeregelset-aanbieder, bij de onderwijscatalogus

![De dienst keuzeregelset-aanbieder bij de onderwijscatalogus](img/dienst-onderwijscatalogus-keuzeregelset-aanbieder.svg)

Deze dienst ontsluit de regelsets als eigen resource, los van de specificaties waarop zij werken, met een eigen identiteit en een eigen versie (ontwerpeis 0017). Het studentkeuzesysteem en het planningssysteem lezen dezelfde regelset met hetzelfde contract (story-0015).

##### O5 · `GET /regelsets` · ophalen

| | |
|---|---|
| Query parameters | `specificatieId`, optioneel; elke specificatiesleutel is toegestaan (besluit B3). `gewijzigdSinds`, optioneel. `geldigOp`, optioneel, standaard nu |
| `200 OK` | `application/json`, de regelsetverwijzingen met hun geldigheid ([het bericht](#o5--get-regelsets--ophalen)); een lege lijst als de specificatie geen regelset draagt |
| `400 Bad Request` | `specificatieId` is geen uuid: `parameterNietTeLezen` |
| Idempotentie | alleen-lezen |
| Stand | voorstel: een nieuw pad op de componentpagina en een nieuw schema (W2) |

**Bericht: de regelsetverwijzingen**

Schema [rule-set-reference.json](schemas/rule-set-reference.json) · voorbeeldpayload [`is-kd-01-regelsetverwijzingen.json`](voorbeeldpayloads/is-kd-01-regelsetverwijzingen.json)

<!-- erd -->
```mermaid
erDiagram
    "Student keuze regelset" {
        uuid ruleSetReferences_ruleSetId FK "1, verplicht"
        string ruleSetReferences_version "1, verplicht"
    }
```

<!-- /erd -->

| Veld | Nederlandse naam | Type | Kardinaliteit | Verplicht | Objecttype | Status |
|---|---|---|---|---|---|---|
| `ruleSetReferences[].ruleSetId` | `regelsetVerwijzingen[].regelsetId` | uuid | 1 | ja | `Student keuze regelset` | voorstel (W2) |
| `ruleSetReferences[].version` | `regelsetVerwijzingen[].versie` | string, semver | 1 | ja | `Student keuze regelset` | voorstel (W2) |
| `ruleSetReferences[].validFrom`, `validUntil` | `geldigVanaf`, `geldigTot` | date, date of null | 0..1 | nee | de geldigheid van die versie | voorstel (W2) |

Na de wijziging van 15 november 2027 draagt de lijst beide versies met hun geldigheid, zodat de gepinde versie opvraagbaar blijft en achteraf vaststaat welke gold (R17).

##### O6 · `GET /regelsets/{id}` · ophalen

| | |
|---|---|
| Query parameters | `versie`, optioneel, standaard de laatst gepubliceerde; pint de regelset voor een lopend keuzemoment. `geldigOp`, optioneel, levert de versie die op dat moment gold |
| `200 OK` | `application/json`, de regelset in de getypeerde vorm ([het bericht](#o6--get-regelsetsid--ophalen)) |
| `304 Not Modified` | bij `If-None-Match` op dezelfde versie; voorstel |
| `400 Bad Request` | `versie` en `geldigOp` komen samen mee: `parametersSluitenUit` |
| `404 Not Found` | onbekende sleutel of versie; ook een gepinde versie die de aanbieder opruimde, waarna de evaluatie reden `regelsetversieOnbeschikbaar` draagt |
| Idempotentie | alleen-lezen |
| Stand | voorstel: een nieuw pad en een nieuw schema naast `rule-set.json` (W1) |

**Bericht: de regelset in de getypeerde vorm**

Schema [typed-rule-set.json](schemas/typed-rule-set.json) · voorbeeldpayload [`is-kd-01-regelset.json`](voorbeeldpayloads/is-kd-01-regelset.json)

```mermaid
sequenceDiagram
    participant OC as Onderwijscatalogus
    participant SKS as Studentkeuzesysteem
    SKS->>OC: O6 GET /regelsets/{id}?versie=0.1.0
    OC-->>SKS: 200 dit bericht
```

<!-- erd -->
```mermaid
erDiagram
    "Student keuze regelset" }o--o{ "Keuzedeel specificatie" : "hangt samen met"
    "Student keuze regelset" {
        uuid id PK "1, verplicht"
        string name "1, 0..1, verplicht"
        uuid scopes_id PK "1, verplicht"
        uuid rules_id PK "1, verplicht"
    }
    "Keuzedeel specificatie" {
        array scopes_specificationIds FK "0..n"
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
| `id`, `version` | `id`, `versie` | uuid, semver | 1 | ja | `Student keuze regelset`; de regelset is de eenheid van versionering | voorstel (W1) |
| `name`, `description` | `naam`, `omschrijving` | string | 1, 0..1 | ja, nee | `Student keuze regelset`, leesbaar buiten het keuzesysteem (ontwerpeis 0015) | voorstel (W1) |
| `appliesTo` | `vanToepassingOp` | uuid | 0..1 | nee | de keuzecontext; weggelaten, omdat `ruleSetReferences` op de specificatie leidend is (besluit B4) | voorstel (W1) |
| `scopes[].id`, `scopes[].name` | `bereiken[].id`, `bereiken[].naam` | uuid, string | 1 | ja | een bereik binnen `Student keuze regelset` | voorstel (W1) |
| `scopes[].specificationIds` | `bereiken[].specificatieIds` | array van uuid | 0..n | een van beide | `Keuzedeel specificatie`, de opsomming | voorstel (W1) |
| `scopes[].selection.terms[]` | `bereiken[].selectie.termen[]` | array van `attribute` plus `values` | 1..n | een van beide | de selectie: EN tussen de termen, OF binnen een term | voorstel (W1) |
| `rules[].id` | `regels[].id` | uuid | 1 | ja | een regel binnen `Student keuze regelset` | voorstel (W1) |
| `rules[].ruleType` | `regels[].regelType` | string, open lijst | 1 | ja | het regeltype, dat de parameters bepaalt | voorstel (W1) |
| `rules[].parameters` | `regels[].parameters` | object, per regeltype | 1 | ja | zie de tabel hieronder | voorstel (W1) |

| `ruleType` | Parameters | Wat de regel zegt | Reden bij afwijzing |
|---|---|---|---|
| `kiesbaarheid` | `scopeId` | De leden van dit bereik zijn kiesbaar binnen de keuzecontext (R1, R10) | geen eigen reden: de kiesbare set bestaat uit de leden van deze bereiken |
| `deelnamevoorwaarde` | `targetSpecificationId`, `requiredLearningOutcomes[]` met `learningOutcomeId` en `status` `behaald` | Deelname vraagt behaalde leeruitkomsten (R7, R14, R15) | `vereisteLeeruitkomstOpen`, of `behaaldStatusOnbekend` zonder gegevens |
| `keuzeomvang` | `scopeId` optioneel, en `volume` met `min` en `max`, of `count` met `min` en `max` | Hoeveel er gekozen wordt, binnen de keuzecontext of een bereik (R5, R12, R16) | `keuzeomvangBereikt` bij een bovengrens, `keuzeomvangOnhaalbaar` bij een ondergrens |
| `beschikbaarheid` | `targetSpecificationId`, en `locationIds` of `period` | Beperking tot locatie en periode (R3) | `buitenLocatieOfPeriode` |

De zeven regels gelden samen. Regel 3 draagt een ondergrens en een bovengrens van 720 SBU: 480 plus 240 vult de ruimte, en 240 plus 240 laat 240 SBU open die binnen deze regels alleen met een lid van het opgesomde bereik van 480 SBU te vullen is. Een regeltype dat het studentkeuzesysteem niet kent, maakt de regelset niet te evalueren: het levert geen kiesbare set en meldt O8 met reden `onbekendRegeltype`. Daarom is `ruleType` een open lijst, zodat de payload door de validatie komt en de afnemer het onbekende type kan aantreffen.

##### O7 · webhook `regelset-gewijzigd` · melden

| | |
|---|---|
| Transport | HTTP POST naar de `callbackUrl` die de afnemer met O9 registreerde; het studentkeuzesysteem en het planningssysteem nemen beide af |
| Request body | [rule-set-changed.json](schemas/rule-set-changed.json) met de omhulling ([het bericht](#o7--webhook-regelset-gewijzigd--melden)) |
| `200 OK` | geen response body; de afnemer haalt de nieuwe versie op met O6 |
| Idempotentie | op `eventId`, of op `ruleSetId` plus `newVersion` |
| Stand | voorstel: een nieuwe meldingssoort en een nieuw schema (W7, W12) |

**Bericht: regelset gewijzigd**

Schema [rule-set-changed.json](schemas/rule-set-changed.json) met [notification-envelope.json](schemas/notification-envelope.json) · voorbeeldpayload [`is-kd-01-melding-regelset-gewijzigd.json`](voorbeeldpayloads/is-kd-01-melding-regelset-gewijzigd.json)

<!-- erd -->
```mermaid
erDiagram
    "Student keuze regelset" {
        uuid ruleSetId FK "1, verplicht"
        string oldVersion "1, verplicht"
    }
```

<!-- /erd -->

| Veld | Nederlandse naam | Type | Kardinaliteit | Verplicht | Objecttype | Status |
|---|---|---|---|---|---|---|
| `ruleSetId` | `regelsetId` | uuid | 1 | ja | `Student keuze regelset` | voorstel (W7) |
| `oldVersion`, `newVersion` | `oudeVersie`, `nieuweVersie` | string, semver | 1 | ja | `Student keuze regelset` | voorstel (W7) |
| `changeClass` | `wijzigingsklasse` | enum: `additief`, `brekend` | 1 | ja | de wijziging van de regelset | voorstel (W7) |

| Wijzigingsklasse | Wanneer | Gedrag voor een lopend keuzemoment |
|---|---|---|
| `additief` | Een regel of een bereik komt erbij, zonder een bestaande uitkomst te verschuiven | Het lopende keuzemoment houdt de gepinde versie, een nieuw keuzemoment volgt de nieuwe |
| `brekend` | Een regel verandert van betekenis, of een bereik verliest een lid | Het studentkeuzesysteem meldt O8 met `nietGelukt` en beide versies, en de instelling beslist over heropenen |

| Operatie | Wat een nieuwe regelsetversie ermee doet |
|---|---|
| O2 | De gepinde specificatieversie draagt de verwijzing die bij het keuzemoment hoort |
| O3 | De delta laat zien dat de verwijzing naar een andere versie wijst |
| O5 | De lijst draagt beide versies met hun geldigheid |
| O6 | `versie` levert de gepinde versie, `geldigOp` de versie die toen gold |
| O8 | Bij `brekend` meldt het studentkeuzesysteem `nietGelukt` met beide versies |
| Hoofdstuk 4 | `appliedRuleSets` legt vast welke versie de uitkomst toepaste |

#### keuzeregelset-afnemer, bij het studentkeuzesysteem

![De dienst keuzeregelset-afnemer bij het studentkeuzesysteem](img/dienst-student-keuze-systeem-sks-keuzeregelset-afnemer.svg)

Deze dienst roept O5 en O6 aan, host de `callbackUrl` voor O7, en behandelt een regel met een onbekend type als een regelset die niet te evalueren is. Het planningssysteem claimt dezelfde dienst in [IS-KD-04](is-kd-04.md#keuzeregelset-afnemer-bij-het-planningssysteem), zodat keuzemoment en planning op dezelfde regel rusten.

#### verwerkingsuitkomst-aanbieder, bij het studentkeuzesysteem

![De dienst verwerkingsuitkomst-aanbieder bij het studentkeuzesysteem](img/dienst-student-keuze-systeem-sks-verwerkingsuitkomst-aanbieder.svg)

Deze dienst meldt wat het inrichten van het keuzemoment opleverde. Zij verstuurt; de `callbackUrl` staat bij de catalogus.

##### O8 · webhook `verwerkingsuitkomst` · melden

| | |
|---|---|
| Transport | HTTP POST naar de `callbackUrl` die de catalogus met O9 bij het studentkeuzesysteem registreerde |
| Request body | [processing-status.json](https://github.com/Npuls-OKx/Public/blob/dev/Informatie-en-gegevensmodellen/schemas/processing-status.json) met de overlay [choice-processing-outcome.json](schemas/choice-processing-outcome.json) en de omhulling ([het bericht](#o8--webhook-verwerkingsuitkomst--melden)) |
| `200 OK` | geen response body |
| Idempotentie | op `eventId`; zonder `eventId` op de verwijzing naar het keuzemoment, want de niet-terminale toestanden kunnen zich herhalen |
| Stand | voorstel: de meldingssoort, het eindpunt bij de catalogus en de overlay (W9, W12) |

**Bericht: de verwerkingsuitkomst van het keuzemoment**

Schema [processing-status.json](https://github.com/Npuls-OKx/Public/blob/dev/Informatie-en-gegevensmodellen/schemas/processing-status.json) met [choice-processing-outcome.json](schemas/choice-processing-outcome.json) en [notification-envelope.json](schemas/notification-envelope.json) · voorbeeldpayloads [`is-kd-01-verwerkingsuitkomst-gelukt.json`](voorbeeldpayloads/is-kd-01-verwerkingsuitkomst-gelukt.json), [`is-kd-01-verwerkingsuitkomst-geen-passend-aanbod.json`](voorbeeldpayloads/is-kd-01-verwerkingsuitkomst-geen-passend-aanbod.json), [`is-kd-01-verwerkingsuitkomst-niet-gelukt.json`](voorbeeldpayloads/is-kd-01-verwerkingsuitkomst-niet-gelukt.json)

```mermaid
sequenceDiagram
    participant OC as Onderwijscatalogus
    participant SKS as Studentkeuzesysteem
    SKS-)OC: O8 verwerkingsuitkomst, dit bericht
    OC-->>SKS: 200 bevestigd
```

<!-- erd -->
```mermaid
erDiagram
    "Student keuze regelset" }o--o{ "Keuzedeelruimte" : "hangt samen met"
    "Keuzedeelruimte" {
        object specificationReference "1, verplicht"
    }
    "Student keuze regelset" {
        object ruleSetReference "0..1"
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
| `status` | `status` | enum: `ontvangen`, `gestart`, `afgekeurd`, `gelukt`, `nietGelukt` | 1 | ja | de inrichting van het keuzemoment | vastgelegd |
| `specificationReference` | `specificatieVerwijzing` | object: `specificationId` plus `version` | 1 | ja | `Keuzedeelruimte` | vastgelegd |
| `createdReference` | `gemaakteVerwijzing` | object: `type` plus `id` | 0..1 | nee | het keuzemoment, zonder objecttype | voorstel (W9) |
| `ruleSetReference` | `regelsetVerwijzing` | object: `ruleSetId` plus `version` | 0..1 | nee | `Student keuze regelset` | voorstel (W9) |
| `reason` | `reden` | object: `code`, `description`, `involvedRuleIds` | 0..1 | nee | de reden, met de codes van de kiesbaarheidsuitkomst | voorstel (W9) |

**Statusafhandeling**

| Melding | `status` | Terminaal | Wat de catalogus daarop doet |
|---|---|---|---|
| Keuzemoment in behandeling genomen | `ontvangen` | nee | wacht |
| Inrichten gestart | `gestart` | nee | wacht |
| Keuzemoment ingericht | `gelukt` | ja | noteert het keuzemoment bij de specificatie |
| Ingericht zonder kiesbaar aanbod | `gelukt` met reden `geenPassendAanbod` | ja | signaleert de instelling, voordat de keuzedeelruimte oningevuld blijft |
| Structuur afgekeurd op een validatiefout | `afgekeurd` | ja | herstelt de structuur en meldt O1 opnieuw |
| Regelset niet te evalueren | `nietGelukt` met reden `onbekendRegeltype` of `regelConflict` | ja | legt het regeltype of het conflict voor aan de beheerder van de regelset |

#### verwerkingsuitkomst-afnemer, bij de onderwijscatalogus

![De dienst verwerkingsuitkomst-afnemer bij de onderwijscatalogus](img/dienst-onderwijscatalogus-verwerkingsuitkomst-afnemer.svg)

Deze dienst host de `callbackUrl` voor O8 en antwoordt met `200 OK`.

#### afleverabonnement-aanbieder, bij de onderwijscatalogus en bij het studentkeuzesysteem

![De dienst afleverabonnement-aanbieder bij de onderwijscatalogus](img/dienst-onderwijscatalogus-afleverabonnement-aanbieder.svg)

![De dienst afleverabonnement-aanbieder bij het studentkeuzesysteem](img/dienst-student-keuze-systeem-sks-afleverabonnement-aanbieder.svg)

Deze dienst neemt de abonnementen aan op de meldingen die het eigen component verstuurt: de catalogus voor O1 en O7, het studentkeuzesysteem voor O8.

##### O9 · `POST /abonnementen` · aanleveren

| | |
|---|---|
| Request body | [subscription.json](https://github.com/Npuls-OKx/Public/blob/dev/Informatie-en-gegevensmodellen/schemas/subscription.json): `callbackUrl` en de `events` ([het bericht](#o9--post-abonnementen--aanleveren)) |
| `201 Created` | het abonnement met zijn `id` |
| `400 Bad Request` | onbekende soort of een onbruikbare `callbackUrl` |
| Idempotentie | op `callbackUrl` plus soort: een herhaalde registratie overschrijft de vorige |
| Stand | vastgelegd bij de catalogus; de soorten `specificatie-beschikbaar`, `regelset-gewijzigd` en `verwerkingsuitkomst` en het pad bij het studentkeuzesysteem zijn voorstel (W12) |

**Bericht: het afleveradres**

Schema [subscription.json](https://github.com/Npuls-OKx/Public/blob/dev/Informatie-en-gegevensmodellen/schemas/subscription.json) · voorbeeldpayload [`is-kd-01-abonnement.json`](voorbeeldpayloads/is-kd-01-abonnement.json)

<!-- erd -->
Dit bericht draagt geen objecttype uit het informatiemodel: de velden zijn eigenschappen van het contract.
<!-- /erd -->

Volgt [subscription.json](https://github.com/Npuls-OKx/Public/blob/dev/Informatie-en-gegevensmodellen/schemas/subscription.json): `id`, `callbackUrl` en `events`. De payload volgt de vastgelegde lijst `events`, die vandaag `specificatie-gewijzigd` en `specificatie-status-gewijzigd` toelaat en de drie soorten van deze interactie nog niet; W12 brengt ze erbij. De velden richten het kanaal in en staan daarmee buiten het informatiemodel ([U5](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/uitgangspunten.md#u5-bericht-versus-kanaal)).

#### afleverabonnement-afnemer, bij het studentkeuzesysteem en bij de onderwijscatalogus

![De dienst afleverabonnement-afnemer bij het studentkeuzesysteem](img/dienst-student-keuze-systeem-sks-afleverabonnement-afnemer.svg)

![De dienst afleverabonnement-afnemer bij de onderwijscatalogus](img/dienst-onderwijscatalogus-afleverabonnement-afnemer.svg)

Deze dienst registreert het eigen afleveradres bij de ander met O9: het studentkeuzesysteem bij de catalogus, de catalogus bij het studentkeuzesysteem.

## 4. Kiesbaarheid bepalen

| Invoer | Waar zij vandaan komt |
|---|---|
| De keuzedeelruimte met haar keuzeopties | O2 van deze interactie |
| De regelset in de gepinde versie | O6 van deze interactie |
| Het kiesbare aanbod met locatie, periode en groepen | O1 van [IS-KD-02](is-kd-02.md) |
| De behaalde leeruitkomsten van de student | buiten deze keten, een signalering bij [ADR 0009](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/adr/0009-sks-svs-rollenverdeling-keuze-vs-resultaat-voortgang.md) |
| De gemaakte en voorgenomen keuzes | het studentkeuzesysteem zelf |

Het studentkeuzesysteem bepaalt met deze invoer per student wat hij mag kiezen, met de reden bij een niet-kiesbare uitkomst. Dit oordeel blijft bij het studentkeuzesysteem; de operatie die het aan een ander component levert, `GET /kiesbaarheid`, staat als signalering, omdat haar afnemer buiten deze keten valt. Het bericht staat hier, zodat elke implementatie hetzelfde oordeel in dezelfde vorm levert (R6).

**Bericht: de kiesbaarheidsuitkomst**

Schema [eligibility-outcome.json](schemas/eligibility-outcome.json) · voorbeeldpayload [`is-kd-01-kiesbaarheidsuitkomst.json`](voorbeeldpayloads/is-kd-01-kiesbaarheidsuitkomst.json)

<!-- erd -->
```mermaid
erDiagram
    "Keuzedeel aanbod" }o--o{ "Keuzedeel aanbod verbintenis" : "hangt samen met"
    "Keuzedeel specificatie" }o--o{ "Keuzedeel aanbod" : "wordt aangeboden als"
    "Keuzedeel specificatie" }o--o{ "Keuzedeelruimte" : "hangt samen met"
    "Student keuze regelset" }o--o{ "Keuzedeel specificatie" : "hangt samen met"
    "Student keuze regelset" }o--o{ "Keuzedeelruimte" : "hangt samen met"
    "Student keuze regelset" }o--o{ "Minor ruimte" : "hangt samen met"
    "Student" {
        uuid studentId FK "1, verplicht"
    }
    "Keuzedeelruimte" {
        uuid choiceContextSpecificationId FK "1, verplicht"
    }
    "Minor ruimte" {
        uuid choiceContextSpecificationId FK "1, verplicht"
    }
    "Student keuze regelset" {
        array appliedRuleSets "0..n"
    }
    "Keuzedeel specificatie" {
        array alreadyChosen "0..n"
        object outcomes_specificationReference "1, verplicht"
    }
    "Keuzedeel aanbod verbintenis" {
        array alreadyChosen "0..n"
    }
    "Keuzedeel aanbod" {
        array outcomes_offeringReferences "0..n"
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
| `studentId` | `studentId` | uuid | 1 | ja | `Student`; het sleuteltype raakt ADR 0009 | voorstel (W8) |
| `choiceContextSpecificationId`, `choiceContextVersion` | `keuzecontextSpecificatieId`, `keuzecontextVersie` | uuid, semver | 1 | ja | `Keuzedeelruimte`, of `Minor ruimte` (S21) | voorstel (W8) |
| `referenceMoment` | `peilmoment` | date-time | 1 | ja | het moment waarop regelset, specificaties en aanbod gelezen zijn | voorstel (W8) |
| `evaluation` | `evaluatie` | enum: `uitgevoerd`, `nietUitvoerbaar` | 1 | ja | de evaluatie zelf | voorstel (W8) |
| `appliedRuleSets` | `toegepasteRegelsets` | array van `ruleSetId` plus `version` | 0..n | nee | `Student keuze regelset` (R17) | voorstel (W8) |
| `resolvedScopes` | `opgelosteBereiken` | array van `scopeId` plus `specificationReferences` | 0..n | nee | de leden per bereik op het peilmoment (R6) | voorstel (W8) |
| `alreadyChosen` | `reedsGekozen` | array van specificatieverwijzingen | 0..n | nee | `Keuzedeel specificatie` waarop de student al een `Keuzedeel aanbod verbintenis` heeft | voorstel (W8) |
| `remainingVolume` | `restopgave` | object: `value` plus `unit` | 0..1 | nee | de omvang die nog gekozen moet worden | voorstel (W8) |
| `outcomes[].specificationReference`, `outcomes[].eligible` | `uitkomsten[].specificatieVerwijzing`, `uitkomsten[].kiesbaar` | object, boolean | 1 | ja | `Keuzedeel specificatie`, met het oordeel | voorstel (W8) |
| `outcomes[].offeringReferences` | `uitkomsten[].aanbodVerwijzingen` | array, de vorm van IS-KD-02 | 0..n | nee | `Keuzedeel aanbod` | voorstel (W8) |
| `outcomes[].reasons`, `reasons` | `uitkomsten[].redenen`, `redenen` | array van `code`, `description`, `involvedRuleIds` | 0..n | nee | de reden per specificatie, en op de keuzecontext zelf | voorstel (W8) |

| Reden | Wanneer |
|---|---|
| `vereisteLeeruitkomstOpen` | Een regel `deelnamevoorwaarde` vraagt een leeruitkomst die nog geen status `behaald` draagt |
| `buitenLocatieOfPeriode` | Een regel `beschikbaarheid` sluit de locatie of de periode van deze student uit |
| `keuzeomvangBereikt` | Een regel `keuzeomvang` is met de gemaakte keuzes bereikt |
| `keuzeomvangOnhaalbaar` | Een ondergrens blijft met deze keuze erbij buiten bereik, gezien de kiesbare set op het peilmoment |
| `geenPassendAanbod` | De zoekvraag levert geen aanbod binnen locatie en periode |
| `specificatieNietMeerKiesbaar` | De specificatie draagt status `gedeactiveerd` of `vervallen` |
| `behaaldStatusOnbekend` | De behaalde leeruitkomsten van deze student zijn niet beschikbaar |
| `onbekendRegeltype` | De regelset draagt een regeltype dat de afnemer nog moet leren kennen |
| `regelConflict` | De regels sluiten elkaar uit |
| `regelsetversieOnbeschikbaar` | De gepinde regelsetversie is bij de aanbieder niet meer opvraagbaar |

In het voorbeeld heeft Jochem K0262 gekozen en vraagt hij wat er verder kiesbaar is: K0037 is kiesbaar met het aanbod in periode 7, K0023 valt af op drie regels samen, en het tweede lid van het opgesomde bereik valt af op twee redenen. `outcomes` draagt elk lid van elk opgelost bereik dat niet in `alreadyChosen` staat. De [casus](casus.md#de-drie-keuzedelen) rekent de vullingen voor.

**Evaluatie in vijf stappen**

Een ondergrens wordt geëvalueerd op het moment dat de student kiest: de vooruitblik. Daarmee krijgt Jochem het signaal voordat hij een keuze maakt die de ruimte niet meer vult. Dat is een voorstel ter bekrachtiging; de strikte lezing laat K0023 kiesbaar met een openblijvende restopgave.

| Stap | Wat het studentkeuzesysteem doet |
|---|---|
| 1 | De bereiken oplossen op het peilmoment: de leden met status `gepubliceerd`, vastgelegd in `resolvedScopes` |
| 2 | Per lid de regels evalueren die niet over omvang gaan: `kiesbaarheid`, `deelnamevoorwaarde` en `beschikbaarheid`. Een lid dat afvalt draagt zijn reden en blijft verder buiten beschouwing |
| 3 | De gemaakte keuzes optellen bij de kandidaat en elke bovengrens evalueren; een overschrijding geeft `keuzeomvangBereikt` |
| 4 | Per ondergrens nagaan of er uit de overige leden een aanvulling bestaat die samen met de kandidaat elke ondergrens haalt zonder een bovengrens te overschrijden. Zo niet, dan geeft de kandidaat `keuzeomvangOnhaalbaar`, met de regels die de grenzen stellen in `involvedRuleIds` |
| 5 | Een lid zonder studielast vult geen ondergrens in omvang en blijft buiten stap 4 |

| Regel | Wat zij eist | Stand na K0262, met K0023 erbij |
|---|---|---|
| 1, `kiesbaarheid` | De leden van het verbredende bereik zijn kiesbaar | gehaald |
| 2, `keuzeomvang` | Hoogstens 2 uit het verbredende bereik | gehaald, en daarmee is de ruimte voor een derde verbredend keuzedeel vergeven |
| 3, `keuzeomvang` | De keuze samen op 720 SBU | open: 480 SBU gekozen, 240 SBU te gaan |
| 5, `keuzeomvang` | Precies 1 uit het opgesomde bereik | open: het enige lid met een studielast is K0037 van 480 SBU, en 960 SBU ligt boven de bovengrens |

| Pad | Wanneer in de casus | Wat de uitkomst zegt |
|---|---|---|
| Nominaal | K0037 staat gepland binnen de locatie en de periode van Jochem | kiesbaar, met de aanbodverwijzing, en de restopgave op 480 SBU |
| Afwijzing | K0023 komt bij K0262 | niet kiesbaar, `keuzeomvangOnhaalbaar`, met de drie regels |
| Leeg resultaat | De zoekvraag levert geen aanbod binnen locatie en periode | `geenPassendAanbod`, en de instelling krijgt het signaal via O8 |
| Foutpad | Een onbekend regeltype, of regels die elkaar uitsluiten | `nietUitvoerbaar`, en de kiesbare set blijft leeg |
| Terugweg | Het keuzemoment is ingericht, of de evaluatie levert geen uitkomst | O8 met `gelukt` en het keuzemoment, of `nietGelukt` met de reden |

| Situatie | Uitkomst |
|---|---|
| Geen enkel lid in de opgeloste bereiken | `outcomes` leeg, en `reasons` op de keuzecontext met `geenPassendAanbod` |
| De behaalde leeruitkomsten zijn niet beschikbaar | de specificaties met een `deelnamevoorwaarde` krijgen `eligible` onwaar met `behaaldStatusOnbekend` |
| Een regeltype is onbekend, of de regels sluiten elkaar uit | `evaluation` op `nietUitvoerbaar`, `outcomes` leeg, `reasons` met `onbekendRegeltype` of `regelConflict`, en O8 naar de catalogus |
| Een nieuwe regelsetversie tijdens een open keuzemoment | dezelfde vraag op hetzelfde peilmoment levert dezelfde uitkomst, want het peilmoment bepaalt de versie (R6, R17) |

## 5. Werkbrieven: de issueset die hieruit volgt

Deze regels horen niet in de koppelvlakspecificatie zelf. Elk van hen wordt een issue in Npuls-OKx/Public of in meta, en blijft hier staan tot dat issue er is. Het nummer tussen haakjes is de werkbrief in de eerdere uitwerking (PR 364).

| Nr | Wat erbij moet | In welk schema of document | Versie-impact |
|---|---|---|---|
| W1 | De getypeerde regelset: bereiken als opsomming of selectie met termen, regels met `ruleType` als open lijst en parameters per type, en `appliesTo` optioneel (1) | `typed-rule-set.json` naast `rule-set.json`, en het pad `/regelsets/{id}` | Een nieuw schema is MINOR. `rule-set.json` vervangen door deze vorm is MAJOR |
| W2 | De regelsetverwijzing met geldigheid, en het pad `/regelsets` (2) | `rule-set-reference.json`, componentpagina | Nieuw schema en nieuw pad |
| W3 | `ruleSetReferences` als lijst verwijzingen met versie, zodat een lopend keuzemoment de versie uit de verwijzing pint (R17) (5) | `education-specification.json` | MAJOR op dat veld |
| W4 | De relatiewaarde `keuzeoptie` en `presortedFor` op het manifest-item (ontwerpeis 0013) (6) | `manifest-item.json`, en tot dan `elective-space-overlay.json` | MINOR, met de codering van de Npuls-leerroute als uitvraag |
| W5 | `codes` op de specificatie, voor crebocode en keuzedeelcode (15) | `education-specification.json` | MINOR |
| W6 | De selectietermen als parameter op `/onderwijsspecificaties`, en de kenmerken in de verwijzing (14) | componentpagina en `specification-summary.json` | MINOR, of een nieuw schema |
| W7 | De melding `regelset-gewijzigd` met wijzigingsklasse (10) | `rule-set-changed.json` | Nieuw schema |
| W8 | De kiesbaarheidsuitkomst met haar tien redencodes (4) | `eligibility-outcome.json` | Nieuw schema |
| W9 | `reason`, `ruleSetReference` en `createdReference` op de verwerkingsuitkomst (9) | `processing-status.json`, en tot dan `choice-processing-outcome.json` | MINOR |
| W10 | Een omhulling om elke melding: `eventType`, `eventId` en `occurredAt` (16) | de meldingsschema's in Public | Optioneel MINOR, verplicht MAJOR |
| W11 | Een genormeerd foutbericht met zes codes, dat W15 van [IS-OA-03](../interactieketen-onderwijsaanbod/is-oa-03.md) invult (13) | `request-error.json` | Nieuw schema |
| W12 | De soorten `specificatie-beschikbaar`, `regelset-gewijzigd` en `verwerkingsuitkomst` in `events` (8) | `subscription.json` | MAJOR voor wie op de gesloten lijst valideert |
| W13 | Een `specificationType` voor de `Minor ruimte`, waarop een regelset ook aangrijpt (besluit B3) (11) | `education-specification.json` | MINOR |

## 6. Wat open blijft

| Punt | Stand |
|---|---|
| De getypeerde vorm hier en de vorm van `student-choice-rule.json` in de keten onderwijsaanbod | Beide staan als signalering in beide ketens; onderwijsaanbod trekt gelijk in een kleine iteratie |
| `GET /kiesbaarheid` als operatie, met een studentsleutel in de query | [signaleringen.md](signaleringen.md), met de autorisatieclaim, het sleuteltype en de plaats van de sleutel |
| De herkomst van de behaald-status | ADR 0009, buiten deze keten |
| Een objecttype voor het keuzemoment, de keuzecontext en de kiesbaarheidsuitkomst | Signalering richting het informatiemodel |
| Twee routes naar de leden van een selectie-bereik: de keuzeopties in O2, of de termen als parameter op O4 | Keuze voor de kerngroep techniek |
| De voorrang van het aanbod boven de regel bij locatie en periode | Voorstel ter bekrachtiging: het aanbod is de feitelijke bron, de regel kadert |
