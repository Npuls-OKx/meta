# De schema's van deze interactieketen

| Schema | Nederlandse naam | Stand | Interactiespecificaties | Wat het in Public toevoegt of wijzigt |
|---|---|---|---|---|
| `choice-processing-outcome.json` | Verwerkingsuitkomst keuzemoment | voorstel | IS-KD-01 | Een overlay op `processing-status.json` met `createdReference`, `ruleSetReference` en `reason`; in dat schema optioneel opnemen is MINOR (W9 van IS-KD-01) |
| `elective-space-overlay.json` | Keuzedeelruimte met keuzeopties | voorstel | IS-KD-01 | Een overlay op `education-specification.json` met `codes` en `presortedFor`, dus additief. De relatiewaarde `keuzeoptie` vraagt een wijziging in `manifest-item.json`: MAJOR voor wie op de gesloten lijst valideert (W4, W5) |
| `eligibility-outcome.json` | Kiesbaarheidsuitkomst | voorstel | IS-KD-01 | Nieuw, met de tien redencodes (W8) |
| `notification-envelope.json` | Meldingsomhulling | voorstel | IS-KD-01 | Nieuw: `eventType`, `eventId` en `occurredAt` op elke melding. Optioneel MINOR, verplicht MAJOR (W10) |
| `offering-search-result.json` | Zoekresultaat aanbod | voorstel | IS-KD-01, IS-KD-02 | Nieuw, naast `offering-reference.json` van de keten onderwijsaanbod (W1 van IS-KD-02) |
| `request-error.json` | Foutbericht | voorstel | IS-KD-01, IS-KD-02 | Nieuw; vult W15 van IS-OA-03 in (W11) |
| `rule-set-changed.json` | Regelset-gewijzigd | voorstel | IS-KD-01 | Nieuw, met de veldnamen van `specification-changed.json` (W7) |
| `rule-set-reference.json` | Regelsetverwijzingen | voorstel | IS-KD-01 | Nieuw. Het element erin is ook de vorm voor `ruleSetReferences` in `education-specification.json`, waar het een lijst sleutels vervangt: MAJOR op dat veld (W2, W3) |
| `specification-summary.json` | Specificatieverwijzing met kenmerken | voorstel | IS-KD-01 | Een overlay op `specification-reference.json`, dus additief (W6) |
| `typed-rule-set.json` | Regelset in getypeerde vorm | voorstel | IS-KD-01 | Nieuw naast `rule-set.json`, met `appliesTo` optioneel. `rule-set.json` vervangen door deze vorm is MAJOR (W1) |

Daarnaast gebruikt deze keten de vastgelegde schema's `education-specification.json`, `education-specification-delta.json`, `education-offering.json`, `processing-status.json`, `specification-reference.json`, `specification-changed.json`, `specification-status-changed.json` en `subscription.json` uit [Public](https://github.com/Npuls-OKx/Public/tree/dev/Informatie-en-gegevensmodellen/schemas), en het voorstel `offering-status-changed.json` uit de [keten onderwijsaanbod](../../interactieketen-onderwijsaanbod/schemas/README.md).

`vastgelegd` staat voor een schema dat Public draagt met het label alfa, `voorstel` voor een schema in deze map met een `$id` op `/voorstel`. Elk voorstel draagt een bestandsnaam die Public nog niet kent, zodat de voorrang van Public in de controles en de sleutel op bestandsnaam in de [binding](../../../../model/informatiemodel/bron/schema-binding.json) blijven kloppen.

## Wat er naast de schema's bij komt

| Wat | Waar | Versie-impact |
|---|---|---|
| De paden `/regelsets` met `/{id}`, en `/onderwijsaanbod` met criteria en `/{id}` bij de catalogus | de componentpagina van de onderwijscatalogus | Nieuwe endpoints |
| `POST /abonnementen` en het eindpunt voor de verwerkingsuitkomst bij het studentkeuzesysteem | de componentpagina van het studentkeuzesysteem | Nieuwe endpoints |
| De meldingssoorten `specificatie-beschikbaar`, `regelset-gewijzigd`, `verwerkingsuitkomst` en `aanbod-gewijzigd` | de gesloten lijst `events` in `subscription.json` | MAJOR voor wie op die lijst valideert |
| De dienst kiesbaarheidsbepaling met haar afnemer, zodra `GET /kiesbaarheid` een operatie wordt | de dienstenlijst | Nieuwe dienstpagina |

## Hoe een payload tegen haar schema loopt

Het manifest `voorbeeldpayloads/<aanduiding>.payloads.json` noemt per payload de schema's waartegen zij valideert. Twee namen staan voor een dragend schema met een overlay erop; de payload gaat dan tegen beide.

```bash
python3 tools/scripts/controleer-interactiespec.py architecture/docs/specificatie/interactieketen-keuzedelen \
  --schemas architecture/docs/specificatie/interactieketen-onderwijsaanbod/schemas
```
