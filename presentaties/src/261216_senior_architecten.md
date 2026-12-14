---
theme: default
title: "OKx in de middenlaag"
info: "Deck voor de senior architecten van Leren Zonder Drempels: hoe OKx sectorkader en implementatie verbindt, met welke producten, langs welke route en met welke werkwijze."
author: Niek Derksen
colorSchema: light
highlighter: shiki
lineNumbers: false
drawings:
  persist: false
  enabled: false
transition: slide-left
mdc: true
fonts:
  provider: none
---

<!-- 1. TITEL -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide1.PNG);"></div>

<div style="position: absolute; inset: 0; display: flex; flex-direction: column; justify-content: center; align-items: center; text-align: center; padding: 2rem 4rem; z-index: 1;">
  <h1 style="font-size: 2.8rem; line-height: 1.15; margin-bottom: 0.5rem; color: var(--np-ink);">Van sectorkader tot koppelvlak</h1>
  <div style="font-size: 1.35rem; font-weight: 600; color: var(--np-orange); margin-bottom: 0.9rem;">OKx verbindt de middenlaag</div>
  <div style="font-size: 0.95rem; color: var(--np-mid-gray);">senior architecten &middot; Leren Zonder Drempels &middot; 16 december 2026</div>
  <div style="display: flex; gap: 0.5rem; margin-top: 1.6rem; font-size: 0.82rem; font-weight: 700;">
    <div style="display: flex; align-items: center; gap: 0.35rem; padding: 0.3rem 0.8rem; border: 1px dashed var(--np-mid-gray); border-radius: 999px; color: var(--np-dark-gray); background: white;"><carbon-earth />sector</div>
    <div style="display: flex; align-items: center; gap: 0.35rem; padding: 0.3rem 0.8rem; border-radius: 999px; color: white; background: #874B83;"><carbon-data-structured />domein</div>
    <div style="display: flex; align-items: center; gap: 0.35rem; padding: 0.3rem 0.8rem; border-radius: 999px; color: white; background: #2D5B8A;"><carbon-flow-connection />solution</div>
    <div style="display: flex; align-items: center; gap: 0.35rem; padding: 0.3rem 0.8rem; border: 1px dashed var(--np-mid-gray); border-radius: 999px; color: var(--np-dark-gray); background: white;"><carbon-tool-box />implementatie</div>
  </div>
</div>

<!--
Kernzin: OKx verbindt de middenlaag
Sleutelwoorden: middenlaag, senior architecten, Leren Zonder Drempels
### Pitch
Welkom. De vraag die op tafel ligt is hoe sector, domein, solution en implementatie met elkaar verbinden, en wat er gebeurt als het midden ontbreekt. OKx werkt precies in dat midden. In acht slides laten we zien wat daar ligt, hoe het ontstaat en welke rol OKx breder kan spelen. Aan het eind vragen we twee besluiten.
### Inhoud
Sessie met de senior architecten van de pijler Leren Zonder Drempels op 16 december 2026. De projectleider brengt de pitch, Niek de inhoud. De vier laagchips volgen de sectorketen: sector is laag 4, domein en solution samen vormen de middenlaag in laag 6, implementatie is laag 7. De middenlaag is gekleurd, de lagen erboven en eronder gestippeld: daar werken andere partijen.
Bron: https://github.com/Npuls-OKx/meta/issues/620
Bron: project/sectorketen-viewpoint.md
Herkomst: nieuw, titel voor de senior architecten
-->

---

<!-- 2. INHOUDSOPGAVE -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<div class="fill">

# Opbouw

<div style="display: flex; flex-direction: column; gap: 0.7rem; margin-top: 0.8rem; max-width: 640px; font-size: 1.15rem; font-weight: 600; color: var(--np-ink);">
  <div style="display: flex; align-items: center; gap: 0.9rem;"><span class="np-num">1</span><carbon-layers style="font-size: 1.6rem; color: var(--np-blue);" />Producten per laag</div>
  <div style="display: flex; align-items: center; gap: 0.9rem;"><span class="np-num">2</span><carbon-flow style="font-size: 1.6rem; color: var(--np-blue);" />Route naar koppelvlakspecificatie</div>
  <div style="display: flex; align-items: center; gap: 0.9rem;"><span class="np-num">3</span><carbon-network-3 style="font-size: 1.6rem; color: var(--np-blue);" />Brede werking</div>
  <div style="display: flex; align-items: center; gap: 0.9rem;"><span class="np-num">4</span><carbon-machine-learning-model style="font-size: 1.6rem; color: var(--np-blue);" />Werkwijze met agents</div>
  <div style="display: flex; align-items: center; gap: 0.9rem;"><span class="np-num" style="background: var(--np-orange);">5</span><carbon-task-approved style="font-size: 1.6rem; color: var(--np-orange);" />Gevraagd besluit</div>
</div>

<div class="np-bottomline" style="margin-top: 1.4rem; max-width: 640px;">Vijf stappen naar een besluit van de senior architecten</div>

</div>

<!--
Kernzin: Vijf stappen naar een besluit van de senior architecten
Sleutelwoorden: producten per laag, route, brede werking, werkwijze, besluit
### Pitch
Na de vraag zelf lopen we in vijf stappen naar een besluit. Eerst welke producten OKx in de middenlaag legt, dan de route waarlangs ze ontstaan. Daarna de hypothese dat hetzelfde informatiemodel breder werkt dan OKx, en de werkwijze waarmee een klein team dit tempo haalt. We sluiten af met twee vragen waar een ja of nee op past.
### Inhoud
De opbouw volgt de verhaallijn uit het bouwpakket van het deck: context, lagen, route, brede werking, werkwijze en vraag. Elke slide draagt een kernzin onderaan; de onderbouwing en de bronnen staan in de notitie.
Bron: eisen/620-deck-senior-architecten/README.md
Herkomst: nieuw, opbouw van dit deck
-->

---

<!-- 3. CONTEXT -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<div class="fill">

# Vraag van de Verbinder Architectuur

<div style="display: grid; grid-template-columns: 1.35fr 1fr; gap: 1.4rem; align-items: center; margin-top: 0.4rem;">
<div style="display: flex; flex-direction: column; gap: 0.45rem; font-size: 0.95rem;">
  <div style="display: flex; align-items: center; gap: 0.6rem; margin-left: 0px; padding: 0.4rem 0.8rem; border: 1px dashed var(--np-mid-gray); border-radius: 10px; background: white;"><span class="np-num" style="background: var(--np-mid-gray);">1</span><carbon-earth style="font-size: 1.4rem; color: var(--np-mid-gray);" /><strong>sector</strong><span class="muted">laag 4 &middot; MORA</span></div>
  <div style="border: 2px solid var(--np-orange); border-radius: 12px; padding: 0.45rem 0.5rem; background: #FFF6F0; display: flex; flex-direction: column; gap: 0.4rem;">
    <div style="font-size: 0.74rem; font-weight: 700; letter-spacing: 0.08em; text-transform: uppercase; color: var(--np-orange); margin-left: 40px;">middenlaag</div>
    <div style="display: flex; align-items: center; gap: 0.6rem; margin-left: 40px; padding: 0.4rem 0.8rem; border-radius: 10px; background: white; border-top: 4px solid #874B83;"><span class="np-num" style="background: #874B83;">2</span><carbon-data-structured style="font-size: 1.4rem; color: #874B83;" /><strong>domein</strong><span class="muted">laag 6 &middot; begrippen, informatie</span></div>
    <div style="display: flex; align-items: center; gap: 0.6rem; margin-left: 80px; padding: 0.4rem 0.8rem; border-radius: 10px; background: white; border-top: 4px solid #2D5B8A;"><span class="np-num" style="background: #2D5B8A;">3</span><carbon-flow-connection style="font-size: 1.4rem; color: #2D5B8A;" /><strong>solution</strong><span class="muted">laag 6 &middot; koppelvlakken</span></div>
  </div>
  <div style="display: flex; align-items: center; gap: 0.6rem; margin-left: 120px; padding: 0.4rem 0.8rem; border: 1px dashed var(--np-mid-gray); border-radius: 10px; background: white;"><span class="np-num" style="background: var(--np-mid-gray);">4</span><carbon-tool-box style="font-size: 1.4rem; color: var(--np-mid-gray);" /><strong>implementatie</strong><span class="muted">laag 7 &middot; leveranciers</span></div>
</div>
<div style="display: flex; flex-direction: column; gap: 0.8rem;">
  <div class="np-card accent-blue" style="padding: 0.6rem 0.9rem; font-size: 0.9rem;">
    <div style="display: flex; align-items: center; gap: 0.5rem; margin-bottom: 0.3rem;"><carbon-help style="font-size: 1.5rem; color: var(--np-blue);" /><strong>Verbinder Architectuur</strong></div>
    <div>vier lagen verbinden</div>
    <div>rol van de middenlaag</div>
  </div>
  <div class="np-card accent-pink" style="padding: 0.6rem 0.9rem; font-size: 0.9rem;">
    <div style="display: flex; align-items: center; gap: 0.5rem; margin-bottom: 0.3rem;"><carbon-warning-alt style="font-size: 1.5rem; color: var(--np-pink);" /><strong>Risico</strong></div>
    <div>elke implementatie vult de middenlaag zelf in</div>
    <div>maatwerk per koppeling</div>
  </div>
</div>
</div>

<div class="np-bottomline">De middenlaag verbindt sectorkader en implementatie</div>

</div>

<!--
Kernzin: De middenlaag verbindt sectorkader en implementatie
Sleutelwoorden: Verbinder Architectuur, middenlaag, implementatie, maatwerk
### Pitch
De Verbinder Architectuur van Npuls stelde ons een scherpe vraag: hoe verbinden sector, domein, solution en implementatie, en wat gebeurt er als de laag daartussen ontbreekt. Ons antwoord: dan vult elke leverancier en elke instelling die laag zelf in, en krijg je maatwerk per koppeling. De middenlaag is de plek waar die afspraken een keer gemaakt worden, voor iedereen.
### Inhoud
De vier lagen liggen op de sectorketen. Sector is laag 4, met MORA en MOSA. Domein en solution vormen samen de middenlaag in laag 6, de solutionarchitectuur. Implementatie is laag 7, waar leveranciers en instellingen bouwen.
De splitsing van laag 6 in domein en solution volgt de vlakken van de product breakdown: domeinarchitectuur beschrijft het onderwijsdomein zelf, solutionarchitectuur hoe OKx de uitwisseling oplost.
Het risico in steekwoorden: zonder gedeelde middenlaag maakt elke implementatie eigen keuzes voor begrippen en berichten, en ontstaat per koppeling maatwerk dat niet overdraagbaar is.
Bron: project/sectorketen-viewpoint.md
Bron: architecture/product-breakdown/README.md
Herkomst: nieuw, vraag van de Verbinder Architectuur
-->

---

<!-- 4. LAGEN -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<div class="fill" style="padding: 1.4rem 2.2rem;">

# Producten per laag

<div style="display: grid; grid-template-columns: 1fr 210px; gap: 1rem; align-items: start; margin-top: 0.2rem;">
<div>

```mermaid {theme: 'base', scale: 0.62, themeVariables: {fontSize: '15px', fontFamily: 'inherit', primaryTextColor: '#1B1B2F', lineColor: '#9AA3AF'}}
%%{init: {'flowchart': {'nodeSpacing': 10, 'rankSpacing': 26, 'padding': 6, 'wrappingWidth': 400, 'subGraphTitleMargin': {'top': 4, 'bottom': 16}}}}%%
flowchart TB
  classDef ext fill:#FFFFFF,stroke:#9AA3AF,stroke-dasharray:4 3,color:#4A4F57
  classDef dom fill:#F3E6F2,stroke:#874B83,color:#1B1B2F
  classDef sol fill:#E2EBF5,stroke:#2D5B8A,color:#1B1B2F
  classDef route fill:#FFFFFF,stroke:#1B1B2F,stroke-width:2px,color:#1B1B2F
  classDef model fill:#DD784B,stroke:#DD784B,color:#FFFFFF
  subgraph SEC["Sector"]
    mora["MORA<br/>kader waaraan OKx bijdraagt"]:::ext
  end
  subgraph DOM["Domein"]
    d1["Leerroute scenario"]:::route
    d2["Leerroute scenario uitwerking"]:::route
    d3["Informatiemodel OKx"]:::model
    d4["Begrippenlijst"]:::dom
    d5["ArchiMate-model OKx"]:::dom
    d6["Architectuurprincipes"]:::dom
    d7["Applicatiediensten"]:::dom
    d8["Logisch gegevensmodel"]:::dom
  end
  subgraph SOL["Solution"]
    s1["Interactieketens"]:::route
    s2["Interactiepatronen"]:::sol
    s3["Interacties"]:::sol
    s4["Operaties"]:::sol
    s5["Koppelvlakdiensten"]:::sol
    s6["Applicatiecomponenten"]:::sol
    s7["JSON-schema's"]:::sol
    s8["Auth-standaard"]:::sol
    s9["Koppelvlakspecificaties"]:::route
    s10["OEAPI-profielen"]:::sol
    s11["Conformiteitstesten"]:::sol
    s12["Uitgangspunten"]:::sol
    s13["Architectuurbesluiten"]:::sol
    s14["Backlog"]:::sol
    s15["Roadmap"]:::sol
    s16["Releasebeheer"]:::sol
  end
  subgraph IMP["Implementatie"]
    i1["Adoptiedocumenten"]:::sol
    i2["Leveranciers en instellingen bouwen"]:::ext
  end
  mora ~~~ d2
  mora ~~~ d3
  d1 ~~~ d5
  d2 ~~~ d6
  d3 ~~~ d7
  d4 ~~~ d8
  d5 ~~~ s1
  d8 ~~~ s4
  s1 ~~~ s5
  s2 ~~~ s6
  s3 ~~~ s7
  s4 ~~~ s8
  s5 ~~~ s9
  s6 ~~~ s10
  s7 ~~~ s11
  s8 ~~~ s12
  s9 ~~~ s13
  s10 ~~~ s14
  s11 ~~~ s15
  s12 ~~~ s16
  s14 ~~~ i1
  s15 ~~~ i2
  style SEC fill:#FFFFFF,stroke:#9AA3AF,stroke-dasharray:4 3
  style DOM fill:#FBF6FA,stroke:#874B83
  style SOL fill:#F4F7FB,stroke:#2D5B8A
  style IMP fill:#FFFFFF,stroke:#9AA3AF,stroke-dasharray:4 3
```

</div>
<div style="display: flex; flex-direction: column; gap: 0.5rem; font-size: 0.78rem;">
  <img src="/platen/product-breakdown.svg" style="width: 100%; height: auto; border: 1px solid #e2e8f0; border-radius: 8px; background: white;" />
  <div class="muted">product breakdown</div>
  <div style="display: flex; align-items: center; gap: 0.4rem; font-weight: 700; color: var(--np-orange);"><carbon-layers style="font-size: 1.2rem;" />middenlaag: 24 van 25 producten</div>
</div>
</div>

<div class="np-bottomline" style="margin-top: 0.5rem;">De producten van OKx vullen de middenlaag tussen kader en implementatie</div>

</div>

<!--
Kernzin: De producten van OKx vullen de middenlaag tussen kader en implementatie
Sleutelwoorden: middenlaag, Domein, Solution, MORA, Adoptiedocumenten
### Pitch
Dit is wat OKx in de middenlaag legt. Boven staat het sectorkader, met MORA, waar OKx aan bijdraagt. Onder bouwen leveranciers en instellingen. Daartussen liggen de producten van OKx: een domeinlaag met begrippen en het informatiemodel, en een solutionlaag met interactieketens en koppelvlakspecificaties. Rechts de product breakdown waar deze indeling uit komt.
### Inhoud
De lagen volgen de sectorketen: Sector is laag 4 (MORA en MOSA), Domein en Solution vormen samen de middenlaag in laag 6, Implementatie is laag 7.
De splitsing van laag 6 in Domein en Solution volgt de vlakken domeinarchitectuur en solutionarchitectuur van de product breakdown versie 0.2.0. Projectmanagement (backlog, roadmap, releasebeheer) staat bij Solution.
Telling: 25 producten met een vlaklabel in de product breakdown; 8 in Domein en 16 in Solution, samen 24 in de middenlaag, en 1 in Implementatie. MORA staat erbij als kader, en leveranciers en instellingen als de partijen die in laag 7 bouwen; dat zijn geen producten van OKx.
Koppelvlakspecificaties, OEAPI-profielen en conformiteitstesten staan in laag 6, omdat de sectorketen daar de uitwisselafspraak en de conformiteitsvoorziening legt. In laag 7 levert OKx het adoptiedocument.
Dik omlijnd: de producten van de route op de volgende slide. Oranje: het informatiemodel.
Welk product in welke laag staat, besliste de opdrachtgever op 14 december 2026.
Bron: project/sectorketen-viewpoint.md
Bron: architecture/product-breakdown/README.md
Bron: https://github.com/Npuls-OKx/meta/issues/620#issuecomment-7705747992
Herkomst: 261108_product_breakdown_en_projectopzet.md, slide 3; 261113_meekijksessie.md, slide 24
-->

---

<!-- 5. ROUTE -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<div class="fill">

# Route naar koppelvlakspecificatie

<div class="np-pipeline" style="margin-top: 1rem; align-items: stretch;">
  <div class="np-step" style="flex: 1; padding: 0.8rem 0.5rem; border-top: 4px solid var(--np-mid-gray);">
    <img src="/platen/leerroutes.png" style="height: 46px; width: auto; margin: 0 auto; border-radius: 4px;" />
    <strong style="font-size: 0.8rem;">Leerroutes en persona's</strong>
    <small>Kader</small>
  </div>
  <div class="np-arrow" style="align-self: center;">&#8594;</div>
  <div class="np-step" style="flex: 1; padding: 0.8rem 0.5rem; border-top: 4px solid #874B83;">
    <carbon-map style="font-size: 1.9rem; color: #874B83; margin: 0 auto;" />
    <strong style="font-size: 0.8rem;">Leerroute scenario</strong>
    <small>Domein</small>
  </div>
  <div class="np-arrow" style="align-self: center;">&#8594;</div>
  <div class="np-step" style="flex: 1; padding: 0.8rem 0.5rem; border-top: 4px solid #874B83;">
    <carbon-tree-view-alt style="font-size: 1.9rem; color: #874B83; margin: 0 auto;" />
    <strong style="font-size: 0.8rem;">Leerroute scenario uitwerking</strong>
    <small>Domein</small>
  </div>
  <div class="np-arrow" style="align-self: center;">&#8594;</div>
  <div class="np-step" style="flex: 1; padding: 0.8rem 0.5rem; border-top: 4px solid #2D5B8A;">
    <carbon-flow-connection style="font-size: 1.9rem; color: #2D5B8A; margin: 0 auto;" />
    <strong style="font-size: 0.8rem;">Interactieketens</strong>
    <small>Solution</small>
  </div>
  <div class="np-arrow" style="align-self: center;">&#8594;</div>
  <div class="np-step" style="flex: 1.3; padding: 0.8rem 0.5rem; border-top: 4px solid #2D5B8A;">
    <carbon-document style="font-size: 1.9rem; color: #2D5B8A; margin: 0 auto;" />
    <strong style="font-size: 0.8rem;">Koppelvlakspecificaties</strong>
    <small>Solution</small>
  </div>
</div>

<div style="display: flex; justify-content: center; margin-top: 1rem;">
  <div class="np-card accent-orange" style="width: 520px; padding: 0.6rem 1rem; font-size: 0.9rem;">
    <div style="display: flex; align-items: center; gap: 0.5rem; margin-bottom: 0.25rem;"><carbon-data-structured style="font-size: 1.5rem; color: var(--np-orange);" /><strong>Informatiemodel OKx</strong><span class="np-badge orange" style="margin-left: auto;">herbruikbaar</span></div>
    <div>zeven begrippenfamilies, leeruitkomst als sleutel</div>
    <div>gebruikt in Leerroute scenario uitwerking en Interactieketens</div>
  </div>
</div>

<div class="np-bottomline">In vijf stappen van leerroute naar koppelvlakspecificatie, met het informatiemodel als vaste schakel</div>

</div>

<!--
Kernzin: In vijf stappen van leerroute naar koppelvlakspecificatie, met het informatiemodel als vaste schakel
Sleutelwoorden: leerroute, interactieketens, koppelvlakspecificaties, informatiemodel, herbruikbaar
### Pitch
Zo ontstaat een koppelvlakspecificatie. We beginnen bij de leerroutes van Npuls en de studenten erachter. Daaruit schrijven we een scenario, dat we stap voor stap uitwerken: welke informatie ontstaat waar. Daaruit volgen interactieketens, en per keten een koppelvlakspecificatie waar een leverancier tegen bouwt. Onder alles ligt het informatiemodel. Dat is de vaste schakel, en precies het stuk dat ook buiten OKx bruikbaar is.
### Inhoud
Stap 1 is invoer uit laag 2 van de sectorketen, de business architectuur: de leerroutes komen van Npuls. Persona's horen daar in de sectorketen niet bij: zij zijn een deelproduct van de scenariobeschrijving in laag 6. Daarom draagt stap 1 het label Kader, en noemt hij de leerroutes en de persona's samen als het vertrekpunt dat OKx gebruikt.
Stap 2 en 3 staan in Domein, stap 4 en 5 in Solution, zoals op de vorige slide.
Het informatiemodel staat buiten de pijplijn omdat het geen stap is maar een bouwsteen. De leerroute scenario uitwerking drukt elke processtap erin uit, en de interactieketens gebruiken het voor de inhoud van elke interactie. Na bekrachtiging is het de grondslag voor gegevensmodellen en interacties.
Volgorde en afhankelijkheden: de product breakdown. Een koppelvlakspecificatie per interactieketen, met een eigen versie en release.
Bron: architecture/product-breakdown/README.md
Bron: project/sectorketen-viewpoint.md
Bron: architecture/model/informatiemodel/informatiemodel.md
Herkomst: 260921_alignment_npuls_pijlers.md, slide 3; 261108_product_breakdown_en_projectopzet.md, slide 4
-->

---

<!-- 6. BREDE WERKING -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<div class="fill">

# Brede werking

<style>
.np-passing { width: 100%; table-layout: auto; border-collapse: collapse; background: white; font-size: 0.68rem; }
.np-passing th { text-transform: none; letter-spacing: 0; font-size: 0.6rem; line-height: 1.25; white-space: normal; overflow-wrap: normal; vertical-align: bottom; padding: 0.35rem 0.25rem; }
.np-passing td { padding: 0.3rem 0.3rem; vertical-align: middle; }
</style>

<div style="margin-top: 0.3rem;">
<table class="np-passing">
<thead>
<tr style="background: #F4F7FB;"><th style="text-align: left; padding: 0.35rem 0.5rem; width: 20%;">initiatief</th><th style="text-align: center; padding: 0.35rem 0.3rem;">kwalificatiekader</th><th style="text-align: center; padding: 0.35rem 0.3rem;">onderwijskundig kader instelling</th><th style="text-align: center; padding: 0.35rem 0.3rem;">onderwijsspecificatie</th><th style="text-align: center; padding: 0.35rem 0.3rem;">onderwijsaanbod</th><th style="text-align: center; padding: 0.35rem 0.3rem;">onderwijsverbintenis</th><th style="text-align: center; padding: 0.35rem 0.3rem;">onderwijsresultaat</th><th style="text-align: center; padding: 0.35rem 0.3rem;">resultaatstructuur</th></tr>
</thead>
<tbody>
<tr><td style="padding: 0.35rem 0.5rem; font-weight: 700;"><carbon-enterprise style="color: var(--np-blue); vertical-align: -0.15rem;" /> MORA en Verbinder Architectuur</td><td style="text-align: center;"><carbon-checkmark /></td><td></td><td style="text-align: center;"><carbon-checkmark /></td><td style="text-align: center;"><carbon-checkmark /></td><td style="text-align: center;"><carbon-checkmark /></td><td style="text-align: center;"><carbon-checkmark /></td><td style="text-align: center;"><carbon-checkmark /></td></tr>
<tr><td style="padding: 0.35rem 0.5rem; font-weight: 700;"><carbon-policy style="color: var(--np-blue); vertical-align: -0.15rem;" /> Afsprakenstelsel leermiddelen</td><td></td><td></td><td style="text-align: center;"><carbon-checkmark /></td><td style="text-align: center;"><carbon-checkmark /></td><td></td><td></td><td></td></tr>
<tr><td style="padding: 0.35rem 0.5rem; font-weight: 700;"><carbon-network-3 style="color: var(--np-blue); vertical-align: -0.15rem;" /> eduXchange en EduHub</td><td></td><td></td><td></td><td style="text-align: center;"><carbon-checkmark /></td><td style="text-align: center;"><carbon-checkmark /></td><td></td><td></td></tr>
<tr><td style="padding: 0.35rem 0.5rem; font-weight: 700;"><carbon-catalog style="color: var(--np-blue); vertical-align: -0.15rem;" /> Onderwijscatalogus</td><td></td><td></td><td style="text-align: center;"><carbon-checkmark /></td><td style="text-align: center;"><carbon-checkmark /></td><td></td><td></td><td></td></tr>
<tr><td style="padding: 0.35rem 0.5rem; font-weight: 700;"><mdi-key-variant style="color: var(--np-blue); vertical-align: -0.15rem;" /> Leeruitkomsten</td><td></td><td style="text-align: center;"><carbon-checkmark /></td><td style="text-align: center;"><carbon-checkmark /></td><td></td><td></td><td></td><td style="text-align: center;"><carbon-checkmark /></td></tr>
</tbody>
</table>
</div>

<div style="display: flex; align-items: center; gap: 0.5rem; margin-top: 0.7rem; font-size: 0.85rem; color: var(--np-dark-gray);"><carbon-idea style="font-size: 1.3rem; color: var(--np-orange);" /><span><strong>hypothese</strong> &middot; vinkje is verwachte passing, te toetsen per initiatief</span></div>

<div class="np-bottomline">Het informatiemodel past breder dan OKx: een hypothese die wij toetsen</div>

</div>

<!--
Kernzin: Het informatiemodel past breder dan OKx: een hypothese die wij toetsen
Sleutelwoorden: informatiemodel, hypothese, MORA, eduXchange, Leeruitkomsten
### Pitch
Het informatiemodel is gemaakt voor OKx, maar de begrippen erin zijn die van het hele onderwijs: van kwalificatiekader tot resultaatstructuur. Wij verwachten dat andere initiatieven dezelfde begrippen nodig hebben. Elk vinkje is een verwachting die we nog toetsen, met per initiatief een bron. Blijkt de hypothese te kloppen, dan is er een gedeelde taal voor meer dan alleen OKx.
### Inhoud
De kolommen zijn de zeven begrippenfamilies van het informatiemodel OKx. Een vinkje is een verwachte passing op familieniveau; een uitwerking per begrip volgt pas na een ja.
MORA en Verbinder Architectuur: kwalificatiekader, onderwijsspecificatie, onderwijsaanbod, onderwijsverbintenis, onderwijsresultaat en resultaatstructuur hebben objecttypen met een MORA-tegenhanger in de begrippenlijst, zoals kwalificatie, opleidingseenheid, aangeboden opleiding, inschrijving, summatief resultaat en summatieve resultaatstructuur. Het onderwijskundig kader instelling is eigen aan OKx.
Afsprakenstelsel leermiddelen: onderwijsspecificatie en onderwijsaanbod. Inschatting van de maker: leermiddelen hangen aan het ontwerp van onderwijs en aan het ingeplande aanbod. De collega's liepen vast op een gedeeld begrippenkader en kwamen kijken hoe OKx dat aanpakt.
eduXchange en EduHub: onderwijsaanbod en onderwijsverbintenis, voor keuzedelen over instellingen heen.
Onderwijscatalogus: onderwijsspecificatie en onderwijsaanbod; hetzelfde functionele gebied, met dezelfde definities en gegevenssets als inzet.
Leeruitkomsten: onderwijskundig kader instelling, onderwijsspecificatie en resultaatstructuur; de leeruitkomst is de sleutel die specificaties en resultaatstructuur verbindt.
Bron: architecture/model/informatiemodel/informatiemodel.md
Bron: architecture/docs/specificatie/begrippen/begrippenlijst.md | MORA en Verbinder Architectuur
Bron: https://github.com/Npuls-OKx/meta/issues/591 | Afsprakenstelsel leermiddelen
Bron: presentaties/src/260921_alignment_npuls_pijlers.md, slide 8 | eduXchange en EduHub
Bron: presentaties/src/260921_alignment_npuls_pijlers.md, slide 10 | Onderwijscatalogus
Bron: presentaties/src/260921_alignment_npuls_pijlers.md, slide 8 | Leeruitkomsten
Bron: architecture/model/informatiemodel/informatiemodel.md | Leeruitkomsten
Herkomst: 260921_alignment_npuls_pijlers.md, slide 8; 260921_alignment_npuls_pijlers.md, slide 10
-->

---

<!-- 7. WERKWIJZE -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<div class="fill">

# Werkwijze met agents

<div class="np-pipeline" style="margin-top: 0.6rem; align-items: stretch;">
  <div class="np-step orange" style="flex: 1;"><carbon-user style="font-size: 1.6rem; color: var(--np-orange); margin: 0 auto;" /><strong style="font-size: 0.84rem;">Criteria</strong><small>akkoord</small></div>
  <div class="np-arrow" style="align-self: center;">&#8594;</div>
  <div class="np-step blue" style="flex: 1;"><carbon-machine-learning-model style="font-size: 1.6rem; color: var(--np-blue); margin: 0 auto;" /><strong style="font-size: 0.84rem;">Plan</strong><small>agent</small></div>
  <div class="np-arrow" style="align-self: center;">&#8594;</div>
  <div class="np-step orange" style="flex: 1;"><carbon-user style="font-size: 1.6rem; color: var(--np-orange); margin: 0 auto;" /><strong style="font-size: 0.84rem;">Tegenlezing</strong><small>groen licht</small></div>
  <div class="np-arrow" style="align-self: center;">&#8594;</div>
  <div class="np-step blue" style="flex: 1;"><carbon-machine-learning-model style="font-size: 1.6rem; color: var(--np-blue); margin: 0 auto;" /><strong style="font-size: 0.84rem;">Uitwerking</strong><small>agent</small></div>
  <div class="np-arrow" style="align-self: center;">&#8594;</div>
  <div class="np-step blue" style="flex: 1;"><carbon-machine-learning-model style="font-size: 1.6rem; color: var(--np-blue); margin: 0 auto;" /><strong style="font-size: 0.84rem;">Review</strong><small>agent</small></div>
  <div class="np-arrow" style="align-self: center;">&#8594;</div>
  <div class="np-step green" style="flex: 1;"><carbon-locked style="font-size: 1.6rem; color: var(--np-green); margin: 0 auto;" /><strong style="font-size: 0.84rem;">Aftekening</strong><small>poort</small></div>
</div>

<div style="display: grid; grid-template-columns: 1fr 1fr 1.3fr; gap: 1rem; align-items: center; margin-top: 1rem;">
  <div style="display: flex; flex-direction: column; gap: 0.2rem;"><span class="np-big-number" style="font-size: 3rem;">129</span><span style="font-size: 0.9rem; font-weight: 600;">acceptatiecriteria</span></div>
  <div style="display: flex; flex-direction: column; gap: 0.2rem;"><span class="np-big-number" style="font-size: 3rem;">44 (34%)</span><span style="font-size: 0.9rem; font-weight: 600;">criteria met een testgeval</span><span class="muted" style="font-size: 0.78rem;">inschatting</span></div>
  <div style="font-size: 0.84rem; line-height: 1.45; color: var(--np-dark-gray);"><strong>nulmeting</strong>: twintig pull requests, 11 november tot en met 9 december 2026<br/><strong>nameting</strong>: na twintig onder de poort</div>
</div>

<div class="np-bottomline">Agents bouwen, mensen beslissen, en de poort houdt de testgevallen vast</div>

</div>

<!--
Kernzin: Agents bouwen, mensen beslissen, en de poort houdt de testgevallen vast
Sleutelwoorden: agent, akkoord, groen licht, poort, nulmeting
### Pitch
Een klein team haalt dit tempo met agents. De agents schrijven het plan, werken uit en reviewen elkaar. Mensen beslissen op twee momenten: akkoord op de criteria en groen licht op het plan. Sinds kort zit er een poort aan het eind: testgevallen worden vastgezet voordat het werk begint, zodat een agent ze niet meer kan bijbuigen. De nulmeting laat zien waarom: maar een derde van de criteria had een testgeval.
### Inhoud
De stappen komen uit de product-flow: story, criteria met akkoord van de opdrachtgever, plan met wargame, tegenlezing door een onafhankelijke agent, groen licht van de opdrachtgever, uitwerking met review door tester, specialist en schrijfstijl in verse contexten, en lokale aftekening op de commit.
Nulmeting over de laatste 20 gemergde pull requests op dev, van 11 november tot en met 9 december 2026, voor de poort. Vaststelling: 129 acceptatiecriteria. Inschatting: 44 (34%) criteria met een testgeval; in die telling zit een oordeel per criterium. Ook in de nulmeting: 52 reviewbevindingen, waarvan 36 (69%) volgens dezelfde inschatting door een testgeval te vangen waren.
De nameting herhaalt dezelfde telling na twintig pull requests onder de poort.
Bron: .agents/skills/okx-product-flow/SKILL.md
Bron: https://github.com/Npuls-OKx/meta/issues/613#issuecomment-7702805954 | nulmeting
Herkomst: 261113_meekijksessie.md, slide 28
-->

---

<!-- 8. VRAAG -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<div class="fill">

# Gevraagd besluit

<div style="display: grid; grid-template-columns: 1fr 1.25fr; gap: 1.2rem; align-items: start; margin-top: 0.3rem;">
<div style="display: flex; flex-direction: column; gap: 0.5rem;">
  <div class="eyebrow" style="margin: 0;">OKx biedt</div>
  <div class="np-card accent-blue" style="padding: 0.45rem 0.8rem; font-size: 0.84rem; display: flex; align-items: center; gap: 0.6rem;"><carbon-data-structured style="font-size: 1.4rem; color: var(--np-blue); flex: none;" /><div><strong>Informatiemodel</strong><br/><span class="muted">gedeelde taal</span></div></div>
  <div class="np-card accent-blue" style="padding: 0.45rem 0.8rem; font-size: 0.84rem; display: flex; align-items: center; gap: 0.6rem;"><carbon-document style="font-size: 1.4rem; color: var(--np-blue); flex: none;" /><div><strong>Koppelvlakspecificatie</strong><br/><span class="muted">per interactieketen</span></div></div>
  <div class="np-card accent-blue" style="padding: 0.45rem 0.8rem; font-size: 0.84rem; display: flex; align-items: center; gap: 0.6rem;"><carbon-machine-learning-model style="font-size: 1.4rem; color: var(--np-blue); flex: none;" /><div><strong>Werkwijze</strong><br/><span class="muted">agents met poort</span></div></div>
</div>
<dl class="np-besluit">
  <dt>Besluit nodig op</dt>
  <dd><ol style="margin: 0; padding-left: 1.1rem;"><li>OKx inzetten als verbinder van de middenlaag?</li><li>Het OKx-team laten opschalen?</li></ol></dd>
  <dt>Door</dt>
  <dd>senior architecten</dd>
  <dt>Capaciteit</dt>
  <dd>tot eind Q1 2027: nodig 4,9–6,9 FTE, beschikbaar 2,8 FTE</dd>
</dl>
</div>

<div class="np-bottomline">Zet OKx in als verbinder van de middenlaag en laat het team opschalen</div>

</div>

<!--
Kernzin: Zet OKx in als verbinder van de middenlaag en laat het team opschalen
Sleutelwoorden: middenlaag, verbinder, opschalen, capaciteit
### Pitch
Daarom twee vragen, beide met ja of nee te beantwoorden. Eén: zetten de senior architecten OKx in als verbinder van de middenlaag, ook voor initiatieven buiten OKx? Twee: mag het team daarvoor opschalen? De schatting tot eind maart laat zien dat het werk meer vraagt dan er nu beschikbaar is. Met een ja op beide kan OKx het informatiemodel, de specificaties en de werkwijze breder aanbieden.
### Inhoud
OKx biedt drie dingen die buiten OKx bruikbaar zijn: het informatiemodel als gedeelde taal, de koppelvlakspecificatie per interactieketen als vorm voor uitwisselafspraken, en de werkwijze met agents onder een poort.
Capaciteit uit de schatting van 8 november, tot eind Q1 2027: nodig technisch 4,9–6,9 FTE, beschikbaar technisch 2,8 FTE. Die schatting dekt leerroute 1 en 2; een bredere rol als verbinder komt daar bovenop.
Bron: presentaties/src/261108_product_breakdown_en_projectopzet.md, slide 7 | capaciteit
Herkomst: 261108_product_breakdown_en_projectopzet.md, slide 7; 261113_meekijksessie.md, slide 33
-->
