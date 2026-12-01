# Interactieketenspecificatie: keuzedelen kiezen, van kiesbaar aanbod tot lesgroep

| | |
|---|---|
| **Document doel** | Zet uiteen welke informatie tussen welke systemen gaat wanneer een instelling keuzedelen kiesbaar maakt, de keuze van een student vastlegt en het gekozen keuzedeel roostert, ten behoeve van de bouw of de verificatie van een implementatie volgens deze specificatie |
| **Doelgroep** | De informatiemanager en architect van een instelling die uitvraagt, en de software-architect en implementatiespecialist van een leverancier die bouwt |
| **Dient als input voor** | Een eis in een aanbesteding, een bouwopdracht aan een leverancier, en de koppelvlakspecificaties in [Npuls-OKx/Public](https://github.com/Npuls-OKx/Public/tree/dev/Koppelvlakspecificaties) |
| **Kaderstelling** | [Leerroute scenario van leerroute 1](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-6--organiseren-van-keuzemomenten) met [persona Jochem](../leerroute-uitwerking/doc/persona_jochem.md), het [informatiemodel OKx](../../../model/informatiemodel/informatiemodel.md), fase 6 van de [voorbeelduitwerking](../../../model/informatiemodel/leerroute-uitwerking-model-lr1-jochem.md#fase-6-organiseren-van-keuzemomenten), en de [keuze-requirements](../student-keuze/keuze-requirements.md) |
| **Inhoud** | Twee interactiespecificaties tussen drie applicatiecomponenten, elk met haar operaties, berichten en een voorbeeldpayload die valideert, plus de terugvoer van planning naar de catalogus |
| **Status** | Tussenoplevering T1 van drie. IS-KD-01 is deels vastgelegd, IS-KD-02 is voorstel. IS-KD-03 tot en met IS-KD-09 komen in T2 en T3 |

## Leeswijzer

| Deel | Inhoud |
|---|---|
| [1 De informatiestromen](#1-de-informatiestromen) | Welke informatie waarheen gaat, met per stroom het beeld van wat erover gaat |
| [2 Wat deze keten oplevert](#2-wat-deze-keten-oplevert) | Waarvoor deze keten dient, per partij, en wat erop bouwt |
| [3 Gegevensoorsprong en bronsysteem](#3-gegevensoorsprong-en-bronsysteem) | Per applicatiecomponent de gegevens die daar ontstaan |
| [4 Koppelvlakdiensten](#4-koppelvlakdiensten) | Per component de diensten met hun endpoints en meldingen |
| [5 Afspraken die elke dienst nakomt](#5-afspraken-die-elke-dienst-nakomt) | Wat voor elke dienst in deze keten geldt |
| [6 De interactieketen](#6-de-interactieketen) | De volgorde over de interactiespecificaties |
| [7 De interactiespecificaties](#7-de-interactiespecificaties) | Per stroom het contract: operaties, berichten, voorbeeldpayload |
| [casus.md](casus.md) | De vaste identificaties van fase 6 |
| [schemas/](schemas/README.md) | De schema's van deze keten, met hun stand |
| [signaleringen.md](signaleringen.md) | De punten die een besluit vragen |

Elk objecttype en elke instantie hier komt uit het [informatiemodel OKx](../../../model/informatiemodel/informatiemodel.md) en de [voorbeelduitwerking van leerroute 1](../../../model/informatiemodel/leerroute-uitwerking-model-lr1-jochem.md). Deze keten bouwt op de [keten onderwijsaanbod](../interactieketen-onderwijsaanbod/README.md), die de keuzedeelruimte, de regelset en het keuzedeelaanbod al beschrijft.

## 1. De informatiestromen

![De informatiestromen van deze keten, uitgelicht op de informatiestromen-hoofdplaat v1.7](img/hoofdplaat-keuzedelen.svg)

De componenten die meedoen zijn omlijnd en bij elke stroom staat wat er overheen gaat. De terugmelding van het studentkeuzesysteem aan de catalogus staat gestippeld: zij krijgt haar lijn op een volgende plaatversie.

| Nr | Naam | Van | Naar | Wat erover gaat | Stand |
|---|---|---|---|---|---|
| IS-OA-04 | Gepland aanbod naar de catalogus | Planningssysteem | Onderwijscatalogus | Het geplande keuzedeelaanbod in zijn lagen, de terugvoer waarna de catalogus de bron is | Vastgelegd in de [keten onderwijsaanbod](../interactieketen-onderwijsaanbod/is-oa-04.md); deze keten voegt er de keuzedeelpayload aan toe |
| IS-KD-01 | Specificatie en keuzeregels naar het studentkeuzesysteem | Onderwijscatalogus | Student Keuze Systeem (SKS) | De keuzedeelruimte met haar keuzedelen, de regelset in de getypeerde vorm, en terug de verwerkingsuitkomst van het keuzemoment | Deels vastgelegd: de specificatie en haar meldingen; de regelset en de verwerkingsuitkomst voorstel |
| IS-KD-02 | Kiesbaar keuzedeelaanbod naar het studentkeuzesysteem | Onderwijscatalogus | Student Keuze Systeem (SKS) | Het geplande keuzedeelaanbod met periode, locatie en groepen, doorzoekbaar | Voorstel: de zoekvraag bij de catalogus ([ADR 0007](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/adr/0007-student-keuze-criteria-als-query-parameters-onderwijs-aanbod.md)) |

Een instelling wijst hier aan welke interactiespecificatie zij uitvraagt; de aanduiding blijft staan ook als de naam verandert.

### IS-KD-01 Specificatie en keuzeregels naar het studentkeuzesysteem

![Beeld F6-02: de keuzedeelspecificatie K0037 met haar eenheid en leeronderdelen, K0262, en de student keuze regelset met twee blokken, van de onderwijscatalogus naar het studentkeuzesysteem](../../../model/informatiemodel/img/regels/f6-02-onderwijscatalogus-ontsluit-specificatie-en-keuzeregels-naar-het-studentkeuzesysteem.svg)

De regelset reist als eigen object naast de specificaties: het studentkeuzesysteem leidt de kiesbare lijst zelf af. Dezelfde regel leest het planningssysteem.

Ontstaan in [F1-08](../../../model/informatiemodel/leerroute-uitwerking-model-lr1-jochem.md#f1-08---onderwijsontwerper-geeft-keuzedelen-en-minor-een-eigen-specificatie), waar de onderwijsontwerper de keuzedelen een eigen specificatie geeft.

### IS-KD-02 Kiesbaar keuzedeelaanbod naar het studentkeuzesysteem

![Beeld F6-03: het keuzedeelaanbod K0037 in periode 7 met het onderwijseenheid-aanbod D1-K1 tot 24 plaatsen, naar het studentkeuzesysteem](../../../model/informatiemodel/img/regels/f6-03-planningssysteem-ontsluit-het-geplande-aanbod-naar-het-studentkeuzesysteem.svg)

Het beeld tekent het planningssysteem als bron; in deze keten voert planning het aanbod eerst met IS-OA-04 aan de catalogus terug. Vanaf daar is de catalogus de bron, en dat verschil staat als signalering voor de regeltabel.

Ontstaan in [F6-01](../../../model/informatiemodel/leerroute-uitwerking-model-lr1-jochem.md#f6-01---planner-maakt-het-keuzedeelaanbod-per-laag), waar de planner het keuzedeelaanbod per laag maakt.

## 2. Wat deze keten oplevert

| Partij | Waarvoor deze keten dient |
|---|---|
| **De sector** | Een regel voor de keuze die elk systeem op dezelfde manier leest. De catalogus levert de regel en niet de uitkomst, zodat het studentkeuzesysteem de lijst afleidt en de planner dezelfde regel gebruikt |
| **De instelling** | De beheerder legt de keuzedeelruimte en haar regels een keer vast, de planner plant het keuzedeelaanbod met periode, locatie en capaciteit, en elke schakel leest terug welke regelsetversie gold. Een lege kiesbare set komt als signaal terug voordat de keuzedeelruimte leeg blijft |
| **De student** | Jochem ziet wat hij binnen zijn keuzedeelruimte van 720 SBU mag kiezen, waar en wanneer het draait, en bij een afgewezen keuzedeel de reden |
| **De leverancier** | Weet wat hij bouwt voordat hij offreert: per interactiespecificatie de endpoints, de volgorde en de berichten, met per regel of die vastligt of een voorstel is |

| Wat hierop bouwt | Wat die keten eraan heeft |
|---|---|
| De keuze vastleggen en inschrijven (F6-04 tot en met F6-11) | Het keuzemoment is ingericht met het kiesbare aanbod, dus kan er een verbintenis op ontstaan |
| Roosteren en de leeromgeving (F6-12 tot en met F6-16) | Het gekozen aanbod draagt zijn capaciteitsgroep, en daaruit vormt de roosteraar de lesgroep |
| De resultaatstructuur van de keuzedelen | De regelset bij de resultaateenheid keuzedelen gebruikt dezelfde getypeerde vorm |

## 3. Gegevensoorsprong en bronsysteem

![Per applicatiecomponent de objecttypen die daar ontstaan, gegroepeerd naar de interactiespecificatie die ze ontsluit](img/gegevens-per-component.svg)

Een component bezit het objecttype waarvan hij in de voorbeelduitwerking het bronsysteem is, en dat is de enige bron ervan ([U3](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/uitgangspunten.md#u3-resource-eigenaarschap)). Het keuzedeelaanbod staat bij het planningssysteem; de catalogus ontsluit het nadat zij het innam.

De plaat komt uit [leerroute-uitwerking-model-lr1.json](../../../model/informatiemodel/leerroute-uitwerking-model-lr1.json) en [bron/stromen-keuzedelen.json](bron/stromen-keuzedelen.json), getekend met `python3 tools/scripts/teken-gegevens-per-component.py`. De objecttypen van de keten staan in de [uitsnede van het informatiemodel](img/uitsnede-keuzedelen.svg).

## 4. Koppelvlakdiensten

![Wie biedt en wie neemt welke koppelvlakdienst af, per applicatiecomponent](img/dienstenmatrix.svg)

Een dienst zegt wat er over een koppeling moet kunnen, en elk component kan hem claimen; de aanbieder en de afnemer zijn twee losse diensten. Een leverancier die meer dan een component in een product draagt, legt dat product op deze laag.

| Component | Dienst | Endpoints en meldingen | Eenheid | Stand |
|---|---|---|---|---|
| Onderwijscatalogus | onderwijsspecificatiestructuur-aanbieder | `GET /onderwijsspecificaties` met `/{id}` en `/{id}/delta`, en de meldingen `specificatie-beschikbaar`, `specificatie-gewijzigd` en `specificatie-status-gewijzigd` | IS-KD-01 | Vastgelegd; `specificatie-beschikbaar` en de selectieparameters voorstel |
| Onderwijscatalogus | keuzeregelset-aanbieder | `GET /regelsets` met `/{id}`, en de melding `regelset-gewijzigd` | IS-KD-01 | Voorstel: twee paden en een melding erbij |
| Onderwijscatalogus | verwerkingsuitkomst-afnemer | de melding `verwerkingsuitkomst` van het studentkeuzesysteem | IS-KD-01 | Voorstel op deze koppeling |
| Onderwijscatalogus | afleverabonnement-aanbieder | `POST /abonnementen`, voor de meldingen van de catalogus | IS-KD-01, IS-KD-02 | Vastgelegd; de soorten `regelset-gewijzigd` en `aanbod-gewijzigd` voorstel |
| Onderwijscatalogus | afleverabonnement-afnemer | `POST /abonnementen` bij het studentkeuzesysteem | IS-KD-01 | Voorstel |
| Onderwijscatalogus | onderwijsaanbod-zoekvraag-aanbieder | `GET /onderwijsaanbod` met criteria en `/{id}`, en de melding `aanbod-gewijzigd` | IS-KD-02 | Voorstel: paden bij de catalogus naast die van planning |
| Student Keuze Systeem (SKS) | onderwijsspecificatiestructuur-afnemer | de drie meldingen over een specificatie, en de opvragen bij de catalogus | IS-KD-01 | Vastgelegd als dienst; de claim bij het studentkeuzesysteem voorstel |
| Student Keuze Systeem (SKS) | keuzeregelset-afnemer | de melding `regelset-gewijzigd`, en `GET /regelsets/{id}` bij de catalogus | IS-KD-01 | Voorstel |
| Student Keuze Systeem (SKS) | verwerkingsuitkomst-aanbieder | de melding `verwerkingsuitkomst` naar de catalogus | IS-KD-01 | Voorstel |
| Student Keuze Systeem (SKS) | afleverabonnement-aanbieder | `POST /abonnementen`, voor de verwerkingsuitkomst | IS-KD-01 | Voorstel |
| Student Keuze Systeem (SKS) | afleverabonnement-afnemer | `POST /abonnementen` bij de catalogus | IS-KD-01, IS-KD-02 | Vastgelegd als pad |
| Student Keuze Systeem (SKS) | onderwijsaanbod-zoekvraag-afnemer | de melding `aanbod-gewijzigd`, en `GET /onderwijsaanbod` bij de catalogus | IS-KD-02 | Voorstel |

De dienstnamen komen uit de [dienstenlijst](https://github.com/Npuls-OKx/Public/blob/d0c20d99b110b29ccf6b0e50109f7d54ffd88d7a/Koppelvlakspecificaties/Applicatiediensten/README.md) op commit d0c20d99. De dienst van de terugvoer, planbaar-onderwijsaanbod, staat in de [keten onderwijsaanbod](../interactieketen-onderwijsaanbod/README.md#4-koppelvlakdiensten) en wordt daar een keer gebouwd.

## 5. Afspraken die elke dienst nakomt

| Afspraak | Wat zij de implementator oplegt | Waar zij staat | Stand in deze keten |
|---|---|---|---|
| Volledige structuur en delta | Wie een structuurresource bezit, ontsluit haar in beide vormen | [U11](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/uitgangspunten.md#u11-toekomstvaste-endpoints-volledige-structuur-en-delta) | Nagekomen op `/onderwijsspecificaties/{id}`; de regelset versioneert als geheel en draagt geen delta |
| Een vorige versie opvraagbaar | Elk `{id}`-endpoint neemt `versie` aan; een eerder afgegeven verwijzing blijft geldig | de componentpagina's | Nagekomen, met `geldigOp` erbij op de regelset (R17) |
| Idempotentie | Een GET levert bij herhaling hetzelfde; een melding is idempotent op `eventId`, een abonnement op `callbackUrl` plus soort | de componentpagina's, [ADR 0018](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/adr/0018-enterprise-messaging-patronen-voor-betrouwbare-koppelvlakken.md) | Nagekomen; `eventId` staat als voorstel in de meldingsomhulling |
| Dunne melding, daarna ophalen | Een melding draagt een verwijzing en geen structuur | [U4](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/uitgangspunten.md#u4-notify-then-pull) | Nagekomen in IS-KD-01 en IS-KD-02 |
| Autorisatie | OAuth 2.0 client credentials, machine naar machine, met een token-endpoint per bezitter | [auth-standaard](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/auth-standaard.md) | Nagekomen; de claim voor een opvraag met een studentsleutel staat als signalering |
| Het foutbericht | Een opvraag die de aanbieder niet kan uitvoeren, antwoordt met een code uit een vaste lijst | [IS-KD-01](is-kd-01.md#3-operaties-en-berichtspecificatie) | Voorstel; een afwijzend oordeel blijft een 200 |
| Scope | Eerst binnen een instelling | [ADR 0008](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/adr/0008-scope-planning-eerst-intra-instelling.md) | Nagekomen; een keuzedeel bij een andere instelling volgt met de federatie |

Een enum leeft in het schema dat het veld draagt. De interactiespecificatie zegt per waarde wat zij de ontvanger oplegt.

## 6. De interactieketen

```mermaid
sequenceDiagram
    autonumber
    participant PL as Planningssysteem
    participant OC as Onderwijscatalogus
    participant SKS as Studentkeuzesysteem

    rect rgba(168, 85, 247, 0.14)
        Note over PL,OC: IS-OA-04 Gepland aanbod naar de catalogus
        PL-)OC: verwerkingsstatus gelukt
        OC->>PL: GET /onderwijsaanbod/{id}
        PL-->>OC: 200 keuzedeelaanbod K0037, periode 7
    end
    rect rgba(59, 130, 246, 0.14)
        Note over OC,SKS: IS-KD-01 Specificatie en keuzeregels
        OC-)SKS: specificatie-beschikbaar*
        SKS->>OC: GET /onderwijsspecificaties/{id}
        OC-->>SKS: 200 keuzedeelruimte met keuzeopties
        SKS->>OC: GET /regelsets/{id}*
        OC-->>SKS: 200 regelset
    end
    rect rgba(16, 185, 129, 0.14)
        Note over OC,SKS: IS-KD-02 Kiesbaar keuzedeelaanbod
        SKS->>OC: GET /onderwijsaanbod*, met specificatie, locatie en periode
        OC-->>SKS: 200 aanbodverwijzingen
    end
    rect rgba(59, 130, 246, 0.14)
        Note over OC,SKS: IS-KD-01 Verwerkingsuitkomst
        SKS-)OC: verwerkingsuitkomst* gelukt, keuzemoment
    end
```

Elk gekleurd kader is een interactiespecificatie, met haar aanduiding erboven. Een `*` markeert wat op die koppeling nog een voorstel is; elk paar legt eerst zijn afleveradres vast met `POST /abonnementen`.

## 7. De interactiespecificaties

| Nr | Naam | Wat erover gaat | Operaties |
|---|---|---|---|
| IS-KD-01 | [Specificatie en keuzeregels naar het studentkeuzesysteem](is-kd-01.md) | De catalogus meldt de keuzedeelruimte, het studentkeuzesysteem haalt structuur en regelset op, richt het keuzemoment in en meldt de uitkomst terug; met de kiesbaarheidsuitkomst als evaluatie | 9 |
| IS-KD-02 | [Kiesbaar keuzedeelaanbod naar het studentkeuzesysteem](is-kd-02.md) | Het studentkeuzesysteem zoekt het geplande aanbod op specificatie, locatie en periode, na de terugvoer van planning naar de catalogus | 4 |

Elke interactiespecificatie draagt hetzelfde: het contract per koppelvlakdienst, de volgorde als sequentiediagram, de berichten veld voor veld met hun ERD, en een voorbeeldpayload die valideert.

De voorbeeldpayloads gebruiken de vaste identificaties uit [casus.md](casus.md). De controle `python3 tools/scripts/controleer-interactiespec.py` haalt elke payload langs haar schema, met de schemamap van de keten onderwijsaanbod erbij via `--schemas`, omdat IS-KD-02 een schema daaruit hergebruikt.
