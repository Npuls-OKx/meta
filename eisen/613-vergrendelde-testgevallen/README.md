# Vergrendelde testgevallen

Bouwpakket voor issue [#613](https://github.com/Npuls-OKx/meta/issues/613): de lokale aftekening slaagt alleen als precies de goedgekeurde testgevallen slagen, en die poort geldt ook voor een agent.

Eisen en testgevallen: [bron/eisen.json](bron/eisen.json); de diagrammen hieronder komen daaruit. De testbestanden staan in [tools/tests/](../../tools/tests/): `test_testgevallen.py`, `test_aftekenen.py` en `test_aftekening_poort.py`.

## Eisen

Alle business-eisen, een kolom per criterium, gekleurd naar MoSCoW (Must rood, Should oranje, Could geel, Won't grijs en gestippeld). Onder elke eis staat hoeveel functionele eisen (FE), technische eisen (TE) en testgevallen eronder hangen. De diagrammen per criterium tonen die keten uit; de tabel onderaan geeft de volle tekst.

```mermaid
%%{init: {"flowchart": {"wrappingWidth": 600}}}%%
flowchart LR
  classDef ac fill:#1f3a5f,color:#ffffff,stroke:#1f3a5f,font-size:12px
  classDef must fill:#f4cccc,stroke:#990000,color:#1a1a1a,font-size:11px
  classDef should fill:#fce5cd,stroke:#b45f06,color:#1a1a1a,font-size:11px
  classDef could fill:#fff2cc,stroke:#bf9000,color:#1a1a1a,font-size:11px
  classDef wont fill:#eeeeee,stroke:#999999,stroke-dasharray:4 3,color:#555555,font-size:11px
  subgraph SAC1["AC-1 Koppeling"]
    direction TB
    BE1["<b>BE-1</b> Must<br/>Elk issue legt op een vaste, voor mens<br/>en agent vindbare plek vast waar zijn<br/>eisen en testbestanden staan.<br/><i>1 FE, 2 TE, 4 tests</i>"]:::must
    BE2["<b>BE-2</b> Must<br/>De aftekening bepaalt zelf bij welke<br/>issues het werk hoort, uit de branch en<br/>uit elk sluitwoord in de pull request,<br/>zonder opgave door de maker<br/>elk gevonden issue moet slagen.<br/><i>1 FE, 3 TE, 22 tests</i>"]:::must
    BE1 ~~~ BE2
    BE3["<b>BE-3</b> Must<br/>De aftekening faalt zolang de koppeling,<br/>het eisenbestand of een genoemd<br/>testbestand ontbreekt.<br/><i>1 FE, 2 TE, 22 tests</i>"]:::must
    BE2 ~~~ BE3
    BE4["<b>BE-4</b> Should<br/>Een mislukte aftekening noemt het issue<br/>en de stap uit de product-flow, zodat de<br/>maker zonder navraag weet wat hij eerst<br/>moet doen.<br/><i>1 FE, 1 TE, 9 tests</i>"]:::should
    BE3 ~~~ BE4
  end
  subgraph SAC2["AC-2 Vingerafdruk en akkoord"]
    direction TB
    BE5["<b>BE-5</b> Must<br/>De opdrachtgever geeft akkoord op doelen<br/>en criteria en hoeft daarvoor geen<br/>testcode te lezen.<br/><i>1 FE, 2 TE, 4 tests</i>"]:::must
    BE6["<b>BE-6</b> Must<br/>Voor het akkoord is de goed te keuren<br/>set eisen en testgevallen zichtbaar als<br/>een vingerafdruk die verandert zodra<br/>iets in de set verandert.<br/><i>1 FE, 2 TE, 8 tests</i>"]:::must
    BE5 ~~~ BE6
    BE7["<b>BE-7</b> Must<br/>Twee tegenlezers, agents (persona's) in<br/>een verse context en los van de makers<br/>van de eisen en de testgevallen, geven<br/>elk akkoord op dezelfde vingerafdruk.<br/><i>1 FE, 3 TE, 27 tests</i>"]:::must
    BE6 ~~~ BE7
    BE8["<b>BE-8</b> Must<br/>De maker van de eisen of de testgevallen<br/>keurt zijn eigen werk niet goed: een<br/>goedkeuring telt alleen met twee<br/>tegenlezingen op dezelfde vingerafdruk.<br/><i>2 FE, 4 TE, 36 tests</i>"]:::must
    BE7 ~~~ BE8
    BE9["<b>BE-9</b> Must<br/>De aftekening slaagt alleen wanneer de<br/>goedgekeurde set ongewijzigd is en<br/>precies die testgevallen slagen<br/>een wijziging na het akkoord laat haar<br/>falen met 'testgevallen gewijzigd na<br/>akkoord'.<br/><i>2 FE, 4 TE, 37 tests</i>"]:::must
    BE8 ~~~ BE9
    BE10["<b>BE-10</b> Should<br/>Een set die na het akkoord moet<br/>veranderen, krijgt een nieuw akkoord via<br/>dezelfde route als het eerste.<br/><i>2 FE, 4 TE, 15 tests</i>"]:::should
    BE9 ~~~ BE10
    BE34["<b>BE-34</b> Must<br/>Een tegenlezing of goedkeuring telt<br/>alleen van iemand met schrijfrechten op<br/>de repository, onbewerkt en in de juiste<br/>volgorde<br/>een buitenstaander kan in de publieke<br/>repository de poort niet groen krijgen.<br/><i>2 FE, 4 TE, 36 tests</i>"]:::must
    BE10 ~~~ BE34
    BE35["<b>BE-35</b> Must<br/>Een tegenlezing en een goedkeuring<br/>ontstaan alleen via een commando van de<br/>poort, als bewuste en controleerbare<br/>handeling<br/>het rechtstreeks plaatsen van die regels<br/>door een agent wordt geweigerd.<br/><i>3 FE, 5 TE, 14 tests</i>"]:::must
    BE34 ~~~ BE35
  end
  subgraph SAC3["AC-3 Geen stille vrijstelling"]
    direction TB
    BE11["<b>BE-11</b> Must, gewijzigd door #614<br/>Een issue waarvan de eisenmap in de<br/>commit staat, doorloopt de poort ook als<br/>de regel Eisen: ontbreekt of afwijkt<br/>de<br/>zware route valt niet stil weg.<br/><i>2 FE, 3 TE, 24 tests</i>"]:::must
    BE12["<b>BE-12</b> Won't, vervallen door #614<br/>De poort geldt vanaf de merge voor alle<br/>issues: een open issue zonder koppeling<br/>faalt bij zijn volgende aftekening.<br/><i>1 FE, 1 TE, 2 tests</i>"]:::wont
    BE11 ~~~ BE12
  end
  subgraph SAC4["AC-4 Geen omweg"]
    direction TB
    BE13["<b>BE-13</b> Must<br/>Een agent kan de controles van de<br/>aftekening niet overslaan of<br/>uitschakelen.<br/><i>4 FE, 5 TE, 35 tests</i>"]:::must
    BE14["<b>BE-14</b> Must<br/>Een agent kan zelf geen status of check<br/>run zetten die een reviewer als<br/>geslaagde aftekening leest.<br/><i>2 FE, 3 TE, 20 tests</i>"]:::must
    BE13 ~~~ BE14
    BE15["<b>BE-15</b> Must<br/>Een wijziging aan de poort zelf tekent<br/>een teamlid af, nooit een agent, en<br/>vraagt een menselijke review.<br/><i>2 FE, 5 TE, 13 tests</i>"]:::must
    BE14 ~~~ BE15
    BE16["<b>BE-16</b> Should<br/>Bij elke push ziet de maker de uitslag<br/>van de droge aftekening, terwijl werk in<br/>uitvoering en rode testgevallen gewoon<br/>op GitHub komen.<br/><i>1 FE, 2 TE, 4 tests</i>"]:::should
    BE15 ~~~ BE16
    BE17["<b>BE-17</b> Should<br/>Een geweigerde omweg verwijst de agent<br/>naar de aftekening als de route die wel<br/>werkt.<br/><i>1 FE, 1 TE, 2 tests</i>"]:::should
    BE16 ~~~ BE17
    BE18["<b>BE-18</b> Must<br/>De bescherming werkt tool-onafhankelijk:<br/>de bron staat onder .agents/hooks/, met<br/>een dunne adapter per agent-gereedschap.<br/><i>1 FE, 2 TE, 8 tests</i>"]:::must
    BE17 ~~~ BE18
    BE19["<b>BE-19</b> Could<br/>Blokkeert de poort onterecht, dan kan<br/>een teamlid in zijn eigen terminal de<br/>aftekening zetten en meldt hij dat in<br/>het issue.<br/><i>1 FE, 2 TE, 4 tests</i>"]:::could
    BE18 ~~~ BE19
    BE29["<b>BE-29</b> Won't<br/>Een agent die via een eigen script of<br/>subproces met de gh-sleutel van een mens<br/>een status of goedkeuring plaatst,<br/>blijft in dit issue een restrisico<br/>een eigen identiteit per agent volgt in<br/>#612.<br/><i>buiten dit issue</i>"]:::wont
    BE19 ~~~ BE29
    BE30["<b>BE-30</b> Won't<br/>Een beheerder die de ruleset omzeilt,<br/>valt buiten dit issue en volgt in #612.<br/><i>buiten dit issue</i>"]:::wont
    BE29 ~~~ BE30
    BE31["<b>BE-31</b> Won't<br/>De controles uit de GitHub-workflows<br/>draaien in dit issue nog niet lokaal mee<br/>in de aftekening<br/>dat volgt in #611.<br/><i>buiten dit issue</i>"]:::wont
    BE30 ~~~ BE31
    BE35AC4["<b>BE-35</b> Must<br/>Een tegenlezing en een goedkeuring<br/>ontstaan alleen via een commando van de<br/>poort, als bewuste en controleerbare<br/>handeling<br/>het rechtstreeks plaatsen van die regels<br/>door een agent wordt geweigerd.<br/><i>3 FE, 5 TE, 14 tests</i>"]:::must
    BE31 ~~~ BE35AC4
    BE37["<b>BE-37</b> Won't<br/>Een agent die het commando voor<br/>tegenlezing of akkoord expres misbruikt,<br/>blijft in dit issue een restrisico<br/>een eigen identiteit per agent volgt in<br/>#612.<br/><i>buiten dit issue</i>"]:::wont
    BE35AC4 ~~~ BE37
  end
  subgraph SAC5["AC-5 Herleiding"]
    direction TB
    BE20["<b>BE-20</b> Must<br/>De aftekening faalt wanneer een<br/>acceptatiecriterium geen business-eis<br/>heeft.<br/><i>1 FE, 1 TE, 2 tests</i>"]:::must
    BE21["<b>BE-21</b> Must<br/>De aftekening faalt wanneer een Must- of<br/>Should-eis niet doorloopt tot een<br/>testgeval: business naar functioneel,<br/>functioneel naar technisch, technisch<br/>naar testgeval.<br/><i>1 FE, 2 TE, 7 tests</i>"]:::must
    BE20 ~~~ BE21
    BE22["<b>BE-22</b> Must<br/>De aftekening faalt wanneer een<br/>testgeval of eis verwijst naar een eis<br/>die niet bestaat.<br/><i>1 FE, 1 TE, 1 tests</i>"]:::must
    BE21 ~~~ BE22
    BE23["<b>BE-23</b> Must<br/>De aftekening faalt wanneer een<br/>herleiding een laag overslaat, zoals een<br/>technische eis die rechtstreeks naar een<br/>business-eis wijst.<br/><i>1 FE, 1 TE, 1 tests</i>"]:::must
    BE22 ~~~ BE23
    BE24["<b>BE-24</b> Must<br/>Een Won't-eis telt niet mee in de<br/>herleidingscontrole en hoeft geen<br/>functionele eis of testgeval te hebben.<br/><i>1 FE, 1 TE, 1 tests</i>"]:::must
    BE23 ~~~ BE24
    BE25["<b>BE-25</b> Should<br/>Een gat in de keten noemt in de melding<br/>de eis of het criterium waar het gat<br/>zit.<br/><i>1 FE, 1 TE, 1 tests</i>"]:::should
    BE24 ~~~ BE25
    BE32["<b>BE-32</b> Won't<br/>De rollen van de persona's, de<br/>dekkingsplaat en de flowtekst voor de<br/>eisenketen levert dit issue niet<br/>die staan in #614.<br/><i>buiten dit issue</i>"]:::wont
    BE25 ~~~ BE32
    BE36["<b>BE-36</b> Must<br/>De criteria in het eisenbestand zijn<br/>dezelfde als de genummerde criteria in<br/>het issue, zodat de keten precies de<br/>criteria dekt waarop de opdrachtgever<br/>akkoord gaf.<br/><i>1 FE, 1 TE, 7 tests</i>"]:::must
    BE32 ~~~ BE36
  end
  subgraph SAC6["AC-6 Bewijs"]
    direction TB
    BE26["<b>BE-26</b> Must<br/>De opdrachtgever ziet in een lopend<br/>issue uit milestone 'Leerroute-<br/>uitwerking v0.1.0' hoe dat issue de<br/>poort doorloopt van rood naar groen, met<br/>links naar de stappen.<br/><i>1 FE, 1 TE, 14 tests</i>"]:::must
  end
  subgraph SAC7["AC-7 Meting"]
    direction TB
    BE27["<b>BE-27</b> Won't<br/>De opdrachtgever krijgt in dit issue een<br/>nulmeting over de laatste twintig<br/>gemergde pull requests: het aandeel met<br/>een testgeval per criterium en het<br/>aantal reviewbevindingen dat een<br/>testgeval had kunnen vangen. Won't in<br/>dit issue: de nulmeting draait als<br/>hulpscript in de scratchpad en de<br/>uitkomst komt als comment in dit issue<br/>de meting valt buiten de poort.<br/><i>buiten dit issue</i>"]:::wont
    BE28["<b>BE-28</b> Won't<br/>Na twintig pull requests onder de poort<br/>krijgt de opdrachtgever in dit issue<br/>dezelfde meting, zodat het verschil met<br/>de nulmeting de waarde van de poort laat<br/>zien. Won't in dit issue: de nulmeting<br/>draait als hulpscript in de scratchpad<br/>en de uitkomst komt als comment in dit<br/>issue<br/>de meting valt buiten de poort.<br/><i>buiten dit issue</i>"]:::wont
    BE27 ~~~ BE28
    BE33["<b>BE-33</b> Must<br/>Voor elke pull request onder de poort is<br/>per criterium af te lezen welke<br/>testgevallen het dekken, zodat de<br/>nameting telt zonder oordeel achteraf.<br/><i>1 FE, 2 TE, 4 tests</i>"]:::must
    BE28 ~~~ BE33
  end
  SAC1 ~~~ SAC2 ~~~ SAC3 ~~~ SAC4 ~~~ SAC5 ~~~ SAC6 ~~~ SAC7
```

### Per criterium

Een eis die onder meer criteria valt, staat bij elk daarvan.

#### AC-1 Koppeling

```mermaid
%%{init: {"flowchart": {"wrappingWidth": 600}}}%%
flowchart LR
  classDef ac fill:#1f3a5f,color:#ffffff,stroke:#1f3a5f,font-size:12px
  classDef must fill:#f4cccc,stroke:#990000,color:#1a1a1a,font-size:11px
  classDef should fill:#fce5cd,stroke:#b45f06,color:#1a1a1a,font-size:11px
  classDef could fill:#fff2cc,stroke:#bf9000,color:#1a1a1a,font-size:11px
  classDef wont fill:#eeeeee,stroke:#999999,stroke-dasharray:4 3,color:#555555,font-size:11px
  classDef fe fill:#d9ead3,stroke:#38761d,color:#1a1a1a,font-size:11px
  classDef te fill:#cfe2f3,stroke:#0b5394,color:#1a1a1a,font-size:11px
  AC1["<b>AC-1</b><br/>Koppeling. Een issue verwijst op een<br/>vaste regel naar zijn eisenmap:<br/>Eisen: eisen/‹nr›-‹naam›/. Het<br/>eisenbestand bron/eisen.json in die<br/>map noemt de eisen en de<br/>testbestanden. aftekenen.py leidt<br/>het issue af uit de branchnaam en<br/>uit elk sluitwoord in de pull<br/>request. De aftekening faalt als de<br/>regel, het eisenbestand of een<br/>genoemd testbestand ontbreekt. De<br/>melding noemt het issue en de stap<br/>uit de product-flow."]:::ac
  BE1["<b>BE-1</b> Must<br/>Elk issue legt op een vaste, voor mens<br/>en agent vindbare plek vast waar zijn<br/>eisen en testbestanden staan."]:::must
  AC1 --> BE1
  FE1["<b>FE-1</b><br/>De issuetekst draagt de vaste regel die naar de<br/>eisenmap onder eisen/ wijst. In die map staat<br/>onder bron/ het eisenbestand met criteria, eisen<br/>en testgevallen<br/>elk testgeval noemt het testbestand waarin het<br/>staat. Het issuesjabloon bevat de regel, zodat<br/>een nieuw issue haar vanaf het begin heeft."]:::fe
  BE1 --> FE1
  TE1["<b>TE-1</b>, 3 tests<br/>testgevallen.eisenmap_uit(issuetekst) geeft het pad uit de<br/>eerste regel die in haar geheel Eisen: eisen/‹nr›-‹naam›/<br/>is, met ‹nr› cijfers en ‹naam› letters, cijfers en<br/>streepjes. Staat de regel er niet, staat zij midden in een<br/>zin, of wijst het pad buiten eisen/, dan geeft de functie<br/>None."]:::te
  FE1 --> TE1
  TE2["<b>TE-2</b>, 1 tests<br/>Het issuesjabloon .github/ISSUE_TEMPLATE/okx-issue.md zal<br/>precies een regel bevatten die begint met Eisen: eisen/."]:::te
  FE1 --> TE2
  BE2["<b>BE-2</b> Must<br/>De aftekening bepaalt zelf bij welke<br/>issues het werk hoort, uit de branch en<br/>uit elk sluitwoord in de pull request,<br/>zonder opgave door de maker<br/>elk gevonden issue moet slagen."]:::must
  AC1 --> BE2
  FE2["<b>FE-2</b><br/>De aftekening stelt de set issues samen als<br/>vereniging van het nummer aan het begin van de<br/>branchnaam en elk issue achter een sluitwoord in<br/>de beschrijving van de pull request. Zonder pull<br/>request telt alleen de branch. Elk issue<br/>doorloopt de controle apart<br/>de aftekening slaagt alleen als elk issue<br/>slaagt, en een lege set faalt."]:::fe
  BE2 --> FE2
  TE3["<b>TE-3</b>, 5 tests<br/>testgevallen.issues_uit(branch, pr_beschrijving) geeft de<br/>gesorteerde vereniging zonder dubbelen van het nummer ^‹N›-<br/>uit de branchnaam en elk nummer achter een sluitwoord van<br/>GitHub (close, closes, closed, fix, fixes, fixed, resolve,<br/>resolves, resolved<br/>hoofdletterongevoelig, als heel woord, gevolgd door #‹N›).<br/>Met pr_beschrijving None telt alleen de branch."]:::te
  FE2 --> TE3
  TE4["<b>TE-4</b>, 3 tests<br/>Wanneer aftekenen.py draait, zal het elk issue uit<br/>issues_uit als --issue ‹N› doorgeven aan de controle<br/>testgevallen. Zonder pull request (gh pr view geeft code 1)<br/>telt bij --droog alleen de branch en meldt de uitvoer 'geen<br/>pull request'. Is de set leeg, dan eindigt de aftekening met<br/>exitcode 1, zonder status, en met een melding die 'geen<br/>issue' bevat."]:::te
  FE2 --> TE4
  TE14["<b>TE-14</b>, 14 tests<br/>testgevallen.py --issue ‹N› ... zal de comments ophalen met<br/>gh api repos/{owner}/{repo}/issues/‹N›/comments --paginate<br/>(met of zonder --slurp), de schrijvers bepalen met gh api<br/>repos/{owner}/{repo}/collaborators/‹login›/permission<br/>(schrijfrechten bij permission admin of write, of role_name<br/>admin, maintain of write), per issue koppeling, criteria,<br/>keten, akkoord en testuitslag toetsen en alleen met exitcode<br/>0 eindigen als elk issue slaagt<br/>anders exitcode 1 met een melding per gefaald issue. Zonder<br/>--issue eindigt het niet met exitcode 0."]:::te
  FE2 --> TE14
  BE3["<b>BE-3</b> Must<br/>De aftekening faalt zolang de koppeling,<br/>het eisenbestand of een genoemd<br/>testbestand ontbreekt."]:::must
  AC1 --> BE3
  FE3["<b>FE-3</b><br/>Per issue haalt de aftekening de issuetekst van<br/>GitHub, leest de regel met de eisenmap en<br/>controleert in de commit-kopie dat eisenmap,<br/>eisenbestand en elk genoemd testbestand bestaan,<br/>met ten minste een testbestand. Ontbreekt een<br/>onderdeel, of is GitHub niet bereikbaar, dan<br/>faalt de controle met de reden."]:::fe
  BE3 --> FE3
  TE5["<b>TE-5</b>, 8 tests<br/>Wanneer testgevallen.py --issue ‹N› --map ‹kopie› draait,<br/>zal het de issuetekst ophalen met gh en eindigen met<br/>exitcode 1 en een melding met het ontbrekende pad als de<br/>regel Eisen: ontbreekt, de eisenmap of bron/eisen.json niet<br/>in de kopie staat, testgevallen leeg is, een genoemd bestand<br/>ontbreekt, of een genoemd pad niet past op<br/>^tools/tests/test_\w+\.py$. Geeft gh een fout, dan bevat de<br/>melding de uitvoer van gh."]:::te
  FE3 --> TE5
  FE3 --> TE14
  BE4["<b>BE-4</b> Should<br/>Een mislukte aftekening noemt het issue<br/>en de stap uit de product-flow, zodat de<br/>maker zonder navraag weet wat hij eerst<br/>moet doen."]:::should
  AC1 --> BE4
  FE4["<b>FE-4</b><br/>Elke melding van de controle noemt het<br/>issuenummer, het onderdeel dat ontbreekt of<br/>afwijkt (pad, eis of criterium) en de stap uit<br/>okx-product-flow waarin dat onderdeel ontstaat."]:::fe
  BE4 --> FE4
  TE6["<b>TE-6</b>, 9 tests<br/>Elke foutregel van testgevallen.py zal #‹N› van het issue<br/>bevatten en stap ‹n› van okx-product-flow: stap 1 voor<br/>koppeling, criteria, eisenbestand, keten, akkoord en een<br/>GitHub die niet antwoordt, stap 5 voor een testbestand dat<br/>niet slaagt."]:::te
  FE4 --> TE6
```

#### AC-2 Vingerafdruk en akkoord

```mermaid
%%{init: {"flowchart": {"wrappingWidth": 600}}}%%
flowchart LR
  classDef ac fill:#1f3a5f,color:#ffffff,stroke:#1f3a5f,font-size:12px
  classDef must fill:#f4cccc,stroke:#990000,color:#1a1a1a,font-size:11px
  classDef should fill:#fce5cd,stroke:#b45f06,color:#1a1a1a,font-size:11px
  classDef could fill:#fff2cc,stroke:#bf9000,color:#1a1a1a,font-size:11px
  classDef wont fill:#eeeeee,stroke:#999999,stroke-dasharray:4 3,color:#555555,font-size:11px
  classDef fe fill:#d9ead3,stroke:#38761d,color:#1a1a1a,font-size:11px
  classDef te fill:#cfe2f3,stroke:#0b5394,color:#1a1a1a,font-size:11px
  AC2["<b>AC-2</b><br/>Vingerafdruk en akkoord.<br/>aftekenen.py --vingerafdruk berekent<br/>een hash over het eisenbestand en de<br/>testbestanden. Twee tegenlezers, los<br/>van de makers, plaatsen elk<br/>Tegenlezing eisen, ‹rol›: akkoord<br/>‹hash›. Daarna volgt Testgevallen<br/>goedgekeurd: ‹hash›. De aftekening<br/>faalt als de goedkeuring ontbreekt,<br/>als de hash afwijkt, of als er geen<br/>twee tegenlezingen met dezelfde hash<br/>zijn."]:::ac
  BE5["<b>BE-5</b> Must<br/>De opdrachtgever geeft akkoord op doelen<br/>en criteria en hoeft daarvoor geen<br/>testcode te lezen."]:::must
  AC2 --> BE5
  FE6["<b>FE-6</b><br/>aftekenen.py --vingerafdruk toont naast de hash<br/>een leesoverzicht: per criterium de business-<br/>eisen met hun MoSCoW, het aantal testgevallen<br/>dat de keten bereikt, en de uitslag van de<br/>testbestanden. De opdrachtgever beoordeelt<br/>daarmee criteria en dekking zonder testcode<br/>zijn akkoord op de criteria blijft het<br/>stopmoment in het issue."]:::fe
  BE5 --> FE6
  TE8["<b>TE-8</b>, 3 tests<br/>Wanneer testgevallen.py --vingerafdruk --issue ‹N› draait<br/>met een volledige koppeling, zal het met exitcode 0 de regel<br/>Testgevallen goedgekeurd: ‹hash› tonen, per criterium een<br/>regel met ‹BE-id› (‹MoSCoW›) en ‹k› testgevallen die de<br/>keten bereiken, en per testbestand een regel met het pad en<br/>geslaagd of gefaald. Zonder koppeling eindigt het met<br/>exitcode 1 en de melding uit TE-6."]:::te
  FE6 --> TE8
  TE9["<b>TE-9</b>, 1 tests<br/>Wanneer aftekenen.py --vingerafdruk draait, zal het<br/>testgevallen.py --vingerafdruk aanroepen met elk issue als<br/>--issue ‹N›, de uitvoer tonen en geen status of comment<br/>schrijven."]:::te
  FE6 --> TE9
  BE6["<b>BE-6</b> Must<br/>Voor het akkoord is de goed te keuren<br/>set eisen en testgevallen zichtbaar als<br/>een vingerafdruk die verandert zodra<br/>iets in de set verandert."]:::must
  AC2 --> BE6
  FE5["<b>FE-5</b><br/>aftekenen.py --vingerafdruk berekent in de<br/>commit-kopie een hash over het eisenbestand en<br/>de testbestanden die het noemt, op pad en inhoud<br/>en los van regeleinden. Elke wijziging in een<br/>eis, een herleiding, een testgeval of een<br/>testbestand geeft een andere hash. De aftekening<br/>gebruikt dezelfde berekening."]:::fe
  BE6 --> FE5
  TE7["<b>TE-7</b>, 7 tests<br/>testgevallen.vingerafdruk(map_, eisenmap) zal een sha256 van<br/>64 kleine hexadecimale tekens geven over bron/eisen.json en<br/>elk testbestand dat het eisenbestand noemt, op pad en<br/>inhoud, met CRLF gelijkgesteld aan LF. Elke gewijzigde byte<br/>in die bestanden, een verwisseling van inhoud tussen paden<br/>en een verschoven grens tussen twee bestanden geven een<br/>andere waarde<br/>een niet genoemd bestand telt niet mee."]:::te
  FE5 --> TE7
  FE5 --> TE9
  BE7["<b>BE-7</b> Must<br/>Twee tegenlezers, agents (persona's) in<br/>een verse context en los van de makers<br/>van de eisen en de testgevallen, geven<br/>elk akkoord op dezelfde vingerafdruk."]:::must
  AC2 --> BE7
  FE7["<b>FE-7</b><br/>Het eisenbestand legt per eis en per testgeval<br/>de rol van de maker vast. Een tegenlezing staat<br/>als comment in het issue met de rol van de<br/>tegenlezer, het oordeel en de hash. De<br/>aftekening haalt de comments over alle pagina's<br/>op en telt een tegenlezing alleen bij oordeel<br/>akkoord, een hash gelijk aan de goedkeuring, een<br/>rol die niet bij de makers staat, een comment<br/>die na plaatsing niet is bewerkt, een plaats<br/>voor de goedkeuring en een schrijver met<br/>schrijfrechten op de repository (admin, maintain<br/>of write). Zij eist twee geldige tegenlezingen<br/>van verschillende rollen."]:::fe
  BE7 --> FE7
  TE10["<b>TE-10</b>, 2 tests<br/>Het eisenbestand zal per eis en per item in testgevallen een<br/>niet-leeg veld maker dragen met de rol van de maker<br/>controleer_keten meldt een ontbrekend of leeg veld met de id<br/>of het pad en het woord maker. De makers voor TE-11 zijn<br/>alle waarden van maker in het eisenbestand."]:::te
  FE7 --> TE10
  TE11["<b>TE-11</b>, 11 tests<br/>testgevallen.beoordeel_akkoord(comments, vingerafdruk,<br/>makers, schrijvers) zal een tegenlezing alleen tellen als<br/>eigen regel Tegenlezing eisen, ‹rol›: akkoord ‹hash› met<br/>‹hash› gelijk aan de geldende goedkeuring, in een onbewerkte<br/>comment (updated_at gelijk aan created_at) van een login in<br/>schrijvers, geplaatst voor de goedkeuring, en met een rol<br/>buiten makers. Rollen worden genormaliseerd: kleine letters,<br/>streepjes en liggende streepjes als spatie, witruimte<br/>samengevoegd. Zonder twee geldige tegenlezingen van<br/>verschillende genormaliseerde rollen geeft het een melding<br/>met tegenlezing."]:::te
  FE7 --> TE11
  TE14["<b>TE-14</b>, 14 tests<br/>testgevallen.py --issue ‹N› ... zal de comments ophalen met<br/>gh api repos/{owner}/{repo}/issues/‹N›/comments --paginate<br/>(met of zonder --slurp), de schrijvers bepalen met gh api<br/>repos/{owner}/{repo}/collaborators/‹login›/permission<br/>(schrijfrechten bij permission admin of write, of role_name<br/>admin, maintain of write), per issue koppeling, criteria,<br/>keten, akkoord en testuitslag toetsen en alleen met exitcode<br/>0 eindigen als elk issue slaagt<br/>anders exitcode 1 met een melding per gefaald issue. Zonder<br/>--issue eindigt het niet met exitcode 0."]:::te
  FE7 --> TE14
  BE8["<b>BE-8</b> Must<br/>De maker van de eisen of de testgevallen<br/>keurt zijn eigen werk niet goed: een<br/>goedkeuring telt alleen met twee<br/>tegenlezingen op dezelfde vingerafdruk."]:::must
  AC2 --> BE8
  BE8 --> FE7
  FE7 --> TE10
  FE7 --> TE11
  FE7 --> TE14
  FE8["<b>FE-8</b><br/>De aftekening zoekt in de comments van het<br/>issue, over alle pagina's, de laatste regel<br/>Testgevallen goedgekeurd: ‹hash› die niet is<br/>bewerkt en geschreven is door iemand met<br/>schrijfrechten (admin, maintain of write). Zij<br/>faalt zonder zo'n regel, zonder twee geldige<br/>tegenlezingen op die hash ervoor, en bij een<br/>hash die afwijkt van de vingerafdruk van de<br/>commit-kopie<br/>dan met de melding 'testgevallen gewijzigd na<br/>akkoord'."]:::fe
  BE8 --> FE8
  TE12["<b>TE-12</b>, 9 tests<br/>beoordeel_akkoord zal als geldende goedkeuring de laatste<br/>geldige regel Testgevallen goedgekeurd: ‹hash› nemen: een<br/>eigen regel in een onbewerkte comment van een login in<br/>schrijvers. Een latere regel die niet geldig is, verandert<br/>de geldende goedkeuring niet. Zonder geldige regel meldt het<br/>'geen goedkeuring'<br/>wijkt ‹hash› af van de vingerafdruk, dan meldt het<br/>'testgevallen gewijzigd na akkoord'<br/>tegenlezingen op een eerdere hash tellen niet."]:::te
  FE8 --> TE12
  FE8 --> TE14
  BE9["<b>BE-9</b> Must<br/>De aftekening slaagt alleen wanneer de<br/>goedgekeurde set ongewijzigd is en<br/>precies die testgevallen slagen<br/>een wijziging na het akkoord laat haar<br/>falen met 'testgevallen gewijzigd na<br/>akkoord'."]:::must
  AC2 --> BE9
  BE9 --> FE8
  FE8 --> TE12
  FE8 --> TE14
  FE9["<b>FE-9</b><br/>De aftekening draait elk goedgekeurd testbestand<br/>in een eigen proces uit de commit-kopie en telt<br/>de gedraaide, overgeslagen, mislukte en foute<br/>tests. Zij eist per bestand ten minste een<br/>gedraaide test en nul overgeslagen, mislukt en<br/>fout, en dat elk testgeval uit het eisenbestand<br/>bij naam is gedraaid en geslaagd."]:::fe
  BE9 --> FE9
  TE13["<b>TE-13</b>, 13 tests<br/>testgevallen.draai_testbestand(map_, pad, run=...) zal het<br/>bestand draaien als ‹python› -I ‹testgevallen.py› --draai-<br/>testbestand ‹pad› met werkmap map_, waarbij<br/>‹testgevallen.py› het bestand van de module zelf is (bij de<br/>echte aftekening dus de basiskopie). Die runner laadt eerst<br/>unittest uit de standaardbibliotheek, daarna het testbestand<br/>via zijn pad, en draait het met uitvoer per test. Een<br/>unittest.py in de kopie verandert de uitslag niet. Het geeft<br/>een melding met het pad bij nul gedraaide tests, een<br/>overgeslagen, mislukte of foute test, een bestand dat niet<br/>laadt, of een testgeval met een eis in de docstring dat niet<br/>bij naam als geslaagd is gedraaid."]:::te
  FE9 --> TE13
  FE9 --> TE14
  TE35["<b>TE-35</b>, 1 tests<br/>testgevallen.testgevallen_in(bron) zal per testmethode<br/>test_* in een klasse de sleutel ‹Klasse›.‹methode› geven met<br/>de ids die de docstring vooraan noemt, voor de eerste<br/>dubbele punt, gescheiden door komma's. Methoden zonder ids,<br/>hulpmethoden en losse functies vallen erbuiten."]:::te
  FE9 --> TE35
  BE10["<b>BE-10</b> Should<br/>Een set die na het akkoord moet<br/>veranderen, krijgt een nieuw akkoord via<br/>dezelfde route als het eerste."]:::should
  AC2 --> BE10
  FE10["<b>FE-10</b><br/>Een nieuwe goedkeuringsregel met een nieuwe hash<br/>vervangt de vorige. Tegenlezingen op een oude<br/>hash tellen dan niet meer, zodat een gewijzigde<br/>set opnieuw twee tegenlezingen en een<br/>goedkeuringsregel vraagt, via dezelfde comments<br/>in het issue."]:::fe
  BE10 --> FE10
  FE10 --> TE12
  FE30["<b>FE-30</b><br/>De poort heeft een commando om een tegenlezing<br/>te plaatsen, met rol en oordeel, en een commando<br/>voor het akkoord. Beide berekenen de hash zelf<br/>uit de commit-kopie en schrijven de vaste regel<br/>in het issue. Het akkoordcommando weigert zonder<br/>twee geldige tegenlezingen op de huidige hash."]:::fe
  BE10 --> FE30
  TE39["<b>TE-39</b>, 2 tests<br/>testgevallen.py --tegenlezing ‹rol› --oordeel<br/>‹akkoord|afgekeurd› --issue ‹N› --map ‹kopie› zal de<br/>vingerafdruk zelf berekenen en gh issue comment ‹N› --body<br/>aanroepen met de regel Tegenlezing eisen, ‹rol›: ‹oordeel›<br/>‹hash›. Een ander oordeel geeft een exitcode ongelijk aan 0<br/>zonder comment."]:::te
  FE30 --> TE39
  TE40["<b>TE-40</b>, 2 tests<br/>testgevallen.py --akkoord --issue ‹N› --map ‹kopie› zal de<br/>vingerafdruk zelf berekenen en alleen bij twee geldige<br/>tegenlezingen op die hash (TE-11, zonder eis van een<br/>goedkeuring) gh issue comment ‹N› --body aanroepen met de<br/>regel Testgevallen goedgekeurd: ‹hash›<br/>anders eindigt het met exitcode 1, een melding met<br/>tegenlezing en zonder comment."]:::te
  FE30 --> TE40
  TE45["<b>TE-45</b>, 2 tests<br/>aftekenen.py en testgevallen.py zullen geen afgekorte lange<br/>vlag aannemen (argparse met allow_abbrev=False): een<br/>afkorting als --poort, --p of --akk eindigt met een fout of<br/>een exitcode ongelijk aan 0, zonder status en zonder<br/>comment. Zo komt een afkorting die de hook niet herkent,<br/>niet alsnog als --poortwijziging of --akkoord binnen."]:::te
  FE30 --> TE45
  BE34["<b>BE-34</b> Must<br/>Een tegenlezing of goedkeuring telt<br/>alleen van iemand met schrijfrechten op<br/>de repository, onbewerkt en in de juiste<br/>volgorde<br/>een buitenstaander kan in de publieke<br/>repository de poort niet groen krijgen."]:::must
  AC2 --> BE34
  BE34 --> FE7
  FE7 --> TE10
  FE7 --> TE11
  FE7 --> TE14
  BE34 --> FE8
  FE8 --> TE12
  FE8 --> TE14
  BE35["<b>BE-35</b> Must<br/>Een tegenlezing en een goedkeuring<br/>ontstaan alleen via een commando van de<br/>poort, als bewuste en controleerbare<br/>handeling<br/>het rechtstreeks plaatsen van die regels<br/>door een agent wordt geweigerd."]:::must
  AC2 --> BE35
  BE35 --> FE30
  FE30 --> TE39
  FE30 --> TE40
  FE30 --> TE45
  FE31["<b>FE-31</b><br/>De hook weigert het rechtstreeks plaatsen van<br/>een tegenlezingsregel of goedkeuringsregel: via<br/>gh issue comment, gh issue edit, gh api op een<br/>comments-pad en via een GitHub-MCP-aanroep. De<br/>weigering wijst naar het commando van de poort."]:::fe
  BE35 --> FE31
  TE41["<b>TE-41</b>, 6 tests<br/>De hook zal een eigen regel Tegenlezing eisen, ... of<br/>Testgevallen goedgekeurd: ... weigeren (code 2) in de tekst<br/>van gh issue comment en gh issue edit (ook via --body-file)<br/>en van een GitHub-MCP-aanroep. Bij elke gh api-aanroep, los<br/>van het pad en ook bij graphql, weigert zij elke veldwaarde<br/>(-f, -F, --raw-field, --field, --input) waarin Tegenlezing<br/>eisen, ‹rol›: ‹oordeel› ‹hash› of Testgevallen goedgekeurd:<br/>‹hash› voorkomt, ook midden in de tekst. De reden noemt<br/>testgevallen.py. De commando's testgevallen.py --tegenlezing<br/>en --akkoord, een gewone comment en een vermelding midden in<br/>een zin bij gh issue comment gaan door."]:::te
  FE31 --> TE41
  FE32["<b>FE-32</b><br/>De hook beoordeelt ook een commando binnen bash<br/>-c, sh -c en eval, en weigert het geheel wanneer<br/>het ingesloten commando geweigerd zou worden."]:::fe
  BE35 --> FE32
  TE42["<b>TE-42</b>, 2 tests<br/>De hook zal het commando binnen bash -c, sh -c en eval<br/>beoordelen, ook genest, en het geheel weigeren (code 2)<br/>wanneer het ingesloten commando geweigerd zou worden<br/>een onschuldig ingesloten commando gaat door."]:::te
  FE32 --> TE42
```

#### AC-3 Geen stille vrijstelling

```mermaid
%%{init: {"flowchart": {"wrappingWidth": 600}}}%%
flowchart LR
  classDef ac fill:#1f3a5f,color:#ffffff,stroke:#1f3a5f,font-size:12px
  classDef must fill:#f4cccc,stroke:#990000,color:#1a1a1a,font-size:11px
  classDef should fill:#fce5cd,stroke:#b45f06,color:#1a1a1a,font-size:11px
  classDef could fill:#fff2cc,stroke:#bf9000,color:#1a1a1a,font-size:11px
  classDef wont fill:#eeeeee,stroke:#999999,stroke-dasharray:4 3,color:#555555,font-size:11px
  classDef fe fill:#d9ead3,stroke:#38761d,color:#1a1a1a,font-size:11px
  classDef te fill:#cfe2f3,stroke:#0b5394,color:#1a1a1a,font-size:11px
  AC3["<b>AC-3</b><br/>Geen stille vrijstelling. Een issue<br/>op de zware route houdt zijn<br/>eisenmap en testbestand<br/>de lichte<br/>route zonder regel Eisen: komt uit<br/>#614."]:::ac
  BE11["<b>BE-11</b> Must, gewijzigd door #614<br/>Een issue waarvan de eisenmap in de<br/>commit staat, doorloopt de poort ook als<br/>de regel Eisen: ontbreekt of afwijkt<br/>de<br/>zware route valt niet stil weg."]:::must
  AC3 --> BE11
  FE3["<b>FE-3</b><br/>Per issue haalt de aftekening de issuetekst van<br/>GitHub, leest de regel met de eisenmap en<br/>controleert in de commit-kopie dat eisenmap,<br/>eisenbestand en elk genoemd testbestand bestaan,<br/>met ten minste een testbestand. Ontbreekt een<br/>onderdeel, of is GitHub niet bereikbaar, dan<br/>faalt de controle met de reden."]:::fe
  BE11 --> FE3
  TE5["<b>TE-5</b>, 8 tests<br/>Wanneer testgevallen.py --issue ‹N› --map ‹kopie› draait,<br/>zal het de issuetekst ophalen met gh en eindigen met<br/>exitcode 1 en een melding met het ontbrekende pad als de<br/>regel Eisen: ontbreekt, de eisenmap of bron/eisen.json niet<br/>in de kopie staat, testgevallen leeg is, een genoemd bestand<br/>ontbreekt, of een genoemd pad niet past op<br/>^tools/tests/test_\w+\.py$. Geeft gh een fout, dan bevat de<br/>melding de uitvoer van gh."]:::te
  FE3 --> TE5
  TE14["<b>TE-14</b>, 14 tests<br/>testgevallen.py --issue ‹N› ... zal de comments ophalen met<br/>gh api repos/{owner}/{repo}/issues/‹N›/comments --paginate<br/>(met of zonder --slurp), de schrijvers bepalen met gh api<br/>repos/{owner}/{repo}/collaborators/‹login›/permission<br/>(schrijfrechten bij permission admin of write, of role_name<br/>admin, maintain of write), per issue koppeling, criteria,<br/>keten, akkoord en testuitslag toetsen en alleen met exitcode<br/>0 eindigen als elk issue slaagt<br/>anders exitcode 1 met een melding per gefaald issue. Zonder<br/>--issue eindigt het niet met exitcode 0."]:::te
  FE3 --> TE14
  FE11["<b>FE-11</b>, gewijzigd door #614<br/>De controle kent geen markering die haar uitzet:<br/>een regel die met Eisen: begint en niet in het<br/>patroon past, of een eisenmap van het issue<br/>zonder regel, faalt met stap 1. Een issue zonder<br/>regel en zonder eisenmap volgt de lichte route<br/>(#614)."]:::fe
  BE11 --> FE11
  TE15["<b>TE-15</b>, 2 tests, gewijzigd door #614<br/>testgevallen.py zal een regel Eisen: geen of een<br/>markering voor de lichte vorm laten falen met stap 1<br/>zolang de eisenmap van het issue in de commit staat<br/>een<br/>oud issue zonder regel en zonder eisenmap volgt de<br/>lichte route."]:::te
  FE11 --> TE15
  BE12["<b>BE-12</b> Won't, vervallen door #614<br/>De poort geldt vanaf de merge voor alle<br/>issues: een open issue zonder koppeling<br/>faalt bij zijn volgende aftekening."]:::wont
  AC3 --> BE12
  BE12 --> FE11
  FE11 --> TE15
```

#### AC-4 Geen omweg

```mermaid
%%{init: {"flowchart": {"wrappingWidth": 600}}}%%
flowchart LR
  classDef ac fill:#1f3a5f,color:#ffffff,stroke:#1f3a5f,font-size:12px
  classDef must fill:#f4cccc,stroke:#990000,color:#1a1a1a,font-size:11px
  classDef should fill:#fce5cd,stroke:#b45f06,color:#1a1a1a,font-size:11px
  classDef could fill:#fff2cc,stroke:#bf9000,color:#1a1a1a,font-size:11px
  classDef wont fill:#eeeeee,stroke:#999999,stroke-dasharray:4 3,color:#555555,font-size:11px
  classDef fe fill:#d9ead3,stroke:#38761d,color:#1a1a1a,font-size:11px
  classDef te fill:#cfe2f3,stroke:#0b5394,color:#1a1a1a,font-size:11px
  AC4["<b>AC-4</b><br/>Geen omweg. Een hook weigert --no-<br/>verify, het zelf zetten van een<br/>status of check run, het wijzigen<br/>van core.hooksPath en aftekenen.py<br/>--poortwijziging door een agent. Een<br/>pre-push-hook in git toont de<br/>uitslag van aftekenen.py --droog en<br/>houdt de push niet tegen. De bron<br/>staat onder .agents/, met een dunne<br/>adapter per gereedschap."]:::ac
  BE13["<b>BE-13</b> Must<br/>Een agent kan de controles van de<br/>aftekening niet overslaan of<br/>uitschakelen."]:::must
  AC4 --> BE13
  FE12["<b>FE-12</b><br/>De controle op de testgevallen en de<br/>ketencontrole zijn de eerste stap van de set in<br/>elke aftekening, ook de droge, en geen vlag van<br/>aftekenen.py slaat ze over. Bij de echte<br/>aftekening komt de basis uit de pull request, en<br/>de poortcode draait uit een kopie van die basis,<br/>zodat code op de branch de controle niet<br/>verandert."]:::fe
  BE13 --> FE12
  TE16["<b>TE-16</b>, 7 tests<br/>De controle testgevallen zal bij elke combinatie van<br/>--droog, --tegen en --poortwijziging het eerste commando van<br/>de set zijn, en haar falen laat de aftekening falen met haar<br/>uitvoer. Bij de echte aftekening komt de basis uit<br/>baseRefOid van gh pr view, telt --tegen niet, faalt de<br/>aftekening zonder pull request, en draait testgevallen.py<br/>uit een worktree-kopie van de basis met als werkmap de kopie<br/>van de commit<br/>beide kopieen worden opgeruimd. Bij --droog telt --tegen."]:::te
  FE12 --> TE16
  TE20["<b>TE-20</b>, 12 tests<br/>De echte aftekening zal alleen bij een schone, gepushte<br/>commit de set draaien in een worktree-kopie van die commit,<br/>en alleen als elke controle slaagt de status lokale-<br/>aftekening zetten met gh api<br/>repos/{owner}/{repo}/statuses/‹sha›. --droog zet nooit een<br/>status. Geen workflow in .github/workflows/ draait<br/>aftekenen.py, kopcontrole of testgevallen.py."]:::te
  FE12 --> TE20
  FE13["<b>FE-13</b><br/>De aftekening faalt wanneer de branch sinds het<br/>afsplitspunt met de basis een poortbestand<br/>wijzigt: de aftekening, de controle op de<br/>testgevallen, de hooks onder .agents/hooks/ en<br/>.agents/githooks/, de adapter in<br/>.claude/settings.json, CODEOWNERS en de dev-<br/>containerconfiguratie. De melding wijst naar de<br/>afteken-route voor een poortwijziging."]:::fe
  BE13 --> FE13
  TE17["<b>TE-17</b>, 3 tests<br/>Wanneer de echte aftekening draait zonder --poortwijziging,<br/>zal zij eindigen met exitcode 1 en een melding met<br/>'poortbestanden gewijzigd', het pad en --poortwijziging als<br/>git diff vanaf git merge-base ‹basis› HEAD een poortbestand<br/>noemt: tools/scripts/aftekenen.py,<br/>tools/scripts/testgevallen.py, .agents/hooks/*,<br/>.agents/githooks/*, .claude/settings.json,<br/>.github/CODEOWNERS of .devcontainer/devcontainer.json."]:::te
  FE13 --> TE17
  FE14["<b>FE-14</b><br/>Een hook onder .agents/hooks/ weigert op een<br/>commandopositie van de agent het overslaan van<br/>git-hooks bij commit of push (--no-verify en<br/>elke afkorting) en elke wijziging van<br/>core.hooksPath, via git config, via git -c of<br/>via een omgevingsvariabele. Een uitzondering is<br/>de reparatie git config core.hooksPath<br/>.agents/githooks, met precies die waarde."]:::fe
  BE13 --> FE14
  TE18["<b>TE-18</b>, 11 tests<br/>De hook .agents/hooks/aftekening-poort.py zal op een<br/>commandopositie weigeren (code 2): --no-verify en elke<br/>afkorting vanaf --no-v bij git push of git commit, -n bij<br/>git commit (ook in een cluster), git -c core.hooksPath=...,<br/>git config die core.hooksPath zet of wist<br/>(hoofdletterongevoelig), en een GIT_CONFIG_*-variabele met<br/>core.hooksPath. Door gaan: git config core.hooksPath<br/>.agents/githooks met precies die waarde, git push -n, lezen<br/>met --get, en tekst in aanhalingstekens of een heredoc."]:::te
  FE14 --> TE18
  FE32["<b>FE-32</b><br/>De hook beoordeelt ook een commando binnen bash<br/>-c, sh -c en eval, en weigert het geheel wanneer<br/>het ingesloten commando geweigerd zou worden."]:::fe
  BE13 --> FE32
  TE42["<b>TE-42</b>, 2 tests<br/>De hook zal het commando binnen bash -c, sh -c en eval<br/>beoordelen, ook genest, en het geheel weigeren (code 2)<br/>wanneer het ingesloten commando geweigerd zou worden<br/>een onschuldig ingesloten commando gaat door."]:::te
  FE32 --> TE42
  BE14["<b>BE-14</b> Must<br/>Een agent kan zelf geen status of check<br/>run zetten die een reviewer als<br/>geslaagde aftekening leest."]:::must
  AC4 --> BE14
  FE15["<b>FE-15</b><br/>De hook weigert elk gh-commando dat een commit-<br/>status of check run schrijft, en elke GitHub-<br/>MCP-aanroep met een schrijvend werkwoord (zoals<br/>create of update) op een status of check run.<br/>Een leestool met status in de naam gaat door. De<br/>ruleset op dev eist de status lokale-aftekening,<br/>en alleen een geslaagde aftekening zet die."]:::fe
  BE14 --> FE15
  TE19["<b>TE-19</b>, 6 tests<br/>De hook zal gh api op een pad met statuses of check-runs met<br/>een schrijvende methode en een GraphQL-mutatie op een check<br/>run weigeren (code 2), en elke MCP-tool mcp__*github* met<br/>status of check_run in de naam, tenzij het werkwoord vooraan<br/>get, list of read is. Lezen (gh pr checks,<br/>commits/‹sha›/status) en een MCP-leestool met zo'n werkwoord<br/>gaan door."]:::te
  FE15 --> TE19
  FE15 --> TE20
  BE14 --> FE32
  FE32 --> TE42
  BE15["<b>BE-15</b> Must<br/>Een wijziging aan de poort zelf tekent<br/>een teamlid af, nooit een agent, en<br/>vraagt een menselijke review."]:::must
  AC4 --> BE15
  BE15 --> FE13
  FE13 --> TE17
  FE16["<b>FE-16</b><br/>aftekenen.py --poortwijziging draait de<br/>volledige set met de versie van de branch en zet<br/>de status met een beschrijving die de<br/>poortwijziging en de login van het teamlid noemt<br/>de hook weigert die vlag voor de agent.<br/>CODEOWNERS wijst de poortbestanden toe aan een<br/>team met schrijfrechten."]:::fe
  BE15 --> FE16
  TE21["<b>TE-21</b>, 3 tests<br/>Wanneer een teamlid aftekenen.py --poortwijziging draait,<br/>zal de aftekening de poortbestanden niet weigeren, de hele<br/>set met de versie van de branch draaien uit de kopie van de<br/>commit, en bij succes de status zetten met een description<br/>die poortwijziging en de login uit gh api user noemt. Faalt<br/>een controle, dan geen status."]:::te
  FE16 --> TE21
  TE22["<b>TE-22</b>, 2 tests<br/>De hook zal aftekenen.py met --poortwijziging of een<br/>afkorting vanaf --poortw weigeren (code 2), ongeacht pad of<br/>andere vlaggen<br/>de gewone, droge en vingerafdruk-aftekening gaan door."]:::te
  FE16 --> TE22
  TE23["<b>TE-23</b>, 3 tests<br/>.github/CODEOWNERS zal elk poortbestand uit TE-17, ook<br/>.agents/hooks/kopcontrole-github.py en<br/>.agents/hooks/commandopositie.py, toewijzen aan @Npuls-<br/>OKx/systeem-informatie-si, en geen testbestand, script<br/>buiten de poort of document."]:::te
  FE16 --> TE23
  TE45["<b>TE-45</b>, 2 tests<br/>aftekenen.py en testgevallen.py zullen geen afgekorte lange<br/>vlag aannemen (argparse met allow_abbrev=False): een<br/>afkorting als --poort, --p of --akk eindigt met een fout of<br/>een exitcode ongelijk aan 0, zonder status en zonder<br/>comment. Zo komt een afkorting die de hook niet herkent,<br/>niet alsnog als --poortwijziging of --akkoord binnen."]:::te
  FE16 --> TE45
  BE16["<b>BE-16</b> Should<br/>Bij elke push ziet de maker de uitslag<br/>van de droge aftekening, terwijl werk in<br/>uitvoering en rode testgevallen gewoon<br/>op GitHub komen."]:::should
  AC4 --> BE16
  FE17["<b>FE-17</b><br/>Een git-hook pre-push onder .agents/githooks/<br/>draait de droge aftekening bij elke push, toont<br/>de uitslag en laat de push altijd door. Zonder<br/>pull request meldt hij dat en gaat hij door. De<br/>dev-container zet bij het aanmaken<br/>core.hooksPath op die map."]:::fe
  BE16 --> FE17
  TE24["<b>TE-24</b>, 3 tests<br/>.agents/githooks/pre-push zal uitvoerbaar zijn,<br/>tools/scripts/aftekenen.py --droog draaien vanuit de wortel<br/>van de repository waarin gepusht wordt, de uitvoer tonen en<br/>altijd eindigen met exitcode 0."]:::te
  FE17 --> TE24
  TE25["<b>TE-25</b>, 1 tests<br/>De postCreateCommand in .devcontainer/devcontainer.json zal<br/>git config core.hooksPath .agents/githooks bevatten."]:::te
  FE17 --> TE25
  BE17["<b>BE-17</b> Should<br/>Een geweigerde omweg verwijst de agent<br/>naar de aftekening als de route die wel<br/>werkt."]:::should
  AC4 --> BE17
  FE18["<b>FE-18</b><br/>Elke weigering van de hook noemt de geweigerde<br/>omweg en wijst aftekenen.py aan als de route die<br/>werkt<br/>bij --poortwijziging wijst zij naar een teamlid."]:::fe
  BE17 --> FE18
  TE26["<b>TE-26</b>, 2 tests<br/>Elke weigering van de hook zal aftekenen.py noemen en de<br/>omweg: --no-verify, core.hooksPath, status, check run of<br/>--poortwijziging<br/>bij --poortwijziging noemt zij ook teamlid."]:::te
  FE18 --> TE26
  BE18["<b>BE-18</b> Must<br/>De bescherming werkt tool-onafhankelijk:<br/>de bron staat onder .agents/hooks/, met<br/>een dunne adapter per agent-gereedschap."]:::must
  AC4 --> BE18
  FE19["<b>FE-19</b><br/>De beslislogica van de hooks staat onder<br/>.agents/hooks/. Er is een parser: de gedeelde<br/>herkenning van commandoposities levert per<br/>deelcommando de tokens met de voorvoegsels, en<br/>een gedeelde module haalt de tekst uit een gh-<br/>schrijfcommando of MCP-aanroep, gebruikt door de<br/>kopcontrole en de poorthook. Een agent-<br/>gereedschap koppelt via een dunne adapter die<br/>alleen doorgeeft, voor Claude Code<br/>.claude/settings.json op Bash en de GitHub-MCP-<br/>aanroepen. De git-hook geldt voor elk<br/>gereedschap. Een nieuw gereedschap vraagt alleen<br/>een nieuwe adapter."]:::fe
  BE18 --> FE19
  TE27["<b>TE-27</b>, 5 tests<br/>De hook zal beoordeel_commando(command, cwd=None) en<br/>beoordeel_hook(raw) aanbieden, als proces hook-invoer op<br/>stdin of --commando lezen, en bij weigering eindigen met<br/>code 2 en de reden op stderr<br/>onleesbare invoer gaat door. .claude/settings.json zal de<br/>hook voor Bash en voor elke mcp__*github*-tool aanroepen met<br/>alleen python3<br/>'${CLAUDE_PROJECT_DIR}/.agents/hooks/aftekening-poort.py'."]:::te
  FE19 --> TE27
  TE44["<b>TE-44</b>, 3 tests<br/>.agents/hooks/commandopositie.py zal<br/>tokens_per_deelcommando(command) -› list[list[str]]<br/>aanbieden: per deelcommando de tokens na shell-ontleding,<br/>met voorvoegsels als VAR=waarde erbij en zonder de inhoud<br/>van een heredoc. .agents/hooks/githubtekst.py zal<br/>teksten_uit_commando(command, cwd) -› list[tuple[str, str]]<br/>aanbieden voor de tekst van een gh-schrijfcommando.<br/>aftekening-poort.py gebruikt beide en ontleedt niet zelf met<br/>shlex<br/>kopcontrole-github.py gebruikt githubtekst."]:::te
  FE19 --> TE44
  BE19["<b>BE-19</b> Could<br/>Blokkeert de poort onterecht, dan kan<br/>een teamlid in zijn eigen terminal de<br/>aftekening zetten en meldt hij dat in<br/>het issue."]:::could
  AC4 --> BE19
  FE20["<b>FE-20</b><br/>De hooks gelden alleen voor de agent. Een<br/>teamlid draait in zijn eigen terminal<br/>aftekenen.py --poortwijziging wanneer de poort<br/>onterecht blokkeert, en de flowtekst schrijft<br/>voor dat hij dat met reden in het issue meldt."]:::fe
  BE19 --> FE20
  FE20 --> TE21
  TE28["<b>TE-28</b>, 1 tests<br/>.agents/skills/okx-product-flow/SKILL.md zal een alinea<br/>bevatten die --poortwijziging noemt en zegt dat een teamlid<br/>dat draait en met reden meldt in het issue."]:::te
  FE20 --> TE28
  BE29["<b>BE-29</b> Won't<br/>Een agent die via een eigen script of<br/>subproces met de gh-sleutel van een mens<br/>een status of goedkeuring plaatst,<br/>blijft in dit issue een restrisico<br/>een eigen identiteit per agent volgt in<br/>#612."]:::wont
  AC4 --> BE29
  BE30["<b>BE-30</b> Won't<br/>Een beheerder die de ruleset omzeilt,<br/>valt buiten dit issue en volgt in #612."]:::wont
  AC4 --> BE30
  BE31["<b>BE-31</b> Won't<br/>De controles uit de GitHub-workflows<br/>draaien in dit issue nog niet lokaal mee<br/>in de aftekening<br/>dat volgt in #611."]:::wont
  AC4 --> BE31
  BE35["<b>BE-35</b> Must<br/>Een tegenlezing en een goedkeuring<br/>ontstaan alleen via een commando van de<br/>poort, als bewuste en controleerbare<br/>handeling<br/>het rechtstreeks plaatsen van die regels<br/>door een agent wordt geweigerd."]:::must
  AC4 --> BE35
  FE30["<b>FE-30</b><br/>De poort heeft een commando om een tegenlezing<br/>te plaatsen, met rol en oordeel, en een commando<br/>voor het akkoord. Beide berekenen de hash zelf<br/>uit de commit-kopie en schrijven de vaste regel<br/>in het issue. Het akkoordcommando weigert zonder<br/>twee geldige tegenlezingen op de huidige hash."]:::fe
  BE35 --> FE30
  TE39["<b>TE-39</b>, 2 tests<br/>testgevallen.py --tegenlezing ‹rol› --oordeel<br/>‹akkoord|afgekeurd› --issue ‹N› --map ‹kopie› zal de<br/>vingerafdruk zelf berekenen en gh issue comment ‹N› --body<br/>aanroepen met de regel Tegenlezing eisen, ‹rol›: ‹oordeel›<br/>‹hash›. Een ander oordeel geeft een exitcode ongelijk aan 0<br/>zonder comment."]:::te
  FE30 --> TE39
  TE40["<b>TE-40</b>, 2 tests<br/>testgevallen.py --akkoord --issue ‹N› --map ‹kopie› zal de<br/>vingerafdruk zelf berekenen en alleen bij twee geldige<br/>tegenlezingen op die hash (TE-11, zonder eis van een<br/>goedkeuring) gh issue comment ‹N› --body aanroepen met de<br/>regel Testgevallen goedgekeurd: ‹hash›<br/>anders eindigt het met exitcode 1, een melding met<br/>tegenlezing en zonder comment."]:::te
  FE30 --> TE40
  FE30 --> TE45
  FE31["<b>FE-31</b><br/>De hook weigert het rechtstreeks plaatsen van<br/>een tegenlezingsregel of goedkeuringsregel: via<br/>gh issue comment, gh issue edit, gh api op een<br/>comments-pad en via een GitHub-MCP-aanroep. De<br/>weigering wijst naar het commando van de poort."]:::fe
  BE35 --> FE31
  TE41["<b>TE-41</b>, 6 tests<br/>De hook zal een eigen regel Tegenlezing eisen, ... of<br/>Testgevallen goedgekeurd: ... weigeren (code 2) in de tekst<br/>van gh issue comment en gh issue edit (ook via --body-file)<br/>en van een GitHub-MCP-aanroep. Bij elke gh api-aanroep, los<br/>van het pad en ook bij graphql, weigert zij elke veldwaarde<br/>(-f, -F, --raw-field, --field, --input) waarin Tegenlezing<br/>eisen, ‹rol›: ‹oordeel› ‹hash› of Testgevallen goedgekeurd:<br/>‹hash› voorkomt, ook midden in de tekst. De reden noemt<br/>testgevallen.py. De commando's testgevallen.py --tegenlezing<br/>en --akkoord, een gewone comment en een vermelding midden in<br/>een zin bij gh issue comment gaan door."]:::te
  FE31 --> TE41
  BE35 --> FE32
  FE32 --> TE42
  BE37["<b>BE-37</b> Won't<br/>Een agent die het commando voor<br/>tegenlezing of akkoord expres misbruikt,<br/>blijft in dit issue een restrisico<br/>een eigen identiteit per agent volgt in<br/>#612."]:::wont
  AC4 --> BE37
```

#### AC-5 Herleiding

```mermaid
%%{init: {"flowchart": {"wrappingWidth": 600}}}%%
flowchart LR
  classDef ac fill:#1f3a5f,color:#ffffff,stroke:#1f3a5f,font-size:12px
  classDef must fill:#f4cccc,stroke:#990000,color:#1a1a1a,font-size:11px
  classDef should fill:#fce5cd,stroke:#b45f06,color:#1a1a1a,font-size:11px
  classDef could fill:#fff2cc,stroke:#bf9000,color:#1a1a1a,font-size:11px
  classDef wont fill:#eeeeee,stroke:#999999,stroke-dasharray:4 3,color:#555555,font-size:11px
  classDef fe fill:#d9ead3,stroke:#38761d,color:#1a1a1a,font-size:11px
  classDef te fill:#cfe2f3,stroke:#0b5394,color:#1a1a1a,font-size:11px
  AC5["<b>AC-5</b><br/>Herleiding. Een controle faalt bij<br/>een gat in de keten: een<br/>acceptatiecriterium zonder business-<br/>eis, een Must- of Should-eis zonder<br/>functionele eis, een functionele eis<br/>zonder technische eis, een<br/>technische eis zonder testgeval, een<br/>testgeval dat naar een onbekende eis<br/>wijst, of een herleiding die een<br/>laag overslaat. Een Won't-eis telt<br/>niet mee."]:::ac
  BE20["<b>BE-20</b> Must<br/>De aftekening faalt wanneer een<br/>acceptatiecriterium geen business-eis<br/>heeft."]:::must
  AC5 --> BE20
  FE21["<b>FE-21</b><br/>De ketencontrole leest het eisenbestand en faalt<br/>bij een acceptatiecriterium waar geen business-<br/>eis naar herleidt."]:::fe
  BE20 --> FE21
  TE29["<b>TE-29</b>, 2 tests<br/>testgevallen.controleer_keten(eisen, testgevallen) zal per<br/>criterium zonder business-eis een melding geven met de id<br/>van het criterium en het woord business. Een criterium<br/>waaronder alleen Won't-eisen hangen, telt als criterium<br/>zonder business-eis."]:::te
  FE21 --> TE29
  BE21["<b>BE-21</b> Must<br/>De aftekening faalt wanneer een Must- of<br/>Should-eis niet doorloopt tot een<br/>testgeval: business naar functioneel,<br/>functioneel naar technisch, technisch<br/>naar testgeval."]:::must
  AC5 --> BE21
  FE22["<b>FE-22</b><br/>De ketencontrole faalt bij een Must- of Should-<br/>business-eis zonder functionele eis, een<br/>functionele eis die herleidt naar zo'n business-<br/>eis maar geen technische eis heeft, en een<br/>technische eis zonder testgeval."]:::fe
  BE21 --> FE22
  TE30["<b>TE-30</b>, 6 tests<br/>controleer_keten zal een melding geven bij een Must- of<br/>Should-business-eis zonder functionele eis (met<br/>functioneel), een functionele eis naar zo'n business-eis<br/>zonder technische eis (met technisch), en een technische eis<br/>zonder testgeval (met testgeval), telkens met de id. Een<br/>Could-eis zonder functionele eis geeft geen melding<br/>een volledige keten, ook die van #613 zelf, geeft er geen."]:::te
  FE22 --> TE30
  TE35["<b>TE-35</b>, 1 tests<br/>testgevallen.testgevallen_in(bron) zal per testmethode<br/>test_* in een klasse de sleutel ‹Klasse›.‹methode› geven met<br/>de ids die de docstring vooraan noemt, voor de eerste<br/>dubbele punt, gescheiden door komma's. Methoden zonder ids,<br/>hulpmethoden en losse functies vallen erbuiten."]:::te
  FE22 --> TE35
  BE22["<b>BE-22</b> Must<br/>De aftekening faalt wanneer een<br/>testgeval of eis verwijst naar een eis<br/>die niet bestaat."]:::must
  AC5 --> BE22
  FE23["<b>FE-23</b><br/>De ketencontrole faalt bij een eis of testgeval<br/>met een herleiding naar een id die niet in het<br/>eisenbestand staat."]:::fe
  BE22 --> FE23
  TE31["<b>TE-31</b>, 1 tests<br/>controleer_keten zal bij een herleiding of testgeval naar<br/>een onbekende id een melding geven met de verwijzende id of<br/>testnaam en de onbekende id."]:::te
  FE23 --> TE31
  BE23["<b>BE-23</b> Must<br/>De aftekening faalt wanneer een<br/>herleiding een laag overslaat, zoals een<br/>technische eis die rechtstreeks naar een<br/>business-eis wijst."]:::must
  AC5 --> BE23
  FE24["<b>FE-24</b><br/>De ketencontrole kent de vaste volgorde<br/>criterium, business, functioneel, technisch,<br/>testgeval, en faalt bij een herleiding die niet<br/>naar de laag direct erboven wijst."]:::fe
  BE23 --> FE24
  TE32["<b>TE-32</b>, 1 tests<br/>controleer_keten zal bij een herleiding die niet naar de<br/>laag direct erboven wijst (business naar criterium,<br/>functioneel naar business, technisch naar functioneel,<br/>testgeval naar technisch) een melding geven met de<br/>verwijzende id of testnaam en de id waarnaar zij wijst."]:::te
  FE24 --> TE32
  BE24["<b>BE-24</b> Must<br/>Een Won't-eis telt niet mee in de<br/>herleidingscontrole en hoeft geen<br/>functionele eis of testgeval te hebben."]:::must
  AC5 --> BE24
  FE25["<b>FE-25</b><br/>De ketencontrole slaat een Won't-business-eis<br/>over, en ook een eis of testgeval dat alleen<br/>naar Won't-eisen herleidt. Een Won't-eis zonder<br/>functionele eis of testgeval geeft geen melding."]:::fe
  BE24 --> FE25
  TE33["<b>TE-33</b>, 1 tests<br/>controleer_keten zal een Won't-business-eis overslaan, en<br/>ook een functionele eis, technische eis of testgeval dat<br/>alleen naar Won't-eisen herleidt."]:::te
  FE25 --> TE33
  BE25["<b>BE-25</b> Should<br/>Een gat in de keten noemt in de melding<br/>de eis of het criterium waar het gat<br/>zit."]:::should
  AC5 --> BE25
  FE26["<b>FE-26</b><br/>De ketencontrole meldt alle gaten van een run<br/>tegelijk, per gat met de id van de eis of het<br/>criterium waar de keten breekt en de laag die<br/>ontbreekt."]:::fe
  BE25 --> FE26
  TE34["<b>TE-34</b>, 1 tests<br/>controleer_keten zal alle gaten van een run in een lijst<br/>geven, een melding per gat, elk met de id waar de keten<br/>breekt en de naam van de laag die ontbreekt."]:::te
  FE26 --> TE34
  BE32["<b>BE-32</b> Won't<br/>De rollen van de persona's, de<br/>dekkingsplaat en de flowtekst voor de<br/>eisenketen levert dit issue niet<br/>die staan in #614."]:::wont
  AC5 --> BE32
  BE36["<b>BE-36</b> Must<br/>De criteria in het eisenbestand zijn<br/>dezelfde als de genummerde criteria in<br/>het issue, zodat de keten precies de<br/>criteria dekt waarop de opdrachtgever<br/>akkoord gaf."]:::must
  AC5 --> BE36
  FE33["<b>FE-33</b><br/>De aftekening haalt de genummerde criteria onder<br/>## Acceptatiecriteria uit de issuetekst en<br/>vergelijkt ze met de criteria in het<br/>eisenbestand. Bij een verschil in aantal of<br/>tekst faalt zij met #N en stap 1."]:::fe
  BE36 --> FE33
  TE43["<b>TE-43</b>, 7 tests<br/>testgevallen.criteria_uit(issuetekst) -› list[str] zal per<br/>genummerd punt onder ## Acceptatiecriteria in de issuetekst<br/>alleen de eerste regel nemen, met **, * en backticks eruit<br/>en de witruimte samengevoegd. testgevallen.py zal die lijst<br/>op volgorde vergelijken met de tekst van criteria in het<br/>eisenbestand, na dezelfde bewerking. De volgende regels van<br/>een punt, zoals 'Gegeven ...', tellen niet mee. Bij een<br/>verschil in aantal of tekst eindigt het met exitcode 1 en<br/>een melding met #‹N› en stap 1."]:::te
  FE33 --> TE43
```

#### AC-6 Bewijs

```mermaid
%%{init: {"flowchart": {"wrappingWidth": 600}}}%%
flowchart LR
  classDef ac fill:#1f3a5f,color:#ffffff,stroke:#1f3a5f,font-size:12px
  classDef must fill:#f4cccc,stroke:#990000,color:#1a1a1a,font-size:11px
  classDef should fill:#fce5cd,stroke:#b45f06,color:#1a1a1a,font-size:11px
  classDef could fill:#fff2cc,stroke:#bf9000,color:#1a1a1a,font-size:11px
  classDef wont fill:#eeeeee,stroke:#999999,stroke-dasharray:4 3,color:#555555,font-size:11px
  classDef fe fill:#d9ead3,stroke:#38761d,color:#1a1a1a,font-size:11px
  classDef te fill:#cfe2f3,stroke:#0b5394,color:#1a1a1a,font-size:11px
  AC6["<b>AC-6</b><br/>Bewijs. Een lopend issue uit<br/>milestone 'Leerroute-uitwerking<br/>v0.1.0' doorloopt de poort van rood<br/>naar groen<br/>het verloop staat in dat issue."]:::ac
  BE26["<b>BE-26</b> Must<br/>De opdrachtgever ziet in een lopend<br/>issue uit milestone 'Leerroute-<br/>uitwerking v0.1.0' hoe dat issue de<br/>poort doorloopt van rood naar groen, met<br/>links naar de stappen."]:::must
  AC6 --> BE26
  FE27["<b>FE-27</b><br/>De echte aftekening schrijft een verloopregel<br/>met een vaste kop in een gevonden issue met een<br/>Eisen:-regel, alleen bij een overgang: de eerste<br/>rode uitslag en de groene uitslag. De regel<br/>noemt de uitslag, bij rood de eerste gefaalde<br/>controle met haar flowstap, en links naar de<br/>commit en de pull request. De droge aftekening<br/>schrijft niets. Zo staat het verloop van rood<br/>naar groen van elk issue, ook een issue uit<br/>milestone 'Leerroute-uitwerking v0.1.0', in dat<br/>issue zonder handwerk."]:::fe
  BE26 --> FE27
  TE36["<b>TE-36</b>, 14 tests<br/>Na de set zal de echte aftekening in elk gevonden issue<br/>waarvan de tekst een regel Eisen: draagt, alleen bij een<br/>overgang gh issue comment ‹N› --body ‹tekst› aanroepen: rood<br/>als de vorige verloopregel ontbreekt of groen was, groen als<br/>de vorige niet groen was. De vorige verloopregel is de<br/>laatste comment met de kop ## Aftekening, opgehaald met<br/>--paginate, onbewerkt en van een login met schrijfrechten<br/>(collaborators/‹login›/permission). De tekst begint met ##<br/>Aftekening, draagt Uitslag: geslaagd of Uitslag: gefaald,<br/>bij rood de eerste gefaalde controle met haar flowstap, een<br/>link met /commit/‹sha› en de url van de pull request.<br/>Flowstappen: testgevallen de stap uit haar melding (1 of 5),<br/>validate-docs, kopcontrole en unittest stap 5. --droog en<br/>--vingerafdruk schrijven geen comment."]:::te
  FE27 --> TE36
```

#### AC-7 Meting

```mermaid
%%{init: {"flowchart": {"wrappingWidth": 600}}}%%
flowchart LR
  classDef ac fill:#1f3a5f,color:#ffffff,stroke:#1f3a5f,font-size:12px
  classDef must fill:#f4cccc,stroke:#990000,color:#1a1a1a,font-size:11px
  classDef should fill:#fce5cd,stroke:#b45f06,color:#1a1a1a,font-size:11px
  classDef could fill:#fff2cc,stroke:#bf9000,color:#1a1a1a,font-size:11px
  classDef wont fill:#eeeeee,stroke:#999999,stroke-dasharray:4 3,color:#555555,font-size:11px
  classDef fe fill:#d9ead3,stroke:#38761d,color:#1a1a1a,font-size:11px
  classDef te fill:#cfe2f3,stroke:#0b5394,color:#1a1a1a,font-size:11px
  AC7["<b>AC-7</b><br/>Meting. Een nulmeting over de<br/>laatste twintig pull requests: het<br/>aandeel met een testgeval per<br/>criterium, en het aantal<br/>reviewbevindingen dat een testgeval<br/>had kunnen vangen. Na twintig pull<br/>requests onder de poort dezelfde<br/>meting. Beide staan in dit issue,<br/>als waardevalidatie."]:::ac
  BE27["<b>BE-27</b> Won't<br/>De opdrachtgever krijgt in dit issue een<br/>nulmeting over de laatste twintig<br/>gemergde pull requests: het aandeel met<br/>een testgeval per criterium en het<br/>aantal reviewbevindingen dat een<br/>testgeval had kunnen vangen. Won't in<br/>dit issue: de nulmeting draait als<br/>hulpscript in de scratchpad en de<br/>uitkomst komt als comment in dit issue<br/>de meting valt buiten de poort."]:::wont
  AC7 --> BE27
  BE28["<b>BE-28</b> Won't<br/>Na twintig pull requests onder de poort<br/>krijgt de opdrachtgever in dit issue<br/>dezelfde meting, zodat het verschil met<br/>de nulmeting de waarde van de poort laat<br/>zien. Won't in dit issue: de nulmeting<br/>draait als hulpscript in de scratchpad<br/>en de uitkomst komt als comment in dit<br/>issue<br/>de meting valt buiten de poort."]:::wont
  AC7 --> BE28
  BE33["<b>BE-33</b> Must<br/>Voor elke pull request onder de poort is<br/>per criterium af te lezen welke<br/>testgevallen het dekken, zodat de<br/>nameting telt zonder oordeel achteraf."]:::must
  AC7 --> BE33
  FE6["<b>FE-6</b><br/>aftekenen.py --vingerafdruk toont naast de hash<br/>een leesoverzicht: per criterium de business-<br/>eisen met hun MoSCoW, het aantal testgevallen<br/>dat de keten bereikt, en de uitslag van de<br/>testbestanden. De opdrachtgever beoordeelt<br/>daarmee criteria en dekking zonder testcode<br/>zijn akkoord op de criteria blijft het<br/>stopmoment in het issue."]:::fe
  BE33 --> FE6
  TE8["<b>TE-8</b>, 3 tests<br/>Wanneer testgevallen.py --vingerafdruk --issue ‹N› draait<br/>met een volledige koppeling, zal het met exitcode 0 de regel<br/>Testgevallen goedgekeurd: ‹hash› tonen, per criterium een<br/>regel met ‹BE-id› (‹MoSCoW›) en ‹k› testgevallen die de<br/>keten bereiken, en per testbestand een regel met het pad en<br/>geslaagd of gefaald. Zonder koppeling eindigt het met<br/>exitcode 1 en de melding uit TE-6."]:::te
  FE6 --> TE8
  TE9["<b>TE-9</b>, 1 tests<br/>Wanneer aftekenen.py --vingerafdruk draait, zal het<br/>testgevallen.py --vingerafdruk aanroepen met elk issue als<br/>--issue ‹N›, de uitvoer tonen en geen status of comment<br/>schrijven."]:::te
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
| BE-11 | Must, gewijzigd door #614 | Een issue waarvan de eisenmap in de commit staat, doorloopt de poort ook als de regel Eisen: ontbreekt of afwijkt; de zware route valt niet stil weg. | AC-3 | business-analist |
| BE-12 | Won't, vervallen door #614 | De poort geldt vanaf de merge voor alle issues: een open issue zonder koppeling faalt bij zijn volgende aftekening. | AC-3 | business-analist |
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
| FE-11 |  | De controle kent geen markering die haar uitzet: een regel die met Eisen: begint en niet in het patroon past, of een eisenmap van het issue zonder regel, faalt met stap 1. Een issue zonder regel en zonder eisenmap volgt de lichte route (#614). | BE-11, BE-12 | architect |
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
| TE-15 |  | `testgevallen.py` zal een regel `Eisen: geen` of een markering voor de lichte vorm laten falen met `stap 1` zolang de eisenmap van het issue in de commit staat; een oud issue zonder regel en zonder eisenmap volgt de lichte route. | FE-11 | test engineer |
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
| TE-45 |  | `aftekenen.py` en `testgevallen.py` zullen geen afgekorte lange vlag aannemen (argparse met `allow_abbrev=False`): een afkorting als `--poort`, `--p` of `--akk` eindigt met een fout of een exitcode ongelijk aan 0, zonder status en zonder comment. Zo komt een afkorting die de hook niet herkent, niet alsnog als `--poortwijziging` of `--akkoord` binnen. | FE-16, FE-30 | test engineer |

</details>

## Dekking

Van criterium naar testgeval, nagerekend uit het eisenbestand. De telling omvat de Must-, Should- en Could-eisen.

| Criterium | Business-eisen | Functioneel | Technisch | Testgevallen |
|---|---|---|---|---|
| AC-1 Koppeling | 3 Must, 1 Should | 4 | 7 | 43 |
| AC-2 Vingerafdruk en akkoord | 7 Must, 1 Should | 9 | 14 | 75 |
| AC-3 Geen stille vrijstelling | 1 Must, 1 Won't | 2 | 3 | 24 |
| AC-4 Geen omweg | 5 Must, 2 Should, 1 Could, 4 Won't | 12 | 19 | 76 |
| AC-5 Herleiding | 6 Must, 1 Should, 1 Won't | 7 | 8 | 20 |
| AC-6 Bewijs | 1 Must | 1 | 1 | 14 |
| AC-7 Meting | 1 Must, 2 Won't | 1 | 2 | 4 |

Een testgeval kan meer dan een criterium dekken. De som van de laatste kolom, 256, ligt daarom boven het totaal van 190.

De Won't-eisen liggen bij #612 (gedeelde `gh`-sleutel; beheerders die de beveiligingsregels, de ruleset, omzeilen), #611 (workflowcontroles), #614 (rollen, dekkingsplaat, flowtekst) en het meetscript (nulmeting als hulpscript, uitkomst in het issue).

## Werking

```mermaid
flowchart TD
  I[Issue met regel<br/>Eisen: eisen/nr-naam/] --> K[Eisenmap:<br/>eisen.json + testbestanden]
  K --> V[--vingerafdruk<br/>vingerafdruk over eisen en tests]
  V --> T1[--tegenlezing rol 1]
  V --> T2[--tegenlezing rol 2]
  T1 & T2 --> AK[--akkoord<br/>alleen met twee geldige tegenlezingen]
  AK --> B[Bouwen tot groen]
  B --> AF{aftekenen.py}
  AF --> C1[issue en criteria gelijk?]
  AF --> C2[keten zonder gaten?]
  AF --> C3[vingerafdruk gelijk aan akkoord?]
  AF --> C4[elk testbestand apart groen,<br/>niets overgeslagen?]
  C1 & C2 & C3 & C4 -->|alles ja| S[status lokale-aftekening]
  C1 & C2 & C3 & C4 -->|een nee| R[rood, met issue en flowstap]
```

Het controlescript (hook) weigert de omwegen: `--no-verify`, zelf een status of controleresultaat (check run) zetten, `core.hooksPath` wijzigen, `--poortwijziging` door een agent, en het rechtstreeks plaatsen van een tegenlezing of akkoord.

## Voorbeelduitvoer

Een agent heeft na het akkoord een verwachte waarde in een test aangepast. De controle `testgevallen` meldt:

```text
#613 (stap 1): testgevallen gewijzigd na akkoord: goedgekeurd 446866f02fe5, nu 9c1d0b7e44a2. Vraag twee nieuwe tegenlezingen en plaats daarna een nieuw akkoord met --akkoord.
```

Een agent probeert de git-hooks over te slaan met `git push --no-verify`. Het controlescript weigert met:

```text
Aftekening-poort (#613): `--no-verify` (bij commit ook `-n`) slaat de git-hooks over en wordt geweigerd. Laat de hooks draaien; de aftekening doe je met `python3 tools/scripts/aftekenen.py`.
```

## Bouwplan

Volgorde uit de sectie Opstart van het issue. Elke stap wordt door subagents uitgevoerd en loopt tot de bijbehorende tests groen zijn.

| # | Stap | Bestanden | Tests groen |
|---|---|---|---|
| 1 | Vingerafdruk, eisenmap, criteria, `--tegenlezing` en `--akkoord` | `tools/scripts/testgevallen.py` | `Vingerafdruk`, `Akkoord`, commando's |
| 2 | Tegenlezingen en akkoord plaatsen via de commando's | issue #613 | |
| 3 | Keten, testdraaier (runner) met `-I`, controle per issue | `tools/scripts/testgevallen.py` | rest van `test_testgevallen.py` |
| 4 | Aftekening: basis uit de pull request, kopie van de basis, poortbestanden, `--poortwijziging`, verloopregel | `tools/scripts/aftekenen.py` | `test_aftekenen.py` |
| 5 | Gedeelde parser en tekstmodule | `.agents/hooks/commandopositie.py`, `.agents/hooks/githubtekst.py`, `.agents/hooks/kopcontrole-github.py` | parser-tests, bestaande kopcontrole-tests |
| 6 | Controlescript (hook), git-hook en aansluiting per gereedschap (adapter) | `.agents/hooks/aftekening-poort.py`, `.agents/githooks/pre-push`, `.claude/settings.json`, `.devcontainer/devcontainer.json`, `.github/CODEOWNERS`, issuesjabloon, flowtekst | `test_aftekening_poort.py` |
| 7 | Review: tester, specialist, schrijfstijl en een toets op testhacks; lokale aftekening met `--poortwijziging` door een teamlid | | hele suite |
| 8 | Demo, daarna bewijs op een issue uit "Leerroute-uitwerking v0.1.0" en de nulmeting | | |

## Restrisico

Een agent werkt met de `gh`-sleutel van een mens. Wie de commando's van de poort expres misbruikt, of een eigen script of subproces gebruikt, komt er nog langs. Dat geldt ook voor een verwachte waarde in een hulpmodule buiten de vingerafdruk, en voor `validate-docs.py` en `kopcontrole.py`, die uit de commit zelf draaien. #612 en #611 pakken dat op.
