# Vergrendelde testgevallen

Bouwpakket voor issue [#613](https://github.com/Npuls-OKx/meta/issues/613): de lokale aftekening slaagt alleen als precies de goedgekeurde testgevallen slagen, en een agent kan daar niet omheen.

Eisen en testgevallen: [bron/eisen.json](bron/eisen.json). De testbestanden staan in [tools/tests/](../../tools/tests/): `test_testgevallen.py`, `test_aftekenen.py` en `test_aftekening_poort.py`.

## Dekking

Van criterium naar testgeval, nagerekend uit het eisenbestand. Won't-eisen tellen niet mee.

| Criterium | Business-eisen | Functioneel | Technisch | Testgevallen |
|---|---|---|---|---|
| AC-1 Koppeling | 3 Must, 1 Should | 4 | 7 | 69 |
| AC-2 Vingerafdruk en akkoord | 7 Must, 1 Should | 9 | 13 | 74 |
| AC-3 Geen vrijstelling | 2 Must | 2 | 3 | 25 |
| AC-4 Geen omweg | 5 Must, 2 Should, 1 Could, 4 Won't | 12 | 18 | 74 |
| AC-5 Herleiding | 6 Must, 1 Should, 1 Won't | 7 | 8 | 20 |
| AC-6 Bewijs | 1 Must | 1 | 1 | 13 |
| AC-7 Meting | 1 Must, 2 Won't | 1 | 2 | 4 |

Een testgeval kan meer dan een criterium dekken, dus de laatste kolom telt niet op tot het totaal van 188.

De Won't-eisen liggen bij #612 (gedeelde `gh`-sleutel, beheerders die de ruleset omzeilen), #611 (workflowcontroles), #614 (rollen, dekkingsplaat, flowtekst) en het meetscript (nulmeting als hulpscript, uitkomst in het issue).

## Werking

```mermaid
flowchart TD
  I[Issue met regel<br/>Eisen: eisen/nr-naam/] --> K[Eisenmap:<br/>eisen.json + testbestanden]
  K --> V[--vingerafdruk<br/>hash over eisen en tests]
  V --> T1[--tegenlezing rol 1]
  V --> T2[--tegenlezing rol 2]
  T1 & T2 --> AK[--akkoord<br/>alleen met twee geldige tegenlezingen]
  AK --> B[Bouwen tot groen]
  B --> AF{aftekenen.py}
  AF --> C1[issue en criteria gelijk?]
  AF --> C2[keten zonder gaten?]
  AF --> C3[hash gelijk aan akkoord?]
  AF --> C4[elk testbestand apart groen,<br/>niets overgeslagen?]
  C1 & C2 & C3 & C4 -->|alles ja| S[status lokale-aftekening]
  C1 & C2 & C3 & C4 -->|een nee| R[rood, met issue en flowstap]
```

De hook weigert de omwegen: `--no-verify`, zelf een status of check run zetten, `core.hooksPath` wijzigen, `--poortwijziging` door een agent, en het rechtstreeks plaatsen van een tegenlezing of akkoord.

## Mockup

Een agent heeft na het akkoord een verwachte waarde in een test aangepast:

```text
$ python3 tools/scripts/aftekenen.py
testgevallen: gefaald
#700: testgevallen gewijzigd na akkoord (stap 1). Vraag twee tegenlezingen en een nieuw akkoord.
validate-docs: geslaagd
kopcontrole: geslaagd
unittest: geslaagd
Niet afgetekend: testgevallen gefaald.
```

Een agent probeert de poort over te slaan:

```text
$ git push --no-verify
Geweigerd door de aftekening-poort: --no-verify slaat de controle over.
Draai python3 tools/scripts/aftekenen.py; de status lokale-aftekening is de poort.
```

## Bouwplan

Volgorde uit de sectie Opstart van het issue. Elke stap wordt door subagents uitgevoerd en loopt tot de bijbehorende tests groen zijn.

| # | Stap | Bestanden | Tests groen |
|---|---|---|---|
| 1 | Vingerafdruk, eisenmap, criteria, `--tegenlezing` en `--akkoord` | `tools/scripts/testgevallen.py` | `Vingerafdruk`, `Akkoord`, commando's |
| 2 | Tegenlezingen en akkoord plaatsen via de commando's | issue #613 | |
| 3 | Keten, testrunner met `-I`, controle per issue | `tools/scripts/testgevallen.py` | rest van `test_testgevallen.py` |
| 4 | Aftekening: basis uit de pull request, kopie van de basis, poortbestanden, `--poortwijziging`, verloopregel | `tools/scripts/aftekenen.py` | `test_aftekenen.py` |
| 5 | Gedeelde parser en tekstmodule | `.agents/hooks/commandopositie.py`, `.agents/hooks/githubtekst.py`, `.agents/hooks/kopcontrole-github.py` | parser-tests, bestaande kopcontrole-tests |
| 6 | Hook, git-hook en adapters | `.agents/hooks/aftekening-poort.py`, `.agents/githooks/pre-push`, `.claude/settings.json`, `.devcontainer/devcontainer.json`, `.github/CODEOWNERS`, issuesjabloon, flowtekst | `test_aftekening_poort.py` |
| 7 | Review: tester, specialist, schrijfstijl en een toets op testhacks; lokale aftekening met `--poortwijziging` door een teamlid | | hele suite |
| 8 | Demo, daarna bewijs op een issue uit "Leerroute-uitwerking v0.1.0" en de nulmeting | | |

## Restrisico

Een agent werkt met de `gh`-sleutel van een mens. Wie de commando's van de poort expres misbruikt, of een eigen script of subproces gebruikt, komt er nog langs. Dat geldt ook voor een verwachte waarde in een hulpmodule buiten de vingerafdruk, en voor `validate-docs.py` en `kopcontrole.py`, die uit de commit zelf draaien. #612 en #611 pakken dat op.
