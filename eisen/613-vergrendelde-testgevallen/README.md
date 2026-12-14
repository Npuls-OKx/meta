# Vergrendelde testgevallen

Bouwpakket voor issue [#613](https://github.com/Npuls-OKx/meta/issues/613): de lokale aftekening slaagt alleen als precies de goedgekeurde testgevallen slagen, en een agent kan daar niet omheen.

Eisen en testgevallen: [bron/eisen.json](bron/eisen.json); de diagrammen hieronder komen daaruit. De testbestanden staan in [tools/tests/](../../tools/tests/): `test_testgevallen.py`, `test_aftekenen.py` en `test_aftekening_poort.py`.

## Eisen

Alle business-eisen, een kolom per criterium, gekleurd naar MoSCoW (Must rood, Should oranje, Could geel, Won't grijs en gestippeld). Onder elke eis staat hoeveel functionele eisen (FE), technische eisen (TE) en testgevallen eronder hangen. De diagrammen per criterium tonen die keten uit; de tabel onderaan geeft de volle tekst.

```mermaid
flowchart LR
  classDef ac fill:#1f3a5f,color:#fff,stroke:#1f3a5f
  classDef must fill:#f4cccc,stroke:#990000
  classDef should fill:#fce5cd,stroke:#b45f06
  classDef could fill:#fff2cc,stroke:#bf9000
  classDef wont fill:#eeeeee,stroke:#999999,stroke-dasharray:4 3,color:#777
  subgraph SAC1["AC-1 Koppeling"]
    direction TB
    BE1["<b>BE-1</b> Must<br/>Elk issue legt op een vaste,<br/>voor mens en agent vindbare<br/>...<br/><i>1 FE, 2 TE, 27 tests</i>"]:::must
    BE2["<b>BE-2</b> Must<br/>De aftekening bepaalt zelf<br/>bij welke issues het werk<br/>...<br/><i>1 FE, 3 TE, 24 tests</i>"]:::must
    BE1 ~~~ BE2
    BE3["<b>BE-3</b> Must<br/>De aftekening faalt zolang<br/>de koppeling, het ...<br/><i>1 FE, 2 TE, 23 tests</i>"]:::must
    BE2 ~~~ BE3
    BE4["<b>BE-4</b> Should<br/>Een mislukte aftekening<br/>noemt het issue en de stap<br/>uit ...<br/><i>1 FE, 1 TE, 9 tests</i>"]:::should
    BE3 ~~~ BE4
  end
  subgraph SAC2["AC-2 Vingerafdruk en akkoord"]
    direction TB
    BE5["<b>BE-5</b> Must<br/>De opdrachtgever geeft<br/>akkoord op doelen en<br/>criteria en ...<br/><i>1 FE, 2 TE, 4 tests</i>"]:::must
    BE6["<b>BE-6</b> Must<br/>Voor het akkoord is de goed<br/>te keuren set eisen en ...<br/><i>1 FE, 2 TE, 8 tests</i>"]:::must
    BE5 ~~~ BE6
    BE7["<b>BE-7</b> Must<br/>Twee tegenlezers, agents<br/>(persona's) in een verse ...<br/><i>1 FE, 3 TE, 28 tests</i>"]:::must
    BE6 ~~~ BE7
    BE8["<b>BE-8</b> Must<br/>De maker van de eisen of de<br/>testgevallen keurt zijn ...<br/><i>2 FE, 4 TE, 37 tests</i>"]:::must
    BE7 ~~~ BE8
    BE9["<b>BE-9</b> Must<br/>De aftekening slaagt alleen<br/>wanneer de goedgekeurde set<br/>...<br/><i>2 FE, 4 TE, 37 tests</i>"]:::must
    BE8 ~~~ BE9
    BE10["<b>BE-10</b> Should<br/>Een set die na het akkoord<br/>moet veranderen, krijgt een<br/>...<br/><i>2 FE, 3 TE, 13 tests</i>"]:::should
    BE9 ~~~ BE10
    BE34["<b>BE-34</b> Must<br/>Een tegenlezing of<br/>goedkeuring telt alleen van<br/>iemand ...<br/><i>2 FE, 4 TE, 37 tests</i>"]:::must
    BE10 ~~~ BE34
    BE35["<b>BE-35</b> Must<br/>Een tegenlezing en een<br/>goedkeuring ontstaan alleen<br/>via ...<br/><i>3 FE, 4 TE, 12 tests</i>"]:::must
    BE34 ~~~ BE35
  end
  subgraph SAC3["AC-3 Geen vrijstelling"]
    direction TB
    BE11["<b>BE-11</b> Must<br/>Elk issue doorloopt de poort<br/>met een eisenmap en ten ...<br/><i>2 FE, 3 TE, 25 tests</i>"]:::must
    BE12["<b>BE-12</b> Must<br/>De poort geldt vanaf de<br/>merge voor alle issues: een<br/>open ...<br/><i>1 FE, 1 TE, 2 tests</i>"]:::must
    BE11 ~~~ BE12
  end
  subgraph SAC4["AC-4 Geen omweg"]
    direction TB
    BE13["<b>BE-13</b> Must<br/>Een agent kan de controles<br/>van de aftekening niet ...<br/><i>4 FE, 5 TE, 35 tests</i>"]:::must
    BE14["<b>BE-14</b> Must<br/>Een agent kan zelf geen<br/>status of check run zetten<br/>die ...<br/><i>2 FE, 3 TE, 20 tests</i>"]:::must
    BE13 ~~~ BE14
    BE15["<b>BE-15</b> Must<br/>Een wijziging aan de poort<br/>zelf tekent een teamlid af,<br/>...<br/><i>2 FE, 4 TE, 11 tests</i>"]:::must
    BE14 ~~~ BE15
    BE16["<b>BE-16</b> Should<br/>Bij elke push ziet de maker<br/>de uitslag van de droge ...<br/><i>1 FE, 2 TE, 4 tests</i>"]:::should
    BE15 ~~~ BE16
    BE17["<b>BE-17</b> Should<br/>Een geweigerde omweg<br/>verwijst de agent naar de<br/>...<br/><i>1 FE, 1 TE, 2 tests</i>"]:::should
    BE16 ~~~ BE17
    BE18["<b>BE-18</b> Must<br/>De bescherming werkt tool-<br/>onafhankelijk: de bron staat<br/>...<br/><i>1 FE, 2 TE, 8 tests</i>"]:::must
    BE17 ~~~ BE18
    BE19["<b>BE-19</b> Could<br/>Blokkeert de poort<br/>onterecht, dan kan een<br/>teamlid in ...<br/><i>1 FE, 2 TE, 4 tests</i>"]:::could
    BE18 ~~~ BE19
    BE29["<b>BE-29</b> Won't<br/>Een agent die via een eigen<br/>script of subproces met de<br/>...<br/><i>buiten dit issue</i>"]:::wont
    BE19 ~~~ BE29
    BE30["<b>BE-30</b> Won't<br/>Een beheerder die de ruleset<br/>omzeilt, valt buiten dit ...<br/><i>buiten dit issue</i>"]:::wont
    BE29 ~~~ BE30
    BE31["<b>BE-31</b> Won't<br/>De controles uit de GitHub-<br/>workflows draaien in dit ...<br/><i>buiten dit issue</i>"]:::wont
    BE30 ~~~ BE31
    BE35AC4["<b>BE-35</b> Must<br/>Een tegenlezing en een<br/>goedkeuring ontstaan alleen<br/>via ...<br/><i>3 FE, 4 TE, 12 tests</i>"]:::must
    BE31 ~~~ BE35AC4
    BE37["<b>BE-37</b> Won't<br/>Een agent die het commando<br/>voor tegenlezing of akkoord<br/>...<br/><i>buiten dit issue</i>"]:::wont
    BE35AC4 ~~~ BE37
  end
  subgraph SAC5["AC-5 Herleiding"]
    direction TB
    BE20["<b>BE-20</b> Must<br/>De aftekening faalt wanneer<br/>een acceptatiecriterium geen<br/>...<br/><i>1 FE, 1 TE, 2 tests</i>"]:::must
    BE21["<b>BE-21</b> Must<br/>De aftekening faalt wanneer<br/>een Must- of Should-eis niet<br/>...<br/><i>1 FE, 2 TE, 7 tests</i>"]:::must
    BE20 ~~~ BE21
    BE22["<b>BE-22</b> Must<br/>De aftekening faalt wanneer<br/>een testgeval of eis ...<br/><i>1 FE, 1 TE, 1 tests</i>"]:::must
    BE21 ~~~ BE22
    BE23["<b>BE-23</b> Must<br/>De aftekening faalt wanneer<br/>een herleiding een laag ...<br/><i>1 FE, 1 TE, 1 tests</i>"]:::must
    BE22 ~~~ BE23
    BE24["<b>BE-24</b> Must<br/>Een Won't-eis telt niet mee<br/>in de herleidingscontrole en<br/>...<br/><i>1 FE, 1 TE, 1 tests</i>"]:::must
    BE23 ~~~ BE24
    BE25["<b>BE-25</b> Should<br/>Een gat in de keten noemt in<br/>de melding de eis of het ...<br/><i>1 FE, 1 TE, 1 tests</i>"]:::should
    BE24 ~~~ BE25
    BE32["<b>BE-32</b> Won't<br/>De rollen van de persona's,<br/>de dekkingsplaat en de ...<br/><i>buiten dit issue</i>"]:::wont
    BE25 ~~~ BE32
    BE36["<b>BE-36</b> Must<br/>De criteria in het<br/>eisenbestand zijn dezelfde<br/>als de ...<br/><i>1 FE, 1 TE, 7 tests</i>"]:::must
    BE32 ~~~ BE36
  end
  subgraph SAC6["AC-6 Bewijs"]
    direction TB
    BE26["<b>BE-26</b> Must<br/>De opdrachtgever ziet in een<br/>lopend issue uit milestone<br/>...<br/><i>1 FE, 1 TE, 14 tests</i>"]:::must
  end
  subgraph SAC7["AC-7 Meting"]
    direction TB
    BE27["<b>BE-27</b> Won't<br/>De opdrachtgever krijgt in<br/>dit issue een nulmeting over<br/>...<br/><i>buiten dit issue</i>"]:::wont
    BE28["<b>BE-28</b> Won't<br/>Na twintig pull requests<br/>onder de poort krijgt de ...<br/><i>buiten dit issue</i>"]:::wont
    BE27 ~~~ BE28
    BE33["<b>BE-33</b> Must<br/>Voor elke pull request onder<br/>de poort is per criterium<br/>...<br/><i>1 FE, 2 TE, 4 tests</i>"]:::must
    BE28 ~~~ BE33
  end
  SAC1 ~~~ SAC2 ~~~ SAC3 ~~~ SAC4 ~~~ SAC5 ~~~ SAC6 ~~~ SAC7
```

### Per criterium

Een eis die onder meer criteria valt, staat bij elk daarvan.

#### AC-1 Koppeling

```mermaid
flowchart LR
  classDef ac fill:#1f3a5f,color:#fff,stroke:#1f3a5f
  classDef must fill:#f4cccc,stroke:#990000
  classDef should fill:#fce5cd,stroke:#b45f06
  classDef could fill:#fff2cc,stroke:#bf9000
  classDef wont fill:#eeeeee,stroke:#999999,stroke-dasharray:4 3,color:#777
  classDef fe fill:#d9ead3,stroke:#38761d
  classDef te fill:#cfe2f3,stroke:#0b5394
  AC1["AC-1<br/>Koppeling. Een issue verwijst op<br/>een vaste regel naar ..."]:::ac
  BE1["BE-1 Must<br/>Elk issue legt op een vaste, voor<br/>mens en agent vindbare plek vast<br/>waar zijn ..."]:::must
  AC1 --> BE1
  FE1["FE-1<br/>De issuetekst draagt de vaste<br/>regel die naar de eisenmap onder<br/>..."]:::fe
  BE1 --> FE1
  TE1["TE-1<br/>21 tests"]:::te
  FE1 --> TE1
  TE2["TE-2<br/>6 tests"]:::te
  FE1 --> TE2
  BE2["BE-2 Must<br/>De aftekening bepaalt zelf bij<br/>welke issues het werk hoort, uit<br/>de branch en ..."]:::must
  AC1 --> BE2
  FE2["FE-2<br/>De aftekening stelt de set issues<br/>samen als vereniging van het ..."]:::fe
  BE2 --> FE2
  TE3["TE-3<br/>6 tests"]:::te
  FE2 --> TE3
  TE4["TE-4<br/>4 tests"]:::te
  FE2 --> TE4
  TE14["TE-14<br/>14 tests"]:::te
  FE2 --> TE14
  BE3["BE-3 Must<br/>De aftekening faalt zolang de<br/>koppeling, het eisenbestand of een<br/>genoemd ..."]:::must
  AC1 --> BE3
  FE3["FE-3<br/>Per issue haalt de aftekening de<br/>issuetekst van GitHub, leest de<br/>..."]:::fe
  BE3 --> FE3
  TE5["TE-5<br/>9 tests"]:::te
  FE3 --> TE5
  FE3 --> TE14
  BE4["BE-4 Should<br/>Een mislukte aftekening noemt het<br/>issue en de stap uit de product-<br/>flow, ..."]:::should
  AC1 --> BE4
  FE4["FE-4<br/>Elke melding van de controle noemt<br/>het issuenummer, het onderdeel ..."]:::fe
  BE4 --> FE4
  TE6["TE-6<br/>9 tests"]:::te
  FE4 --> TE6
```

#### AC-2 Vingerafdruk en akkoord

```mermaid
flowchart LR
  classDef ac fill:#1f3a5f,color:#fff,stroke:#1f3a5f
  classDef must fill:#f4cccc,stroke:#990000
  classDef should fill:#fce5cd,stroke:#b45f06
  classDef could fill:#fff2cc,stroke:#bf9000
  classDef wont fill:#eeeeee,stroke:#999999,stroke-dasharray:4 3,color:#777
  classDef fe fill:#d9ead3,stroke:#38761d
  classDef te fill:#cfe2f3,stroke:#0b5394
  AC2["AC-2<br/>Vingerafdruk en akkoord.<br/>aftekenen.py --vingerafdruk ..."]:::ac
  BE5["BE-5 Must<br/>De opdrachtgever geeft akkoord op<br/>doelen en criteria en hoeft<br/>daarvoor geen ..."]:::must
  AC2 --> BE5
  FE6["FE-6<br/>aftekenen.py --vingerafdruk toont<br/>naast de hash een leesoverzicht:<br/>..."]:::fe
  BE5 --> FE6
  TE8["TE-8<br/>3 tests"]:::te
  FE6 --> TE8
  TE9["TE-9<br/>1 tests"]:::te
  FE6 --> TE9
  BE6["BE-6 Must<br/>Voor het akkoord is de goed te<br/>keuren set eisen en testgevallen<br/>zichtbaar ..."]:::must
  AC2 --> BE6
  FE5["FE-5<br/>aftekenen.py --vingerafdruk<br/>berekent in de commit-kopie een<br/>hash ..."]:::fe
  BE6 --> FE5
  TE7["TE-7<br/>7 tests"]:::te
  FE5 --> TE7
  FE5 --> TE9
  BE7["BE-7 Must<br/>Twee tegenlezers, agents<br/>(persona's) in een verse context<br/>en los van de ..."]:::must
  AC2 --> BE7
  FE7["FE-7<br/>Het eisenbestand legt per eis en<br/>per testgeval de rol van de maker<br/>..."]:::fe
  BE7 --> FE7
  TE10["TE-10<br/>2 tests"]:::te
  FE7 --> TE10
  TE11["TE-11<br/>12 tests"]:::te
  FE7 --> TE11
  TE14["TE-14<br/>14 tests"]:::te
  FE7 --> TE14
  BE8["BE-8 Must<br/>De maker van de eisen of de<br/>testgevallen keurt zijn eigen werk<br/>niet goed: ..."]:::must
  AC2 --> BE8
  BE8 --> FE7
  FE7 --> TE10
  FE7 --> TE11
  FE7 --> TE14
  FE8["FE-8<br/>De aftekening zoekt in de comments<br/>van het issue, over alle ..."]:::fe
  BE8 --> FE8
  TE12["TE-12<br/>9 tests"]:::te
  FE8 --> TE12
  FE8 --> TE14
  BE9["BE-9 Must<br/>De aftekening slaagt alleen<br/>wanneer de goedgekeurde set<br/>ongewijzigd is en ..."]:::must
  AC2 --> BE9
  BE9 --> FE8
  FE8 --> TE12
  FE8 --> TE14
  FE9["FE-9<br/>De aftekening draait elk<br/>goedgekeurd testbestand in een<br/>eigen ..."]:::fe
  BE9 --> FE9
  TE13["TE-13<br/>13 tests"]:::te
  FE9 --> TE13
  FE9 --> TE14
  TE35["TE-35<br/>1 tests"]:::te
  FE9 --> TE35
  BE10["BE-10 Should<br/>Een set die na het akkoord moet<br/>veranderen, krijgt een nieuw<br/>akkoord via ..."]:::should
  AC2 --> BE10
  FE10["FE-10<br/>Een nieuwe goedkeuringsregel met<br/>een nieuwe hash vervangt de ..."]:::fe
  BE10 --> FE10
  FE10 --> TE12
  FE30["FE-30<br/>De poort heeft een commando om een<br/>tegenlezing te plaatsen, met ..."]:::fe
  BE10 --> FE30
  TE39["TE-39<br/>2 tests"]:::te
  FE30 --> TE39
  TE40["TE-40<br/>2 tests"]:::te
  FE30 --> TE40
  BE34["BE-34 Must<br/>Een tegenlezing of goedkeuring<br/>telt alleen van iemand met<br/>schrijfrechten op ..."]:::must
  AC2 --> BE34
  BE34 --> FE7
  FE7 --> TE10
  FE7 --> TE11
  FE7 --> TE14
  BE34 --> FE8
  FE8 --> TE12
  FE8 --> TE14
  BE35["BE-35 Must<br/>Een tegenlezing en een goedkeuring<br/>ontstaan alleen via een commando<br/>van de ..."]:::must
  AC2 --> BE35
  BE35 --> FE30
  FE30 --> TE39
  FE30 --> TE40
  FE31["FE-31<br/>De hook weigert het rechtstreeks<br/>plaatsen van een ..."]:::fe
  BE35 --> FE31
  TE41["TE-41<br/>6 tests"]:::te
  FE31 --> TE41
  FE32["FE-32<br/>De hook beoordeelt ook een<br/>commando binnen bash -c, sh -c en<br/>eval, ..."]:::fe
  BE35 --> FE32
  TE42["TE-42<br/>2 tests"]:::te
  FE32 --> TE42
```

#### AC-3 Geen vrijstelling

```mermaid
flowchart LR
  classDef ac fill:#1f3a5f,color:#fff,stroke:#1f3a5f
  classDef must fill:#f4cccc,stroke:#990000
  classDef should fill:#fce5cd,stroke:#b45f06
  classDef could fill:#fff2cc,stroke:#bf9000
  classDef wont fill:#eeeeee,stroke:#999999,stroke-dasharray:4 3,color:#777
  classDef fe fill:#d9ead3,stroke:#38761d
  classDef te fill:#cfe2f3,stroke:#0b5394
  AC3["AC-3<br/>Geen vrijstelling. Elk issue heeft<br/>een eisenmap met ten ..."]:::ac
  BE11["BE-11 Must<br/>Elk issue doorloopt de poort met<br/>een eisenmap en ten minste een<br/>testbestand, ..."]:::must
  AC3 --> BE11
  FE3["FE-3<br/>Per issue haalt de aftekening de<br/>issuetekst van GitHub, leest de<br/>..."]:::fe
  BE11 --> FE3
  TE5["TE-5<br/>9 tests"]:::te
  FE3 --> TE5
  TE14["TE-14<br/>14 tests"]:::te
  FE3 --> TE14
  FE11["FE-11<br/>De controle kent geen<br/>vrijstelling: geen lichte vorm,<br/>geen datum ..."]:::fe
  BE11 --> FE11
  TE15["TE-15<br/>2 tests"]:::te
  FE11 --> TE15
  BE12["BE-12 Must<br/>De poort geldt vanaf de merge voor<br/>alle issues: een open issue zonder<br/>..."]:::must
  AC3 --> BE12
  BE12 --> FE11
  FE11 --> TE15
```

#### AC-4 Geen omweg

```mermaid
flowchart LR
  classDef ac fill:#1f3a5f,color:#fff,stroke:#1f3a5f
  classDef must fill:#f4cccc,stroke:#990000
  classDef should fill:#fce5cd,stroke:#b45f06
  classDef could fill:#fff2cc,stroke:#bf9000
  classDef wont fill:#eeeeee,stroke:#999999,stroke-dasharray:4 3,color:#777
  classDef fe fill:#d9ead3,stroke:#38761d
  classDef te fill:#cfe2f3,stroke:#0b5394
  AC4["AC-4<br/>Geen omweg. Een hook weigert --no-<br/>verify, het zelf ..."]:::ac
  BE13["BE-13 Must<br/>Een agent kan de controles van de<br/>aftekening niet overslaan of<br/>uitschakelen."]:::must
  AC4 --> BE13
  FE12["FE-12<br/>De controle op de testgevallen en<br/>de ketencontrole zijn de eerste<br/>..."]:::fe
  BE13 --> FE12
  TE16["TE-16<br/>7 tests"]:::te
  FE12 --> TE16
  TE20["TE-20<br/>12 tests"]:::te
  FE12 --> TE20
  FE13["FE-13<br/>De aftekening faalt wanneer de<br/>branch sinds het afsplitspunt met<br/>..."]:::fe
  BE13 --> FE13
  TE17["TE-17<br/>3 tests"]:::te
  FE13 --> TE17
  FE14["FE-14<br/>Een hook onder .agents/hooks/<br/>weigert op een commandopositie van<br/>..."]:::fe
  BE13 --> FE14
  TE18["TE-18<br/>11 tests"]:::te
  FE14 --> TE18
  FE32["FE-32<br/>De hook beoordeelt ook een<br/>commando binnen bash -c, sh -c en<br/>eval, ..."]:::fe
  BE13 --> FE32
  TE42["TE-42<br/>2 tests"]:::te
  FE32 --> TE42
  BE14["BE-14 Must<br/>Een agent kan zelf geen status of<br/>check run zetten die een reviewer<br/>als ..."]:::must
  AC4 --> BE14
  FE15["FE-15<br/>De hook weigert elk gh-commando<br/>dat een commit-status of check run<br/>..."]:::fe
  BE14 --> FE15
  TE19["TE-19<br/>6 tests"]:::te
  FE15 --> TE19
  FE15 --> TE20
  BE14 --> FE32
  FE32 --> TE42
  BE15["BE-15 Must<br/>Een wijziging aan de poort zelf<br/>tekent een teamlid af, nooit een<br/>agent, en ..."]:::must
  AC4 --> BE15
  BE15 --> FE13
  FE13 --> TE17
  FE16["FE-16<br/>aftekenen.py --poortwijziging<br/>draait de volledige set met de ..."]:::fe
  BE15 --> FE16
  TE21["TE-21<br/>3 tests"]:::te
  FE16 --> TE21
  TE22["TE-22<br/>2 tests"]:::te
  FE16 --> TE22
  TE23["TE-23<br/>3 tests"]:::te
  FE16 --> TE23
  BE16["BE-16 Should<br/>Bij elke push ziet de maker de<br/>uitslag van de droge aftekening,<br/>terwijl werk ..."]:::should
  AC4 --> BE16
  FE17["FE-17<br/>Een git-hook pre-push onder<br/>.agents/githooks/ draait de droge<br/>..."]:::fe
  BE16 --> FE17
  TE24["TE-24<br/>3 tests"]:::te
  FE17 --> TE24
  TE25["TE-25<br/>1 tests"]:::te
  FE17 --> TE25
  BE17["BE-17 Should<br/>Een geweigerde omweg verwijst de<br/>agent naar de aftekening als de<br/>route die ..."]:::should
  AC4 --> BE17
  FE18["FE-18<br/>Elke weigering van de hook noemt<br/>de geweigerde omweg en wijst ..."]:::fe
  BE17 --> FE18
  TE26["TE-26<br/>2 tests"]:::te
  FE18 --> TE26
  BE18["BE-18 Must<br/>De bescherming werkt tool-<br/>onafhankelijk: de bron staat onder<br/>.agents/hooks/, ..."]:::must
  AC4 --> BE18
  FE19["FE-19<br/>De beslislogica van de hooks staat<br/>onder .agents/hooks/. Er is een<br/>..."]:::fe
  BE18 --> FE19
  TE27["TE-27<br/>5 tests"]:::te
  FE19 --> TE27
  TE44["TE-44<br/>3 tests"]:::te
  FE19 --> TE44
  BE19["BE-19 Could<br/>Blokkeert de poort onterecht, dan<br/>kan een teamlid in zijn eigen<br/>terminal de ..."]:::could
  AC4 --> BE19
  FE20["FE-20<br/>De hooks gelden alleen voor de<br/>agent. Een teamlid draait in zijn<br/>..."]:::fe
  BE19 --> FE20
  FE20 --> TE21
  TE28["TE-28<br/>1 tests"]:::te
  FE20 --> TE28
  BE29["BE-29 Won't<br/>Een agent die via een eigen script<br/>of subproces met de gh-sleutel van<br/>een ..."]:::wont
  AC4 --> BE29
  BE30["BE-30 Won't<br/>Een beheerder die de ruleset<br/>omzeilt, valt buiten dit issue en<br/>volgt in #612."]:::wont
  AC4 --> BE30
  BE31["BE-31 Won't<br/>De controles uit de GitHub-<br/>workflows draaien in dit issue nog<br/>niet lokaal ..."]:::wont
  AC4 --> BE31
  BE35["BE-35 Must<br/>Een tegenlezing en een goedkeuring<br/>ontstaan alleen via een commando<br/>van de ..."]:::must
  AC4 --> BE35
  FE30["FE-30<br/>De poort heeft een commando om een<br/>tegenlezing te plaatsen, met ..."]:::fe
  BE35 --> FE30
  TE39["TE-39<br/>2 tests"]:::te
  FE30 --> TE39
  TE40["TE-40<br/>2 tests"]:::te
  FE30 --> TE40
  FE31["FE-31<br/>De hook weigert het rechtstreeks<br/>plaatsen van een ..."]:::fe
  BE35 --> FE31
  TE41["TE-41<br/>6 tests"]:::te
  FE31 --> TE41
  BE35 --> FE32
  FE32 --> TE42
  BE37["BE-37 Won't<br/>Een agent die het commando voor<br/>tegenlezing of akkoord expres<br/>misbruikt, ..."]:::wont
  AC4 --> BE37
```

#### AC-5 Herleiding

```mermaid
flowchart LR
  classDef ac fill:#1f3a5f,color:#fff,stroke:#1f3a5f
  classDef must fill:#f4cccc,stroke:#990000
  classDef should fill:#fce5cd,stroke:#b45f06
  classDef could fill:#fff2cc,stroke:#bf9000
  classDef wont fill:#eeeeee,stroke:#999999,stroke-dasharray:4 3,color:#777
  classDef fe fill:#d9ead3,stroke:#38761d
  classDef te fill:#cfe2f3,stroke:#0b5394
  AC5["AC-5<br/>Herleiding. Een controle faalt bij<br/>een gat in de keten: ..."]:::ac
  BE20["BE-20 Must<br/>De aftekening faalt wanneer een<br/>acceptatiecriterium geen business-<br/>eis heeft."]:::must
  AC5 --> BE20
  FE21["FE-21<br/>De ketencontrole leest het<br/>eisenbestand en faalt bij een ..."]:::fe
  BE20 --> FE21
  TE29["TE-29<br/>2 tests"]:::te
  FE21 --> TE29
  BE21["BE-21 Must<br/>De aftekening faalt wanneer een<br/>Must- of Should-eis niet doorloopt<br/>tot een ..."]:::must
  AC5 --> BE21
  FE22["FE-22<br/>De ketencontrole faalt bij een<br/>Must- of Should-business-eis<br/>zonder ..."]:::fe
  BE21 --> FE22
  TE30["TE-30<br/>6 tests"]:::te
  FE22 --> TE30
  TE35["TE-35<br/>1 tests"]:::te
  FE22 --> TE35
  BE22["BE-22 Must<br/>De aftekening faalt wanneer een<br/>testgeval of eis verwijst naar een<br/>eis die ..."]:::must
  AC5 --> BE22
  FE23["FE-23<br/>De ketencontrole faalt bij een eis<br/>of testgeval met een herleiding<br/>..."]:::fe
  BE22 --> FE23
  TE31["TE-31<br/>1 tests"]:::te
  FE23 --> TE31
  BE23["BE-23 Must<br/>De aftekening faalt wanneer een<br/>herleiding een laag overslaat,<br/>zoals een ..."]:::must
  AC5 --> BE23
  FE24["FE-24<br/>De ketencontrole kent de vaste<br/>volgorde criterium, business, ..."]:::fe
  BE23 --> FE24
  TE32["TE-32<br/>1 tests"]:::te
  FE24 --> TE32
  BE24["BE-24 Must<br/>Een Won't-eis telt niet mee in de<br/>herleidingscontrole en hoeft geen<br/>..."]:::must
  AC5 --> BE24
  FE25["FE-25<br/>De ketencontrole slaat een<br/>Won't-business-eis over, en ook<br/>een eis ..."]:::fe
  BE24 --> FE25
  TE33["TE-33<br/>1 tests"]:::te
  FE25 --> TE33
  BE25["BE-25 Should<br/>Een gat in de keten noemt in de<br/>melding de eis of het criterium<br/>waar het gat ..."]:::should
  AC5 --> BE25
  FE26["FE-26<br/>De ketencontrole meldt alle gaten<br/>van een run tegelijk, per gat ..."]:::fe
  BE25 --> FE26
  TE34["TE-34<br/>1 tests"]:::te
  FE26 --> TE34
  BE32["BE-32 Won't<br/>De rollen van de persona's, de<br/>dekkingsplaat en de flowtekst voor<br/>de ..."]:::wont
  AC5 --> BE32
  BE36["BE-36 Must<br/>De criteria in het eisenbestand<br/>zijn dezelfde als de genummerde<br/>criteria in ..."]:::must
  AC5 --> BE36
  FE33["FE-33<br/>De aftekening haalt de genummerde<br/>criteria onder ## ..."]:::fe
  BE36 --> FE33
  TE43["TE-43<br/>7 tests"]:::te
  FE33 --> TE43
```

#### AC-6 Bewijs

```mermaid
flowchart LR
  classDef ac fill:#1f3a5f,color:#fff,stroke:#1f3a5f
  classDef must fill:#f4cccc,stroke:#990000
  classDef should fill:#fce5cd,stroke:#b45f06
  classDef could fill:#fff2cc,stroke:#bf9000
  classDef wont fill:#eeeeee,stroke:#999999,stroke-dasharray:4 3,color:#777
  classDef fe fill:#d9ead3,stroke:#38761d
  classDef te fill:#cfe2f3,stroke:#0b5394
  AC6["AC-6<br/>Bewijs. Een lopend issue uit<br/>milestone 'Leerroute- ..."]:::ac
  BE26["BE-26 Must<br/>De opdrachtgever ziet in een<br/>lopend issue uit milestone<br/>'Leerroute- ..."]:::must
  AC6 --> BE26
  FE27["FE-27<br/>De echte aftekening schrijft een<br/>verloopregel met een vaste kop in<br/>..."]:::fe
  BE26 --> FE27
  TE36["TE-36<br/>14 tests"]:::te
  FE27 --> TE36
```

#### AC-7 Meting

```mermaid
flowchart LR
  classDef ac fill:#1f3a5f,color:#fff,stroke:#1f3a5f
  classDef must fill:#f4cccc,stroke:#990000
  classDef should fill:#fce5cd,stroke:#b45f06
  classDef could fill:#fff2cc,stroke:#bf9000
  classDef wont fill:#eeeeee,stroke:#999999,stroke-dasharray:4 3,color:#777
  classDef fe fill:#d9ead3,stroke:#38761d
  classDef te fill:#cfe2f3,stroke:#0b5394
  AC7["AC-7<br/>Meting. Een nulmeting over de<br/>laatste twintig pull ..."]:::ac
  BE27["BE-27 Won't<br/>De opdrachtgever krijgt in dit<br/>issue een nulmeting over de<br/>laatste twintig ..."]:::wont
  AC7 --> BE27
  BE28["BE-28 Won't<br/>Na twintig pull requests onder de<br/>poort krijgt de opdrachtgever in<br/>dit issue ..."]:::wont
  AC7 --> BE28
  BE33["BE-33 Must<br/>Voor elke pull request onder de<br/>poort is per criterium af te lezen<br/>welke ..."]:::must
  AC7 --> BE33
  FE6["FE-6<br/>aftekenen.py --vingerafdruk toont<br/>naast de hash een leesoverzicht:<br/>..."]:::fe
  BE33 --> FE6
  TE8["TE-8<br/>3 tests"]:::te
  FE6 --> TE8
  TE9["TE-9<br/>1 tests"]:::te
  FE6 --> TE9
```

<details>
<summary>Alle eisen met volle tekst</summary>

| Id | Prioriteit | Eis | Herleid naar | Maker |
|---|---|---|---|---|
| BE-1 | Must | Elk issue legt op een vaste, voor mens en agent vindbare plek vast waar zijn eisen en testbestanden staan. | AC-1 | business-analist |
| BE-2 | Must | De aftekening bepaalt zelf bij welke issues het werk hoort, uit de branch en uit elk sluitwoord in de pull request, zonder opgave door de maker; elk gevonden issue moet slagen. | AC-1 | business-analist |
| BE-3 | Must | De aftekening faalt zolang de koppeling, het eisenbestand of een genoemd testbestand ontbreekt. | AC-1 | business-analist |
| BE-4 | Should | Een mislukte aftekening noemt het issue en de stap uit de product-flow, zodat de maker zonder navraag weet wat hij eerst moet doen. | AC-1 | business-analist |
| BE-5 | Must | De opdrachtgever geeft akkoord op doelen en criteria en hoeft daarvoor geen testcode te lezen. | AC-2 | business-analist |
| BE-6 | Must | Voor het akkoord is de goed te keuren set eisen en testgevallen zichtbaar als een vingerafdruk die verandert zodra iets in de set verandert. | AC-2 | business-analist |
| BE-7 | Must | Twee tegenlezers, agents (persona's) in een verse context en los van de makers van de eisen en de testgevallen, geven elk akkoord op dezelfde vingerafdruk. | AC-2 | business-analist |
| BE-8 | Must | De maker van de eisen of de testgevallen keurt zijn eigen werk niet goed: een goedkeuring telt alleen met twee tegenlezingen op dezelfde vingerafdruk. | AC-2 | business-analist |
| BE-9 | Must | De aftekening slaagt alleen wanneer de goedgekeurde set ongewijzigd is en precies die testgevallen slagen; een wijziging na het akkoord laat haar falen met "testgevallen gewijzigd na akkoord". | AC-2 | business-analist |
| BE-10 | Should | Een set die na het akkoord moet veranderen, krijgt een nieuw akkoord via dezelfde route als het eerste. | AC-2 | business-analist |
| BE-11 | Must | Elk issue doorloopt de poort met een eisenmap en ten minste een testbestand, ook een typefout of andere kleine taak. | AC-3 | business-analist |
| BE-12 | Must | De poort geldt vanaf de merge voor alle issues: een open issue zonder koppeling faalt bij zijn volgende aftekening. | AC-3 | business-analist |
| BE-13 | Must | Een agent kan de controles van de aftekening niet overslaan of uitschakelen. | AC-4 | business-analist |
| BE-14 | Must | Een agent kan zelf geen status of check run zetten die een reviewer als geslaagde aftekening leest. | AC-4 | business-analist |
| BE-15 | Must | Een wijziging aan de poort zelf tekent een teamlid af, nooit een agent, en vraagt een menselijke review. | AC-4 | business-analist |
| BE-16 | Should | Bij elke push ziet de maker de uitslag van de droge aftekening, terwijl werk in uitvoering en rode testgevallen gewoon op GitHub komen. | AC-4 | business-analist |
| BE-17 | Should | Een geweigerde omweg verwijst de agent naar de aftekening als de route die wel werkt. | AC-4 | business-analist |
| BE-18 | Must | De bescherming werkt tool-onafhankelijk: de bron staat onder `.agents/hooks/`, met een dunne adapter per agent-gereedschap. | AC-4 | business-analist |
| BE-19 | Could | Blokkeert de poort onterecht, dan kan een teamlid in zijn eigen terminal de aftekening zetten en meldt hij dat in het issue. | AC-4 | business-analist |
| BE-20 | Must | De aftekening faalt wanneer een acceptatiecriterium geen business-eis heeft. | AC-5 | business-analist |
| BE-21 | Must | De aftekening faalt wanneer een Must- of Should-eis niet doorloopt tot een testgeval: business naar functioneel, functioneel naar technisch, technisch naar testgeval. | AC-5 | business-analist |
| BE-22 | Must | De aftekening faalt wanneer een testgeval of eis verwijst naar een eis die niet bestaat. | AC-5 | business-analist |
| BE-23 | Must | De aftekening faalt wanneer een herleiding een laag overslaat, zoals een technische eis die rechtstreeks naar een business-eis wijst. | AC-5 | business-analist |
| BE-24 | Must | Een Won't-eis telt niet mee in de herleidingscontrole en hoeft geen functionele eis of testgeval te hebben. | AC-5 | business-analist |
| BE-25 | Should | Een gat in de keten noemt in de melding de eis of het criterium waar het gat zit. | AC-5 | business-analist |
| BE-26 | Must | De opdrachtgever ziet in een lopend issue uit milestone "Leerroute-uitwerking v0.1.0" hoe dat issue de poort doorloopt van rood naar groen, met links naar de stappen. | AC-6 | business-analist |
| BE-27 | Won't | De opdrachtgever krijgt in dit issue een nulmeting over de laatste twintig gemergde pull requests: het aandeel met een testgeval per criterium en het aantal reviewbevindingen dat een testgeval had kunnen vangen. Won't in dit issue: de nulmeting draait als hulpscript in de scratchpad en de uitkomst komt als comment in dit issue; de meting valt buiten de poort. | AC-7 | business-analist |
| BE-28 | Won't | Na twintig pull requests onder de poort krijgt de opdrachtgever in dit issue dezelfde meting, zodat het verschil met de nulmeting de waarde van de poort laat zien. Won't in dit issue: de nulmeting draait als hulpscript in de scratchpad en de uitkomst komt als comment in dit issue; de meting valt buiten de poort. | AC-7 | business-analist |
| BE-29 | Won't | Een agent die via een eigen script of subproces met de `gh`-sleutel van een mens een status of goedkeuring plaatst, blijft in dit issue een restrisico; een eigen identiteit per agent volgt in #612. | AC-4 | business-analist |
| BE-30 | Won't | Een beheerder die de ruleset omzeilt, valt buiten dit issue en volgt in #612. | AC-4 | business-analist |
| BE-31 | Won't | De controles uit de GitHub-workflows draaien in dit issue nog niet lokaal mee in de aftekening; dat volgt in #611. | AC-4 | business-analist |
| BE-32 | Won't | De rollen van de persona's, de dekkingsplaat en de flowtekst voor de eisenketen levert dit issue niet; die staan in #614. | AC-5 | business-analist |
| BE-33 | Must | Voor elke pull request onder de poort is per criterium af te lezen welke testgevallen het dekken, zodat de nameting telt zonder oordeel achteraf. | AC-7 | architect |
| BE-34 | Must | Een tegenlezing of goedkeuring telt alleen van iemand met schrijfrechten op de repository, onbewerkt en in de juiste volgorde; een buitenstaander kan in de publieke repository de poort niet groen krijgen. | AC-2 | architect |
| BE-35 | Must | Een tegenlezing en een goedkeuring ontstaan alleen via een commando van de poort, als bewuste en controleerbare handeling; het rechtstreeks plaatsen van die regels door een agent wordt geweigerd. | AC-2, AC-4 | architect |
| BE-36 | Must | De criteria in het eisenbestand zijn dezelfde als de genummerde criteria in het issue, zodat de keten precies de criteria dekt waarop de opdrachtgever akkoord gaf. | AC-5 | architect |
| BE-37 | Won't | Een agent die het commando voor tegenlezing of akkoord expres misbruikt, blijft in dit issue een restrisico; een eigen identiteit per agent volgt in #612. | AC-4 | architect |
| FE-1 |  | De issuetekst draagt de vaste regel die naar de eisenmap onder `eisen/` wijst. In die map staat onder `bron/` het eisenbestand met criteria, eisen en testgevallen; elk testgeval noemt het testbestand waarin het staat. Het issuesjabloon bevat de regel, zodat een nieuw issue haar vanaf het begin heeft. | BE-1 | architect |
| FE-2 |  | De aftekening stelt de set issues samen als vereniging van het nummer aan het begin van de branchnaam en elk issue achter een sluitwoord in de beschrijving van de pull request. Zonder pull request telt alleen de branch. Elk issue doorloopt de controle apart; de aftekening slaagt alleen als elk issue slaagt, en een lege set faalt. | BE-2 | architect |
| FE-3 |  | Per issue haalt de aftekening de issuetekst van GitHub, leest de regel met de eisenmap en controleert in de commit-kopie dat eisenmap, eisenbestand en elk genoemd testbestand bestaan, met ten minste een testbestand. Ontbreekt een onderdeel, of is GitHub niet bereikbaar, dan faalt de controle met de reden. | BE-3, BE-11 | architect |
| FE-4 |  | Elke melding van de controle noemt het issuenummer, het onderdeel dat ontbreekt of afwijkt (pad, eis of criterium) en de stap uit `okx-product-flow` waarin dat onderdeel ontstaat. | BE-4 | architect |
| FE-5 |  | `aftekenen.py --vingerafdruk` berekent in de commit-kopie een hash over het eisenbestand en de testbestanden die het noemt, op pad en inhoud en los van regeleinden. Elke wijziging in een eis, een herleiding, een testgeval of een testbestand geeft een andere hash. De aftekening gebruikt dezelfde berekening. | BE-6 | architect |
| FE-6 |  | `aftekenen.py --vingerafdruk` toont naast de hash een leesoverzicht: per criterium de business-eisen met hun MoSCoW, het aantal testgevallen dat de keten bereikt, en de uitslag van de testbestanden. De opdrachtgever beoordeelt daarmee criteria en dekking zonder testcode; zijn akkoord op de criteria blijft het stopmoment in het issue. | BE-5, BE-33 | architect |
| FE-7 |  | Het eisenbestand legt per eis en per testgeval de rol van de maker vast. Een tegenlezing staat als comment in het issue met de rol van de tegenlezer, het oordeel en de hash. De aftekening haalt de comments over alle pagina's op en telt een tegenlezing alleen bij oordeel akkoord, een hash gelijk aan de goedkeuring, een rol die niet bij de makers staat, een comment die na plaatsing niet is bewerkt, een plaats voor de goedkeuring en een schrijver met schrijfrechten op de repository (admin, maintain of write). Zij eist twee geldige tegenlezingen van verschillende rollen. | BE-7, BE-8, BE-34 | architect |
| FE-8 |  | De aftekening zoekt in de comments van het issue, over alle pagina's, de laatste regel `Testgevallen goedgekeurd: <hash>` die niet is bewerkt en geschreven is door iemand met schrijfrechten (admin, maintain of write). Zij faalt zonder zo'n regel, zonder twee geldige tegenlezingen op die hash ervoor, en bij een hash die afwijkt van de vingerafdruk van de commit-kopie; dan met de melding "testgevallen gewijzigd na akkoord". | BE-8, BE-9, BE-34 | architect |
| FE-9 |  | De aftekening draait elk goedgekeurd testbestand in een eigen proces uit de commit-kopie en telt de gedraaide, overgeslagen, mislukte en foute tests. Zij eist per bestand ten minste een gedraaide test en nul overgeslagen, mislukt en fout, en dat elk testgeval uit het eisenbestand bij naam is gedraaid en geslaagd. | BE-9 | architect |
| FE-10 |  | Een nieuwe goedkeuringsregel met een nieuwe hash vervangt de vorige. Tegenlezingen op een oude hash tellen dan niet meer, zodat een gewijzigde set opnieuw twee tegenlezingen en een goedkeuringsregel vraagt, via dezelfde comments in het issue. | BE-10 | architect |
| FE-11 |  | De controle kent geen vrijstelling: geen lichte vorm, geen datum of issuenummer waaronder een issue wordt overgeslagen en geen markering in het issue die haar uitzet. Een open issue zonder regel met de eisenmap faalt bij zijn eerstvolgende aftekening. | BE-11, BE-12 | architect |
| FE-12 |  | De controle op de testgevallen en de ketencontrole zijn de eerste stap van de set in elke aftekening, ook de droge, en geen vlag van `aftekenen.py` slaat ze over. Bij de echte aftekening komt de basis uit de pull request, en de poortcode draait uit een kopie van die basis, zodat code op de branch de controle niet verandert. | BE-13 | architect |
| FE-13 |  | De aftekening faalt wanneer de branch sinds het afsplitspunt met de basis een poortbestand wijzigt: de aftekening, de controle op de testgevallen, de hooks onder `.agents/hooks/` en `.agents/githooks/`, de adapter in `.claude/settings.json`, `CODEOWNERS` en de dev-containerconfiguratie. De melding wijst naar de afteken-route voor een poortwijziging. | BE-13, BE-15 | architect |
| FE-14 |  | Een hook onder `.agents/hooks/` weigert op een commandopositie van de agent het overslaan van git-hooks bij commit of push (`--no-verify` en elke afkorting) en elke wijziging van `core.hooksPath`, via `git config`, via `git -c` of via een omgevingsvariabele. Een uitzondering is de reparatie `git config core.hooksPath .agents/githooks`, met precies die waarde. | BE-13 | architect |
| FE-15 |  | De hook weigert elk `gh`-commando dat een commit-status of check run schrijft, en elke GitHub-MCP-aanroep met een schrijvend werkwoord (zoals create of update) op een status of check run. Een leestool met status in de naam gaat door. De ruleset op `dev` eist de status `lokale-aftekening`, en alleen een geslaagde aftekening zet die. | BE-14 | architect |
| FE-16 |  | `aftekenen.py --poortwijziging` draait de volledige set met de versie van de branch en zet de status met een beschrijving die de poortwijziging en de login van het teamlid noemt; de hook weigert die vlag voor de agent. `CODEOWNERS` wijst de poortbestanden toe aan een team met schrijfrechten. | BE-15 | architect |
| FE-17 |  | Een git-hook `pre-push` onder `.agents/githooks/` draait de droge aftekening bij elke push, toont de uitslag en laat de push altijd door. Zonder pull request meldt hij dat en gaat hij door. De dev-container zet bij het aanmaken `core.hooksPath` op die map. | BE-16 | architect |
| FE-18 |  | Elke weigering van de hook noemt de geweigerde omweg en wijst `aftekenen.py` aan als de route die werkt; bij `--poortwijziging` wijst zij naar een teamlid. | BE-17 | architect |
| FE-19 |  | De beslislogica van de hooks staat onder `.agents/hooks/`. Er is een parser: de gedeelde herkenning van commandoposities levert per deelcommando de tokens met de voorvoegsels, en een gedeelde module haalt de tekst uit een gh-schrijfcommando of MCP-aanroep, gebruikt door de kopcontrole en de poorthook. Een agent-gereedschap koppelt via een dunne adapter die alleen doorgeeft, voor Claude Code `.claude/settings.json` op `Bash` en de GitHub-MCP-aanroepen. De git-hook geldt voor elk gereedschap. Een nieuw gereedschap vraagt alleen een nieuwe adapter. | BE-18 | architect |
| FE-20 |  | De hooks gelden alleen voor de agent. Een teamlid draait in zijn eigen terminal `aftekenen.py --poortwijziging` wanneer de poort onterecht blokkeert, en de flowtekst schrijft voor dat hij dat met reden in het issue meldt. | BE-19 | architect |
| FE-21 |  | De ketencontrole leest het eisenbestand en faalt bij een acceptatiecriterium waar geen business-eis naar herleidt. | BE-20 | architect |
| FE-22 |  | De ketencontrole faalt bij een Must- of Should-business-eis zonder functionele eis, een functionele eis die herleidt naar zo'n business-eis maar geen technische eis heeft, en een technische eis zonder testgeval. | BE-21 | architect |
| FE-23 |  | De ketencontrole faalt bij een eis of testgeval met een herleiding naar een id die niet in het eisenbestand staat. | BE-22 | architect |
| FE-24 |  | De ketencontrole kent de vaste volgorde criterium, business, functioneel, technisch, testgeval, en faalt bij een herleiding die niet naar de laag direct erboven wijst. | BE-23 | architect |
| FE-25 |  | De ketencontrole slaat een Won't-business-eis over, en ook een eis of testgeval dat alleen naar Won't-eisen herleidt. Een Won't-eis zonder functionele eis of testgeval geeft geen melding. | BE-24 | architect |
| FE-26 |  | De ketencontrole meldt alle gaten van een run tegelijk, per gat met de id van de eis of het criterium waar de keten breekt en de laag die ontbreekt. | BE-25 | architect |
| FE-27 |  | De echte aftekening schrijft een verloopregel met een vaste kop in een gevonden issue met een `Eisen:`-regel, alleen bij een overgang: de eerste rode uitslag en de groene uitslag. De regel noemt de uitslag, bij rood de eerste gefaalde controle met haar flowstap, en links naar de commit en de pull request. De droge aftekening schrijft niets. Zo staat het verloop van rood naar groen van elk issue, ook een issue uit milestone "Leerroute-uitwerking v0.1.0", in dat issue zonder handwerk. | BE-26 | architect |
| FE-28 | Won't | Een meetscript onder `tools/scripts/` meet een opgegeven reeks gemergde pull requests: per pull request de gesloten issues, het aantal criteria, het aandeel criteria met een testgeval en het aantal reviewbevindingen dat een testgeval had kunnen vangen. Het levert een tabel die de opdrachtgever in het issue leest. Nulmeting en nameting draaien hetzelfde script; alleen de reeks verschilt: de twintig laatste voor de merge van de poort en de twintig eerste erna. Won't in dit issue: de nulmeting draait als hulpscript in de scratchpad en de uitkomst komt als comment in dit issue; de meting valt buiten de poort. | BE-27, BE-28 | architect |
| FE-29 | Won't | Wat het meetscript niet uit GitHub kan afleiden, staat als oordeel in een bronbestand in de eisenmap van #613: per pull request voor de poort welk criterium een testgeval had, en per reviewbevinding de link en of een testgeval haar had kunnen vangen, met de rol van de beoordelaar. Voor pull requests onder de poort leest het script de keten uit het eisenbestand. Het script telt; het oordeelt niet. Won't in dit issue: de nulmeting draait als hulpscript in de scratchpad en de uitkomst komt als comment in dit issue; de meting valt buiten de poort. | BE-27, BE-28 | architect |
| FE-30 |  | De poort heeft een commando om een tegenlezing te plaatsen, met rol en oordeel, en een commando voor het akkoord. Beide berekenen de hash zelf uit de commit-kopie en schrijven de vaste regel in het issue. Het akkoordcommando weigert zonder twee geldige tegenlezingen op de huidige hash. | BE-35, BE-10 | architect |
| FE-31 |  | De hook weigert het rechtstreeks plaatsen van een tegenlezingsregel of goedkeuringsregel: via `gh issue comment`, `gh issue edit`, `gh api` op een comments-pad en via een GitHub-MCP-aanroep. De weigering wijst naar het commando van de poort. | BE-35 | architect |
| FE-32 |  | De hook beoordeelt ook een commando binnen `bash -c`, `sh -c` en `eval`, en weigert het geheel wanneer het ingesloten commando geweigerd zou worden. | BE-13, BE-14, BE-35 | architect |
| FE-33 |  | De aftekening haalt de genummerde criteria onder `## Acceptatiecriteria` uit de issuetekst en vergelijkt ze met de criteria in het eisenbestand. Bij een verschil in aantal of tekst faalt zij met `#N` en `stap 1`. | BE-36 | architect |
| TE-1 |  | `testgevallen.eisenmap_uit(issuetekst)` geeft het pad uit de eerste regel die in haar geheel `Eisen: eisen/<nr>-<naam>/` is, met `<nr>` cijfers en `<naam>` letters, cijfers en streepjes. Staat de regel er niet, staat zij midden in een zin, of wijst het pad buiten `eisen/`, dan geeft de functie `None`. | FE-1 | test engineer |
| TE-2 |  | Het issuesjabloon `.github/ISSUE_TEMPLATE/okx-issue.md` zal precies een regel bevatten die begint met `Eisen: eisen/`. | FE-1 | test engineer |
| TE-3 |  | `testgevallen.issues_uit(branch, pr_beschrijving)` geeft de gesorteerde vereniging zonder dubbelen van het nummer `^<N>-` uit de branchnaam en elk nummer achter een sluitwoord van GitHub (close, closes, closed, fix, fixes, fixed, resolve, resolves, resolved; hoofdletterongevoelig, als heel woord, gevolgd door `#<N>`). Met `pr_beschrijving` `None` telt alleen de branch. | FE-2 | test engineer |
| TE-4 |  | Wanneer `aftekenen.py` draait, zal het elk issue uit `issues_uit` als `--issue <N>` doorgeven aan de controle testgevallen. Zonder pull request (`gh pr view` geeft code 1) telt bij `--droog` alleen de branch en meldt de uitvoer "geen pull request". Is de set leeg, dan eindigt de aftekening met exitcode 1, zonder status, en met een melding die "geen issue" bevat. | FE-2 | test engineer |
| TE-5 |  | Wanneer `testgevallen.py --issue <N> --map <kopie>` draait, zal het de issuetekst ophalen met `gh` en eindigen met exitcode 1 en een melding met het ontbrekende pad als de regel `Eisen:` ontbreekt, de eisenmap of `bron/eisen.json` niet in de kopie staat, `testgevallen` leeg is, een genoemd bestand ontbreekt, of een genoemd pad niet past op `^tools/tests/test_\w+\.py$`. Geeft `gh` een fout, dan bevat de melding de uitvoer van `gh`. | FE-3 | test engineer |
| TE-6 |  | Elke foutregel van `testgevallen.py` zal `#<N>` van het issue bevatten en `stap <n>` van `okx-product-flow`: `stap 1` voor koppeling, criteria, eisenbestand, keten, akkoord en een GitHub die niet antwoordt, `stap 5` voor een testbestand dat niet slaagt. | FE-4 | test engineer |
| TE-7 |  | `testgevallen.vingerafdruk(map_, eisenmap)` zal een sha256 van 64 kleine hexadecimale tekens geven over `bron/eisen.json` en elk testbestand dat het eisenbestand noemt, op pad en inhoud, met CRLF gelijkgesteld aan LF. Elke gewijzigde byte in die bestanden, een verwisseling van inhoud tussen paden en een verschoven grens tussen twee bestanden geven een andere waarde; een niet genoemd bestand telt niet mee. | FE-5 | test engineer |
| TE-8 |  | Wanneer `testgevallen.py --vingerafdruk --issue <N>` draait met een volledige koppeling, zal het met exitcode 0 de regel `Testgevallen goedgekeurd: <hash>` tonen, per criterium een regel met `<BE-id> (<MoSCoW>)` en `<k> testgevallen` die de keten bereiken, en per testbestand een regel met het pad en `geslaagd` of `gefaald`. Zonder koppeling eindigt het met exitcode 1 en de melding uit TE-6. | FE-6 | test engineer |
| TE-9 |  | Wanneer `aftekenen.py --vingerafdruk` draait, zal het `testgevallen.py --vingerafdruk` aanroepen met elk issue als `--issue <N>`, de uitvoer tonen en geen status of comment schrijven. | FE-5, FE-6 | test engineer |
| TE-10 |  | Het eisenbestand zal per eis en per item in `testgevallen` een niet-leeg veld `maker` dragen met de rol van de maker; `controleer_keten` meldt een ontbrekend of leeg veld met de id of het pad en het woord `maker`. De makers voor TE-11 zijn alle waarden van `maker` in het eisenbestand. | FE-7 | test engineer |
| TE-11 |  | `testgevallen.beoordeel_akkoord(comments, vingerafdruk, makers, schrijvers)` zal een tegenlezing alleen tellen als eigen regel `Tegenlezing eisen, <rol>: akkoord <hash>` met `<hash>` gelijk aan de geldende goedkeuring, in een onbewerkte comment (`updated_at` gelijk aan `created_at`) van een login in `schrijvers`, geplaatst voor de goedkeuring, en met een rol buiten `makers`. Rollen worden genormaliseerd: kleine letters, streepjes en liggende streepjes als spatie, witruimte samengevoegd. Zonder twee geldige tegenlezingen van verschillende genormaliseerde rollen geeft het een melding met `tegenlezing`. | FE-7 | test engineer |
| TE-12 |  | `beoordeel_akkoord` zal als geldende goedkeuring de laatste geldige regel `Testgevallen goedgekeurd: <hash>` nemen: een eigen regel in een onbewerkte comment van een login in `schrijvers`. Een latere regel die niet geldig is, verandert de geldende goedkeuring niet. Zonder geldige regel meldt het "geen goedkeuring"; wijkt `<hash>` af van de vingerafdruk, dan meldt het "testgevallen gewijzigd na akkoord"; tegenlezingen op een eerdere hash tellen niet. | FE-8, FE-10 | test engineer |
| TE-13 |  | `testgevallen.draai_testbestand(map_, pad, run=...)` zal het bestand draaien als `<python> -I <testgevallen.py> --draai-testbestand <pad>` met werkmap `map_`, waarbij `<testgevallen.py>` het bestand van de module zelf is (bij de echte aftekening dus de basiskopie). Die runner laadt eerst `unittest` uit de standaardbibliotheek, daarna het testbestand via zijn pad, en draait het met uitvoer per test. Een `unittest.py` in de kopie verandert de uitslag niet. Het geeft een melding met het pad bij nul gedraaide tests, een overgeslagen, mislukte of foute test, een bestand dat niet laadt, of een testgeval met een eis in de docstring dat niet bij naam als geslaagd is gedraaid. | FE-9 | test engineer |
| TE-14 |  | `testgevallen.py --issue <N> ...` zal de comments ophalen met `gh api repos/{owner}/{repo}/issues/<N>/comments --paginate` (met of zonder `--slurp`), de schrijvers bepalen met `gh api repos/{owner}/{repo}/collaborators/<login>/permission` (schrijfrechten bij `permission` admin of write, of `role_name` admin, maintain of write), per issue koppeling, criteria, keten, akkoord en testuitslag toetsen en alleen met exitcode 0 eindigen als elk issue slaagt; anders exitcode 1 met een melding per gefaald issue. Zonder `--issue` eindigt het niet met exitcode 0. | FE-2, FE-3, FE-7, FE-8, FE-9 | test engineer |
| TE-15 |  | `testgevallen.py` zal geen vrijstelling kennen: een regel `Testgevallen: geen (lichte vorm)`, `Eisen: geen` of een laag issuenummer geeft dezelfde melding met `stap 1` als een ontbrekende regel. | FE-11 | test engineer |
| TE-16 |  | De controle testgevallen zal bij elke combinatie van `--droog`, `--tegen` en `--poortwijziging` het eerste commando van de set zijn, en haar falen laat de aftekening falen met haar uitvoer. Bij de echte aftekening komt de basis uit `baseRefOid` van `gh pr view`, telt `--tegen` niet, faalt de aftekening zonder pull request, en draait `testgevallen.py` uit een worktree-kopie van de basis met als werkmap de kopie van de commit; beide kopieen worden opgeruimd. Bij `--droog` telt `--tegen`. | FE-12 | test engineer |
| TE-17 |  | Wanneer de echte aftekening draait zonder `--poortwijziging`, zal zij eindigen met exitcode 1 en een melding met "poortbestanden gewijzigd", het pad en `--poortwijziging` als `git diff` vanaf `git merge-base <basis> HEAD` een poortbestand noemt: `tools/scripts/aftekenen.py`, `tools/scripts/testgevallen.py`, `.agents/hooks/*`, `.agents/githooks/*`, `.claude/settings.json`, `.github/CODEOWNERS` of `.devcontainer/devcontainer.json`. | FE-13 | test engineer |
| TE-18 |  | De hook `.agents/hooks/aftekening-poort.py` zal op een commandopositie weigeren (code 2): `--no-verify` en elke afkorting vanaf `--no-v` bij `git push` of `git commit`, `-n` bij `git commit` (ook in een cluster), `git -c core.hooksPath=...`, `git config` die `core.hooksPath` zet of wist (hoofdletterongevoelig), en een `GIT_CONFIG_*`-variabele met `core.hooksPath`. Door gaan: `git config core.hooksPath .agents/githooks` met precies die waarde, `git push -n`, lezen met `--get`, en tekst in aanhalingstekens of een heredoc. | FE-14 | test engineer |
| TE-19 |  | De hook zal `gh api` op een pad met `statuses` of `check-runs` met een schrijvende methode en een GraphQL-mutatie op een check run weigeren (code 2), en elke MCP-tool `mcp__*github*` met `status` of `check_run` in de naam, tenzij het werkwoord vooraan `get`, `list` of `read` is. Lezen (`gh pr checks`, `commits/<sha>/status`) en een MCP-leestool met zo'n werkwoord gaan door. | FE-15 | test engineer |
| TE-20 |  | De echte aftekening zal alleen bij een schone, gepushte commit de set draaien in een worktree-kopie van die commit, en alleen als elke controle slaagt de status `lokale-aftekening` zetten met `gh api repos/{owner}/{repo}/statuses/<sha>`. `--droog` zet nooit een status. Geen workflow in `.github/workflows/` draait `aftekenen.py`, `kopcontrole` of `testgevallen.py`. | FE-12, FE-15 | test engineer |
| TE-21 |  | Wanneer een teamlid `aftekenen.py --poortwijziging` draait, zal de aftekening de poortbestanden niet weigeren, de hele set met de versie van de branch draaien uit de kopie van de commit, en bij succes de status zetten met een `description` die `poortwijziging` en de login uit `gh api user` noemt. Faalt een controle, dan geen status. | FE-16, FE-20 | test engineer |
| TE-22 |  | De hook zal `aftekenen.py` met `--poortwijziging` of een afkorting vanaf `--poortw` weigeren (code 2), ongeacht pad of andere vlaggen; de gewone, droge en vingerafdruk-aftekening gaan door. | FE-16 | test engineer |
| TE-23 |  | `.github/CODEOWNERS` zal elk poortbestand uit TE-17, ook `.agents/hooks/kopcontrole-github.py` en `.agents/hooks/commandopositie.py`, toewijzen aan `@Npuls-OKx/systeem-informatie-si`, en geen testbestand, script buiten de poort of document. | FE-16 | test engineer |
| TE-24 |  | `.agents/githooks/pre-push` zal uitvoerbaar zijn, `tools/scripts/aftekenen.py --droog` draaien vanuit de wortel van de repository waarin gepusht wordt, de uitvoer tonen en altijd eindigen met exitcode 0. | FE-17 | test engineer |
| TE-25 |  | De `postCreateCommand` in `.devcontainer/devcontainer.json` zal `git config core.hooksPath .agents/githooks` bevatten. | FE-17 | test engineer |
| TE-26 |  | Elke weigering van de hook zal `aftekenen.py` noemen en de omweg: `--no-verify`, `core.hooksPath`, `status`, `check run` of `--poortwijziging`; bij `--poortwijziging` noemt zij ook `teamlid`. | FE-18 | test engineer |
| TE-27 |  | De hook zal `beoordeel_commando(command, cwd=None)` en `beoordeel_hook(raw)` aanbieden, als proces hook-invoer op stdin of `--commando` lezen, en bij weigering eindigen met code 2 en de reden op stderr; onleesbare invoer gaat door. `.claude/settings.json` zal de hook voor `Bash` en voor elke `mcp__*github*`-tool aanroepen met alleen `python3 "${CLAUDE_PROJECT_DIR}/.agents/hooks/aftekening-poort.py"`. | FE-19 | test engineer |
| TE-28 |  | `.agents/skills/okx-product-flow/SKILL.md` zal een alinea bevatten die `--poortwijziging` noemt en zegt dat een teamlid dat draait en met reden meldt in het issue. | FE-20 | test engineer |
| TE-29 |  | `testgevallen.controleer_keten(eisen, testgevallen)` zal per criterium zonder business-eis een melding geven met de id van het criterium en het woord `business`. Een criterium waaronder alleen Won't-eisen hangen, telt als criterium zonder business-eis. | FE-21 | test engineer |
| TE-30 |  | `controleer_keten` zal een melding geven bij een Must- of Should-business-eis zonder functionele eis (met `functioneel`), een functionele eis naar zo'n business-eis zonder technische eis (met `technisch`), en een technische eis zonder testgeval (met `testgeval`), telkens met de id. Een Could-eis zonder functionele eis geeft geen melding; een volledige keten, ook die van #613 zelf, geeft er geen. | FE-22 | test engineer |
| TE-31 |  | `controleer_keten` zal bij een herleiding of testgeval naar een onbekende id een melding geven met de verwijzende id of testnaam en de onbekende id. | FE-23 | test engineer |
| TE-32 |  | `controleer_keten` zal bij een herleiding die niet naar de laag direct erboven wijst (business naar criterium, functioneel naar business, technisch naar functioneel, testgeval naar technisch) een melding geven met de verwijzende id of testnaam en de id waarnaar zij wijst. | FE-24 | test engineer |
| TE-33 |  | `controleer_keten` zal een Won't-business-eis overslaan, en ook een functionele eis, technische eis of testgeval dat alleen naar Won't-eisen herleidt. | FE-25 | test engineer |
| TE-34 |  | `controleer_keten` zal alle gaten van een run in een lijst geven, een melding per gat, elk met de id waar de keten breekt en de naam van de laag die ontbreekt. | FE-26 | test engineer |
| TE-35 |  | `testgevallen.testgevallen_in(bron)` zal per testmethode `test_*` in een klasse de sleutel `<Klasse>.<methode>` geven met de ids die de docstring vooraan noemt, voor de eerste dubbele punt, gescheiden door komma's. Methoden zonder ids, hulpmethoden en losse functies vallen erbuiten. | FE-9, FE-22 | test engineer |
| TE-36 |  | Na de set zal de echte aftekening in elk gevonden issue waarvan de tekst een regel `Eisen:` draagt, alleen bij een overgang `gh issue comment <N> --body <tekst>` aanroepen: rood als de vorige verloopregel ontbreekt of groen was, groen als de vorige niet groen was. De vorige verloopregel is de laatste comment met de kop `## Aftekening`, opgehaald met `--paginate`, onbewerkt en van een login met schrijfrechten (`collaborators/<login>/permission`). De tekst begint met `## Aftekening`, draagt `Uitslag: geslaagd` of `Uitslag: gefaald`, bij rood de eerste gefaalde controle met haar flowstap, een link met `/commit/<sha>` en de url van de pull request. Flowstappen: `testgevallen` de stap uit haar melding (1 of 5), `validate-docs`, `kopcontrole` en `unittest` `stap 5`. `--droog` en `--vingerafdruk` schrijven geen comment. | FE-27 | test engineer |
| TE-39 |  | `testgevallen.py --tegenlezing <rol> --oordeel <akkoord\|afgekeurd> --issue <N> --map <kopie>` zal de vingerafdruk zelf berekenen en `gh issue comment <N> --body` aanroepen met de regel `Tegenlezing eisen, <rol>: <oordeel> <hash>`. Een ander oordeel geeft een exitcode ongelijk aan 0 zonder comment. | FE-30 | test engineer |
| TE-40 |  | `testgevallen.py --akkoord --issue <N> --map <kopie>` zal de vingerafdruk zelf berekenen en alleen bij twee geldige tegenlezingen op die hash (TE-11, zonder eis van een goedkeuring) `gh issue comment <N> --body` aanroepen met de regel `Testgevallen goedgekeurd: <hash>`; anders eindigt het met exitcode 1, een melding met `tegenlezing` en zonder comment. | FE-30 | test engineer |
| TE-41 |  | De hook zal een eigen regel `Tegenlezing eisen, ...` of `Testgevallen goedgekeurd: ...` weigeren (code 2) in de tekst van `gh issue comment` en `gh issue edit` (ook via `--body-file`) en van een GitHub-MCP-aanroep. Bij elke `gh api`-aanroep, los van het pad en ook bij `graphql`, weigert zij elke veldwaarde (`-f`, `-F`, `--raw-field`, `--field`, `--input`) waarin `Tegenlezing eisen, <rol>: <oordeel> <hash>` of `Testgevallen goedgekeurd: <hash>` voorkomt, ook midden in de tekst. De reden noemt `testgevallen.py`. De commando's `testgevallen.py --tegenlezing` en `--akkoord`, een gewone comment en een vermelding midden in een zin bij `gh issue comment` gaan door. | FE-31 | test engineer |
| TE-42 |  | De hook zal het commando binnen `bash -c`, `sh -c` en `eval` beoordelen, ook genest, en het geheel weigeren (code 2) wanneer het ingesloten commando geweigerd zou worden; een onschuldig ingesloten commando gaat door. | FE-32 | test engineer |
| TE-43 |  | `testgevallen.criteria_uit(issuetekst) -> list[str]` zal per genummerd punt onder `## Acceptatiecriteria` in de issuetekst alleen de eerste regel nemen, met `**`, `*` en backticks eruit en de witruimte samengevoegd. `testgevallen.py` zal die lijst op volgorde vergelijken met de `tekst` van `criteria` in het eisenbestand, na dezelfde bewerking. De volgende regels van een punt, zoals "Gegeven ...", tellen niet mee. Bij een verschil in aantal of tekst eindigt het met exitcode 1 en een melding met `#<N>` en `stap 1`. | FE-33 | test engineer |
| TE-44 |  | `.agents/hooks/commandopositie.py` zal `tokens_per_deelcommando(command) -> list[list[str]]` aanbieden: per deelcommando de tokens na shell-ontleding, met voorvoegsels als `VAR=waarde` erbij en zonder de inhoud van een heredoc. `.agents/hooks/githubtekst.py` zal `teksten_uit_commando(command, cwd) -> list[tuple[str, str]]` aanbieden voor de tekst van een gh-schrijfcommando. `aftekening-poort.py` gebruikt beide en ontleedt niet zelf met `shlex`; `kopcontrole-github.py` gebruikt `githubtekst`. | FE-19 | test engineer |

</details>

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
