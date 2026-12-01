# Interactieketenspecificatie: keuzedelen kiezen, van kiesbaar aanbod tot lesgroep

| | |
|---|---|
| **Document doel** | Zet uiteen welke informatie tussen welke systemen gaat wanneer een instelling keuzedelen kiesbaar maakt, de keuze van een student vastlegt en het gekozen keuzedeel roostert, ten behoeve van de bouw of de verificatie van een implementatie volgens deze specificatie |
| **Doelgroep** | De informatiemanager en architect van een instelling die uitvraagt, en de software-architect en implementatiespecialist van een leverancier die bouwt |
| **Dient als input voor** | Een eis in een aanbesteding, een bouwopdracht aan een leverancier, en de koppelvlakspecificaties in [Npuls-OKx/Public](https://github.com/Npuls-OKx/Public/tree/dev/Koppelvlakspecificaties) |
| **Kaderstelling** | [Leerroute scenario van leerroute 1](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#fase-6--organiseren-van-keuzemomenten) met [persona Jochem](../leerroute-uitwerking/doc/persona_jochem.md), het [informatiemodel OKx](../../../model/informatiemodel/informatiemodel.md), fase 6 van de [voorbeelduitwerking](../../../model/informatiemodel/leerroute-uitwerking-model-lr1-jochem.md#fase-6-organiseren-van-keuzemomenten), en de [keuze-requirements](../student-keuze/keuze-requirements.md) |
| **Inhoud** | Negen interactiespecificaties tussen zeven applicatiecomponenten, elk met haar operaties, berichten en een voorbeeldpayload die valideert, plus de terugvoer van planning naar de catalogus |
| **Status** | IS-KD-01 is deels vastgelegd en IS-KD-04 vastgelegd via IS-OA-04; de overige zijn voorstel. IS-KD-03 en IS-KD-05 tot en met IS-KD-09 voeren contracten uit de keten student-instroom uit ([PR 387](https://github.com/Npuls-OKx/meta/pull/387)). De variant capaciteitsgestuurd staat als concept |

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

De componenten die meedoen zijn omlijnd en bij elke stroom staat wat er overheen gaat. Gestippeld staat wat de plaat nog niet kent: de terugmelding aan de catalogus en de lijn naar het studentvolgsysteem.

| Nr | Naam | Van | Naar | Wat erover gaat | Stand |
|---|---|---|---|---|---|
| IS-OA-04 | Gepland aanbod naar de catalogus | Planningssysteem | Onderwijscatalogus | Het geplande keuzedeelaanbod in zijn lagen, de terugvoer waarna de catalogus de bron is | Vastgelegd in de [keten onderwijsaanbod](../interactieketen-onderwijsaanbod/is-oa-04.md); deze keten voegt er de keuzedeelpayload aan toe |
| IS-KD-01 | Specificatie en keuzeregels naar het studentkeuzesysteem | Onderwijscatalogus | Student Keuze Systeem (SKS) | De keuzedeelruimte met haar keuzedelen, de regelset in de getypeerde vorm, en terug de verwerkingsuitkomst van het keuzemoment | Deels vastgelegd: de specificatie en haar meldingen; de regelset en de verwerkingsuitkomst voorstel |
| IS-KD-02 | Kiesbaar keuzedeelaanbod naar het studentkeuzesysteem | Onderwijscatalogus | Student Keuze Systeem (SKS) | Het geplande keuzedeelaanbod met periode, locatie en groepen, doorzoekbaar | Voorstel: de zoekvraag bij de catalogus ([ADR 0007](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/adr/0007-student-keuze-criteria-als-query-parameters-onderwijs-aanbod.md)) |
| IS-KD-03 | Keuzes naar planning | Student Keuze Systeem (SKS) | Planningssysteem | De verbintenissen op het keuzedeelaanbod in de toestand `aangemeld`, en terug de capaciteitsgroep | Voorstel, op het contract van IS-SI-02 en IS-OA-04 |
| IS-KD-04 | Bijgewerkt keuzedeelaanbod naar de catalogus | Planningssysteem | Onderwijscatalogus | Het keuzedeelaanbod na de indeling, en de regelset naar planning | Vastgelegd via IS-OA-04; de regelset voorstel via IS-KD-01 |
| IS-KD-05 | Keuzes naar de kernregistratie en inschrijving terug | Student Keuze Systeem (SKS) | Kernregistratie systeem studenten (KRS) | De keuze als aanmelding, en terug de verbintenis in de toestand `ingeschreven` | Voorstel, op het contract van IS-SI-01 en IS-SI-02 |
| IS-KD-06 | Verbintenissen naar het studentvolgsysteem | Kernregistratie systeem studenten (KRS) | Student volg systeem (SVS) | De verbintenissen op het keuzedeel na de inschrijving | Voorstel, op het contract van IS-SI-02; de lijn staat nog niet op de plaat |
| IS-KD-07 | Leergelegenheden naar het roostersysteem | Planningssysteem | Roostersysteem | De leergelegenheden van het keuzedeel met de capaciteitsgroep, en terug de lessen | Voorstel, op het contract van IS-SI-04 |
| IS-KD-08 | Rooster en lesgroep naar het studentkeuzesysteem | Roostersysteem | Student Keuze Systeem (SKS) | Het rooster van het keuzedeel, en de geroosterde verbintenis | Voorstel, op het contract van IS-SI-05 |
| IS-KD-09 | Verbintenis en lesgroep naar het leermanagementsysteem | Student Keuze Systeem (SKS) | Leer management systeem (LMS) | De verbintenissen op eenheid en leergelegenheid, en de lesgroep | Voorstel, op het contract van IS-SI-06 |

Een instelling wijst hier aan welke interactiespecificatie zij uitvraagt; de aanduiding blijft staan ook als de naam verandert.

### IS-KD-01 Specificatie en keuzeregels naar het studentkeuzesysteem

![Beeld F6-02: de keuzedeelspecificatie K0037 met haar eenheid en leeronderdelen, K0262, en de student keuze regelset met twee blokken, van de onderwijscatalogus naar het studentkeuzesysteem](../../../model/informatiemodel/img/regels/f6-02-onderwijscatalogus-ontsluit-specificatie-en-keuzeregels-naar-het-studentkeuzesysteem.svg)

De regelset reist als eigen object mee: het studentkeuzesysteem leidt de kiesbare lijst zelf af, en het planningssysteem leest dezelfde regel.

Ontstaan in [F1-08](../../../model/informatiemodel/leerroute-uitwerking-model-lr1-jochem.md#f1-08---onderwijsontwerper-geeft-keuzedelen-en-minor-een-eigen-specificatie).

### IS-KD-02 Kiesbaar keuzedeelaanbod naar het studentkeuzesysteem

![Beeld F6-03: het keuzedeelaanbod K0037 in periode 7 met het onderwijseenheid-aanbod D1-K1 tot 24 plaatsen, naar het studentkeuzesysteem](../../../model/informatiemodel/img/regels/f6-03-planningssysteem-ontsluit-het-geplande-aanbod-naar-het-studentkeuzesysteem.svg)

Het beeld tekent planning als bron; in deze keten voert planning het aanbod eerst met IS-OA-04 aan de catalogus terug, die daarna de bron is. Dat verschil is signalering S1.

Ontstaan in [F6-01](../../../model/informatiemodel/leerroute-uitwerking-model-lr1-jochem.md#f6-01---planner-maakt-het-keuzedeelaanbod-per-laag).

### IS-KD-03 Keuzes naar planning

![Beeld F6-05: Jochems verbintenissen op K0037 en op D1-K1, van het studentkeuzesysteem naar het planningssysteem](../../../model/informatiemodel/img/regels/f6-05-studentkeuzesysteem-stuurt-jochems-verbintenissen-op-k0037-naar-het-planningssysteem.svg)

De keuze reist als verbintenis in de toestand `aangemeld`; de planner deelt de keuzes daarna in de capaciteitsgroep in.

Ontstaan in [F6-04](../../../model/informatiemodel/leerroute-uitwerking-model-lr1-jochem.md#f6-04---jochem-en-medestudenten-kiezen-keuzedeel-k0037).

### IS-KD-04 Bijgewerkt keuzedeelaanbod naar de catalogus

![Beeld F6-07: het keuzedeelaanbod K0037 met een groep tot 24 en 18 ingedeeld, van het planningssysteem naar de onderwijscatalogus](../../../model/informatiemodel/img/regels/f6-07-planningssysteem-stuurt-het-bijgewerkte-keuzedeelaanbod-naar-de-onderwijscatalogus.svg)

Hetzelfde contract als de terugvoer, nu met het aanbod na de indeling. De planner deelt in volgens de regelset van IS-KD-01.

Ontstaan in [F6-06](../../../model/informatiemodel/leerroute-uitwerking-model-lr1-jochem.md#f6-06---planner-deelt-de-keuzes-in-de-capaciteitsgroep-van-k0037-in).

### IS-KD-05 Keuzes naar de kernregistratie en inschrijving terug

![Beeld F6-08: Jochems verbintenissen op K0037, aangemeld, van het studentkeuzesysteem naar de kernregistratie](../../../model/informatiemodel/img/regels/f6-08-studentkeuzesysteem-stuurt-jochems-verbintenissen-op-k0037-naar-de-kernregistratie.svg)

De keuze gaat als aanmelding naar de kernregistratie; beeld F6-11 meldt de inschrijving terug op dezelfde lijn.

Ontstaan in [F6-09](../../../model/informatiemodel/leerroute-uitwerking-model-lr1-jochem.md#f6-09---studentadministratie-schrijft-jochem-in-op-het-keuzedeel).

### IS-KD-06 Verbintenissen naar het studentvolgsysteem

![Beeld F6-10: Jochems verbintenissen op K0037 en D1-K1, ingeschreven, van de kernregistratie naar het studentvolgsysteem](../../../model/informatiemodel/img/regels/f6-10-kernregistratie-stuurt-de-verbintenissen-op-k0037-naar-het-studentvolgsysteem.svg)

Het studentvolgsysteem volgt Jochem vanaf de inschrijving; de lijn staat nog niet op de plaat.

Ontstaan in [F6-09](../../../model/informatiemodel/leerroute-uitwerking-model-lr1-jochem.md#f6-09---studentadministratie-schrijft-jochem-in-op-het-keuzedeel).

### IS-KD-07 Leergelegenheden naar het roostersysteem

![Beeld F6-12: de twee leergelegenheden van K0037 met de capaciteitsgroep, van het planningssysteem naar het roostersysteem](../../../model/informatiemodel/img/regels/f6-12-planningssysteem-stuurt-de-leergelegenheden-van-k0037-naar-het-roostersysteem.svg)

Dezelfde roosteropdracht als voor de opleiding, nu voor het keuzedeel.

Ontstaan in [F6-06](../../../model/informatiemodel/leerroute-uitwerking-model-lr1-jochem.md#f6-06---planner-deelt-de-keuzes-in-de-capaciteitsgroep-van-k0037-in).

### IS-KD-08 Rooster en lesgroep naar het studentkeuzesysteem

![Beeld F6-15: Jochems verbintenissen en de lesgroep K0037-P7-A, van het roostersysteem naar het studentkeuzesysteem](../../../model/informatiemodel/img/regels/f6-15-roostersysteem-stuurt-jochems-verbintenis-en-lesgroep-naar-het-studentkeuzesysteem.svg)

Beeld F6-14 brengt het rooster, F6-15 de verbintenis met de lesgroep die bij het roosteren ontstond.

Ontstaan in [F6-13](../../../model/informatiemodel/leerroute-uitwerking-model-lr1-jochem.md#f6-13---roosteraar-roostert-k0037-voor-jochem).

### IS-KD-09 Verbintenis en lesgroep naar het leermanagementsysteem

![Beeld F6-16: Jochem, zijn verbintenissen en de lesgroep, van het studentkeuzesysteem naar het leermanagementsysteem](../../../model/informatiemodel/img/regels/f6-16-studentkeuzesysteem-stuurt-verbintenis-en-lesgroep-naar-het-lms.svg)

De leeromgeving weet wie zij in het keuzedeel verwacht, en in welke groep.

Ontstaan in [F6-13](../../../model/informatiemodel/leerroute-uitwerking-model-lr1-jochem.md#f6-13---roosteraar-roostert-k0037-voor-jochem).

### Variant capaciteitsgestuurd, concept

| Beeld | Wat er ontstaat of verandert | Interactie die het draagt |
|---|---|---|
| F6-C01, de planner toetst de capaciteitsplanning aan de animo | `Leergelegenheid` per planningsgroep: KD-A gepland met 19 aanmeldingen, KD-B geannuleerd | IS-KD-03 brengt de keuzes als animo, IS-KD-04 meldt de uitkomst aan de catalogus, en IS-KD-02 O3 meldt het vervallen aanbod |
| F6-C02, Jochem kiest een plek in de vastgestelde groep | `Aanmelding` op D1-K1 in groep KD-A | IS-KD-05 O1, met de groep in de aanmelding: zie S35 |
| F6-C03, de planner wijst Jochem toe binnen de capaciteit | `Inschrijving`, plek 19 van 24 | IS-KD-05 O6 meldt de inschrijving terug |

Status concept: de beelden zijn nog zonder stroom, en een eigen contract volgt bij een stroom. F6-06 en F6-09 vervallen of schuiven hierheen ([de variant](../../../model/informatiemodel/leerroute-uitwerking-model-lr1-jochem.md#variant-capaciteitsgestuurd)).

![Beeld F6-C01: de planner toetst de capaciteitsplanning van K0037 aan de animo](../../../model/informatiemodel/img/regels/f6-c01-planner-toetst-de-capaciteitsplanning-aan-de-animo.svg)

De groep met animo blijft staan, de andere vervalt.

![Beeld F6-C02: Jochem kiest een plek in de vastgestelde groep](../../../model/informatiemodel/img/regels/f6-c02-jochem-kiest-een-plek-in-de-vastgestelde-groep.svg)

De keuze valt op een plek in een groep in plaats van op het keuzedeel.

![Beeld F6-C03: de planner wijst Jochem toe binnen de capaciteit](../../../model/informatiemodel/img/regels/f6-c03-planner-wijst-jochem-toe-binnen-de-capaciteit.svg)

De toewijzing is de inschrijving.

## 2. Wat deze keten oplevert

| Partij | Waarvoor deze keten dient |
|---|---|
| **De sector** | Een regel voor de keuze die elk systeem op dezelfde manier leest. De catalogus levert de regel, het studentkeuzesysteem leidt de lijst af, en de planner gebruikt dezelfde regel |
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

Een component bezit het objecttype waarvan hij in de voorbeelduitwerking het bronsysteem is, en dat is de enige bron ervan ([U3](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/uitgangspunten.md#u3-resource-eigenaarschap)). Planning bezit het keuzedeelaanbod tot de terugvoer en de catalogus daarna (S1), en wie alleen doorgeeft staat er ook (S36).

De plaat komt uit [leerroute-uitwerking-model-lr1.json](../../../model/informatiemodel/leerroute-uitwerking-model-lr1.json) en [bron/stromen-keuzedelen.json](bron/stromen-keuzedelen.json), getekend met `python3 tools/scripts/teken-gegevens-per-component.py`. De objecttypen van de keten staan in de [uitsnede van het informatiemodel](img/uitsnede-keuzedelen.svg).

## 4. Koppelvlakdiensten

![Wie biedt en wie neemt welke koppelvlakdienst af, per applicatiecomponent](img/dienstenmatrix.svg)

Een dienst zegt wat er over een koppeling moet kunnen, en elk component kan hem claimen; de aanbieder en de afnemer zijn twee losse diensten. Een leverancier die meer dan een component in een product draagt, legt dat product op deze laag.

| Component | Dienst | Endpoints en meldingen | Eenheid | Stand |
|---|---|---|---|---|
| Onderwijscatalogus | onderwijsspecificatiestructuur-aanbieder | `GET /onderwijsspecificaties` met `/{id}` en `/{id}/delta`, en de meldingen `specificatie-beschikbaar`, `specificatie-gewijzigd` en `specificatie-status-gewijzigd` | IS-KD-01 | Vastgelegd; `specificatie-beschikbaar` en de selectieparameters voorstel |
| Onderwijscatalogus | keuzeregelset-aanbieder | `GET /regelsets` met `/{id}`, en de melding `regelset-gewijzigd` | IS-KD-01, IS-KD-04 | Voorstel: twee paden en een melding erbij |
| Onderwijscatalogus | verwerkingsuitkomst-afnemer | de melding `verwerkingsuitkomst` van het studentkeuzesysteem, en `verwerkingsstatus` van planning | IS-KD-01, IS-KD-04 | Voorstel bij het studentkeuzesysteem, vastgelegd bij planning |
| Onderwijscatalogus | afleverabonnement-aanbieder | `POST /abonnementen`, voor de meldingen van de catalogus | IS-KD-01, IS-KD-02, IS-KD-04 | Vastgelegd; de soorten `regelset-gewijzigd` en `aanbod-gewijzigd` voorstel |
| Onderwijscatalogus | afleverabonnement-afnemer | `POST /abonnementen` bij het studentkeuzesysteem en bij planning | IS-KD-01, IS-KD-04 | Voorstel bij het studentkeuzesysteem |
| Onderwijscatalogus | planbaar-onderwijsaanbod-afnemer | `GET /onderwijsaanbod` met `/{id}` bij planning | IS-KD-04 | Vastgelegd, contract in IS-OA-04 |
| Onderwijscatalogus | onderwijsaanbod-zoekvraag-aanbieder | `GET /onderwijsaanbod` met criteria en `/{id}`, en de melding `aanbod-gewijzigd` | IS-KD-02 | Voorstel: paden bij de catalogus naast die van planning |
| Student Keuze Systeem (SKS) | onderwijsspecificatiestructuur-afnemer | de drie meldingen over een specificatie, en de opvragen bij de catalogus | IS-KD-01 | Vastgelegd als dienst; de claim bij het studentkeuzesysteem voorstel |
| Student Keuze Systeem (SKS) | keuzeregelset-afnemer | de melding `regelset-gewijzigd`, en `GET /regelsets/{id}` bij de catalogus | IS-KD-01 | Voorstel |
| Student Keuze Systeem (SKS) | verwerkingsuitkomst-aanbieder | de melding `verwerkingsuitkomst` naar de catalogus | IS-KD-01 | Voorstel |
| Student Keuze Systeem (SKS) | verwerkingsuitkomst-afnemer | `verwerkingsstatus` van planning, `aanmelding-verwerkt` van de kernregistratie | IS-KD-03, IS-KD-05 | Voorstel |
| Student Keuze Systeem (SKS) | verbintenistoestand-aanbieder | `GET /verbintenissen` en de melding `verbintenistoestand-gewijzigd` | IS-KD-03, IS-KD-09 | Voorstel, contract in IS-SI-02 en IS-SI-06 |
| Student Keuze Systeem (SKS) | plaatsingsgroep-aanbieder | `GET /plaatsingsgroepen` en de melding `plaatsingsgroep-gewijzigd`, voor de lesgroep | IS-KD-09 | Voorstel, contract in IS-SI-06 |
| Student Keuze Systeem (SKS) | geroosterd-onderwijsaanbod-afnemer | de melding en `GET /geroosterd-aanbod` bij het roostersysteem | IS-KD-08 | Voorstel |
| Student Keuze Systeem (SKS) | verbintenistoestand-afnemer | de melding en `GET /verbintenissen` bij de kernregistratie en het roostersysteem | IS-KD-05, IS-KD-08 | Voorstel, contract in IS-SI-02 en IS-SI-05 |
| Student Keuze Systeem (SKS) | aanmelding-inname-afnemer | `POST /aanmeldingen` bij de kernregistratie | IS-KD-05 | Voorstel, contract in IS-SI-01 |
| Student Keuze Systeem (SKS) | afleverabonnement-aanbieder | `POST /abonnementen`, voor de verwerkingsuitkomst, de verbintenistoestand en de lesgroep | IS-KD-01, IS-KD-03, IS-KD-09 | Voorstel |
| Student Keuze Systeem (SKS) | afleverabonnement-afnemer | `POST /abonnementen` bij de catalogus, planning, de kernregistratie en het roostersysteem | IS-KD-01, IS-KD-02, IS-KD-03, IS-KD-05, IS-KD-08 | Vastgelegd als pad |
| Student Keuze Systeem (SKS) | onderwijsaanbod-zoekvraag-afnemer | de melding `aanbod-gewijzigd`, en `GET /onderwijsaanbod` bij de catalogus | IS-KD-02 | Voorstel |
| Planningssysteem | verbintenistoestand-afnemer | de melding en `GET /verbintenissen` bij het studentkeuzesysteem | IS-KD-03 | Voorstel |
| Planningssysteem | verwerkingsuitkomst-aanbieder | de melding `verwerkingsstatus` | IS-KD-03, IS-KD-04 | Vastgelegd, contract in IS-OA-04 |
| Planningssysteem | planbaar-onderwijsaanbod-aanbieder | `/onderwijsaanbod` met `/{id}` | IS-KD-04 | Vastgelegd, contract in IS-OA-04 |
| Planningssysteem | keuzeregelset-afnemer | de melding `regelset-gewijzigd`, en `GET /regelsets/{id}` bij de catalogus | IS-KD-04 | Voorstel |
| Planningssysteem | afleverabonnement-aanbieder | `POST /abonnementen` | IS-KD-03, IS-KD-04 | Vastgelegd |
| Planningssysteem | afleverabonnement-afnemer | `POST /abonnementen` bij het studentkeuzesysteem, de catalogus en het roostersysteem | IS-KD-03, IS-KD-04, IS-KD-07 | Voorstel |
| Planningssysteem | roosteropdracht-inname-afnemer | `POST /roosteropdrachten` bij het roostersysteem | IS-KD-07 | Voorstel, contract in IS-SI-04 |
| Planningssysteem | verwerkingsuitkomst-afnemer | de melding `roosteropdracht-verwerkt` | IS-KD-07 | Voorstel, contract in IS-SI-04 |
| Roostersysteem | roosteropdracht-inname-aanbieder | `POST /roosteropdrachten`, `GET /roosteropdrachten/{id}` | IS-KD-07 | Voorstel, contract in IS-SI-04 |
| Roostersysteem | verwerkingsuitkomst-aanbieder | de melding `roosteropdracht-verwerkt` | IS-KD-07 | Voorstel, contract in IS-SI-04 |
| Roostersysteem | geroosterd-onderwijsaanbod-aanbieder | `GET /geroosterd-aanbod` met `/{id}`, en de melding `rooster-vastgesteld` | IS-KD-08 | Voorstel, contract in IS-SI-05 |
| Roostersysteem | verbintenistoestand-aanbieder | `GET /verbintenissen`, en de melding `verbintenis-geroosterd` | IS-KD-08 | Voorstel, contract in IS-SI-05 |
| Roostersysteem | afleverabonnement-aanbieder | `POST /abonnementen` | IS-KD-07, IS-KD-08 | Voorstel |
| Leer management systeem (LMS) | verbintenistoestand-afnemer | de melding en `GET /verbintenissen` bij het studentkeuzesysteem | IS-KD-09 | Voorstel |
| Leer management systeem (LMS) | plaatsingsgroep-afnemer | de melding en `GET /plaatsingsgroepen` bij het studentkeuzesysteem | IS-KD-09 | Voorstel |
| Leer management systeem (LMS) | afleverabonnement-afnemer | `POST /abonnementen` bij het studentkeuzesysteem | IS-KD-09 | Voorstel |
| Kernregistratie systeem studenten (KRS) | aanmelding-inname-aanbieder | `POST /aanmeldingen`, `GET /aanmeldingen/{id}` | IS-KD-05 | Voorstel, contract in IS-SI-01 |
| Kernregistratie systeem studenten (KRS) | verwerkingsuitkomst-aanbieder | de melding `aanmelding-verwerkt` | IS-KD-05 | Voorstel, contract in IS-SI-01 |
| Kernregistratie systeem studenten (KRS) | verbintenistoestand-aanbieder | `GET /verbintenissen`, de melding `verbintenistoestand-gewijzigd` | IS-KD-05, IS-KD-06 | Voorstel, contract in IS-SI-02 |
| Kernregistratie systeem studenten (KRS) | afleverabonnement-aanbieder | `POST /abonnementen` | IS-KD-05, IS-KD-06 | Voorstel |
| Student volg systeem (SVS) | verbintenistoestand-afnemer | de melding en `GET /verbintenissen` bij de kernregistratie | IS-KD-06 | Voorstel |
| Student volg systeem (SVS) | afleverabonnement-afnemer | `POST /abonnementen` bij de kernregistratie | IS-KD-06 | Voorstel |

De dienstnamen komen uit de [dienstenlijst](https://github.com/Npuls-OKx/Public/blob/d0c20d99b110b29ccf6b0e50109f7d54ffd88d7a/Koppelvlakspecificaties/Applicatiediensten/README.md) op commit d0c20d99. Een dienst die al een contract heeft in de [keten onderwijsaanbod](../interactieketen-onderwijsaanbod/README.md#4-koppelvlakdiensten) of de keten student-instroom, wordt daar een keer gebouwd; deze keten claimt hem en linkt per operatie. `/verbintenissen` bouwt een leverancier per bezitter: het studentkeuzesysteem, de kernregistratie en het roostersysteem.

## 5. Afspraken die elke dienst nakomt

| Afspraak | Wat zij de implementator oplegt | Waar zij staat | Stand in deze keten |
|---|---|---|---|
| Volledige structuur en delta | Wie een structuurresource bezit, ontsluit haar in beide vormen | [U11](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/uitgangspunten.md#u11-toekomstvaste-endpoints-volledige-structuur-en-delta) | Nagekomen op `/onderwijsspecificaties/{id}`; de regelset versioneert als geheel en draagt geen delta |
| Een vorige versie opvraagbaar | Elk `{id}`-endpoint neemt `versie` aan; een eerder afgegeven verwijzing blijft geldig | de componentpagina's | Nagekomen, met `geldigOp` erbij op de regelset (R17) |
| Idempotentie | Een GET levert bij herhaling hetzelfde; een melding is idempotent op `eventId`, een abonnement op `callbackUrl` plus soort | de componentpagina's, [ADR 0018](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/adr/0018-enterprise-messaging-patronen-voor-betrouwbare-koppelvlakken.md) | Nagekomen; `eventId` staat als voorstel in de meldingsomhulling |
| Dunne melding, daarna ophalen | Een melding draagt een verwijzing; de afnemer haalt de inhoud op | [U4](https://github.com/Npuls-OKx/Public/blob/dev/Koppelvlakspecificaties/uitgangspunten.md#u4-notify-then-pull) | Nagekomen in IS-KD-01 en IS-KD-02 |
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
    participant KRS as Kernregistratie
    participant SVS as Studentvolgsysteem
    participant RS as Roostersysteem
    participant LMS as Leeromgeving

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
    rect rgba(245, 158, 11, 0.14)
        Note over SKS,PL: IS-KD-03 Keuzes naar planning
        SKS-)PL: verbintenistoestand-gewijzigd* aangemeld
        PL->>SKS: GET /verbintenissen*
        PL-)SKS: verwerkingsstatus gelukt, capaciteitsgroep
    end
    rect rgba(168, 85, 247, 0.14)
        Note over PL,OC: IS-KD-04 Bijgewerkt keuzedeelaanbod
        PL-)OC: verwerkingsstatus gelukt
        OC->>PL: GET /onderwijsaanbod/{id}
    end
    rect rgba(239, 68, 68, 0.14)
        Note over SKS,KRS: IS-KD-05 Keuze en inschrijving
        SKS->>KRS: POST /aanmeldingen*
        KRS-)SKS: verbintenistoestand-gewijzigd* ingeschreven
    end
    rect rgba(20, 184, 166, 0.14)
        Note over KRS,SVS: IS-KD-06 Verbintenissen naar het volgsysteem
        KRS-)SVS: verbintenistoestand-gewijzigd* ingeschreven
        SVS->>KRS: GET /verbintenissen*
    end
    rect rgba(245, 158, 11, 0.14)
        Note over PL,RS: IS-KD-07 Leergelegenheden naar het rooster
        PL->>RS: POST /roosteropdrachten*
        RS-)PL: roosteropdracht-verwerkt* geroosterd
    end
    rect rgba(16, 185, 129, 0.14)
        Note over RS,SKS: IS-KD-08 Rooster en lesgroep
        RS-)SKS: rooster-vastgesteld*
        SKS->>RS: GET /geroosterd-aanbod* en GET /verbintenissen*
    end
    rect rgba(59, 130, 246, 0.14)
        Note over SKS,LMS: IS-KD-09 Verbintenis en lesgroep naar de leeromgeving
        SKS-)LMS: verbintenistoestand-gewijzigd*
        LMS->>SKS: GET /verbintenissen* en GET /plaatsingsgroepen*
    end
```

Elk gekleurd kader is een interactiespecificatie, met haar aanduiding erboven. Een `*` markeert wat op die koppeling nog een voorstel is; elk paar legt eerst zijn afleveradres vast met `POST /abonnementen`.

## 7. De interactiespecificaties

| Nr | Naam | Wat erover gaat | Operaties |
|---|---|---|---|
| IS-KD-01 | [Specificatie en keuzeregels naar het studentkeuzesysteem](is-kd-01.md) | De catalogus meldt de keuzedeelruimte, het studentkeuzesysteem haalt structuur en regelset op, richt het keuzemoment in en meldt de uitkomst terug; met de kiesbaarheidsuitkomst als evaluatie | 9 |
| IS-KD-02 | [Kiesbaar keuzedeelaanbod naar het studentkeuzesysteem](is-kd-02.md) | Het studentkeuzesysteem zoekt het geplande aanbod op specificatie, locatie en periode, na de terugvoer van planning naar de catalogus | 4 |
| IS-KD-03 | [Keuzes naar planning](is-kd-03.md) | Het studentkeuzesysteem meldt de verbintenissen, de planner haalt ze op en meldt de capaciteitsgroep terug | 4, met links |
| IS-KD-04 | [Bijgewerkt keuzedeelaanbod naar de catalogus](is-kd-04.md) | De planner leest de regelset, deelt in, en meldt het bijgewerkte aanbod aan de catalogus | 7, met links |
| IS-KD-05 | [Keuzes naar de kernregistratie en inschrijving terug](is-kd-05.md) | Het studentkeuzesysteem levert de keuze als aanmelding aan, de kernregistratie meldt de inschrijving terug | 6, met links |
| IS-KD-06 | [Verbintenissen naar het studentvolgsysteem](is-kd-06.md) | De kernregistratie meldt de verbintenissen na de inschrijving aan het studentvolgsysteem | 3, met links |
| IS-KD-07 | [Leergelegenheden naar het roostersysteem](is-kd-07.md) | De planner levert de leergelegenheden als roosteropdracht, het rooster meldt de lessen | 4, met links |
| IS-KD-08 | [Rooster en lesgroep naar het studentkeuzesysteem](is-kd-08.md) | Het rooster meldt het vastgestelde rooster en de geroosterde verbintenis | 6, met links |
| IS-KD-09 | [Verbintenis en lesgroep naar het leermanagementsysteem](is-kd-09.md) | Het studentkeuzesysteem levert verbintenissen en lesgroep aan de leeromgeving | 5, met links |

Elke interactiespecificatie draagt hetzelfde: het contract per koppelvlakdienst, de volgorde als sequentiediagram, de berichten veld voor veld met hun ERD, en een voorbeeldpayload die valideert.

De voorbeeldpayloads gebruiken de vaste identificaties uit [casus.md](casus.md). De controle `python3 tools/scripts/controleer-interactiespec.py` haalt elke payload langs haar schema, met de schemamappen van de ketens onderwijsaanbod en student-instroom erbij via `--schemas`, omdat deze keten schema's daaruit hergebruikt.
