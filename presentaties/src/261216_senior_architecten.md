---
theme: default
title: "OKx: van sectorwens tot koppelvlak"
info: "Deck voor de senior architecten van Npuls: wat OKx integreert, de route door de product breakdown van leerroute tot koppelvlakspecificatie, de bestaande praktijk bij instellingen en de werkwijze met agents."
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
  <h1 style="font-size: 2.9rem; line-height: 1.15; margin-bottom: 0.6rem; color: var(--np-ink);">Van sectorwens tot koppelvlak</h1>
  <div style="font-size: 1.3rem; font-weight: 600; color: var(--np-orange); margin-bottom: 1.4rem;">Top down en bottom up samen in de solutionlaag</div>
  <div style="display: flex; gap: 0.6rem; font-size: 0.9rem; font-weight: 700; margin-bottom: 1.4rem;">
    <div style="display: flex; align-items: center; gap: 0.35rem; padding: 0.35rem 0.9rem; border-radius: 999px; color: white; background: #874B83;"><carbon-arrow-down />top down</div>
    <div style="display: flex; align-items: center; gap: 0.35rem; padding: 0.35rem 0.9rem; border-radius: 999px; color: white; background: var(--np-orange);"><carbon-flow-connection />solutionlaag</div>
    <div style="display: flex; align-items: center; gap: 0.35rem; padding: 0.35rem 0.9rem; border-radius: 999px; color: white; background: #2D5B8A;"><carbon-arrow-up />bottom up</div>
  </div>
  <div style="font-size: 0.95rem; color: var(--np-mid-gray);">OKx &middot; senior architecten Npuls &middot; 16 december 2026</div>
</div>

<!--
Kernzin: Top down en bottom up samen in de solutionlaag
Sleutelwoorden: top down, bottom up, solutionlaag
### Pitch (Hans)
OKx maakt de afspraken voor gegevensuitwisseling in de onderwijslogistiek van het mbo. In een kwartier laten we zien waar die afspraken vandaan komen: van boven uit wat de sector wil, van onder uit wat instellingen en leveranciers al hebben. Die twee komen samen in de solutionlaag, en daar ligt de oplossing.
### Inhoud (Niek)
De drie pillen zijn de verhaallijn van het deck: eerst top down de route door de product breakdown (slide 4 tot en met 11), dan bottom up de bestaande praktijk (slide 12), dan de integratie in de solutionlaag (slide 13). Daarna de werkwijze en de uitdagingen.
Bron: architecture/product-breakdown/README.md
Bron: project/sectorketen-viewpoint.md
-->

---

<!-- 2. CONTEXT -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<div class="fill">

# Opgave OKx

<div style="display: flex; flex-direction: column; align-items: center; gap: 0.25rem; margin-top: 0.3rem;">
  <div style="width: 78%; display: flex; align-items: center; gap: 0.9rem; padding: 0.6rem 1.1rem; background: white; border: 1px solid var(--np-light-gray); border-left: 6px solid #874B83;">
    <carbon-earth style="font-size: 2rem; color: #874B83; flex: none;" />
    <div style="font-weight: 700; color: var(--np-ink); font-size: 1.05rem; width: 12rem;">Sector</div>
    <div style="display: flex; gap: 0.4rem; font-size: 0.8rem;">
      <span style="padding: 0.15rem 0.6rem; border-radius: 999px; background: #F3E6F2;">leerroutes</span>
      <span style="padding: 0.15rem 0.6rem; border-radius: 999px; background: #F3E6F2;">MORA</span>
      <span style="padding: 0.15rem 0.6rem; border-radius: 999px; background: #F3E6F2;">ambitie Npuls</span>
    </div>
  </div>
  <div style="display: flex; align-items: center; gap: 0.5rem; color: #874B83; font-weight: 700; font-size: 0.9rem;"><carbon-arrow-down style="font-size: 1.6rem;" />top down &middot; wat de sector wil</div>
  <div style="width: 78%; display: flex; align-items: center; gap: 0.9rem; padding: 0.8rem 1.1rem; background: var(--np-orange); color: white;">
    <carbon-flow-connection style="font-size: 2.2rem; flex: none;" />
    <div style="font-weight: 700; font-size: 1.2rem; width: 12rem;">Solutionlaag</div>
    <div style="font-size: 1rem; font-weight: 600;">integrale oplossing</div>
  </div>
  <div style="display: flex; align-items: center; gap: 0.5rem; color: #2D5B8A; font-weight: 700; font-size: 0.9rem;"><carbon-arrow-up style="font-size: 1.6rem;" />bottom up &middot; wat er al is</div>
  <div style="width: 78%; display: flex; align-items: center; gap: 0.9rem; padding: 0.6rem 1.1rem; background: white; border: 1px solid var(--np-light-gray); border-left: 6px solid #2D5B8A;">
    <carbon-building style="font-size: 2rem; color: #2D5B8A; flex: none;" />
    <div style="font-weight: 700; color: var(--np-ink); font-size: 1.05rem; width: 12rem;">Instellingen en leveranciers</div>
    <div style="display: flex; gap: 0.4rem; font-size: 0.8rem;">
      <span style="padding: 0.15rem 0.6rem; border-radius: 999px; background: #E2EBF5;">onderwijscatalogus</span>
      <span style="padding: 0.15rem 0.6rem; border-radius: 999px; background: #E2EBF5;">rooster</span>
      <span style="padding: 0.15rem 0.6rem; border-radius: 999px; background: #E2EBF5;">SIS</span>
    </div>
  </div>
</div>

<div class="np-bottomline" style="width: 78%; margin-left: auto; margin-right: auto;">OKx integreert beide richtingen in de solutionlaag</div>

</div>

<!--
Kernzin: OKx integreert beide richtingen in de solutionlaag
Sleutelwoorden: sector, top down, bottom up, instellingen en leveranciers, solutionlaag
### Pitch (Hans)
OKx moet twee dingen bij elkaar brengen. Van boven komt wat de sector wil: de leerroutes van Npuls, de referentiearchitectuur MORA, de ambitie van flexibel onderwijs. Dat vertalen we naar beneden. Van onder komt wat er al is: elke instelling en elke leverancier heeft systemen en koppelingen die vandaag draaien. Die twee komen samen in de solutionlaag. Daar ligt de integrale oplossing, en daar werkt OKx.
### Inhoud (Niek)
Top down: de sector ontwerpt van bovenaf. In de sectorketen zijn dat laag 2 tot en met 4 (Npuls, ROSA en AMIGO, MORA en MOSA). Bottom up: instellingen en leveranciers hebben implementaties in laag 7, zoals onderwijscatalogus, roosterapplicatie en studentinformatiesysteem (SIS, dat is KRS plus SVS). De solutionlaag is laag 6. Een solution kiest zijn standaarden op grond van wat de oplossing vraagt; OEAPI is de voorkeur, met een signalering naar de standaard waar een eis niet past.
Bron: project/sectorketen-viewpoint.md, sectie De ordening
-->

---

<!-- 3. WAT ONTBREEKT -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<div class="fill">

# Domeinlaag

<div style="display: grid; grid-template-columns: 1.15fr 1fr; gap: 1.6rem; align-items: center; margin-top: 0.3rem;">
<div style="display: flex; flex-direction: column; gap: 0.45rem; font-size: 0.95rem;">
  <div style="display: flex; align-items: center; gap: 0.6rem; padding: 0.45rem 0.8rem; border: 1px dashed var(--np-mid-gray); background: white; color: var(--np-dark-gray);"><carbon-earth style="font-size: 1.4rem;" /><strong>Sector</strong><span class="muted" style="margin-left: auto; font-size: 0.8rem;">leerroutes, MORA</span></div>
  <div style="display: flex; align-items: center; gap: 0.6rem; padding: 0.7rem 0.8rem; margin-left: 1.4rem; border: 3px solid var(--np-orange); background: #FFF6F0; color: var(--np-ink);"><carbon-data-structured style="font-size: 1.7rem; color: var(--np-orange);" /><div><strong style="font-size: 1.1rem;">Domein</strong><div style="font-size: 0.8rem; color: var(--np-dark-gray);">wat de sector wil, eenduidig</div></div><span style="margin-left: auto; padding: 0.15rem 0.6rem; border-radius: 999px; background: var(--np-orange); color: white; font-size: 0.75rem; font-weight: 700;">OKx bouwt</span></div>
  <div style="display: flex; align-items: center; gap: 0.6rem; padding: 0.45rem 0.8rem; margin-left: 2.8rem; border: 1px solid var(--np-light-gray); background: white; color: var(--np-dark-gray);"><carbon-flow-connection style="font-size: 1.4rem;" /><strong>Solution</strong><span class="muted" style="margin-left: auto; font-size: 0.8rem;">koppelvlakken</span></div>
  <div style="display: flex; align-items: center; gap: 0.6rem; padding: 0.45rem 0.8rem; margin-left: 4.2rem; border: 1px dashed var(--np-mid-gray); background: white; color: var(--np-dark-gray);"><carbon-tool-box style="font-size: 1.4rem;" /><strong>Implementatie</strong><span class="muted" style="margin-left: auto; font-size: 0.8rem;">systemen</span></div>
</div>
<div style="display: flex; flex-direction: column; gap: 0.55rem;">
  <div class="eyebrow" style="margin: 0;">Complexe wensen</div>
  <div class="np-card accent-green" style="padding: 0.5rem 0.8rem; display: flex; gap: 0.7rem; align-items: center;"><carbon-map style="font-size: 1.6rem; color: var(--np-green); flex: none;" /><div><strong style="font-size: 0.9rem;">Standaard route</strong><div style="font-size: 0.78rem; color: var(--np-dark-gray);">regulier, temporiseren, versnellen</div></div></div>
  <div class="np-card accent-pink" style="padding: 0.5rem 0.8rem; display: flex; gap: 0.7rem; align-items: center;"><carbon-user-favorite style="font-size: 1.6rem; color: #C9737E; flex: none;" /><div><strong style="font-size: 0.9rem;">Eigen diplomaroute</strong><div style="font-size: 0.78rem; color: var(--np-dark-gray);">binnen, buiten de instelling, over sectoren</div></div></div>
  <div class="np-card accent-blue" style="padding: 0.5rem 0.8rem; display: flex; gap: 0.7rem; align-items: center;"><carbon-assembly-cluster style="font-size: 1.6rem; color: var(--np-blue); flex: none;" /><div><strong style="font-size: 0.9rem;">Modulair studeren</strong><div style="font-size: 0.78rem; color: var(--np-dark-gray);">vrije keuze, bundelen, stapelen</div></div></div>
</div>
</div>

<div class="np-bottomline">De domeinlaag legt vast wat de sector wil, voor iedereen gelijk</div>

</div>

<!--
Kernzin: De domeinlaag legt vast wat de sector wil, voor iedereen gelijk
Sleutelwoorden: domeinlaag, complexe wensen, leerroutes
### Pitch (Hans)
Tussen sector en oplossing zit een laag die nog niemand gemaakt heeft: het domein. Daar staat wat de sector wil, zo precies dat een leverancier ertegen kan bouwen. Die laag bouwt OKx nu. En de wensen zijn niet klein: negen leerroutes, van regulier tot stapelen, binnen en buiten de eigen instelling.
### Inhoud (Niek)
De sector levert ambitie en referentie, de implementatie levert systemen. Wat ertussen hoort is de domeinlaag: de begrippen, het informatiemodel, de processtappen per leerroute en de diensten per systeem, onafhankelijk van een standaard of een leverancier. Zonder die laag vult elke koppeling haar zelf in, met maatwerk als gevolg.
De drie kaarten zijn de drie groepen van de negen Npuls-leerroutes, met de namen uit de bron: standaard route (1 regulier, 2 temporiseren, 3 versnellen), personaliseren diplomaroute (4 binnen de instelling, 5 buiten de instelling binnen de sector, 6 over sectoren heen) en modulair studeren (7 vrije keuze, 8 bundelen, 9 stapelen). "Eigen diplomaroute" op de slide is een inkorting van "personaliseren diplomaroute".
Elke groep brengt eisen mee die regulier onderwijs niet kent: een student bij meer dan een instelling, een resultaat per leeruitkomst, een rooster dat met de keuze meebeweegt.
Bron: presentaties/src/public/platen/leerroutes.png (Npuls)
Bron: architecture/product-breakdown/README.md, sectie Overzicht (vlak domeinarchitectuur)
-->

---

<!-- 4. PRODUCT BREAKDOWN ALS ROUTE -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<div class="fill" style="padding: 0.9rem 1.4rem;">

<h1 style="font-size: 1.75rem !important; margin: 0 0 0.3rem;">Product breakdown</h1>

<div style="flex: 1; min-height: 0; display: flex; gap: 0.9rem; align-items: stretch;">
  <img src="/platen/product-breakdown-route.svg" style="height: 100%; width: auto; object-fit: contain; min-width: 0; background: white;" />
  <div style="flex: 1; display: flex; flex-direction: column; justify-content: center; gap: 0.38rem; font-size: 0.78rem; font-weight: 600; color: var(--np-ink);">
    <div class="eyebrow" style="margin: 0 0 0.2rem; display: flex; align-items: center; gap: 0.3rem;"><carbon-arrow-down />Route top down</div>
    <div style="display: flex; align-items: center; gap: 0.5rem;"><span class="np-num" style="width: 26px; height: 26px; font-size: 0.8rem; background: var(--np-orange);">5</span>Leerroutes en persona's</div>
    <div style="display: flex; align-items: center; gap: 0.5rem;"><span class="np-num" style="width: 26px; height: 26px; font-size: 0.8rem; background: var(--np-orange);">6</span>Leerroute scenario</div>
    <div style="display: flex; align-items: center; gap: 0.5rem;"><span class="np-num" style="width: 26px; height: 26px; font-size: 0.8rem; background: var(--np-orange);">7</span>Scenario uitwerking</div>
    <div style="display: flex; align-items: center; gap: 0.5rem;"><span class="np-num" style="width: 26px; height: 26px; font-size: 0.8rem; background: var(--np-orange);">8</span>Informatiemodel</div>
    <div style="display: flex; align-items: center; gap: 0.5rem;"><span class="np-num" style="width: 26px; height: 26px; font-size: 0.8rem; background: var(--np-orange);">9</span>Interactieketens</div>
    <div style="display: flex; align-items: center; gap: 0.5rem;"><span class="np-num" style="width: 26px; height: 26px; font-size: 0.8rem; background: var(--np-orange);">10</span>Bouwblokken</div>
    <div style="display: flex; align-items: center; gap: 0.5rem;"><span class="np-num" style="width: 26px; height: 26px; font-size: 0.8rem; background: var(--np-orange);">11</span>Koppelvlak&shy;specificatie</div>
  </div>
</div>

</div>

<!--
Kernzin: De product breakdown is de route van leerroute naar koppelvlakspecificatie
Sleutelwoorden: product breakdown, route, top down
### Pitch (Hans)
Dit is de kaart van alles wat OKx maakt: bijna dertig producten, van leerroute tot koppelvlakspecificatie. We lopen hem van boven naar beneden af. De oranje vakken zijn de route; de nummers zijn de slides die volgen. Bovenaan begint het bij de student, onderaan eindigt het bij een specificatie waar een leverancier tegen bouwt.
### Inhoud (Niek)
Vlakken: domeinarchitectuur (paars) beschrijft het onderwijsdomein zelf, solutionarchitectuur (blauw) hoe OKx de uitwisseling oplost, het eindproduct (groen) is wat leveranciers en instellingen krijgen. Projectmanagement staat links. Doorgetrokken pijlen tonen welk product de inhoud levert voor een ander.
De route top down: leerroutes en persona's (5), leerroute scenario (6), leerroute scenario uitwerking in het informatiemodel (7), informatiemodel OKx met de begrippenlijst (8), interactieketens (9), de bouwblokken interacties, koppelvlakdiensten, operaties, JSON-schema's en applicatiecomponenten (10), en de koppelvlakspecificaties (11).
De plaat is versie 0.2.0. De uitsneden op deze en de volgende slides maakt tools/scripts/snijd-product-breakdown.py uit presentaties/src/public/platen/product-breakdown.svg, zonder de bron te wijzigen:
python3 tools/scripts/snijd-product-breakdown.py --route --naam route --vanaf 5 "Leerroutes+Persona's" "Leerroute scenario" "Leerroute scenario uitwerking" "Informatiemodel+Begrippenlijst" "Interactieketens" "Interacties+Koppelvlakdiensten+Operaties+JSON+Applicatiecomponenten" "Koppelvlakspecificaties"
Uitvoer: presentaties/src/public/platen/product-breakdown-route.svg
Bron: architecture/product-breakdown/README.md
-->

---

<!-- 5. LEERROUTES EN PERSONA'S -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<img src="/platen/product-breakdown-leerroutes-personas-overzicht.svg" style="position: absolute; top: 0.9rem; right: 1.4rem; width: 150px; background: white; border: 1px solid var(--np-light-gray); z-index: 2;" />

<div class="fill" style="padding: 0.9rem 1.4rem; justify-content: flex-start;">

<h1 style="font-size: 1.75rem !important; margin: 0 0 0.5rem;">Leerroutes en persona's</h1>

<img src="/platen/product-breakdown-leerroutes-personas.svg" style="width: calc(100% - 170px); height: 165px; object-fit: contain; background: white; border: 1px solid var(--np-light-gray);" />

<div style="display: flex; gap: 0.9rem; margin-top: 0.6rem; align-items: flex-end;">
  <div style="display: flex; flex-direction: column; gap: 0.25rem;">
    <div style="position: relative; height: 190px; width: 400px;">
      <img src="/platen/leerroutes.png" style="height: 190px; width: 400px; display: block;" />
      <div style="position: absolute; left: 1.2%; top: 44.5%; width: 31.4%; height: 14.6%; border: 3px solid var(--np-orange); border-radius: 999px;"></div>
    </div>
    <div style="font-size: 0.78rem; font-weight: 600; color: var(--np-dark-gray);">Negen leerroutes van Npuls</div>
  </div>
  <div style="display: flex; flex-direction: column; gap: 0.25rem;">
    <div style="height: 190px; width: 164px; background: url(/platen/jochem.png) right center / auto 190px no-repeat; border: 1px solid var(--np-light-gray);"></div>
    <div style="font-size: 0.78rem; font-weight: 600; color: var(--np-dark-gray);">Persona Jochem, leerroute 1</div>
  </div>
  <div class="np-card accent-orange" style="flex: 1; padding: 0.6rem 0.8rem; align-self: stretch; display: flex; flex-direction: column; justify-content: center; gap: 0.5rem; font-size: 0.82rem;">
    <div style="display: flex; align-items: center; gap: 0.5rem;"><carbon-map style="font-size: 1.4rem; color: var(--np-orange); flex: none;" /><span><strong>Leerroute</strong><br/>route door het onderwijs</span></div>
    <div style="display: flex; align-items: center; gap: 0.5rem;"><carbon-user style="font-size: 1.4rem; color: var(--np-orange); flex: none;" /><span><strong>Persona</strong><br/>student met een situatie</span></div>
  </div>
</div>

<div class="np-bottomline" style="margin-top: 0.6rem; padding: 0.5rem 1rem;">Leerroute en persona maken de wens van de sector concreet</div>

</div>

<!--
Kernzin: Leerroute en persona maken de wens van de sector concreet
Sleutelwoorden: leerroutes, persona, Jochem, begin top down
### Pitch (Hans)
Hier begint top down. Npuls heeft negen leerroutes benoemd, van regulier tot stapelen. Bij elke leerroute hoort een persona: een fictieve student met een eigen situatie. Jochem is de eerste: hij wil apothekersassistent worden en volgt een voltijd mbo-4-opleiding van drie jaar. Geen maatwerk, de gewone route. Met hem beginnen we, omdat alles wat voor Jochem moet werken ook voor de andere routes de basis is.
### Inhoud (Niek)
Rechtsboven het overzicht: de oranje vakken zijn de producten van deze slide, het kader is de uitsnede. De uitsnede toont de buren: de PoC-inbreng en de bestaande maatwerkkoppelingen ernaast, het leerroute scenario eronder.
Leerroutes zijn van Npuls; OKx draagt alleen bij (bijdrage, prioriteit 6). Persona's maakt OKx per leerroute, met naam, situatie en drijfveer. Een persona levert de user stories; zie de tabel Eisen bij de producten in de README van de product breakdown.
Het beeld van Jochem is de persona-kaart van Npuls, uitgesneden op de persona. Volledige persona: architecture/docs/specificatie/leerroute-uitwerking/doc/persona_jochem.md.
Uitsnede gemaakt met:
python3 tools/scripts/snijd-product-breakdown.py --naam leerroutes-personas "Leerroutes+Persona's" --rand 70 50 --verhouding 4.6
Uitvoer: presentaties/src/public/platen/product-breakdown-leerroutes-personas.svg en product-breakdown-leerroutes-personas-overzicht.svg
Bron: presentaties/src/public/platen/leerroutes.png, jochem.png (Npuls)
Bron: architecture/product-breakdown/README.md
-->

---

<!-- 6. LEERROUTE SCENARIO (placeholder) -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<div class="fill">

# Leerroute scenario

</div>

<!--
Placeholder. Bedoeling: het leerroute scenario als volgende stap top down. Studentreis, instellingsreis en processtappen per leerroute, met de instellingseisen en functionele eisen die het oplevert. Zelfde vorm als slide 5: overzicht rechtsboven, uitsnede uit de product breakdown, voorbeeld uit het scenario van leerroute 1.
Uitsnede: python3 tools/scripts/snijd-product-breakdown.py --naam leerroute-scenario "Leerroute scenario" --verhouding 4.6
-->

---

<!-- 7. LEERROUTE SCENARIO UITWERKING (placeholder) -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<div class="fill">

# Leerroute scenario uitwerking

</div>

<!--
Placeholder. Bedoeling: de leerroute scenario uitwerking in het informatiemodel. Per processtap de objecttypen, relaties en een ingevuld voorbeeld voor Jochem, met de functionele eisen per uitwisseling. Voorbeeld: een fase uit de voorbeelduitwerking van Jochem, zoals jochem-f2-01-planbaar.png. Zelfde vorm als slide 5.
Uitsnede: python3 tools/scripts/snijd-product-breakdown.py --naam scenario-uitwerking "Leerroute scenario uitwerking" --verhouding 4.6
-->

---

<!-- 8. INFORMATIEMODEL EN BEGRIPPENLIJST (placeholder) -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<div class="fill">

# Informatiemodel en begrippenlijst

</div>

<!--
Placeholder. Bedoeling: het informatiemodel OKx met de zeven begrippenfamilies, en de begrippenlijst die elk begrip eenduidig definieert. De leeruitkomst als sleutel. Voorbeeld: informatiemodel-v0.2.jpg of een uitsnede ervan. Zelfde vorm als slide 5.
Uitsnede: python3 tools/scripts/snijd-product-breakdown.py --naam informatiemodel "Informatiemodel+Begrippenlijst" --verhouding 4.6
-->

---

<!-- 9. INTERACTIEKETENS (placeholder) -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<div class="fill">

# Interactieketens

</div>

<!--
Placeholder. Bedoeling: de interactieketen als de reeks interacties die samen een stuk van het onderwijsproces afmaken, zoals onderwijsaanbod, student-instroom en bijsturen. Elke keten krijgt een eigen koppelvlakspecificatie. Zelfde vorm als slide 5.
Uitsnede: python3 tools/scripts/snijd-product-breakdown.py --naam interactieketens "Interactieketens" --verhouding 4.6
-->

---

<!-- 10. BOUWBLOKKEN (placeholder) -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<div class="fill">

# Bouwblokken

</div>

<!--
Placeholder. Bedoeling: de generieke bouwblokken van een koppelvlakspecificatie: interacties, koppelvlakdiensten, operaties, JSON-schema's en applicatiecomponenten. Een keten is opgebouwd uit deze blokken. Zelfde vorm als slide 5.
Uitsnede: python3 tools/scripts/snijd-product-breakdown.py --naam bouwblokken "Interacties+Koppelvlakdiensten+Operaties+JSON+Applicatiecomponenten" --verhouding 4.6
-->

---

<!-- 11. KOPPELVLAKSPECIFICATIE (placeholder) -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<div class="fill">

# Koppelvlakspecificatie

</div>

<!--
Placeholder. Bedoeling: de koppelvlakspecificatie per interactieketen als release voor leveranciers, met de eindproducten ernaast: OEAPI-profielen, adoptiedocumenten en conformiteitstesten. Zelfde vorm als slide 5.
Uitsnede: python3 tools/scripts/snijd-product-breakdown.py --naam koppelvlakspecificatie "Koppelvlakspecificaties" --verhouding 4.6
-->

---

<!-- 12. BOTTOM UP (placeholder) -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<div class="fill">

# Bestaande praktijk

</div>

<!--
Placeholder. Bedoeling: bottom up, wat er al is. Een hypothetische invulling van de leveranciersprompts (architecture/docs/leveranciersinbreng/README.md), zonder naam van een echte leverancier of instelling. Voorbeeld: een instelling legt het curriculumontwerp ongestandaardiseerd vast in de onderwijscatalogus, gebruikt wel roosterapplicaties, en zet de keuze van studenten via omwegen en handmatige imports in het studentinformatiesysteem. OKx legt dat naast het ontwerp en de kennisbank en analyseert wat past en wat ontbreekt (gap-fit).
-->

---

<!-- 13. INTEGRATIE IN DE SOLUTIONLAAG (placeholder) -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<div class="fill">

# Integratie in de solutionlaag

</div>

<!--
Placeholder. Bedoeling: de inzichten uit de gap-fit van slide 12 integreren in de solutionlaag, als de volgende uitdaging. Top down en bottom up komen hier samen; de pillen van de titelslide keren terug.
-->

---

<!-- 14. AGENTISCH WERKEN (placeholder) -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<div class="fill">

# Agentisch werken

</div>

<!--
Placeholder. Bedoeling: de werkwijze met harnas, tools en agents. Basis: de lopende band uit presentaties/src/261113_meekijksessie.md, slide "Nou, gewoon... beginnen" (vanaf r. 999), en "Zo zie ik het: van probleem naar oplossing" (r. 621).
-->

---

<!-- 15. GITHUB (placeholder) -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<div class="fill">

# GitHub

</div>

<!--
Placeholder. Bedoeling: GitHub als werkplek: versiebeheer, issues, milestones, pull requests en releases. Mogelijke beelden: repo-inrichting.png, release-branching.png.
-->

---

<!-- 16. UITDAGINGEN (placeholder) -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<div class="fill">

# Uitdagingen

</div>

<!--
Placeholder. Bedoeling: de uitdagingen voor de komende periode: planning en roadmap, en een nieuwe werkwijze die veel onboarding vraagt. Mogelijk beeld: architecture/product-breakdown/img/roadmap-leerroute-1.svg.
-->
