Maak één of meer ADR's op basis van meeting-transcripties, samenvattingen en bestaande besluiten. $ARGUMENTS

**De besluiten leven niet in deze repository.** Architectuurbesluiten staan sinds juli 2026 in [`Referentiemateriaal/adr/` in Npuls-OKx/Public](https://github.com/Npuls-OKx/Public/tree/dev/Referentiemateriaal/adr). Een besluit onderbouwt wat er in het releasepakket staat, dus het hoort bij wat gepubliceerd wordt. Het [ADR-template](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/adr/template.md) en de paragraaf [Een besluit toevoegen](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/adr/README.md#een-besluit-toevoegen) zijn leidend; dit command voegt toe wat uit deze repository komt.

Werkwijze:

1. Lees hier in deze repository de bron: de meeting-notulen in `architecture/meetings/`, het [ArchiMate-model](../../architecture/model/) en de betrokken documentatie in `architecture/docs/`.
2. Bepaal hoeveel besluiten de bron bevat. Een ADR legt één besluit vast: komen er twee besluiten uit één overleg, dan zijn het twee ADR's. Een werkafspraak, een prioritering of een verslag is geen besluit en wordt geen ADR.
3. Werk elk besluit uit in **Npuls-OKx/Public**, op een feature branch vanaf `dev` daar, met het template als basis. Neem het eerstvolgende vrije nummer en zet het besluit in de tabel met besluiten in de [index](https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/adr/README.md).
4. Geef het besluit in dezelfde pull request een plek in het register van `scripts/check-adr.py`: met de regels die nagaan wat het vastlegt, met de reden waarom er niets na te gaan is, of als open punt.

Opbouw van het besluit:

| Deel | Inhoud |
|---|---|
| `Datum:` | de datum van het overleg waarin het besluit viel, niet de dag van opschrijven |
| `Status:` | `actief`. Een nieuw besluit is actief; de pull request is het concept |
| Context | de aanleiding, met een link naar de meeting-notulen en naar de relevante OKx- en OKE-documentatie |
| Overwogen opties | de alternatieven met hun afweging. Een besluit zonder alternatieven is een mededeling. Noemt de bron er geen, verzin ze dan niet: vraag ze na, en schrijf anders op dat de bron ze niet vastlegt |
| Besluit | het besluit zelf |
| Impact | de gevolgen, ook voor `architecture/model/model.archimate` in deze repository, en wat nog openstaat |

Vergelijk met de bestaande besluiten:

- Overlapt het nieuwe besluit met een bestaand besluit, benoem die overlap dan met een link.
- Vervangt het een bestaand besluit, zet dat oude besluit dan in dezelfde pull request op `vervallen — vervangen door ADR NNNN` en verplaats het naar de tabel met vervallen besluiten. Een nummer wordt niet opnieuw uitgegeven.
- Spreken twee besluiten elkaar tegen, benoem de tegenspraak dan als open punt in de Impact en los haar niet zelf op.

Let op: in Npuls-OKx/Public gelden de conventies voor gereleasde documenten. Geen issueverwijzingen in de tekst zelf; die horen in de commit message en de pull request. Een link naar deze repository staat vast op een commit en nooit op een branch, zoals `https://github.com/Npuls-OKx/meta/blob/<commit>/architecture/meetings/...`. Draai daar voordat je de pull request opent:

```bash
python3 scripts/check-links.py
python3 scripts/check-conventies.py
python3 scripts/check-adr.py
```
