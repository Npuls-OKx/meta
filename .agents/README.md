# .agents

Het agent-harnas van OKx-meta: rules, commands, hooks, skills en lezerspersona's op een plek. Basisdocument voor agents: [AGENTS.md](../AGENTS.md) op de repo-root.

## Uitgangspunt

Het harnas werkt in VS Code en is tool-onafhankelijk waar dat kan. De bron staat hier; een tool sluit aan met een dunne adapter die naar deze map wijst. Voor Claude Code zijn dat de symlinks in `.claude/` en de hook in `.claude/settings.json`; Codex en Copilot in VS Code lezen [AGENTS.md](../AGENTS.md). Een nieuwe tool krijgt een eigen adapter die naar dezelfde rules wijst.

Elke wijziging aan het harnas draagt dit als vast acceptatiecriterium (zie de [product-flow](skills/okx-product-flow/SKILL.md), stap 0). [`tools/tests/test_harnas_tool_onafhankelijk.py`](../tools/tests/test_harnas_tool_onafhankelijk.py) toetst de adapters, de laadvoorwaarde van elke rule, de guard, en dat de bron alleen onder `.agents/` staat.

## Controles

Het harnas werkt opdrachtgericht ([samenwerken](rules/samenwerken.md)): het doel en de eindstand liggen vast, de invulling is vrij, en een controle toetst de eindstand. Een vormregel die steeds misgaat, krijgt een script in plaats van meer tekst.

| Harnaselement | Eindstand | Controle |
|---|---|---|
| Koppen | label van een tot vier woorden, hooguit zes, zonder vraagwoord, persoonsvorm of bijzin; een beeldkop met de naam van een processtap, zoals F4-07, valt erbuiten | [`kopcontrole.py`](../tools/scripts/kopcontrole.py) op de koppen die op een branch nieuw zijn, en de hook [`kopcontrole-github.py`](hooks/kopcontrole-github.py) op elke tekst naar GitHub |
| Sluitwoord | `Closes #123` in elke PR-beschrijving | [`pull-request.yml`](../.github/workflows/pull-request.yml) |
| Mapindeling | hoofdmap, `bron/`, `gegenereerd/` | [`test_mapindeling.py`](../tools/tests/test_mapindeling.py) |
| Plaatversie | versie op de export, regel in het manifest | [`test_maak_versiemanifest_plaat.py`](../tools/tests/test_maak_versiemanifest_plaat.py) |
| Installaties | alleen in de dev-container | de hook [`guard-install.py`](hooks/guard-install.py) |
| Tool-onafhankelijk | bron onder `.agents/`, een dunne adapter per tool | [`test_harnas_tool_onafhankelijk.py`](../tools/tests/test_harnas_tool_onafhankelijk.py) |
| Route | licht zonder regel `Eisen:`; zwaar met eisenmap, keten en akkoord op de vingerafdruk ([`okx-eisenketen`](skills/okx-eisenketen/SKILL.md)); een eisenmap zonder regel faalt | [`testgevallen.py`](../tools/scripts/testgevallen.py) in de aftekening, met [`test_lichte_route.py`](../tools/tests/test_lichte_route.py) |
| Stopmomenten | akkoord op de criteria, groen licht op het plan | mensenwerk: de opdrachtgever |

Een nieuwe rule of skill noemt zijn eindstand en zijn controle. Kan geen script de eindstand toetsen, dan staat er "mensenwerk" bij, met wie aftekent.

### Lokale aftekening

De controles draaien in de dev-container. Voor een pull request tekent de maker de laatste commit af met [`aftekenen.py`](../tools/scripts/aftekenen.py):

```bash
python3 tools/scripts/aftekenen.py --droog   # alleen de controles, ook voor de commit
python3 tools/scripts/aftekenen.py           # na commit en push: controles en status
```

Slagen `validate-docs.py`, `kopcontrole.py` en de tests, dan zet het script de status `lokale-aftekening` op de commit, en de pull request toont die. De controles draaien lokaal en kosten zo geen Actions-minuten. Een status zetten vraagt schrijfrechten; bij een externe bijdrage draait de reviewer het script.

## Structuur

```text
AGENTS.md                ingang voor elke agent-tool
CLAUDE.md                haalt AGENTS.md binnen voor Claude Code
.agents/
├── rules/               voorwaarden waaronder een agent werkt
├── commands/            herbruikbare opdrachten, te starten met /
├── hooks/               controlescripts die ingrijpen
├── skills/              een submap per skill met een SKILL.md
├── personas/            lezerspersona's
├── skills.json          manifest van de skills
└── skill-bronnen.md     bronnenlijst en selectieproces
.claude/
├── rules -> ../.agents/rules
├── commands -> ../.agents/commands
├── skills -> ../.agents/skills
└── settings.json        koppelt de hooks
```

| Onderdeel | Inhoud |
|---|---|
| [`rules/`](rules/) | Een `.md` per rule met een metadatakop: `description`, en `alwaysApply: true` voor een rule die altijd geldt of `paths` voor een rule die bij bepaalde bestanden hoort. Claude Code laadt de map via `.claude/rules`; een andere tool leest de lijst in [AGENTS.md](../AGENTS.md). Een README hoort niet in deze map, want elk `.md` daarin laadt als rule |
| [`commands/`](commands/) | Opdrachtteksten voor terugkerende OKx-workflows: projectaanvraag, plannen, ontwerpen, notuleren, release notes, de product-flow. De bestandsnaam zonder `.md` is de naam; typ `/` in de chat |
| [`hooks/`](hooks/) | De installatie-guard ([`guard-install.py`](hooks/guard-install.py)), die een installatie op de host laat bevestigen, de kopcontrole op GitHub-teksten ([`kopcontrole-github.py`](hooks/kopcontrole-github.py)) en de aftekening-poort ([`aftekening-poort.py`](hooks/aftekening-poort.py)), die `--no-verify`, een zelf gezette status, een gewijzigd `core.hooksPath` en een rechtstreeks geplaatste tegenlezing of goedkeuring weigert. Ze herkennen een commando op een commandopositie via [`commandopositie.py`](hooks/commandopositie.py). Gekoppeld in [`.claude/settings.json`](../.claude/settings.json) |
| [`skills/`](skills/) | Alle skills, een submap per skill met een `SKILL.md` (naam en beschrijving in de metadatakop) |
| [`skills.json`](skills.json) | Per skill: naam, type (`okx-specifiek` of `extern`), doel, en voor externe skills de bron en de adaptatie-wrapper |
| [`personas/`](personas/README.md) | De lezerspersona's door wier ogen makers en reviewers een deliverable lezen |
| [`skill-bronnen.md`](skill-bronnen.md) | De vaste bronnenlijst waarover we zoeken, plus het selectieproces |
| [`../skills-lock.json`](../skills-lock.json) | Herkomst van extern geïnstalleerde skills (formaat van de skills-CLI: bron-repo, bronpad, hash) |

Begin een deliverable met het command `/product-flow`: dat start de keten uit [`skills/okx-product-flow/SKILL.md`](skills/okx-product-flow/SKILL.md), met de story, de acceptatiecriteria en de stopmomenten op hun plek.

## Externe skills (register skills.sh)

Externe, professioneel geschreven skills worden gevendord via de skills-CLI, altijd **in de dev-container**:

```bash
npx skills find "business analysis"           # zoeken in het register
npx skills add <owner/repo> -s <skill> -a claude-code -y --copy
npx skills update                              # bijwerken naar de laatste versies
npx skills list                                # wat staat er geïnstalleerd
```

De skill landt via de symlink `.claude/skills` in `.agents/skills/`.

Afspraken:

- **Nooit rechtstreeks bewerken.** Een externe skill blijft zoals gevendord, anders breekt het update-pad. OKx-aanpassingen gaan via een adaptatie-wrapper (voorbeeld: [`skills/business-analyse-okx/`](skills/business-analyse-okx/SKILL.md)), die de externe skill aanroept en de OKx-kaders erboven zet.
- **Na elke add of update**: manifest [`skills.json`](skills.json) bijwerken (doel, type, adaptatie) en de wijziging als gewone PR reviewen.
- **Review bij binnenkomst**: gevendorde skills draaien met volledige agent-rechten; lees ze bij binnenkomst.

## Werken met een agent

- Een agent werkt in stappen met de repository: bestanden inzien, tekstvoorstellen doen, en wijzigingen of terminalacties uitvoeren nadat jij ze hebt bevestigd. Jij bepaalt wat er in Git terechtkomt.
- **Source Control**, het takicoon links in VS Code, geeft dezelfde commit- en push-stappen als de terminal, naast elkaar in beeld.
- Nieuwe bestanden horen in de juiste map; de indeling staat in [`AGENTS.md`](../AGENTS.md) onder "Waar vind ik wat".
- Agent-artifacten dragen **geen metadatakop**: GitHub is de bron voor auteurschap en datums. Zie [`architecture/agent-artifacts/README.md`](../architecture/agent-artifacts/README.md).
- Stem grote binaire bestanden eerst af met het team.
- Controleer een voorstel van een agent altijd inhoudelijk: juistheid, privacy, en geen vertrouwelijke gegevens.
- Mermaid rendert betrouwbaar op GitHub; PlantUML kan ernaast.

## Symlinks en Windows

De symlinks werken in de dev-container (Linux). Wie buiten de container op Windows uitcheckt heeft `git config core.symlinks true` en Developer Mode nodig; de dev-container is de norm ([rules/dev-omgeving.md](rules/dev-omgeving.md)).

Zonder symlinks worden `.claude/rules`, `.claude/commands` en `.claude/skills` gewone tekstbestanden en laadt Claude Code geen rules. De terugval staat in [`CLAUDE.md`](../CLAUDE.md): de agent leest dan de rules met `alwaysApply: true` zelf uit `rules/`. Wie ze vast wil laden, zet per rule een regel `@.agents/rules/<naam>.md` in een eigen `CLAUDE.local.md`; dat bestand blijft persoonlijk en dubbel laden in de container blijft zo uit.

De hooks draaien via `python3`. Ontbreekt dat, dan geldt de gewone toestemming van Claude Code; in de dev-container is `python3` er altijd.
