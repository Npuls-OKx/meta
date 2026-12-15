---
theme: default
title: "OKx: van sectorwens tot koppelvlak"
info: "Deck voor de Npuls ArchitectSync: wat OKx integreert, de route door de product breakdown van leerroute tot koppelvlakspecificatie, de bestaande praktijk bij instellingen en de werkwijze met agents."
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
  <div style="font-size: 1.3rem; font-weight: 600; color: var(--np-orange); margin-bottom: 1.4rem;">Top down en bottom up samen in het koppelvlakontwerp</div>
  <div style="display: flex; gap: 0.6rem; font-size: 0.9rem; font-weight: 700; margin-bottom: 1.4rem;">
    <div style="display: flex; align-items: center; gap: 0.35rem; padding: 0.35rem 0.9rem; border-radius: 999px; color: white; background: #874B83;"><carbon-arrow-down />top down</div>
    <div style="display: flex; align-items: center; gap: 0.35rem; padding: 0.35rem 0.9rem; border-radius: 999px; color: white; background: #2D5B8A;"><carbon-flow-connection />koppelvlakontwerp</div>
    <div style="display: flex; align-items: center; gap: 0.35rem; padding: 0.35rem 0.9rem; border-radius: 999px; color: white; background: #4A5560;"><carbon-arrow-up />bottom up</div>
  </div>
  <div style="font-size: 0.95rem; color: var(--np-mid-gray);">OKx &middot; Npuls ArchitectSync &middot; 16 december 2026</div>
</div>

<!--
Kernzin: Top down en bottom up samen in het koppelvlakontwerp
Sleutelwoorden: top down, bottom up, koppelvlakontwerp
### Pitch (Hans)
OKx levert koppelvlakspecificaties voor de onderwijslogistiek in het mbo. In een kwartier laten we zien wat daarvoor nodig is. Van boven komt wat de sector wil, van onder wat instellingen en leveranciers al hebben. Die twee komen samen in het koppelvlakontwerp, de solutionarchitectuur.
### Inhoud (Niek)
De drie pillen zijn de verhaallijn van het deck: eerst top down de route door de product breakdown (slide 4 tot en met 14), dan bottom up de bestaande praktijk (slide 15), dan de integratie in het koppelvlakontwerp (slide 16). Daarna de werkwijze en de uitdagingen.
Bron: architecture/product-breakdown/README.md
Bron: project/sectorketen-viewpoint.md
-->

---

<!-- 2. CONTEXT -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<div class="fill" style="padding: 1rem 2.4rem;">

<h1 style="margin: 0 0 0.5rem;">Opgave OKx</h1>

<div style="display: grid; grid-template-columns: 6.5rem 1fr 6.5rem; gap: 0.7rem; align-items: stretch;">
  <div style="display: flex; flex-direction: column; align-items: center; color: #874B83; font-weight: 700; font-size: 0.85rem; text-align: center;">top down<div style="flex: 1; width: 4px; background: #874B83; margin-top: 0.3rem;"></div><carbon-caret-down style="font-size: 1.8rem; margin-top: -0.6rem;" /><span style="font-weight: 600; font-size: 0.78rem;">wat de sector wil</span></div>
  <div style="display: grid; grid-template-columns: 2rem 1fr; gap: 0.35rem 0.4rem; font-size: 0.9rem;">
    <div style="grid-row: span 3; background: #874B83; color: white; writing-mode: vertical-rl; transform: rotate(180deg); display: flex; align-items: center; justify-content: center; font-weight: 700; font-size: 0.78rem; letter-spacing: 0.06em;">Architectuur</div>
    <div style="display: flex; align-items: center; gap: 0.6rem; padding: 0.4rem 0.8rem; background: #ECEEF5;"><carbon-earth style="font-size: 1.4rem; color: var(--np-dark-gray); flex: none;" /><strong style="width: 11rem;">Sectorarchitectuur</strong><span style="display: flex; flex-direction: column; gap: 0.15rem; font-size: 0.78rem; color: var(--np-dark-gray);"><span><strong style="color: var(--np-ink);">MOSA, HOSA</strong> sectorarchitectuur</span><span><strong style="color: var(--np-ink);">MORA, HORA, ROSA</strong> referentiearchitectuur</span></span></div>
    <div style="display: flex; align-items: center; gap: 0.6rem; padding: 0.4rem 0.8rem; background: #F3E6F2;"><carbon-data-structured style="font-size: 1.4rem; color: #874B83; flex: none;" /><strong style="width: 11rem;">Domeinarchitectuur</strong><span style="font-size: 0.78rem; color: var(--np-dark-gray);">onderwijsflexibilisering, visie en missie, leven lang ontwikkelen</span></div>
    <div style="display: flex; align-items: center; gap: 0.6rem; padding: 0.4rem 0.8rem; background: #E2EBF5;"><carbon-flow-connection style="font-size: 1.4rem; color: #2D5B8A; flex: none;" /><strong style="width: 11rem;">Solutionarchitectuur</strong><span style="font-size: 0.78rem; color: var(--np-dark-gray);">koppelvlakontwerp</span></div>
    <div style="background: #1C6464; color: white; writing-mode: vertical-rl; transform: rotate(180deg); display: flex; align-items: center; justify-content: center; font-weight: 700; font-size: 0.7rem;">Programma</div>
    <div style="display: flex; align-items: center; gap: 0.6rem; padding: 0.55rem 0.8rem; background: #E4F2E8; border: 3px solid #1C6464;"><carbon-document style="font-size: 1.6rem; color: #1C6464; flex: none;" /><strong style="width: 11rem;">Koppelvlak&shy;specificaties</strong><span style="padding: 0.15rem 0.7rem; border-radius: 999px; background: #1C6464; color: white; font-size: 0.78rem; font-weight: 700;">doel OKx</span></div>
    <div style="background: #4A5560; color: white; writing-mode: vertical-rl; transform: rotate(180deg); display: flex; align-items: center; justify-content: center; font-weight: 700; font-size: 0.7rem;">Project</div>
    <div style="display: flex; align-items: center; gap: 0.6rem; padding: 0.4rem 0.8rem; background: white; border: 1px dashed var(--np-mid-gray);"><carbon-tool-box style="font-size: 1.4rem; color: var(--np-dark-gray); flex: none;" /><strong style="width: 11rem;">Implementatie</strong><span style="font-size: 0.78rem; color: var(--np-dark-gray);">gestandaardiseerde koppelvlakken</span></div>
  </div>
  <div style="display: flex; flex-direction: column; align-items: center; color: #4A5560; font-weight: 700; font-size: 0.85rem; text-align: center;"><span style="font-weight: 600; font-size: 0.78rem;">wat er al is</span><carbon-caret-up style="font-size: 1.8rem; margin-bottom: -0.6rem;" /><div style="flex: 1; width: 4px; background: #4A5560; margin-bottom: 0.3rem;"></div>bottom up</div>
</div>

<div class="np-bottomline" style="margin-top: 0.7rem;">OKx levert koppelvlakspecificaties, ontworpen van twee kanten</div>

</div>

<!--
Kernzin: OKx levert koppelvlakspecificaties, ontworpen van twee kanten
Sleutelwoorden: architectuur, programma OKx, project, koppelvlakspecificaties, top down, bottom up
### Pitch (Hans)
Het doel van OKx is het groene vak: koppelvlakspecificaties waar leveranciers tegen bouwen. Erboven ligt de architectuur: wat wil de sector in het algemeen, wat wil het onderwijsdomein, en hoe ontwerpen we het koppelvlak. Eronder ligt het project: de implementatie van gestandaardiseerde koppelvlakken bij instellingen en leveranciers. Van boven komt wat de sector wil, van onder wat er al is. In het koppelvlakontwerp komen die twee samen.
### Inhoud (Niek)
Drie groepen. Architectuur: sectorarchitectuur (wat wil de sector in het algemeen: MOSA, de Middelbaar beroepsonderwijs Sector Architectuur van mbo Digitaal, en HOSA voor het hoger onderwijs; daaronder de referentiearchitecturen MORA, HORA en ROSA, die de bouwstenen leveren waar OKx zijn begrippen tegen legt), domeinarchitectuur (wat wil het onderwijsdomein, zoals onderwijsflexibilisering, visie en missie, leven lang ontwikkelen) en solutionarchitectuur (het koppelvlakontwerp). Programma OKx: de koppelvlakspecificaties, programmadeliverables op basis van de architectuur erboven. Project: de implementatie van gestandaardiseerde koppelvlakken voor onderwijsontwerp en onderwijslogistieke gegevensuitwisseling.
De indeling volgt de vlakken van de product breakdown zonder projectmanagement, en de sectorketen (solutionarchitectuur is daar trede 6, implementatie trede 7). Top down loopt vanaf de sector naar beneden, bottom up vanaf de implementatie naar boven.
Bron: architecture/product-breakdown/README.md, sectie Overzicht
Bron: project/sectorketen-viewpoint.md, sectie De ordening
Bron: https://mbodigitaal.nl/mosa/
-->

---

<!-- 3. DOMEINARCHITECTUUR -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<div class="fill">

# Domeinarchitectuur

<div style="display: grid; grid-template-columns: 1.2fr 1fr; gap: 1.5rem; align-items: center; margin-top: 0.3rem;">
<div style="display: flex; flex-direction: column; gap: 0.35rem; font-size: 0.9rem;">
  <div style="display: flex; align-items: center; gap: 0.6rem; padding: 0.35rem 0.8rem; background: #ECEEF5; color: var(--np-dark-gray);"><carbon-earth style="font-size: 1.3rem;" /><strong>Sectorarchitectuur</strong></div>
  <div style="display: flex; align-items: center; gap: 0.6rem; padding: 0.7rem 0.8rem; margin-left: 1rem; border: 3px dashed var(--np-orange); background: #FFF6F0; color: var(--np-ink);"><carbon-data-structured style="font-size: 1.7rem; color: var(--np-orange);" /><strong style="font-size: 1.05rem;">Domeinarchitectuur</strong><span style="margin-left: auto; display: flex; align-items: center; gap: 0.3rem; padding: 0.2rem 0.7rem; border-radius: 999px; background: var(--np-orange); color: white; font-size: 0.8rem; font-weight: 700;"><carbon-help />wat wil de sector?</span></div>
  <div style="display: flex; align-items: center; gap: 0.6rem; padding: 0.35rem 0.8rem; margin-left: 2rem; background: #E2EBF5; color: var(--np-dark-gray);"><carbon-flow-connection style="font-size: 1.3rem;" /><strong>Solutionarchitectuur</strong></div>
  <div style="display: flex; align-items: center; gap: 0.6rem; padding: 0.35rem 0.8rem; margin-left: 3rem; background: #E4F2E8; color: var(--np-dark-gray);"><carbon-document style="font-size: 1.3rem;" /><strong>Koppelvlakspecificaties</strong></div>
  <div style="display: flex; align-items: center; gap: 0.6rem; padding: 0.35rem 0.8rem; margin-left: 4rem; border: 1px dashed var(--np-mid-gray); background: white; color: var(--np-dark-gray);"><carbon-tool-box style="font-size: 1.3rem;" /><strong>Implementatie</strong></div>
</div>
<div style="display: flex; flex-direction: column; gap: 0.5rem;">
  <div class="eyebrow" style="margin: 0;">Complexe, vaak ongedefinieerde wensen</div>
  <div class="np-card accent-green" style="padding: 0.5rem 0.8rem; display: flex; gap: 0.7rem; align-items: center;"><carbon-map style="font-size: 1.6rem; color: var(--np-green); flex: none;" /><div><strong style="font-size: 0.9rem;">Onderwijsflexibilisering</strong><div style="font-size: 0.78rem; color: var(--np-dark-gray);">negen leerroutes, regulier tot stapelen</div></div></div>
  <div class="np-card accent-pink" style="padding: 0.5rem 0.8rem; display: flex; gap: 0.7rem; align-items: center;"><carbon-view style="font-size: 1.6rem; color: #C9737E; flex: none;" /><div><strong style="font-size: 0.9rem;">Visie en missie</strong></div></div>
  <div class="np-card accent-blue" style="padding: 0.5rem 0.8rem; display: flex; gap: 0.7rem; align-items: center;"><carbon-education style="font-size: 1.6rem; color: var(--np-blue); flex: none;" /><div><strong style="font-size: 0.9rem;">Leven lang ontwikkelen</strong></div></div>
</div>
</div>

<div class="np-bottomline">De domeinarchitectuur is een open plek, met complexe wensen erin</div>

</div>

<!--
Kernzin: De domeinarchitectuur is een open plek, met complexe wensen erin
Sleutelwoorden: domeinarchitectuur, wat wil de sector, complexe wensen
### Pitch (Hans)
Tussen sectorarchitectuur en solutionarchitectuur hoort een architectuur die zegt wat het onderwijsdomein precies wil. Die is er vandaag niet, of niemand heeft haar geregeld. De sector heeft ambitie en referentie, de instellingen hebben systemen, maar de vraag "wat wil de sector?" staat nergens zo precies dat een leverancier ertegen kan bouwen. En de wensen zijn complex en vaak ongedefinieerd: onderwijsflexibilisering met negen leerroutes, de visie en missie van elke instelling, leven lang ontwikkelen.
### Inhoud (Niek)
De trap volgt dezelfde indeling als slide 2. De domeinarchitectuur is gestippeld: zij ontbreekt in de sector, of is niet belegd. Zonder haar vult elke koppeling haar zelf in, met maatwerk als gevolg. OKx vult haar in zover de koppelvlakspecificaties dat nodig hebben; het beheer erna is een vraag aan de sector (zie het besluit in project/sectorketen-viewpoint.md).
Onderwijsflexibilisering: de negen Npuls-leerroutes in drie groepen, standaard route (regulier, temporiseren, versnellen), personaliseren diplomaroute (binnen de instelling, buiten de instelling binnen de sector, over sectoren heen) en modulair studeren (vrije keuze, bundelen, stapelen).
Elke wens brengt eisen mee die regulier onderwijs niet kent: een student bij meer dan een instelling, een resultaat per leeruitkomst, een rooster dat met de keuze meebeweegt.
Bron: presentaties/src/public/platen/leerroutes.png (Npuls)
Bron: architecture/product-breakdown/README.md, sectie Overzicht
-->

---

<!-- 4. PRODUCT BREAKDOWN -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<div style="position: absolute; inset: 0; display: flex; gap: 0.8rem; padding: 0.6rem 1rem 0.6rem 0.8rem;">
  <img src="/platen/product-breakdown.svg" style="height: 100%; width: auto; min-width: 0; object-fit: contain; background: white;" />
  <div style="flex: 1; display: flex; flex-direction: column; justify-content: center; gap: 0.6rem;">
    <h1 style="font-size: 1.6rem !important; line-height: 1.15; margin: 0;">Product breakdown</h1>
    <div style="padding: 0.5rem 0.7rem; background: #E4F2E8; border-left: 5px solid #1C6464; font-size: 0.8rem;"><strong style="color: #1C6464;">Eindproduct</strong><br/>wat OKx oplevert</div>
    <div style="padding: 0.5rem 0.7rem; background: white; border: 1px solid var(--np-light-gray); border-left: 5px solid #874B83; font-size: 0.8rem;"><strong style="color: #874B83;">Alles erboven</strong><br/>nodig om er te komen</div>
    <div style="font-size: 0.68rem; color: var(--np-dark-gray); line-height: 1.5;"><div class="eyebrow" style="font-size: 0.66rem; margin: 0;">Route</div>1 leerroutes, persona's<br/>2 leerroute scenario<br/>3 uitwerking<br/>4 informatiemodel<br/>5 interactieketens<br/>6 bouwblokken<br/>7 koppelvlakspecificatie</div>
  </div>
</div>

<!--
Kernzin: OKx levert de groene eindproducten; alles erboven is nodig om er te komen
Sleutelwoorden: product breakdown, eindproduct, route
### Pitch (Hans)
Dit is de kaart van alles wat OKx maakt. Onderaan in het groen staat wat OKx oplevert: de koppelvlakspecificaties, met de OEAPI-profielen, de adoptiedocumenten en de conformiteitstesten. Alles erboven is nodig om daar te komen. We lopen de route nu van boven naar beneden af, in zeven stappen.
### Inhoud (Niek)
Vlakken: domeinarchitectuur (paars) beschrijft het onderwijsdomein zelf, solutionarchitectuur (blauw) is het koppelvlakontwerp, het eindproduct (groen) is wat leveranciers en instellingen krijgen. Bovenaan los van de vlakken de kaders: PoC-inbreng, leerroutes, persona's, MORA en de bestaande maatwerkkoppelingen van leveranciers. Links projectmanagement. Doorgetrokken pijlen tonen welk product de inhoud levert voor een ander; het getal rechtsboven in een vak is de prioriteit.
De route in zeven stappen, slide 5 tot en met 13: leerroutes en persona's, leerroute scenario, leerroute scenario uitwerking, informatiemodel met begrippenlijst, interactieketens, bouwblokken, koppelvlakspecificatie.
Plaat: presentaties/src/public/platen/product-breakdown.svg, versie 0.2.0 (gelijk aan architecture/product-breakdown/img/product-breakdown-v0.2.0.svg).
Bron: architecture/product-breakdown/README.md
-->

---

<!-- 5. LEERROUTES EN PERSONA'S -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<img src="/platen/product-breakdown-leerroutes-personas-overzicht.svg" class="pb-overzicht" />

<div class="fill pb-slide">

<h1 class="pb-titel">Leerroutes en persona's</h1>

<img src="/platen/product-breakdown-leerroutes-personas.svg" class="pb-uitsnede" />

<div class="pb-voorbeeld">
  <div>
    <div style="position: relative; height: 170px; width: 358px;">
      <img src="/platen/leerroutes.png" style="height: 170px; width: 358px;" />
      <div style="position: absolute; left: 1.2%; top: 44.5%; width: 31.4%; height: 14.6%; border: 3px solid var(--np-orange); border-radius: 999px;"></div>
    </div>
    <div class="pb-bijschrift">Negen leerroutes van Npuls</div>
  </div>
  <div>
    <div style="height: 170px; width: 147px; background: white url(/platen/jochem.png) right center / auto 170px no-repeat; border: 1px solid var(--np-light-gray);"></div>
    <div class="pb-bijschrift">Jochem, leerroute 1</div>
  </div>
  <div style="flex: 1; align-self: center; display: flex; flex-direction: column; gap: 0.35rem;">
    <div class="eyebrow" style="margin: 0; font-size: 0.66rem; letter-spacing: 0.08em;">Voorbeeld uit persona Jochem: wat Jochem ervaart</div>
    <div style="display: grid; grid-template-columns: 1.6rem repeat(3, 1fr); gap: 0.25rem; font-size: 0.76rem; line-height: 1.25;">
      <div></div>
      <div style="font-weight: 700; color: var(--np-ink);">Aanmelden</div>
      <div style="font-weight: 700; color: var(--np-ink);">Inschrijven</div>
      <div style="font-weight: 700; color: var(--np-ink);">Keuzedelen</div>
      <div style="display: flex; align-items: center; color: var(--np-orange); font-size: 1.3rem;"><carbon-user /></div>
      <div style="background: #FFF6F0; border-top: 3px solid var(--np-orange); padding: 0.35rem;">meldt zich aan</div>
      <div style="background: #FFF6F0; border-top: 3px solid var(--np-orange); padding: 0.35rem;">intakegesprek, bewijs van inschrijving</div>
      <div style="background: #FFF6F0; border-top: 3px solid var(--np-orange); padding: 0.35rem;">kiest een keuzedeel</div>
    </div>
  </div>
</div>

<div class="np-bottomline pb-kern">Leerroute en persona maken de wens van de sector concreet</div>

</div>

<!--
Kernzin: Leerroute en persona maken de wens van de sector concreet
Sleutelwoorden: leerroutes, persona, Jochem, studentjourney, instellingsjourney
### Pitch (Hans)
Hier begint top down. Npuls heeft negen leerroutes benoemd. Bij elke leerroute hoort een persona: een fictieve student met een eigen situatie. Jochem is de eerste: hij wil apothekersassistent worden en volgt een voltijd mbo-4-opleiding van drie jaar. Per stap staat wat Jochem meemaakt. Wat de instelling daarvoor doet, staat in het leerroute scenario op de volgende slide.
### Inhoud (Niek)
Rechtsboven het overzicht: de oranje vakken zijn de producten van deze slide, het kader is de uitsnede. De uitsnede toont de buren: de PoC-inbreng en de bestaande maatwerkkoppelingen.
Leerroutes zijn van Npuls; OKx draagt bij (prioriteit 6). Persona's maakt OKx per leerroute. Een persona levert de user stories.
De verdieping rechts komt uit de studentjourney van de persona (elf stappen). Drie stappen, ingekort:
- Aanmelden: Jochem meldt zich aan met de juiste vooropleiding.
- Inschrijven: Jochem voert een intakegesprek en krijgt een bewijs van inschrijving.
- Kiezen keuzedelen: Jochem kiest keuzedelen die passen binnen zijn traject.
De instelling komt terug op slide 6, bij het leerroute scenario, met de detaillering van de intake.
Bron: architecture/docs/specificatie/leerroute-uitwerking/doc/persona_jochem.md
Bron: presentaties/src/public/platen/leerroutes.png, jochem.png (Npuls)
Uitsnede: python3 tools/scripts/snijd-product-breakdown.py --naam leerroutes-personas "Leerroutes+Persona's" --rand 70 50 --verhouding 4.6
Uitvoer: presentaties/src/public/platen/product-breakdown-leerroutes-personas.svg en -overzicht.svg
-->

---

<!-- 6. LEERROUTE SCENARIO -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<img src="/platen/product-breakdown-leerroute-scenario-overzicht.svg" class="pb-overzicht" />

<div class="fill pb-slide">

<h1 class="pb-titel">Leerroute scenario</h1>

<div style="width: calc(100% - 170px);">
<div class="eyebrow" style="margin: 0 0 0.25rem; font-size: 0.66rem; letter-spacing: 0.08em;">Leerroute scenario 1: Jochem</div>
<div style="display:flex;flex-direction:column;gap:0.3rem;margin-top:0;">
<div style="display:flex;align-items:center;gap:0.6rem;background:#E1E9F5;padding:0.42rem 0.8rem;"><div style="width:104px;flex:none;font-weight:700;color:var(--np-ink);font-size:0.8rem;">Instelling</div><div style="flex:1;display:flex;align-items:flex-start;"><div style="flex:1;display:flex;flex-direction:column;align-items:center;gap:0.15rem;min-width:0;"><div style="position:relative;width:2rem;height:2rem;border-radius:50%;background:#fff;border:2px solid #3D68EC;color:#3D68EC;display:flex;align-items:center;justify-content:center;font-size:1.1rem;"><carbon-pen /></div><div style="font-size:0.64rem;font-weight:600;color:var(--np-ink);text-align:center;">Ontwerpen</div></div><div style="flex:1;display:flex;flex-direction:column;align-items:center;gap:0.15rem;min-width:0;"><div style="position:relative;width:2rem;height:2rem;border-radius:50%;background:#fff;border:2px solid #00AF81;color:#00AF81;display:flex;align-items:center;justify-content:center;font-size:1.1rem;"><carbon-event-schedule /><span style="position:absolute;left:-1.75rem;top:0.4rem;color:var(--np-ink);font-size:1rem;display:flex;"><carbon-arrows-horizontal /></span></div><div style="font-size:0.64rem;font-weight:600;color:var(--np-ink);text-align:center;">Plannen</div></div><div style="flex:1;display:flex;flex-direction:column;align-items:center;gap:0.15rem;min-width:0;"><div style="position:relative;width:2rem;height:2rem;border-radius:50%;background:#fff;border:2px solid #3D68EC;color:#3D68EC;display:flex;align-items:center;justify-content:center;font-size:1.1rem;"><carbon-catalog /></div><div style="font-size:0.64rem;font-weight:600;color:var(--np-ink);text-align:center;">Publiceren</div></div><div style="background:#FCE3D6;outline:2px solid #DD784B;border-radius:6px;padding:0.1rem 0;flex:1;display:flex;flex-direction:column;align-items:center;gap:0.15rem;min-width:0;"><div style="position:relative;width:2rem;height:2rem;border-radius:50%;background:#fff;border:2px solid #DD784B;color:#DD784B;display:flex;align-items:center;justify-content:center;font-size:1.1rem;"><carbon-user-follow /></div><div style="font-size:0.64rem;font-weight:600;color:var(--np-ink);text-align:center;">Intake en plaatsen</div></div><div style="flex:1;display:flex;flex-direction:column;align-items:center;gap:0.15rem;min-width:0;"><div style="position:relative;width:2rem;height:2rem;border-radius:50%;background:#fff;border:2px solid #00AF81;color:#00AF81;display:flex;align-items:center;justify-content:center;font-size:1.1rem;"><carbon-calendar /></div><div style="font-size:0.64rem;font-weight:600;color:var(--np-ink);text-align:center;">Roosteren</div></div><div style="flex:1;display:flex;flex-direction:column;align-items:center;gap:0.15rem;min-width:0;"><div style="position:relative;width:2rem;height:2rem;border-radius:50%;background:#fff;border:2px solid #C9A400;color:#C9A400;display:flex;align-items:center;justify-content:center;font-size:1.1rem;"><carbon-education /></div><div style="font-size:0.64rem;font-weight:600;color:var(--np-ink);text-align:center;">Uitvoeren</div></div><div style="flex:1;display:flex;flex-direction:column;align-items:center;gap:0.15rem;min-width:0;"><div style="position:relative;width:2rem;height:2rem;border-radius:50%;background:#fff;border:2px solid #DD784B;color:#DD784B;display:flex;align-items:center;justify-content:center;font-size:1.1rem;"><carbon-user-favorite /></div><div style="font-size:0.64rem;font-weight:600;color:var(--np-ink);text-align:center;">Keuzemomenten</div></div><div style="flex:1;display:flex;flex-direction:column;align-items:center;gap:0.15rem;min-width:0;"><div style="position:relative;width:2rem;height:2rem;border-radius:50%;background:#fff;border:2px solid #00AF81;color:#00AF81;display:flex;align-items:center;justify-content:center;font-size:1.1rem;"><carbon-settings-adjust /></div><div style="font-size:0.64rem;font-weight:600;color:var(--np-ink);text-align:center;">Bijsturen</div></div><div style="flex:1;display:flex;flex-direction:column;align-items:center;gap:0.15rem;min-width:0;"><div style="position:relative;width:2rem;height:2rem;border-radius:50%;background:#fff;border:2px solid #C9A400;color:#C9A400;display:flex;align-items:center;justify-content:center;font-size:1.1rem;"><carbon-certificate /></div><div style="font-size:0.64rem;font-weight:600;color:var(--np-ink);text-align:center;">Diplomeren</div></div></div></div>
<div style="display:flex;align-items:center;gap:0.6rem;background:#EEF1F6;padding:0.42rem 0.8rem;"><div style="width:104px;flex:none;font-weight:700;color:var(--np-ink);font-size:0.8rem;">Student</div><div style="flex:3;"></div><div style="flex:6;display:flex;align-items:flex-start;"><div style="flex:1;display:flex;flex-direction:column;align-items:center;gap:0.15rem;min-width:0;"><div style="position:relative;width:2rem;height:2rem;border-radius:50%;background:#fff;border:2px solid #3D68EC;color:#3D68EC;display:flex;align-items:center;justify-content:center;font-size:1.1rem;"><carbon-search /></div><div style="font-size:0.64rem;font-weight:600;color:var(--np-ink);text-align:center;">Oriënteren</div></div><div style="background:#FCE3D6;outline:2px solid #DD784B;border-radius:6px;padding:0.1rem 0;flex:1;display:flex;flex-direction:column;align-items:center;gap:0.15rem;min-width:0;"><div style="position:relative;width:2rem;height:2rem;border-radius:50%;background:#fff;border:2px solid #DD784B;color:#DD784B;display:flex;align-items:center;justify-content:center;font-size:1.1rem;"><carbon-user-follow /></div><div style="font-size:0.64rem;font-weight:600;color:var(--np-ink);text-align:center;">Aanmelden</div></div><div style="background:#FCE3D6;outline:2px solid #DD784B;border-radius:6px;padding:0.1rem 0;flex:1;display:flex;flex-direction:column;align-items:center;gap:0.15rem;min-width:0;"><div style="position:relative;width:2rem;height:2rem;border-radius:50%;background:#fff;border:2px solid #DD784B;color:#DD784B;display:flex;align-items:center;justify-content:center;font-size:1.1rem;"><carbon-identification /></div><div style="font-size:0.64rem;font-weight:600;color:var(--np-ink);text-align:center;">Inschrijven</div></div><div style="flex:1;display:flex;flex-direction:column;align-items:center;gap:0.15rem;min-width:0;"><div style="position:relative;width:2rem;height:2rem;border-radius:50%;background:#fff;border:2px solid #C9A400;color:#C9A400;display:flex;align-items:center;justify-content:center;font-size:1.1rem;"><carbon-education /></div><div style="font-size:0.64rem;font-weight:600;color:var(--np-ink);text-align:center;">Studeren</div></div><div style="flex:1;display:flex;flex-direction:column;align-items:center;gap:0.15rem;min-width:0;"><div style="position:relative;width:2rem;height:2rem;border-radius:50%;background:#fff;border:2px solid #DD784B;color:#DD784B;display:flex;align-items:center;justify-content:center;font-size:1.1rem;"><carbon-user-favorite /></div><div style="font-size:0.64rem;font-weight:600;color:var(--np-ink);text-align:center;">Kiezen</div></div><div style="flex:1;display:flex;flex-direction:column;align-items:center;gap:0.15rem;min-width:0;"><div style="position:relative;width:2rem;height:2rem;border-radius:50%;background:#fff;border:2px solid #C9A400;color:#C9A400;display:flex;align-items:center;justify-content:center;font-size:1.1rem;"><carbon-task-complete /></div><div style="font-size:0.64rem;font-weight:600;color:var(--np-ink);text-align:center;">Examineren</div></div><div style="flex:1;display:flex;flex-direction:column;align-items:center;gap:0.15rem;min-width:0;"><div style="position:relative;width:2rem;height:2rem;border-radius:50%;background:#fff;border:2px solid #C9A400;color:#C9A400;display:flex;align-items:center;justify-content:center;font-size:1.1rem;"><carbon-certificate /></div><div style="font-size:0.64rem;font-weight:600;color:var(--np-ink);text-align:center;">Diploma</div></div></div></div>
</div>
<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:0.5rem;margin-top:0.45rem;"><div style="background:#fff;border:1px solid var(--np-light-gray);border-top:4px solid #3D68EC;padding:0.5rem 0.65rem;display:flex;gap:0.5rem;align-items:flex-start;"><div style="color:#3D68EC;font-size:1.45rem;line-height:1;flex:none;margin-top:0.1rem;"><carbon-document /></div><div><div style="font-size:0.64rem;letter-spacing:0.08em;text-transform:uppercase;color:var(--np-mid-gray);">Wat</div><div style="font-weight:700;color:var(--np-ink);font-size:0.9rem;">Specificatie</div></div></div><div style="background:#fff;border:1px solid var(--np-light-gray);border-top:4px solid #00AF81;padding:0.5rem 0.65rem;display:flex;gap:0.5rem;align-items:flex-start;"><div style="color:#00AF81;font-size:1.45rem;line-height:1;flex:none;margin-top:0.1rem;"><carbon-calendar /></div><div><div style="font-size:0.64rem;letter-spacing:0.08em;text-transform:uppercase;color:var(--np-mid-gray);">Wanneer</div><div style="font-weight:700;color:var(--np-ink);font-size:0.9rem;">Aanbod</div></div></div><div style="background:#fff;border:1px solid var(--np-light-gray);border-top:4px solid #DD784B;padding:0.5rem 0.65rem;display:flex;gap:0.5rem;align-items:flex-start;"><div style="color:#DD784B;font-size:1.45rem;line-height:1;flex:none;margin-top:0.1rem;"><carbon-link /></div><div><div style="font-size:0.64rem;letter-spacing:0.08em;text-transform:uppercase;color:var(--np-mid-gray);">Wie</div><div style="font-weight:700;color:var(--np-ink);font-size:0.9rem;">Verbintenis</div></div></div><div style="background:#fff;border:1px solid var(--np-light-gray);border-top:4px solid #C9A400;padding:0.5rem 0.65rem;display:flex;gap:0.5rem;align-items:flex-start;"><div style="color:#C9A400;font-size:1.45rem;line-height:1;flex:none;margin-top:0.1rem;"><carbon-result /></div><div><div style="font-size:0.64rem;letter-spacing:0.08em;text-transform:uppercase;color:var(--np-mid-gray);">Behaald</div><div style="font-weight:700;color:var(--np-ink);font-size:0.9rem;">Resultaat</div></div></div></div>
</div>

<div style="display: flex; align-items: center; gap: 0.5rem; margin-top: 0.55rem;">
<div style="width: 2.4rem; flex: none; font-size: 1.8rem; color: #DD784B; display: flex; justify-content: center;"><carbon-zoom-in /></div>
<div style="flex: 1; display: grid; grid-template-columns: repeat(5, 1fr); gap: 0.4rem;"><div style="background:#fff;border:1px solid var(--np-light-gray);border-top:4px solid #DD784B;padding:0.35rem 0.5rem;"><div style="display:flex;align-items:center;gap:0.35rem;"><span style="width:1.3rem;height:1.3rem;border-radius:50%;background:#DD784B;color:#fff;font-weight:700;font-size:0.72rem;display:flex;align-items:center;justify-content:center;flex:none;">B</span><span style="font-weight:700;font-size:0.8rem;color:var(--np-ink);">Beleid</span></div><div style="font-size:0.72rem;color:var(--np-dark-gray);margin-top:0.2rem;line-height:1.25;">moment keuzedeelkeuze</div></div><div style="background:#fff;border:1px solid var(--np-light-gray);border-top:4px solid #DD784B;padding:0.35rem 0.5rem;"><div style="display:flex;align-items:center;gap:0.35rem;"><span style="width:1.3rem;height:1.3rem;border-radius:50%;background:#DD784B;color:#fff;font-weight:700;font-size:0.72rem;display:flex;align-items:center;justify-content:center;flex:none;">O</span><span style="font-weight:700;font-size:0.8rem;color:var(--np-ink);">Organisatie</span></div><div style="font-size:0.72rem;color:var(--np-dark-gray);margin-top:0.2rem;line-height:1.25;">SLB'er doet intake</div></div><div style="background:#fff;border:1px solid var(--np-light-gray);border-top:4px solid #DD784B;padding:0.35rem 0.5rem;"><div style="display:flex;align-items:center;gap:0.35rem;"><span style="width:1.3rem;height:1.3rem;border-radius:50%;background:#DD784B;color:#fff;font-weight:700;font-size:0.72rem;display:flex;align-items:center;justify-content:center;flex:none;">P</span><span style="font-weight:700;font-size:0.8rem;color:var(--np-ink);">Proces</span></div><div style="font-size:0.72rem;color:var(--np-dark-gray);margin-top:0.2rem;line-height:1.25;">aanmelden tot plaatsen</div></div><div style="background:#fff;border:1px solid var(--np-light-gray);border-top:4px solid #DD784B;padding:0.35rem 0.5rem;"><div style="display:flex;align-items:center;gap:0.35rem;"><span style="width:1.3rem;height:1.3rem;border-radius:50%;background:#DD784B;color:#fff;font-weight:700;font-size:0.72rem;display:flex;align-items:center;justify-content:center;flex:none;">S</span><span style="font-weight:700;font-size:0.8rem;color:var(--np-ink);">Systeem</span></div><div style="font-size:0.72rem;color:var(--np-dark-gray);margin-top:0.2rem;line-height:1.25;">centraal aanmelden, KRS</div></div><div style="background:#fff;border:1px solid var(--np-light-gray);border-top:4px solid #DD784B;padding:0.35rem 0.5rem;"><div style="display:flex;align-items:center;gap:0.35rem;"><span style="width:1.3rem;height:1.3rem;border-radius:50%;background:#DD784B;color:#fff;font-weight:700;font-size:0.72rem;display:flex;align-items:center;justify-content:center;flex:none;">I</span><span style="font-weight:700;font-size:0.8rem;color:var(--np-ink);">Informatie</span></div><div style="font-size:0.72rem;color:var(--np-dark-gray);margin-top:0.2rem;line-height:1.25;">persoon, verbintenis, groep</div></div></div>
</div>

<div class="np-bottomline pb-kern">Per stap de detaillering in vijf dimensies</div>

</div>

<!--
Kernzin: Per stap de detaillering in vijf dimensies
Sleutelwoorden: leerroute scenario, wat, wanneer, wie, BOPSI, intake en plaatsen
### Pitch (Hans)
Uit de persona volgt het leerroute scenario. Bovenin de reis van Jochem: wat de instelling doet en wat Jochem doet, van ontwerpen tot diploma. Elke kleur is een vraag: wat wordt er aangeboden, wanneer, en wie doet mee. Voor Jochem is er van alles precies een, en dat doet elke instelling al redelijk goed. Daarna gaan we per stap de diepte in. Hier de intake en het plaatsen: welk beleid geldt er, wie doet het, welk proces loopt er, welke systemen doen mee en welke informatie ontstaat er.
### Inhoud (Niek)
Bovenin de eindstand van de slide "Jochem: een opleiding" uit de meekijksessie van 13 november, zonder klikstappen: blauw is wat (specificatie), groen is wanneer (aanbod), oranje is wie (verbintenis), geel is behaald (resultaat). De slotregel daar ("Dit doet elke instelling al, en het gaat redelijk goed") en de regels onder de vier kaarten (een opleiding, een rooster, een inschrijving, een diploma) staan hier in de pitch. Uitgelicht in oranje: fase 3, instroom, intake en plaatsing.
De onderste rij is de BOPSI-detaillering (beleid, organisatie, proces, systeem, informatie) van die stap, ingekort uit de leerroute-uitwerking van leerroute 1:
- Beleid: het instellingsbeleid bepaalt wanneer een student zijn keuzedeel aanmeldt: bij de intake, definitief of voorlopig, of pas als de keuzedeelruimte nadert (procesbeeld, beslissing 8).
- Organisatie: de SLB'er uit het team onderwijsbegeleiding voert de intake met Jochem.
- Proces: oriënteren, aanmelden, intake en plaatsen (fase 3, student journey stap 1 tot en met 4).
- Systeem: de voorziening voor centraal aanmelden, de intake en de kernregistratie (KRS); de KRS wordt bron voor persoon en plaatsing. De leerroute-uitwerking noemt hier nog het intakesysteem; in de interactieketen student-instroom (slide 9) is de intake een toestandswijziging binnen de KRS.
- Informatie: Persoon, opleidingsverbintenis en opleidingsprogramma-verbintenis, en een eerste plaatsingsgroep.
In de leerroute-uitwerking van leerroute 2 staat dezelfde indeling als tabel "Randvoorwaarden, negen concern-dimensies"; voor leerroute 1 is ze verdeeld over de fasen.
Bron: presentaties/src/261113_meekijksessie.md, slide "Jochem: één opleiding"
Bron: architecture/docs/specificatie/leerroute-uitwerking/doc/leerroute-uitwerking-lr1.md, secties "De procesbeleving achter 'regulier' onderwijs" en "Fase 3, Instroom, intake en plaatsing"
-->

---

<!-- 7. LEERROUTE SCENARIO UITWERKING -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<img src="/platen/product-breakdown-scenario-uitwerking-overzicht.svg" class="pb-overzicht" />

<div class="fill pb-slide">

<h1 class="pb-titel">Leerroute scenario uitwerking</h1>

<div style="display: flex; gap: 0.9rem; align-items: flex-start; margin-top: 0.3rem;">
  <div style="flex: none;">
    <div class="pb-bijschrift" style="margin: 0 0 0.2rem; color: var(--np-green);">Processtap: wat ontstaat er</div>
    <img src="/platen/jochem-f2-01-planbaar.png" style="height: 300px; width: auto; display: block; background: white; border: 1px solid var(--np-light-gray);" />
    <div class="pb-bijschrift">Jochem F2-01: specificatie planbaar</div>
  </div>
  <div style="flex: 1; min-width: 0; margin-top: 3.2rem;">
    <div class="pb-bijschrift" style="margin: 0 0 0.2rem; color: var(--np-orange);">Uitwisseling: welk systeem stuurt wat naar welk systeem</div>
    <div style="width: 100%; aspect-ratio: 1295 / 400; background: white url(/platen/jochem-f3-07-uitwisseling.svg) 0 0 / 100% auto no-repeat; border: 2px solid var(--np-orange);"></div>
    <div class="pb-bijschrift">Jochem F3-07: CAMBO stuurt inschrijving en verbintenissen naar de KRS</div>
  </div>
</div>

<div class="np-bottomline pb-kern">De uitwerking legt elke stap naast het informatiemodel, en vindt zo de uitwisselingen</div>

</div>

<!--
Kernzin: De uitwerking legt elke stap naast het informatiemodel, en vindt zo de uitwisselingen
Sleutelwoorden: uitwerking, processtap, objecttype, toestand, uitwisseling
### Pitch (Hans)
Daarna gaan we per stap in detail. Links een processtap: de onderwijsontwerper maakt de opleiding van Jochem planbaar, en we zien welke gegevens er ontstaan en in welke toestand. Rechts een uitwisseling: na de intake stuurt de voorziening voor centraal aanmelden Jochem en zijn verbintenissen naar de kernregistratie van de school. Zo'n uitwisseling is precies waar een koppelvlak nodig is. Dat is de brug naar de interactieketens.
### Inhoud (Niek)
Links regel F2-01 uit de voorbeelduitwerking van Jochem: rol onderwijsontwerper, processtap "specificatie aanvullen tot planbare specificatie", drie lagen specificatie (opleidingsprogramma, onderwijseenheid, leeronderdeel), alle in de toestand planbaar.
Rechts regel F3-07, een uitwisselingsstap: van de Voorziening Centraal Aanmelden (CAMBO) naar het Kernregistratie systeem studenten (KRS) gaan de inschrijving, de persoon Jochem (met de rol student) en zijn verbintenissen op opleiding en opleidingsprogramma, in de toestand ingeschreven. De stroom staat op hoofdplaat 1.7.2 zonder koppelingspecificatie. In de interactieketen student-instroom wordt dit IS-SI-01 (slide 9 en 11).
Op het beeld is de toelichting onder de regel weggesneden; die staat in de bron.
De uitwerking levert de functionele eisen per uitwisseling. Ze wordt getoetst tegen de informatiemodelplaat en de hoofdplaat (skill okx-leerroute-uitwerking-model).
Bron: presentaties/src/public/platen/jochem-f2-01-planbaar.png
Bron: architecture/model/informatiemodel/img/regels/f3-07-cambo-stuurt-inschrijving-en-verbintenissen-naar-de-kernregistratie.svg, gekopieerd als presentaties/src/public/platen/jochem-f3-07-uitwisseling.svg
-->

---

<!-- 8. INFORMATIEMODEL EN BEGRIPPENLIJST -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<img src="/platen/product-breakdown-informatiemodel-overzicht.svg" class="pb-overzicht" />

<div class="fill pb-slide">

<h1 class="pb-titel">Informatiemodel en begrippenlijst</h1>

<div style="display: grid; grid-template-columns: 1fr 9.5rem 400px; gap: 1rem; align-items: start; margin-top: 0.4rem; width: calc(100% - 0px);">
  <div style="margin-top: 3rem;">
    <div style="display:inline-flex;align-items:center;gap:0.35rem;margin-bottom:0.3rem;"><span style="padding:0.1rem 0.55rem;border-radius:999px;background:#874B83;color:#fff;font-size:0.7rem;font-weight:700;white-space:nowrap;flex:none;">MIM 1</span><span style="font-size:0.74rem;font-weight:700;color:var(--np-ink);">begrippen</span></div>
    <div style="display: flex; flex-direction: column; gap: 0.4rem;">
      <div style="background:#fff;border:1px solid var(--np-light-gray);border-left:4px solid #874B83;padding:0.4rem 0.6rem;"><div style="font-weight:700;font-size:0.84rem;color:var(--np-ink);">Onderwijsspecificatie</div><div style="font-size:0.74rem;color:var(--np-dark-gray);line-height:1.3;margin-top:0.15rem;">Het herbruikbare ontwerp van een onderwijsonderdeel, los van wanneer het draait en wie eraan meedoet</div></div>
      <div style="background:#fff;border:1px solid var(--np-light-gray);border-left:4px solid #874B83;padding:0.4rem 0.6rem;"><div style="font-weight:700;font-size:0.84rem;color:var(--np-ink);">Onderwijsaanbod</div><div style="font-size:0.74rem;color:var(--np-dark-gray);line-height:1.3;margin-top:0.15rem;">Een specificatie die is ingepland: een periode, een capaciteit en waar van toepassing plek, docent en tijd</div></div>
    </div>
  </div>
  <div style="margin-top: 3rem;">
    <div style="display:inline-flex;align-items:center;gap:0.35rem;margin-bottom:0.3rem;"><span style="padding:0.1rem 0.55rem;border-radius:999px;background:#874B83;color:#fff;font-size:0.7rem;font-weight:700;white-space:nowrap;flex:none;">MIM 2</span><span style="font-size:0.74rem;font-weight:700;color:var(--np-ink);">relaties</span></div>
    <div style="display: flex; flex-direction: column;">
      <div style="background:#2D5B8A;color:#fff;font-weight:700;font-size:0.78rem;padding:0.35rem 0.5rem;text-align:center;border-radius:4px;">Specificatie</div><div style="display:flex;flex-direction:column;align-items:center;font-size:0.66rem;color:var(--np-dark-gray);line-height:1.1;padding:0.1rem 0;"><span>ingepland als</span><carbon-arrow-down style="font-size:0.9rem;" /></div><div style="background:#1C6464;color:#fff;font-weight:700;font-size:0.78rem;padding:0.35rem 0.5rem;text-align:center;border-radius:4px;">Aanbod</div><div style="display:flex;flex-direction:column;align-items:center;font-size:0.66rem;color:var(--np-dark-gray);line-height:1.1;padding:0.1rem 0;"><span>ingeschreven op</span><carbon-arrow-down style="font-size:0.9rem;" /></div><div style="background:#DD784B;color:#fff;font-weight:700;font-size:0.78rem;padding:0.35rem 0.5rem;text-align:center;border-radius:4px;">Verbintenis</div><div style="display:flex;flex-direction:column;align-items:center;font-size:0.66rem;color:var(--np-dark-gray);line-height:1.1;padding:0.1rem 0;"><span>levert</span><carbon-arrow-down style="font-size:0.9rem;" /></div><div style="background:#C9A400;color:#fff;font-weight:700;font-size:0.78rem;padding:0.35rem 0.5rem;text-align:center;border-radius:4px;">Resultaat</div>
    </div>
  </div>
  <div style="margin-top: 3rem;">
    <div style="display:inline-flex;align-items:center;gap:0.35rem;margin-bottom:0.3rem;"><span style="padding:0.1rem 0.55rem;border-radius:999px;background:#874B83;color:#fff;font-size:0.7rem;font-weight:700;white-space:nowrap;flex:none;">MIM 2</span><span style="font-size:0.74rem;font-weight:700;color:var(--np-ink);">informatiemodel</span></div>
    <div style="width:400px;height:170px;background:white url(/platen/informatiemodel-v0.2.jpg) -191px -82px / 643px auto no-repeat;border:1px solid var(--np-light-gray);"></div>
    
  </div>
</div>

<div class="np-bottomline pb-kern">Begrippen met definitie, objecttypen met relaties</div>

</div>

<!--
Kernzin: Begrippen met definitie, objecttypen met relaties
Sleutelwoorden: MIM 1, MIM 2, begrippenlijst, informatiemodel, specificatie, aanbod, verbintenis, resultaat
### Pitch (Hans)
Alle stappen samen leveren een gedeelde taal op. De begrippenlijst geeft elk begrip een definitie, zoals onderwijsspecificatie en onderwijsaanbod. Het informatiemodel legt de samenhang vast: een specificatie wordt ingepland als aanbod, een student schrijft zich in op dat aanbod en krijgt zo een verbintenis, en op die verbintenis ontstaat het resultaat. Elk systeem spreekt dan dezelfde taal.
### Inhoud (Niek)
OKx werkt volgens MIM, het Metamodel Informatiemodellering van Geonovum. MIM niveau 1 is het model van begrippen: de begrippenlijst. MIM niveau 2 is het conceptuele informatiemodel: objecttypen en hun relaties. Niveau 3 (logisch) en 4 (technisch) volgen in de bouwblokken en de OEAPI-profielen.
Links twee definities letterlijk uit de begrippenlijst (op de slide zonder herkomstregel), beide begrippenfamilies, beide een verbijzondering van onderwijsaanbod (koi) uit ROSA-KOI: KOI vat ontwerp en uitvoering samen, OKx splitst ze in specificatie en aanbod.
In het midden de conceptuele relaties tussen vier begrippenfamilies. De labels zijn een samenvatting: aanbod is een ingeplande specificatie; aanmelden gebeurt op aanbod en inschrijven is de verbintenis (ontwerpkeuze 13); resultaten ontstaan op de verbintenis (ontwerpkeuze 7). Op de plaat heten de relaties "Leidt tot", "Op basis van" en "middels".
Rechts de bovenste rijen van het informatiemodel v0.2: de kolommen onderwijsspecificatie, onderwijsaanbod, onderwijsverbintenis en onderwijsresultaat, voor opleiding, opleidingsprogramma, keuzedeel en minor. Het model kent zeven begrippenfamilies; daarnaast het kwalificatiekader, het onderwijskundig kader van de instelling met de leeruitkomst, en de resultaatstructuur.
Bron: architecture/docs/specificatie/begrippen/begrippenlijst.md, tabel Begrippenfamilies
Bron: architecture/model/informatiemodel/informatiemodel.md, sectie Ontwerpkeuzes
Bron: presentaties/src/public/platen/informatiemodel-v0.2.jpg
-->

---

<!-- 9. INTERACTIEKETENS: DE PLAAT -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<img src="/platen/product-breakdown-interactieketens-overzicht.svg" class="pb-overzicht" />

<div class="fill pb-slide">

<h1 class="pb-titel">Interactieketen student-instroom</h1>

<div style="display: flex; gap: 0.9rem; align-items: flex-start; margin-top: 0.2rem;">
  <div style="flex: none;">
    <img src="/platen/interactieketen-student-instroom-hoofdplaat.svg" style="height: 372px; width: auto; display: block; background: white; border: 1px solid var(--np-light-gray);" />
  </div>
  <div style="flex: 1; display: flex; flex-direction: column; gap: 0.35rem; font-size: 0.76rem; font-weight: 600; color: var(--np-ink); margin-top: 6.8rem;">
    <div class="eyebrow" style="margin: 0; font-size: 0.66rem;">Van aanmelden tot de start</div>
    <div style="display:flex;align-items:center;gap:0.4rem;"><span style="flex:none;padding:0.05rem 0.4rem;border:1.5px solid #d9531e;border-radius:4px;color:#d9531e;font-weight:700;font-size:0.68rem;">IS-SI-01</span><span>aanmelding binnen</span></div><div style="display:flex;align-items:center;gap:0.4rem;"><span style="flex:none;padding:0.05rem 0.4rem;border:1.5px solid #d9531e;border-radius:4px;color:#d9531e;font-weight:700;font-size:0.68rem;">IS-SI-02</span><span>verbintenis naar keuzesysteem</span></div><div style="display:flex;align-items:center;gap:0.4rem;"><span style="flex:none;padding:0.05rem 0.4rem;border:1.5px solid #d9531e;border-radius:4px;color:#d9531e;font-weight:700;font-size:0.68rem;">IS-SI-03</span><span>groepen naar planning</span></div><div style="display:flex;align-items:center;gap:0.4rem;"><span style="flex:none;padding:0.05rem 0.4rem;border:1.5px solid #d9531e;border-radius:4px;color:#d9531e;font-weight:700;font-size:0.68rem;">IS-SI-04</span><span>roosteren</span></div><div style="display:flex;align-items:center;gap:0.4rem;"><span style="flex:none;padding:0.05rem 0.4rem;border:1.5px solid #d9531e;border-radius:4px;color:#d9531e;font-weight:700;font-size:0.68rem;">IS-SI-05</span><span>rooster naar keuzesysteem</span></div><div style="display:flex;align-items:center;gap:0.4rem;"><span style="flex:none;padding:0.05rem 0.4rem;border:1.5px solid #d9531e;border-radius:4px;color:#d9531e;font-weight:700;font-size:0.68rem;">IS-SI-06</span><span>verbintenis naar leeromgeving</span></div><div style="display:flex;align-items:center;gap:0.4rem;"><span style="flex:none;padding:0.05rem 0.4rem;border:1.5px solid #d9531e;border-radius:4px;color:#d9531e;font-weight:700;font-size:0.68rem;">IS-SI-07</span><span>resultaatstructuur naar studentvolgsysteem</span></div>
  </div>
</div>

<div class="np-bottomline pb-kern">Een interactieketen verbindt systemen tot een stuk onderwijsproces</div>

</div>

<!--
Kernzin: Een interactieketen verbindt systemen tot een stuk onderwijsproces
Sleutelwoorden: interactieketen, student-instroom, informatiestromen, hoofdplaat
### Pitch (Hans)
Uit de uitwerking volgt welke systemen wat aan elkaar moeten doorgeven. Die stromen knippen we in ketens: een reeks uitwisselingen die samen een stuk onderwijsproces afmaakt. Dit is de keten van aanmelden tot de start van de opleiding: zeven stromen, van de aanmelding tot het moment dat Jochem een rooster heeft en in de leeromgeving staat.
### Inhoud (Niek)
Het beeld is de hoofdplaat v1.7 met de zeven informatiestromen van de keten student-instroom uitgelicht in oranje en de componenten die meedoen omlijnd in blauw. Het linkervlak (onderwijsontwikkeling) is grijs: dat is de keten onderwijsaanbod.
IS-SI-01 tot en met 07 lopen van de voorziening voor centraal aanmelden via de kernregistratie naar studentkeuzesysteem, planning, rooster en leeromgeving, en van de onderwijscatalogus naar het studentvolgsysteem. De intake valt buiten de keten: dat is een toestandswijziging binnen de kernregistratie.
Status: de interactieketen student-instroom staat in concept op de branch 386-interactieketen-aanmelden-tot-start; alle diensten hebben de stand voorstel. Niets op deze en de volgende drie slides is vastgesteld.
Leerroute 1 kent daarnaast de ketens onderwijsaanbod en bijsturen.
Bron: architecture/docs/specificatie/interactieketen-student-instroom/README.md, kop 1 "De informatiestromen" (branch 386), beeld img/hoofdplaat-student-instroom.svg, gekopieerd als presentaties/src/public/platen/interactieketen-student-instroom-hoofdplaat.svg
-->

---

<!-- 10. INTERACTIEKETENS: DE VOLGORDE -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<img src="/platen/product-breakdown-interactieketens-overzicht.svg" class="pb-overzicht" />

<div class="fill pb-slide">

<h1 class="pb-titel">Interactieketen in volgorde</h1>

<div style="display: flex; gap: 0.8rem; align-items: flex-start;">
<div class="sis-mermaid" style="flex: none; width: 540px; --h: 372px;">

```mermaid
sequenceDiagram
    autonumber
    participant CA as Centraal aanmelden
    participant KRS as KRS
    participant SKS as SKS
    participant P as Planning
    participant R as Rooster
    participant LMS as LMS
    rect rgba(59, 130, 246, 0.14)
        Note over CA,KRS: IS-SI-01
        CA->>KRS: aanmelding
        KRS-->>CA: uitkomst
    end
    rect rgba(16, 185, 129, 0.14)
        Note over KRS,SKS: IS-SI-02
        KRS->>SKS: student, verbintenissen
    end
    rect rgba(245, 158, 11, 0.14)
        Note over KRS,P: IS-SI-03
        KRS->>P: plaatsingsgroepen
    end
    rect rgba(168, 85, 247, 0.14)
        Note over P,R: IS-SI-04
        P->>R: te roosteren
        R-->>P: rooster
    end
    rect rgba(239, 68, 68, 0.14)
        Note over R,SKS: IS-SI-05
        R->>SKS: geroosterd
    end
    rect rgba(99, 102, 241, 0.14)
        Note over KRS,LMS: IS-SI-06
        KRS->>LMS: verbintenis
    end
```

</div>
<div style="flex: 1; min-width: 0; margin-top: 4rem;">
<v-switch>
<template #0><div class="sis-paneel"><img src="/platen/interactieketen-student-instroom-hoofdplaat.svg" style="width:100%;height:100%;object-fit:contain;display:block;" /></div><div class="pb-bijschrift">De hele keten op de hoofdplaat</div></template>
<template #1><div class="sis-paneel"><svg viewBox="1250 1080 800 491" style="width:100%;height:100%;display:block;background:white;"><defs><marker id="sis1" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="4" markerHeight="4" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="#d9531e"/></marker></defs><image href="/platen/interactieketen-student-instroom-hoofdplaat.svg" x="0" y="0" width="3377" height="1879"/><rect x="0" y="0" width="3377" height="1879" fill="white" fill-opacity="0.62"/><rect x="1511" y="1468" width="116" height="89" rx="6" fill="rgba(59,130,246,0.18)" stroke="#1f6feb" stroke-width="6"/><rect x="1417" y="1134" width="477" height="63" rx="6" fill="rgba(59,130,246,0.18)" stroke="#1f6feb" stroke-width="6"/><path d="M1569,1472 L1569,1193" fill="none" stroke="rgba(59,130,246,0.45)" stroke-width="26" stroke-linejoin="round"/><path d="M1569,1472 L1569,1193" fill="none" stroke="#d9531e" stroke-width="7" stroke-linejoin="round" marker-end="url(#sis1)"/><rect x="1558" y="1318" width="140" height="46" rx="6" fill="#fff" stroke="#d9531e" stroke-width="3"/><text x="1628" y="1350" text-anchor="middle" fill="#d9531e" style="font-size:28px;font-weight:700;font-family:Segoe UI, Arial, sans-serif;">IS-SI-01</text></svg></div><div class="pb-bijschrift">IS-SI-01: de aanmelding de instelling in</div></template>
<template #2><div class="sis-paneel"><svg viewBox="1350 660 1080 663" style="width:100%;height:100%;display:block;background:white;"><defs><marker id="sis2" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="4" markerHeight="4" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="#d9531e"/></marker></defs><image href="/platen/interactieketen-student-instroom-hoofdplaat.svg" x="0" y="0" width="3377" height="1879"/><rect x="0" y="0" width="3377" height="1879" fill="white" fill-opacity="0.62"/><rect x="1417" y="1134" width="477" height="63" rx="6" fill="rgba(16,185,129,0.18)" stroke="#1f6feb" stroke-width="6"/><rect x="1669" y="722" width="683" height="93" rx="6" fill="rgba(16,185,129,0.18)" stroke="#1f6feb" stroke-width="6"/><path d="M1890,1169.4 L2123.8,1169.4 L2123.8,941" fill="none" stroke="rgba(16,185,129,0.45)" stroke-width="26" stroke-linejoin="round"/><path d="M2125.5,926 L2125.5,811" fill="none" stroke="rgba(16,185,129,0.45)" stroke-width="26" stroke-linejoin="round"/><path d="M1890,1169.4 L2123.8,1169.4 L2123.8,941" fill="none" stroke="#d9531e" stroke-width="7" stroke-linejoin="round" marker-end="url(#sis2)"/><path d="M2125.5,926 L2125.5,811" fill="none" stroke="#d9531e" stroke-width="7" stroke-linejoin="round" marker-end="url(#sis2)"/><rect x="1937" y="1169" width="140" height="46" rx="6" fill="#fff" stroke="#d9531e" stroke-width="3"/><text x="2007" y="1201" text-anchor="middle" fill="#d9531e" style="font-size:28px;font-weight:700;font-family:Segoe UI, Arial, sans-serif;">IS-SI-02</text></svg></div><div class="pb-bijschrift">IS-SI-02: de verbintenis naar het studentkeuzesysteem</div></template>
<template #3><div class="sis-paneel"><svg viewBox="1100 300 1500 920" style="width:100%;height:100%;display:block;background:white;"><defs><marker id="sis3" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="4" markerHeight="4" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="#d9531e"/></marker></defs><image href="/platen/interactieketen-student-instroom-hoofdplaat.svg" x="0" y="0" width="3377" height="1879"/><rect x="0" y="0" width="3377" height="1879" fill="white" fill-opacity="0.62"/><rect x="1417" y="1134" width="477" height="63" rx="6" fill="rgba(245,158,11,0.18)" stroke="#1f6feb" stroke-width="6"/><rect x="1228" y="345" width="393" height="81" rx="6" fill="rgba(245,158,11,0.18)" stroke="#1f6feb" stroke-width="6"/><path d="M1435,1138 L1435,422" fill="none" stroke="rgba(245,158,11,0.45)" stroke-width="26" stroke-linejoin="round"/><path d="M1435,1138 L1435,422" fill="none" stroke="#d9531e" stroke-width="7" stroke-linejoin="round" marker-end="url(#sis3)"/><rect x="1424" y="757" width="140" height="46" rx="6" fill="#fff" stroke="#d9531e" stroke-width="3"/><text x="1494" y="789" text-anchor="middle" fill="#d9531e" style="font-size:28px;font-weight:700;font-family:Segoe UI, Arial, sans-serif;">IS-SI-03</text></svg></div><div class="pb-bijschrift">IS-SI-03: plaatsingsgroepen naar planning</div></template>
<template #4><div class="sis-paneel"><svg viewBox="1180 150 1350 828" style="width:100%;height:100%;display:block;background:white;"><defs><marker id="sis4" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="4" markerHeight="4" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="#d9531e"/></marker></defs><image href="/platen/interactieketen-student-instroom-hoofdplaat.svg" x="0" y="0" width="3377" height="1879"/><rect x="0" y="0" width="3377" height="1879" fill="white" fill-opacity="0.62"/><rect x="1228" y="345" width="393" height="81" rx="6" fill="rgba(168,85,247,0.18)" stroke="#1f6feb" stroke-width="6"/><rect x="2136" y="345" width="310" height="81" rx="6" fill="rgba(168,85,247,0.18)" stroke="#1f6feb" stroke-width="6"/><path d="M1617,363 L2140,363" fill="none" stroke="rgba(168,85,247,0.45)" stroke-width="26" stroke-linejoin="round"/><path d="M1617,363 L2140,363" fill="none" stroke="#d9531e" stroke-width="7" stroke-linejoin="round" marker-end="url(#sis4)"/><rect x="1809" y="363" width="140" height="46" rx="6" fill="#fff" stroke="#d9531e" stroke-width="3"/><text x="1879" y="395" text-anchor="middle" fill="#d9531e" style="font-size:28px;font-weight:700;font-family:Segoe UI, Arial, sans-serif;">IS-SI-04</text></svg></div><div class="pb-bijschrift">IS-SI-04: roosteren van de leergelegenheden</div></template>
<template #5><div class="sis-paneel"><svg viewBox="1650 280 1100 675" style="width:100%;height:100%;display:block;background:white;"><defs><marker id="sis5" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="4" markerHeight="4" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="#d9531e"/></marker></defs><image href="/platen/interactieketen-student-instroom-hoofdplaat.svg" x="0" y="0" width="3377" height="1879"/><rect x="0" y="0" width="3377" height="1879" fill="white" fill-opacity="0.62"/><rect x="2136" y="345" width="310" height="81" rx="6" fill="rgba(239,68,68,0.18)" stroke="#1f6feb" stroke-width="6"/><rect x="1669" y="722" width="683" height="93" rx="6" fill="rgba(239,68,68,0.18)" stroke="#1f6feb" stroke-width="6"/><path d="M2154,422 L2154,726" fill="none" stroke="rgba(239,68,68,0.45)" stroke-width="26" stroke-linejoin="round"/><path d="M2154,422 L2154,726" fill="none" stroke="#d9531e" stroke-width="7" stroke-linejoin="round" marker-end="url(#sis5)"/><rect x="2026" y="543" width="140" height="46" rx="6" fill="#fff" stroke="#d9531e" stroke-width="3"/><text x="2096" y="575" text-anchor="middle" fill="#d9531e" style="font-size:28px;font-weight:700;font-family:Segoe UI, Arial, sans-serif;">IS-SI-05</text></svg></div><div class="pb-bijschrift">IS-SI-05: het rooster naar het studentkeuzesysteem</div></template>
<template #6><div class="sis-paneel"><svg viewBox="1400 450 1900 1166" style="width:100%;height:100%;display:block;background:white;"><defs><marker id="sis6" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="4" markerHeight="4" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="#d9531e"/></marker></defs><image href="/platen/interactieketen-student-instroom-hoofdplaat.svg" x="0" y="0" width="3377" height="1879"/><rect x="0" y="0" width="3377" height="1879" fill="white" fill-opacity="0.62"/><rect x="1417" y="1134" width="477" height="63" rx="6" fill="rgba(99,102,241,0.18)" stroke="#1f6feb" stroke-width="6"/><rect x="2967" y="722" width="278" height="117" rx="6" fill="rgba(99,102,241,0.18)" stroke="#1f6feb" stroke-width="6"/><path d="M1890,1169.4 L2123.8,1169.4 L2123.8,941" fill="none" stroke="rgba(99,102,241,0.45)" stroke-width="26" stroke-linejoin="round"/><path d="M2133,933.5 L3082,933.5 L3082,835" fill="none" stroke="rgba(99,102,241,0.45)" stroke-width="26" stroke-linejoin="round"/><path d="M1890,1169.4 L2123.8,1169.4 L2123.8,941" fill="none" stroke="#d9531e" stroke-width="7" stroke-linejoin="round"/><path d="M2133,933.5 L3082,933.5 L3082,835" fill="none" stroke="#d9531e" stroke-width="7" stroke-linejoin="round" marker-end="url(#sis6)"/><rect x="2594" y="888" width="140" height="46" rx="6" fill="#fff" stroke="#d9531e" stroke-width="3"/><text x="2664" y="920" text-anchor="middle" fill="#d9531e" style="font-size:28px;font-weight:700;font-family:Segoe UI, Arial, sans-serif;">IS-SI-06</text></svg></div><div class="pb-bijschrift">IS-SI-06: de verbintenis naar de leeromgeving</div></template>
</v-switch>
</div>
</div>

<div class="np-bottomline pb-kern">Elke stap in de volgorde is een lijn op de plaat</div>

</div>

<!--
Kernzin: Elke stap in de volgorde is een lijn op de plaat
Sleutelwoorden: sequentiediagram, IS-SI-01 tot en met 06, uitsnede, volgorde
### Pitch (Hans)
Dezelfde keten in de tijd. Links de volgorde: eerst komt de aanmelding binnen, dan gaat de verbintenis naar het keuzesysteem, de groepen naar planning, planning laat roosteren, het rooster gaat terug naar het keuzesysteem, en de verbintenis naar de leeromgeving. Bij elke klik lichten we de lijn op de plaat uit die bij die stap hoort.
### Inhoud (Niek)
Zes klikken, een per gekleurd blok in het sequentiediagram: IS-SI-01 (blauw) tot en met IS-SI-06 (indigo). Rechts per klik de uitsnede van de hoofdplaat met die stroom uitgelicht en de twee componenten omlijnd. IS-SI-02 en 06 delen de lijn uit de kernregistratie tot de junctie; daarna splitst de stroom naar het studentkeuzesysteem en de leeromgeving.
IS-SI-07 (onderwijscatalogus naar studentvolgsysteem, de resultaatstructuur) staat op de plaat maar niet in het diagram: die loopt los van de volgorde van de student.
Het sequentiediagram is kop 6, met ingekorte opschriften: de notities dragen alleen het nummer, de berichten een kernwoord. Het volledige diagram staat in kop 6 "De interactieketen" uit de README van de keten. Concept, branch 386-interactieketen-aanmelden-tot-start.
Bron: architecture/docs/specificatie/interactieketen-student-instroom/README.md, kop 6 (branch 386)
-->

---

<!-- 11. BOUWBLOKKEN: INTERACTIE, DIENST, OPERATIE -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<img src="/platen/product-breakdown-bouwblokken-overzicht.svg" class="pb-overzicht" />

<div class="fill pb-slide">

<h1 class="pb-titel">Bouwblokken: interactie IS-SI-01</h1>

<div style="display: flex; gap: 1rem; align-items: flex-start; margin-top: 0.2rem;">
<div class="sis-mermaid" style="flex: none; width: 360px; --h: 345px;">
<div style="margin-bottom: 0.2rem;"><span style="padding:0.1rem 0.6rem;border-radius:999px;background:#2D5B8A;color:#fff;font-size:0.7rem;font-weight:700;">interactie</span></div>

```mermaid
sequenceDiagram
    autonumber
    participant CA as Centraal aanmelden
    participant KRS as Kernregistratie
    Note over CA,KRS: afleveradres vastgelegd (O4)
    CA->>KRS: O1 POST /aanmeldingen
    KRS-->>CA: 202 met toegekend id
    KRS->>CA: O3 aanmelding-verwerkt
    CA-->>KRS: 200 ontvangst bevestigd
    opt stand opvragen
        CA->>KRS: O2 GET /aanmeldingen/{id}
        KRS-->>CA: 200 met toestand
    end
```

</div>
<div style="flex: 1; min-width: 0; margin-top: 3rem; display: flex; flex-direction: column; gap: 0.6rem;">
  <div>
    <div style="margin-bottom: 0.25rem;"><span style="padding:0.1rem 0.6rem;border-radius:999px;background:#2D5B8A;color:#fff;font-size:0.7rem;font-weight:700;">koppelvlakdienst</span></div>
    <div style="width: 100%; aspect-ratio: 900 / 240; background: white url(/platen/interactieketen-student-instroom-diensten-is-si-01.svg) 0 0 / 102.4% auto no-repeat; border: 1px solid var(--np-light-gray);"></div>
  </div>
  <div>
    <div style="margin-bottom: 0.25rem; display: flex; align-items: center; gap: 0.5rem;"><span style="padding:0.1rem 0.6rem;border-radius:999px;background:#2D5B8A;color:#fff;font-size:0.7rem;font-weight:700;">operatie</span><code style="font-size: 0.78rem; font-weight: 700;">O1 POST /aanmeldingen</code></div>
    <div style="display:grid;grid-template-columns:7.4rem 1fr;gap:0.4rem;font-size:0.72rem;padding:0.15rem 0;border-bottom:1px solid var(--np-light-gray);"><code style="font-size:0.7rem;white-space:nowrap;">202 Accepted</code><span style="color:var(--np-dark-gray);">aanmelding met toegekend id</span></div><div style="display:grid;grid-template-columns:7.4rem 1fr;gap:0.4rem;font-size:0.72rem;padding:0.15rem 0;border-bottom:1px solid var(--np-light-gray);"><code style="font-size:0.7rem;white-space:nowrap;">400 Bad Request</code><span style="color:var(--np-dark-gray);">bevindingen bij vorm of verwijzing</span></div><div style="display:grid;grid-template-columns:7.4rem 1fr;gap:0.4rem;font-size:0.72rem;padding:0.15rem 0;border-bottom:1px solid var(--np-light-gray);"><code style="font-size:0.7rem;white-space:nowrap;">409 Conflict</code><span style="color:var(--np-dark-gray);">zelfde persoon, zelfde aanbod</span></div>
  </div>
</div>
</div>

<div class="np-bottomline pb-kern">Uit de interactie volgen de dienst en de operaties</div>

</div>

<!--
Kernzin: Uit de interactie volgen de dienst en de operaties
Sleutelwoorden: interactie, koppelvlakdienst, operatie, aanbieder, afnemer
### Pitch (Hans)
De bouwblokken volgen uit de interacties. Neem de eerste stap uit de keten: de aanmelding komt de school binnen. Links de interactie in de tijd: de voorziening levert de aanmelding aan, de kernregistratie bevestigt en meldt later de uitkomst. Rechtsboven de diensten die daarvoor nodig zijn, aan beide kanten. Rechtsonder een operatie met de antwoorden die een bouwer moet kunnen geven.
### Inhoud (Niek)
IS-SI-01, de aanmelding de instelling in, van de Voorziening Centraal Aanmelden naar de Kernregistratie systeem studenten. Vier operaties: O1 POST /aanmeldingen (aanleveren), O2 GET /aanmeldingen/{id} (ophalen), O3 de webhook aanmelding-verwerkt (melden, met retry en idempotent op eventId) en O4 POST /abonnementen (afleveradres vastleggen).
De diensten staan als paar: aanbieder bij de kernregistratie, afnemer bij de voorziening (aanmelding-inname, verwerkingsuitkomst, afleverabonnement). Bij een melding bouwt de afnemer het endpoint, op zijn callbackUrl.
Het oordeel over de inhoud volgt asynchroon op O3, zodat de voorziening niet wacht op een intake die dagen kan duren.
Concept, branch 386-interactieketen-aanmelden-tot-start; alle diensten in de stand voorstel. Hoofdplaat v1.7 draagt de stroom zonder koppelingspecificatie.
Bron: architecture/docs/specificatie/interactieketen-student-instroom/is-si-01.md, secties 2 en 3, en README kop 4 en 7 (branch 386)
Bron: img/diensten-is-si-01.svg (branch 386), gekopieerd als presentaties/src/public/platen/interactieketen-student-instroom-diensten-is-si-01.svg
-->

---

<!-- 12. VAN BEGRIP TOT BERICHT -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<img src="/platen/product-breakdown-bouwblokken-overzicht.svg" class="pb-overzicht" />

<div class="fill pb-slide">

<h1 class="pb-titel">Van begrip tot bericht</h1>

<div style="margin-top: 4.2rem;">
<img src="/platen/mim-van-begrip-tot-bericht.svg" style="width:100%;" />
</div>

<div class="np-bottomline pb-kern">Elk veld in het bericht is terug te voeren op een begrip</div>

</div>

<!--
Kernzin: Elk veld in het bericht is terug te voeren op een begrip
Sleutelwoorden: MIM, begrip, informatieobject, dataobject, gegevensmodel, JSON
### Pitch (Hans)
Hoe komt een woord uit de sector in een bericht tussen twee systemen? Van links naar rechts: eerst het begrip, dan wat de sector erover wil weten, dan welke gegevens erbij horen, dan de velden, en tot slot wat er echt over de lijn gaat. Elke stap is herleidbaar naar de vorige.
### Inhoud (Niek)
De vier niveaus van MIM (Metamodel Informatiemodellering): 1 begrippen, 2 conceptueel informatiemodel, 3 logisch gegevensmodel, 4 technisch gegevensmodel. Het informatieobject (ArchiMate business object, geel) wordt gerealiseerd door een dataobject (ArchiMate data object, blauw) met de gegevenssettypes persoonsgegevens en instellingsregistratiegegevens. Dat dataobject krijgt in het logisch gegevensmodel zijn velden en sleutels, en die gaan als JSON-schema in de OpenAPI-specificatie.
Het begrip op de slide is Student, met de definitie uit MORA. Persoon zelf staat in de begrippenlijst zonder eigen definitie: een open punt voor de begrippenlijst.
De gegevenssettypes zijn een voorbeeld; de indeling in gegevenssets ligt nog niet vast.
Bron: architecture/docs/specificatie/begrippen/begrippenlijst.md
Bron: architecture/docs/specificatie/interactieketen-student-instroom/is-si-01.md (branch 386), sectie 3
-->

---

<!-- 13. BOUWBLOKKEN: BERICHT EN INFORMATIEMODEL -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<img src="/platen/product-breakdown-bouwblokken-overzicht.svg" class="pb-overzicht" />

<div class="fill pb-slide">

<h1 class="pb-titel">Gegevensmodel en bericht</h1>

<div style="display: flex; gap: 1rem; align-items: flex-start; margin-top: 0.2rem;">
<div class="sis-mermaid" style="flex: none; width: 590px; --h: 360px;">
<div style="margin-bottom: 0.2rem; display: flex; gap: 0.4rem; align-items: center;"><span style="padding:0.1rem 0.6rem;border-radius:999px;background:#2D5B8A;color:#fff;font-size:0.7rem;font-weight:700;white-space:nowrap;flex:none;">MIM 3</span><span style="font-size: 0.74rem; font-weight: 600; color: var(--np-dark-gray);">logisch gegevensmodel: entiteiten in de aanmelding</span></div>

```mermaid
erDiagram
    direction LR
    "Persoon" }o--o{ "Aanmelding" : "hangt samen met"
    "Opleidingsprogramma aanbod" }o--o{ "Aanmelding" : "Op basis van"
    "Aanmelding" }o--o{ "Opleidingsprogramma aanbod verbintenis" : "middels"
    "Aanmelding" {
        string id PK "0..1"
        string externalId "1"
        string submittedAt "1"
    }
    "Persoon" {
        string identifier "1"
        string givenName "1"
        string familyName "1"
        date dateOfBirth "1"
    }
    "Opleidingsprogramma aanbod" {
        string offeringId FK "1"
        string offeringVersion "1"
    }
    "Opleidingsprogramma aanbod verbintenis" {
        string state "0..1"
    }
```

</div>
<div style="flex: 1; min-width: 0; margin-top: 3.8rem;" class="sis-json">
<div style="margin-bottom: 0.2rem; display: flex; gap: 0.4rem; align-items: center;"><span style="padding:0.1rem 0.6rem;border-radius:999px;background:#0F7A5C;color:#fff;font-size:0.7rem;font-weight:700;white-space:nowrap;flex:none;">MIM 4</span><span style="font-size: 0.74rem; font-weight: 600; color: var(--np-dark-gray);">technisch gegevensmodel: JSON-schema</span> <code style="font-size: 0.7rem;">application.json</code></div>

```json
{
  "person": {
    "identifier": "b1f0c7d2-5a84-...",
    "givenName": "Jochem",
    "familyName": "de Vries",
    "dateOfBirth": "2009-02-11"
  },
  "offeringId": "8c494250-b67a-...",
  "offeringVersion": "0.1.0"
}
```

</div>
</div>

<div class="np-bottomline pb-kern">Het logisch gegevensmodel wordt het JSON-schema van het bericht</div>

</div>

<!--
Kernzin: Het logisch gegevensmodel wordt het JSON-schema van het bericht
Sleutelwoorden: MIM 3, logisch gegevensmodel, MIM 4, technisch gegevensmodel, JSON-schema
### Pitch (Hans)
Wat gaat er over de lijn? Rechts het bericht zelf: de aanmelding van Jochem, met zijn persoonsgegevens en het aanbod waarop hij zich meldt. Links waar elk veld vandaan komt: uit het informatiemodel van de vorige slides. Persoon, aanmelding, aanbod en verbintenis. Zo blijft het bericht in de taal van de sector.
### Inhoud (Niek)
Links een ingekorte ERD (entiteit-relatiediagram) uit is-si-01.md: de vier objecttypen die het bericht raakt, met de veldnamen en hun kardinaliteit in dit bericht. De relatienamen komen uit het informatiemodel: een aanmelding gaat "Op basis van" aanbod en loopt "middels" een verbintenis. In de bron staat de volledige ERD, met de onderliggende lagen (onderwijseenheid, leergelegenheid, lesgelegenheid).
Rechts de voorbeeldpayload is-si-01-aanmelding.json, ingekort: de uuid's afgekapt, en externalId (CA-2026-0041872) en submittedAt (2026-04-14T09:21:00Z) weggelaten. Het schema is application.json. De verbintenissen gaan niet mee over deze koppeling: de instelling maakt ze, en ze komen terug op O3.
Velden met de bron "voorstel" zijn nog niet aan Public getoetst; werkbrief W2 (persoonsidentificatie) ligt bij de afstemming met de partij die centraal aanmelden beschrijft.
Concept, branch 386-interactieketen-aanmelden-tot-start.
Bron: architecture/docs/specificatie/interactieketen-student-instroom/is-si-01.md, sectie 3 "Bericht: de aanmelding" (branch 386)
Bron: architecture/docs/specificatie/interactieketen-student-instroom/voorbeeldpayloads/is-si-01-aanmelding.json (branch 386)
-->

---

<!-- 14. KOPPELVLAKSPECIFICATIE -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<img src="/platen/product-breakdown-koppelvlakspecificatie-overzicht.svg" class="pb-overzicht" />

<div class="fill pb-slide">

<h1 class="pb-titel">Koppelvlakspecificatie</h1>

<div style="display:grid;grid-template-columns:1fr auto 1.05fr auto 1.25fr;gap:0.7rem;align-items:center;margin-top:2.6rem;">
<div style="display:flex;flex-direction:column;gap:0.3rem;">
<div class="eyebrow" style="margin:0 0 0.1rem;font-size:0.64rem;">Bouwstenen uit de vorige stappen</div>
<div style="display:flex;align-items:center;gap:0.45rem;background:#fff;border:1px solid #D1D5DB;border-left:4px solid #2D5B8A;padding:0.28rem 0.55rem;"><span style="font-size:1.05rem;color:#2D5B8A;display:flex;flex:none;"><carbon-flow /></span><div><div style="font-weight:700;font-size:0.74rem;color:var(--np-ink);line-height:1.15;">Interactieketen</div><div style="font-size:0.64rem;color:var(--np-dark-gray);line-height:1.15;">volgorde van de interacties</div></div></div>
<div style="display:flex;align-items:center;gap:0.45rem;background:#fff;border:1px solid #D1D5DB;border-left:4px solid #2D5B8A;padding:0.28rem 0.55rem;"><span style="font-size:1.05rem;color:#2D5B8A;display:flex;flex:none;"><carbon-arrows-horizontal /></span><div><div style="font-weight:700;font-size:0.74rem;color:var(--np-ink);line-height:1.15;">Interacties</div><div style="font-size:0.64rem;color:var(--np-dark-gray);line-height:1.15;">wie stuurt wat naar wie</div></div></div>
<div style="display:flex;align-items:center;gap:0.45rem;background:#fff;border:1px solid #D1D5DB;border-left:4px solid #2D5B8A;padding:0.28rem 0.55rem;"><span style="font-size:1.05rem;color:#2D5B8A;display:flex;flex:none;"><carbon-api /></span><div><div style="font-weight:700;font-size:0.74rem;color:var(--np-ink);line-height:1.15;">Koppelvlakdiensten en operaties</div><div style="font-size:0.64rem;color:var(--np-dark-gray);line-height:1.15;">POST /aanmeldingen, 202, 409</div></div></div>
<div style="display:flex;align-items:center;gap:0.45rem;background:#fff;border:1px solid #D1D5DB;border-left:4px solid #2D5B8A;padding:0.28rem 0.55rem;"><span style="font-size:1.05rem;color:#2D5B8A;display:flex;flex:none;"><carbon-data-table /></span><div><div style="font-weight:700;font-size:0.74rem;color:var(--np-ink);line-height:1.15;">Gegevensmodel</div><div style="font-size:0.64rem;color:var(--np-dark-gray);line-height:1.15;">MIM 3, entiteiten en sleutels</div></div></div>
<div style="display:flex;align-items:center;gap:0.45rem;background:#fff;border:1px solid #D1D5DB;border-left:4px solid #2D5B8A;padding:0.28rem 0.55rem;"><span style="font-size:1.05rem;color:#2D5B8A;display:flex;flex:none;"><carbon-code /></span><div><div style="font-weight:700;font-size:0.74rem;color:var(--np-ink);line-height:1.15;">JSON-schema's</div><div style="font-size:0.64rem;color:var(--np-dark-gray);line-height:1.15;">MIM 4, het bericht</div></div></div>
<div style="display:flex;align-items:center;gap:0.45rem;background:#fff;border:1px solid #D1D5DB;border-left:4px solid #2D5B8A;padding:0.28rem 0.55rem;"><span style="font-size:1.05rem;color:#2D5B8A;display:flex;flex:none;"><carbon-application /></span><div><div style="font-weight:700;font-size:0.74rem;color:var(--np-ink);line-height:1.15;">Applicatiecomponenten</div><div style="font-size:0.64rem;color:var(--np-dark-gray);line-height:1.15;">rol per systeem</div></div></div>
</div>
<div style="font-size:1.8rem;color:var(--np-orange);"><carbon-arrow-right /></div>
<div style="background:#E1F5EE;border:2px solid #0F7A5C;padding:0.8rem 0.9rem;text-align:center;">
<div style="font-size:2rem;color:#0F7A5C;"><carbon-document /></div>
<div style="font-weight:700;font-size:1rem;color:var(--np-ink);">Koppelvlakspecificatie</div>
<div style="font-size:0.74rem;color:var(--np-dark-gray);margin-top:0.2rem;">per interactieketen een release met eigen versie</div>
<img src="/platen/product-breakdown-koppelvlakspecificatie.svg" style="width:100%;margin-top:0.6rem;border:1px solid #D1D5DB;" />
</div>
<div style="font-size:1.8rem;color:var(--np-orange);"><carbon-arrow-left /></div>
<div style="display:flex;flex-direction:column;gap:0.4rem;border-left:4px solid #0F7A5C;padding-left:0.7rem;">
<div class="eyebrow" style="margin:0 0 0.1rem;font-size:0.64rem;">Afsprakenstelsel voor de hele keten</div>
<div style="display:flex;align-items:flex-start;gap:0.45rem;"><span style="font-size:1.1rem;color:#0F7A5C;display:flex;flex:none;"><carbon-locked /></span><div><div style="font-weight:700;font-size:0.76rem;color:var(--np-ink);line-height:1.15;">Authenticatie</div><div style="font-size:0.66rem;color:var(--np-dark-gray);line-height:1.2;">OAuth 2.0 client credentials, token-endpoint per systeem</div></div></div>
<div style="display:flex;align-items:flex-start;gap:0.45rem;"><span style="font-size:1.1rem;color:#0F7A5C;display:flex;flex:none;"><carbon-user-access /></span><div><div style="font-weight:700;font-size:0.76rem;color:var(--np-ink);line-height:1.15;">Provisioning</div><div style="font-size:0.66rem;color:var(--np-dark-gray);line-height:1.2;">sleutels vooraf uitgewisseld, abonnement met afleveradres</div></div></div>
<div style="display:flex;align-items:flex-start;gap:0.45rem;"><span style="font-size:1.1rem;color:#0F7A5C;display:flex;flex:none;"><carbon-notification /></span><div><div style="font-weight:700;font-size:0.76rem;color:var(--np-ink);line-height:1.15;">Eventgedreven</div><div style="font-size:0.66rem;color:var(--np-dark-gray);line-height:1.2;">webhook meldt, de afnemer haalt daarna op</div></div></div>
<div style="display:flex;align-items:flex-start;gap:0.45rem;"><span style="font-size:1.1rem;color:#0F7A5C;display:flex;flex:none;"><carbon-repeat /></span><div><div style="font-weight:700;font-size:0.76rem;color:var(--np-ink);line-height:1.15;">Idempotentie</div><div style="font-size:0.66rem;color:var(--np-dark-gray);line-height:1.2;">zelfde event twee keer, een keer effect (eventId)</div></div></div>
<div style="display:flex;align-items:flex-start;gap:0.45rem;"><span style="font-size:1.1rem;color:#0F7A5C;display:flex;flex:none;"><carbon-data-share /></span><div><div style="font-weight:700;font-size:0.76rem;color:var(--np-ink);line-height:1.15;">Volledig of delta</div><div style="font-size:0.66rem;color:var(--np-dark-gray);line-height:1.2;">hele structuur of alleen de wijziging (JSON Patch)</div></div></div>
</div>
</div>

<div class="np-bottomline pb-kern">Bouwstenen plus ketenafspraken vormen samen de koppelvlakspecificatie</div>

</div>

<!--
Kernzin: Bouwstenen plus ketenafspraken vormen samen de koppelvlakspecificatie
Sleutelwoorden: koppelvlakspecificatie, bouwstenen, afsprakenstelsel, authenticatie, provisioning, idempotentie
### Pitch (Hans)
Hier komt alles samen. Links de bouwstenen uit de vorige stappen: de keten, de interacties, de diensten, het gegevensmodel en het bericht. Rechts de afspraken die voor de hele keten gelden: hoe een systeem zich aanmeldt, hoe toegang wordt ingericht, en hoe berichten zich gedragen. Samen is dat de koppelvlakspecificatie, per keten met een eigen versie.
### Inhoud (Niek)
De koppelvlakspecificatie is de samenvoeging per interactieketen van applicatiecomponenten, interacties, koppelvlakdiensten, operaties en JSON-schema's, met de uitgangspunten, de auth-standaard en de interactiepatronen. Per keten een release; ernaast adoptiedocumenten voor instellingen en conformiteitstesten voor leveranciers.
Afsprakenstelsel:
- Authenticatie: de auth-standaard in Public legt OAuth 2.0 Client Credentials vast; elk systeem met endpoints heeft een eigen token-endpoint, er is geen centrale OKx-autorisatieserver. Bij een webhook authenticeert de afzender zich bij de ontvanger. Scopes, tokenlevensduur en sleutelbeheer zijn nog niet uitgewerkt.
- Provisioning (inrichten van toegang): client_id en client_secret worden vooraf bilateraal uitgewisseld; de afnemer legt zijn afleveradres vast met een abonnement (O4 POST /abonnementen, idempotent op callbackUrl plus event).
- Eventgedreven, melden dan ophalen (U4, notify-then-pull): een event draagt een verwijzing, de afnemer haalt daarna op.
- Idempotentie: een GET levert bij herhaling hetzelfde, een webhook delivery is idempotent op eventId.
- Volledig of delta (U11): volledige structuur of een delta als JSON Patch (RFC 6902). In de keten student-instroom is U11 nog niet nagekomen (README sectie 5).
Bron: Npuls-OKx/Public, Koppelvlakspecificaties/auth-standaard.md en uitgangspunten.md
Bron: architecture/docs/specificatie/interactieketen-student-instroom/README.md, sectie 5 (branch 386)
-->

---

<!-- 15. OEAPI-PROFIELEN -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<img src="/platen/product-breakdown-oeapi-profielen-overzicht.svg" class="pb-overzicht" />

<div class="fill pb-slide">

<h1 class="pb-titel">OEAPI-profielen</h1>

<div style="display:flex;align-items:stretch;gap:0.4rem;width:calc(100% - 175px);margin-top:0.3rem;"><div style="flex:1;background:#fff;border-top:4px solid #0F7A5C;box-shadow:0 1px 3px rgba(0,0,0,0.08);padding:0.45rem 0.7rem;display:flex;gap:0.55rem;align-items:center;"><span style="font-size:1.6rem;color:#0F7A5C;display:flex;flex:none;"><carbon-document /></span><div><div style="font-size:0.6rem;font-weight:700;letter-spacing:0.06em;text-transform:uppercase;color:#0F7A5C;">Ontwerp · programma OKx</div><div style="font-weight:700;font-size:0.86rem;color:var(--np-ink);line-height:1.15;">Koppelvlakspecificatie</div><div style="font-size:0.66rem;color:var(--np-dark-gray);line-height:1.2;">wat er per keten moet gebeuren</div></div></div><div style="font-size:1.5rem;color:var(--np-orange);flex:none;"><carbon-arrow-right /></div><div style="flex:1;background:#fff;border-top:4px solid #DD784B;box-shadow:0 1px 3px rgba(0,0,0,0.08);padding:0.45rem 0.7rem;display:flex;gap:0.55rem;align-items:center;"><span style="font-size:1.6rem;color:#DD784B;display:flex;flex:none;"><carbon-template /></span><div><div style="font-size:0.6rem;font-weight:700;letter-spacing:0.06em;text-transform:uppercase;color:#DD784B;">Mal</div><div style="font-weight:700;font-size:0.86rem;color:var(--np-ink);line-height:1.15;">OEAPI-profiel</div><div style="font-size:0.66rem;color:var(--np-dark-gray);line-height:1.2;">dezelfde vorm voor elke koppeling</div></div></div><div style="font-size:1.5rem;color:var(--np-orange);flex:none;"><carbon-arrow-right /></div><div style="flex:1;background:#fff;border-top:4px solid #2D5B8A;box-shadow:0 1px 3px rgba(0,0,0,0.08);padding:0.45rem 0.7rem;display:flex;gap:0.55rem;align-items:center;"><span style="font-size:1.6rem;color:#2D5B8A;display:flex;flex:none;"><carbon-tools /></span><div><div style="font-size:0.6rem;font-weight:700;letter-spacing:0.06em;text-transform:uppercase;color:#2D5B8A;">Implementatie · project</div><div style="font-weight:700;font-size:0.86rem;color:var(--np-ink);line-height:1.15;">Koppeling</div><div style="font-size:0.66rem;color:var(--np-dark-gray);line-height:1.2;">instelling en leverancier bouwen, de conformiteitstest toetst</div></div></div></div>

<div style="margin-top:0.9rem;border:1px dashed #DD784B;padding:0.5rem 0.7rem 0.4rem;">
<div class="eyebrow" style="margin:0 0 0.2rem;font-size:0.64rem;">De mal: zo ontstaat een OEAPI-profiel</div>
<div style="display: flex; align-items: center; gap: 0.5rem; width: 100%; margin-top: 0.4rem;">
  <div style="flex:1;background:#fff;border:2px solid #4A5560;padding:0.4rem 0.5rem;text-align:center;"><div style="font-weight:700;font-size:0.84rem;color:var(--np-ink);">OEAPI basis</div><div style="font-size:0.68rem;color:var(--np-dark-gray);">submodule op versielabel</div></div><div style="font-size:1.4rem;font-weight:700;color:var(--np-dark-gray);flex:none;">+</div><div style="flex:1;background:#fff;border:2px solid #1C6464;padding:0.4rem 0.5rem;text-align:center;"><div style="font-weight:700;font-size:0.84rem;color:var(--np-ink);">Profiel-overlay</div><div style="font-size:0.68rem;color:var(--np-dark-gray);">uit de koppelvlakspecificatie</div></div><div style="font-size:1.4rem;font-weight:700;color:var(--np-dark-gray);flex:none;">+</div><div style="flex:1;background:#fff;border:2px solid #2D5B8A;padding:0.4rem 0.5rem;text-align:center;"><div style="font-weight:700;font-size:0.84rem;color:var(--np-ink);">Consumer-overlay</div><div style="font-size:0.68rem;color:var(--np-dark-gray);">per afnemer</div></div><div style="font-size:1.4rem;font-weight:700;color:var(--np-dark-gray);flex:none;">=</div><div style="flex:1;background:#fff;border:2px dashed #DD784B;padding:0.4rem 0.5rem;text-align:center;"><div style="font-weight:700;font-size:0.84rem;color:var(--np-ink);">OpenAPI</div><div style="font-size:0.68rem;color:var(--np-dark-gray);">gegenereerd</div></div>
</div>

<div style="display: flex; gap: 1rem; align-items: flex-start; margin-top: 0.7rem;">
  <div style="flex: none; width: 250px;">
    <div class="eyebrow" style="margin: 0 0 0.3rem; font-size: 0.66rem;">Voorbeeld: profiel programma OKE</div>
    <div style="font-family: monospace; font-size: 0.62rem; line-height: 1.4; background: #fff; border: 1px solid var(--np-light-gray); padding: 0.5rem 0.7rem; color: var(--np-ink);">specification/v5/<br>├── spec.yaml<br>├── paths/ schemas/<br>└── consumers/<br>&nbsp;&nbsp;&nbsp;&nbsp;└── NL-TEST-ADMIN/V1/<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;├── <strong>…-Association.yaml</strong><br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;├── …-Component.yaml<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;├── …-Offering.yaml<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;├── …-Person.yaml<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;└── …-Result.yaml</div>
  </div>
  <div style="flex: 1; min-width: 0;" class="sis-json">
    <div class="eyebrow" style="margin: 0 0 0.3rem; font-size: 0.66rem;">Consumer-overlay op de verbintenis</div>

```yaml
type: object
properties:
  consumerKey:
    type: string
  additionalTimeInMin:
    type: integer
  personalNeeds:
    type: array
  attempt:
    type: integer
```

  </div>
</div>

</div>

<div class="np-bottomline pb-kern">Het OEAPI-profiel is de mal waarmee instellingen en leveranciers de koppeling bouwen</div>

</div>

<!--
Kernzin: Het OEAPI-profiel is de mal waarmee instellingen en leveranciers de koppeling bouwen
Sleutelwoorden: OEAPI, profiel-overlay, consumer-overlay, submodule, gegenereerde OpenAPI
### Pitch (Hans)
De koppelvlakspecificatie is het ontwerp; het OEAPI-profiel is de mal. Met die mal gaan we straks naar instellingen en leveranciers: implementeer maar. Dat is een project per instelling, en de conformiteitstest laat zien of de koppeling in de mal past.
De koppelvlakspecificatie is het ontwerp. De echte koppeling bouwen we in de Open Education API, de standaard die het hoger onderwijs en het mbo al gebruiken. Dat gaat in lagen: de standaard zelf blijft onaangeroerd, daar komt een profiel overheen met wat OKx vastlegt, en per afnemer de velden die hij extra nodig heeft. Samen levert dat een specificatie op waar een leverancier direct tegen kan programmeren. Hier een voorbeeld uit het programma voor digitale examinering, dat zo al werkt.
### Inhoud (Niek)
De vorm komt uit oeapi-profile-example van OEAPI zelf: OEAPI base specification plus profile overlay plus consumer overlay geeft de gegenereerde OpenAPI-specificatie. De basis komt binnen als git-submodule op een vastgezet versielabel (bijvoorbeeld v6.0-rc.3); de overlay gaat erover met overlay-merger.js en het resultaat komt in generated/. Een verschil tussen een OKx-eis en wat OEAPI toestaat blijft een signalering richting de standaard (AGENTS.md, Specificeren bovenop OEAPI).
Het voorbeeld is het NED-profiel (Netwerk Examinering Digitalisering, programma OKE) op OOAPI v5: de consumer NL-TEST-ADMIN voegt per objecttype eigen attributen toe. Op de slide het begin van de overlay op Association (de verbintenis): een consumerKey, extra tijd in minuten, persoonlijke behoeften en de poging. Dat is precies het soort bijkomende eis dat een koppelvlakspecificatie per keten oplevert. NED werkt nog met de consumer-map in de spec zelf; OKx kiest de overlay op een submodule.
In de product breakdown is OEAPI-profielen een eindproduct naast de koppelvlakspecificaties: per interactie de mapping op OEAPI, operaties en velden.
Bron: AGENTS.md, sectie Specificeren bovenop OEAPI
Bron: https://github.com/NetwerkExamineringDigitalisering/NED-OOAPI, specification/v5/consumers/NL-TEST-ADMIN/V1/nl-test-admin-Association.yaml (ingekort tot elf regels: description, required (consumerKey), formats, items en de overige attributen weggelaten)
Uitsnede: python3 tools/scripts/snijd-product-breakdown.py --naam oeapi-profielen "OEAPI-profielen" --rand 40 30 --verhouding 4.6
-->

---

<!-- 16. BOTTOM UP (placeholder) -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<div class="fill">

# Bestaande praktijk

</div>

<!--
Placeholder. Bedoeling: bottom up, wat er al is. Een hypothetische invulling van de leveranciersprompts (architecture/docs/leveranciersinbreng/README.md), zonder naam van een echte leverancier of instelling. Voorbeeld: een instelling legt het curriculumontwerp ongestandaardiseerd vast in de onderwijscatalogus, gebruikt wel roosterapplicaties, en zet de keuze van studenten via omwegen en handmatige imports in het studentinformatiesysteem. OKx legt dat naast het ontwerp en de kennisbank en analyseert wat past en wat ontbreekt (gap-fit).
-->

---

<!-- 17. INTEGRATIE IN HET KOPPELVLAKONTWERP (placeholder) -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<div class="fill">

# Integratie in het koppelvlakontwerp

</div>

<!--
Placeholder. Bedoeling: de inzichten uit de gap-fit van slide 15 integreren in het koppelvlakontwerp, als de volgende uitdaging. Top down en bottom up komen hier samen; de pillen van de titelslide keren terug.
-->

---

<!-- 18. AGENTISCH WERKEN (placeholder) -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<div class="fill">

# Agentisch werken

</div>

<!--
Placeholder. Bedoeling: de werkwijze met harnas, tools en agents. Basis: de lopende band uit presentaties/src/261113_meekijksessie.md, slide "Nou, gewoon... beginnen" (vanaf r. 999), en "Zo zie ik het: van probleem naar oplossing" (r. 621).
-->

---

<!-- 19. GITHUB (placeholder) -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<div class="fill">

# GitHub

</div>

<!--
Placeholder. Bedoeling: GitHub als werkplek: versiebeheer, issues, milestones, pull requests en releases. Mogelijke beelden: repo-inrichting.png, release-branching.png.
-->

---

<!-- 20. UITDAGINGEN (placeholder) -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<div class="fill">

# Uitdagingen

</div>

<!--
Placeholder. Bedoeling: de uitdagingen voor de komende periode: planning en roadmap, en een nieuwe werkwijze die veel onboarding vraagt. Mogelijk beeld: architecture/product-breakdown/img/roadmap-leerroute-1.svg.
-->
