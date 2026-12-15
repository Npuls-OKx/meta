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
De drie pillen zijn de verhaallijn van het deck: eerst top down de route door de product breakdown (slide 4 tot en met 11), dan bottom up de bestaande praktijk (slide 12), dan de integratie in het koppelvlakontwerp (slide 13). Daarna de werkwijze en de uitdagingen.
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
    <div style="display: flex; align-items: center; gap: 0.6rem; padding: 0.4rem 0.8rem; background: #ECEEF5;"><carbon-earth style="font-size: 1.4rem; color: var(--np-dark-gray); flex: none;" /><strong style="width: 11rem;">Sectorarchitectuur</strong><span style="font-size: 0.78rem; color: var(--np-dark-gray);">ROSA, MORA, HORA</span></div>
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
Drie groepen. Architectuur: sectorarchitectuur (wat wil de sector in het algemeen, zoals ROSA, MORA en HORA), domeinarchitectuur (wat wil het onderwijsdomein, zoals onderwijsflexibilisering, visie en missie, leven lang ontwikkelen) en solutionarchitectuur (het koppelvlakontwerp). Programma OKx: de koppelvlakspecificaties, programmadeliverables op basis van de architectuur erboven. Project: de implementatie van gestandaardiseerde koppelvlakken voor onderwijsontwerp en onderwijslogistieke gegevensuitwisseling.
De indeling volgt de vlakken van de product breakdown zonder projectmanagement, en de sectorketen (solutionarchitectuur is daar trede 6, implementatie trede 7). Top down loopt vanaf de sector naar beneden, bottom up vanaf de implementatie naar boven.
Bron: architecture/product-breakdown/README.md, sectie Overzicht
Bron: project/sectorketen-viewpoint.md, sectie De ordening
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
De route in zeven stappen, slide 5 tot en met 11: leerroutes en persona's, leerroute scenario, leerroute scenario uitwerking, informatiemodel met begrippenlijst, interactieketens, bouwblokken, koppelvlakspecificatie.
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
De instellingsjourney staat op slide 6, bij het leerroute scenario.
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

<img src="/platen/product-breakdown-leerroute-scenario.svg" class="pb-uitsnede" />

<div class="pb-voorbeeld">
  <div style="flex: 1; min-width: 0;">
    <img src="/platen/leerroute-1-procesbeeld.svg" style="width: 100%; height: 196px; object-fit: cover; object-position: 0% 50%;" />
    <div class="pb-bijschrift">Procesbeeld leerroute 1: ontwerpen, plannen, aanmelden, plaatsen, roosteren</div>
  </div>
  <div style="width: 300px; align-self: center; display: flex; flex-direction: column; gap: 0.3rem;">
    <div class="eyebrow" style="margin: 0; font-size: 0.66rem; letter-spacing: 0.08em;">Voorbeeld uit leerroute scenario 1: instellingsreis</div>
    <div style="display: grid; grid-template-columns: 5.2rem 1fr; gap: 0.25rem; font-size: 0.76rem; line-height: 1.25;">
      <div style="font-weight: 700; color: var(--np-ink); display: flex; align-items: center;">Aanmelden</div>
      <div style="background: #E2EBF5; border-left: 3px solid #2D5B8A; padding: 0.35rem;">controleert toelatingseisen</div>
      <div style="font-weight: 700; color: var(--np-ink); display: flex; align-items: center;">Inschrijven</div>
      <div style="background: #E2EBF5; border-left: 3px solid #2D5B8A; padding: 0.35rem;">plaatst en schrijft in, in het KRS</div>
      <div style="font-weight: 700; color: var(--np-ink); display: flex; align-items: center;">Keuzedelen</div>
      <div style="background: #E2EBF5; border-left: 3px solid #2D5B8A; padding: 0.35rem;">verwerkt keuze in planning en LMS</div>
    </div>
  </div>
</div>

<div class="np-bottomline pb-kern">Het scenario zet de reis van student en instelling in processtappen</div>

</div>

<!--
Kernzin: Het scenario zet de reis van student en instelling in processtappen
Sleutelwoorden: leerroute scenario, studentreis, instellingsreis, processtappen
### Pitch (Hans)
Uit de persona volgt het leerroute scenario. Daarin staat per rol wie wat doet, van het ontwerpen van de opleiding tot het moment dat Jochem in de les zit. Elke pijl tussen twee banen is een moment waarop informatie van de een naar de ander moet.
### Inhoud (Niek)
Rechts de instellingsreis bij dezelfde drie stappen als op slide 5, ingekort uit de instellingsjourney in persona_jochem.md: de instelling controleert toelatingseisen en vraagt naar een ondersteuningsbehoefte; plaatst Jochem en schrijft hem in in de kernregistratie (KRS); verwerkt de keuzedeelkeuze in KRS, studentvolgsysteem, planning en LMS.
Het beeld is het procesbeeld van leerroute 1 in BPMN, met banen voor onderwijsontwerper, planner, student, KRS-beheer, roosteraar, docent en onderwijsontwikkelaar. Op de slide staat het linkerdeel; de volledige plaat loopt door tot "onderwijs uitvoeren".
Het scenario levert de instellingseisen en de functionele eisen (README product breakdown, tabel Eisen bij de producten). Het leerroute scenario van leerroute 1 staat in Public onder Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md.
Bron: presentaties/src/public/platen/leerroute-1-procesbeeld.svg
Bron: architecture/docs/specificatie/leerroute-uitwerking/doc/persona_jochem.md, sectie Instellingsjourney
Uitsnede: python3 tools/scripts/snijd-product-breakdown.py --naam leerroute-scenario "Leerroute scenario" --rand 70 50 --verhouding 4.6
-->

---

<!-- 7. LEERROUTE SCENARIO UITWERKING -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<img src="/platen/product-breakdown-scenario-uitwerking-overzicht.svg" class="pb-overzicht" />

<div class="fill pb-slide">

<h1 class="pb-titel">Leerroute scenario uitwerking</h1>

<img src="/platen/product-breakdown-scenario-uitwerking.svg" class="pb-uitsnede" />

<div class="pb-voorbeeld">
  <div>
    <img src="/platen/jochem-f2-01-planbaar.png" style="height: 196px; width: auto;" />
    <div class="pb-bijschrift">Jochem, fase 2, stap 1</div>
  </div>
  <div style="flex: 1; display: flex; flex-direction: column; gap: 0.5rem; align-self: center;">
    <div style="display: flex; align-items: center; gap: 0.6rem; font-size: 0.85rem;"><carbon-flow style="font-size: 1.5rem; color: var(--np-green); flex: none;" /><span><strong>processtap</strong> uit het scenario</span></div>
    <div style="display: flex; align-items: center; gap: 0.6rem; font-size: 0.85rem;"><carbon-data-structured style="font-size: 1.5rem; color: #874B83; flex: none;" /><span><strong>objecttype</strong> uit het informatiemodel</span></div>
    <div style="display: flex; align-items: center; gap: 0.6rem; font-size: 0.85rem;"><carbon-checkmark-outline style="font-size: 1.5rem; color: var(--np-orange); flex: none;" /><span><strong>toestand</strong> met voorbeeld</span></div>
  </div>
</div>

<div class="np-bottomline pb-kern">De uitwerking legt elke processtap naast het informatiemodel</div>

</div>

<!--
Kernzin: De uitwerking legt elke processtap naast het informatiemodel
Sleutelwoorden: uitwerking, processtap, objecttype, toestand
### Pitch (Hans)
Daarna gaan we per stap in detail. Wie doet wat, welk gegeven ontstaat er, en in welke staat is het? Hier maakt de onderwijsontwerper de opleiding van Jochem planbaar: tijdvensters en capaciteit erbij. Zo zien we precies welke informatie in welke stap nodig is.
### Inhoud (Niek)
Het beeld is regel F2-01 uit de voorbeelduitwerking van Jochem: rol onderwijsontwerper, processtap "specificatie aanvullen tot planbare specificatie", en drie lagen specificatie (opleidingsprogramma, onderwijseenheid, leeronderdeel), alle in de toestand planbaar. De specificatie rijpt per trede; de toestand staat in het vak.
De uitwerking levert de functionele eisen per uitwisseling. Ze wordt getoetst tegen de informatiemodelplaat en de hoofdplaat (skill okx-leerroute-uitwerking-model).
Bron: presentaties/src/public/platen/jochem-f2-01-planbaar.png
Bron: architecture/docs/specificatie/leerroute-uitwerking/doc/scenario-uitwerkingen/
Uitsnede: python3 tools/scripts/snijd-product-breakdown.py --naam scenario-uitwerking "Leerroute scenario uitwerking" --rand 70 50 --verhouding 4.6
-->

---

<!-- 8. INFORMATIEMODEL EN BEGRIPPENLIJST -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<img src="/platen/product-breakdown-informatiemodel-overzicht.svg" class="pb-overzicht" />

<div class="fill pb-slide">

<h1 class="pb-titel">Informatiemodel en begrippenlijst</h1>

<img src="/platen/product-breakdown-informatiemodel.svg" class="pb-uitsnede" />

<div class="pb-voorbeeld">
  <div style="flex: 1; min-width: 0;">
    <div style="height: 196px; background: white url(/platen/informatiemodel-v0.2.jpg) 100% 20% / 150% auto no-repeat; border: 1px solid var(--np-light-gray);"></div>
    <div class="pb-bijschrift">Informatiemodel OKx v0.2: specificatie, aanbod, verbintenis, resultaat</div>
  </div>
  <div style="width: 150px; display: flex; flex-direction: column; gap: 0.4rem; font-size: 0.78rem; font-weight: 600; color: var(--np-ink); align-self: center;">
    <div style="display: flex; align-items: center; gap: 0.4rem;"><mdi-key-variant style="font-size: 1.2rem; color: var(--np-orange);" />leeruitkomst als sleutel</div>
    <div style="display: flex; align-items: center; gap: 0.4rem;"><carbon-book style="font-size: 1.2rem; color: #874B83;" />begrip met definitie</div>
  </div>
</div>

<div class="np-bottomline pb-kern">Een taal voor alle systemen: begrippen en objecttypen</div>

</div>

<!--
Kernzin: Een taal voor alle systemen: begrippen en objecttypen
Sleutelwoorden: informatiemodel, begrippenlijst, begrippenfamilies, leeruitkomst
### Pitch (Hans)
Alle stappen samen leveren een gedeelde taal op. Wat is een opleiding, wat is een aanbod, wanneer is een student ingeschreven? Het informatiemodel legt dat vast, de begrippenlijst geeft elk begrip een definitie. Elk systeem spreekt dan dezelfde taal.
### Inhoud (Niek)
Het beeld toont het middendeel van het informatiemodel v0.2: de kolommen onderwijsspecificatie, onderwijsaanbod, onderwijsverbintenis en onderwijsresultaat, telkens van opleiding naar onderwijseenheid. Daarnaast kent het model het kwalificatiekader, het onderwijskundig kader van de instelling en de resultaatstructuur: zeven begrippenfamilies.
De leeruitkomst is de sleutel: specificaties en de resultaatstructuur verwijzen ernaar; resultaten ontstaan op de verbintenis.
Bron: presentaties/src/public/platen/informatiemodel-v0.2.jpg
Bron: architecture/model/informatiemodel/informatiemodel.md, architecture/docs/specificatie/begrippen/begrippenlijst.md
Uitsnede: python3 tools/scripts/snijd-product-breakdown.py --naam informatiemodel "Informatiemodel+Begrippenlijst" --rand 70 30 --verhouding 4.6
-->

---

<!-- 9. INTERACTIEKETENS -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<img src="/platen/product-breakdown-interactieketens-overzicht.svg" class="pb-overzicht" />

<div class="fill pb-slide">

<h1 class="pb-titel">Interactieketens</h1>

<img src="/platen/product-breakdown-interactieketens.svg" class="pb-uitsnede" />

<div class="pb-voorbeeld">
  <div>
    <img src="/platen/lr1-informatiestromen.jpg" style="height: 196px; width: auto;" />
    <div class="pb-bijschrift">Informatiestromen leerroute 1</div>
  </div>
  <div style="flex: 1; display: flex; flex-direction: column; gap: 0.4rem; align-self: center; font-size: 0.8rem; font-weight: 600; color: var(--np-ink);">
    <div class="eyebrow" style="margin: 0; font-size: 0.7rem;">Ketens leerroute 1</div>
    <div style="display: flex; align-items: center; gap: 0.4rem;"><carbon-catalog style="font-size: 1.2rem; color: #2D5B8A;" />onderwijsaanbod</div>
    <div style="display: flex; align-items: center; gap: 0.4rem;"><carbon-user-follow style="font-size: 1.2rem; color: #2D5B8A;" />student-instroom</div>
    <div style="display: flex; align-items: center; gap: 0.4rem;"><carbon-settings-adjust style="font-size: 1.2rem; color: #2D5B8A;" />bijsturen</div>
  </div>
</div>

<div class="np-bottomline pb-kern">Een interactieketen verbindt systemen tot een stuk onderwijsproces</div>

</div>

<!--
Kernzin: Een interactieketen verbindt systemen tot een stuk onderwijsproces
Sleutelwoorden: interactieketen, informatiestromen, onderwijsaanbod, student-instroom, bijsturen
### Pitch (Hans)
Uit de uitwerking volgt welke systemen wat aan elkaar moeten doorgeven. Dat zijn de informatiestromen van leerroute 1. We knippen ze in ketens: een reeks uitwisselingen die samen een stuk van het onderwijsproces afmaakt. Voor leerroute 1 zijn dat er drie.
### Inhoud (Niek)
Het beeld is de plaat informatiestromen leerroute 1 (scenario 1, Jochem, op basis van hoofdplaat 1.6b): links de inrichting van nominaal en keuzeaanbod, rechts de student die studeert en kiest. Elke pijl is een informatiestroom tussen twee applicatiecomponenten.
Een interactieketen bestaat uit de betrokken applicatiecomponenten en interacties en krijgt een eigen koppelvlakspecificatie met eigen versie. Leerroute 1 kent de ketens onderwijsaanbod, student-instroom en bijsturen (README product breakdown, sectie Opbouw).
Bron: presentaties/src/public/platen/lr1-informatiestromen.jpg
Uitsnede: python3 tools/scripts/snijd-product-breakdown.py --naam interactieketens "Interactieketens" --rand 70 50 --verhouding 4.6
-->

---

<!-- 10. BOUWBLOKKEN -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<img src="/platen/product-breakdown-bouwblokken-overzicht.svg" class="pb-overzicht" />

<div class="fill pb-slide">

<h1 class="pb-titel">Bouwblokken</h1>

<img src="/platen/product-breakdown-bouwblokken.svg" class="pb-uitsnede" style="height: 240px;" />

<div class="pb-voorbeeld" style="height: 175px;">
  <div>
    <img src="/platen/koppelvlak-specificatie-breakdown.png" style="height: 150px; width: auto;" />
    <div class="pb-bijschrift">Eerdere opbouw</div>
  </div>
  <div style="flex: 1; display: flex; flex-wrap: wrap; gap: 0.4rem; align-self: center; font-size: 0.8rem; font-weight: 600;">
    <span style="padding: 0.2rem 0.7rem; border-radius: 999px; background: #E2EBF5;">applicatiecomponenten</span>
    <span style="padding: 0.2rem 0.7rem; border-radius: 999px; background: #E2EBF5;">interacties</span>
    <span style="padding: 0.2rem 0.7rem; border-radius: 999px; background: #E2EBF5;">koppelvlakdiensten</span>
    <span style="padding: 0.2rem 0.7rem; border-radius: 999px; background: #E2EBF5;">operaties</span>
    <span style="padding: 0.2rem 0.7rem; border-radius: 999px; background: #E2EBF5;">JSON-schema's</span>
  </div>
</div>

<div class="np-bottomline pb-kern">Vaste bouwblokken maken elke keten op dezelfde manier</div>

</div>

<!--
Kernzin: Vaste bouwblokken maken elke keten op dezelfde manier
Sleutelwoorden: interacties, koppelvlakdiensten, operaties, JSON-schema's, applicatiecomponenten
### Pitch (Hans)
Elke keten bouwen we uit dezelfde vijf blokken: de applicatiecomponenten die meedoen, de interacties tussen hen, de koppelvlakdiensten die een systeem aanbiedt of afneemt, de operaties per dienst en de JSON-schema's van de berichten. Een leverancier herkent zo in elke specificatie dezelfde opbouw.
### Inhoud (Niek)
De uitsnede toont het kader "Bouwblokken koppelvlakspecificatie" uit de product breakdown, met de lijnen ertussen: een interactie zet het doel van een berichtstroom vast, wordt opgeteld per systeem en zet een koppelvlakdienst in; een operatie hoort bij een dienst en gebruikt de JSON-schema's voor request en response.
Onder de uitsnede de eerdere breakdown van de koppelvlakspecificatie (datamodelschema's, referentiesystemen, endpoints, functionele eisen, interactiepatronen, auth-standaard). Die is de voorloper; de product breakdown v0.2.0 vervangt haar.
Bron: presentaties/src/public/platen/koppelvlak-specificatie-breakdown.png
Uitsnede: python3 tools/scripts/snijd-product-breakdown.py --naam bouwblokken "Interacties+Koppelvlakdiensten+Operaties+JSON+Applicatiecomponenten" --rand 30 20 --verhouding 3.2
-->

---

<!-- 11. KOPPELVLAKSPECIFICATIE -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<img src="/platen/product-breakdown-koppelvlakspecificatie-overzicht.svg" class="pb-overzicht" />

<div class="fill pb-slide">

<h1 class="pb-titel">Koppelvlakspecificatie</h1>

<img src="/platen/product-breakdown-koppelvlakspecificatie.svg" class="pb-uitsnede" />

<div class="pb-voorbeeld">
  <div>
    <img src="/platen/koppelvlak-oc.jpg" style="height: 196px; width: auto;" />
    <div class="pb-bijschrift">Koppelvlak onderwijscatalogus</div>
  </div>
  <div style="flex: 1; display: flex; flex-direction: column; gap: 0.4rem; align-self: center; font-size: 0.8rem; font-weight: 600; color: var(--np-ink);">
    <div class="eyebrow" style="margin: 0; font-size: 0.7rem;">Per keten een release</div>
    <div style="display: flex; align-items: center; gap: 0.4rem;"><carbon-document style="font-size: 1.2rem; color: #1C6464;" />specificatie</div>
    <div style="display: flex; align-items: center; gap: 0.4rem;"><carbon-map style="font-size: 1.2rem; color: #1C6464;" />adoptie</div>
    <div style="display: flex; align-items: center; gap: 0.4rem;"><carbon-task-complete style="font-size: 1.2rem; color: #1C6464;" />conformiteit</div>
  </div>
</div>

<div class="np-bottomline pb-kern">Tegen de koppelvlakspecificatie bouwt de leverancier</div>

</div>

<!--
Kernzin: Tegen de koppelvlakspecificatie bouwt de leverancier
Sleutelwoorden: koppelvlakspecificatie, release per keten, adoptie, conformiteit
### Pitch (Hans)
Hier komt de route uit. Per interactieketen een koppelvlakspecificatie, met een eigen versie en een eigen release. Daar bouwt een leverancier tegen. Ernaast komen adoptiedocumenten voor instellingen en conformiteitstesten voor leveranciers.
### Inhoud (Niek)
Het beeld is het koppelvlak van de onderwijscatalogus: de stromen tussen de onderwijscatalogus en planningssysteem, studentinformatiesysteem (KRS en SVS), LMS en studentkeuzesysteem, en een stroom naar een federatieve voorziening.
De koppelvlakspecificatie bundelt de uitgangspunten, de auth-standaard, de interactiepatronen, de interacties, de koppelvlakdiensten en de applicatiecomponenten. Per interactie komt er een OEAPI-profiel. De specificaties staan in Npuls-OKx/Public onder Koppelvlakspecificaties.
Bron: presentaties/src/public/platen/koppelvlak-oc.jpg
Uitsnede: python3 tools/scripts/snijd-product-breakdown.py --naam koppelvlakspecificatie "Koppelvlakspecificaties" --rand 40 30 --verhouding 4.6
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

<!-- 13. INTEGRATIE IN HET KOPPELVLAKONTWERP (placeholder) -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<div class="fill">

# Integratie in het koppelvlakontwerp

</div>

<!--
Placeholder. Bedoeling: de inzichten uit de gap-fit van slide 12 integreren in het koppelvlakontwerp, als de volgende uitdaging. Top down en bottom up komen hier samen; de pillen van de titelslide keren terug.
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
