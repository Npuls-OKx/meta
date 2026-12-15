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
De drie pillen zijn de verhaallijn van het deck: eerst top down de route door de product breakdown (slide 6 tot en met 17), dan bottom up de druk van onderop, de werkwijze, een gap-fit en de terugkoppeling (slide 19 tot en met 22) en de opbrengst (slide 23). Daarna de werkwijze en de uitdagingen.
Bron: architecture/product-breakdown/README.md
Bron: project/sectorketen-viewpoint.md
-->

---

<!-- 2. KERNPUNTEN -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<div class="fill">

# Kernpunten

<div style="display:flex;flex-direction:column;gap:0.55rem;margin-top:0.5rem;">
<div style="display:flex;align-items:center;gap:0.9rem;background:#fff;border-left:6px solid #874B83;box-shadow:0 1px 3px rgba(0,0,0,0.08);padding:0.55rem 0.9rem;"><span style="font-size:1.7rem;color:#874B83;display:flex;flex:none;"><carbon-link /></span><div><div style="font-size:0.62rem;font-weight:700;letter-spacing:0.06em;text-transform:uppercase;color:#874B83;">ontwerp</div><div style="font-size:1.25rem;font-weight:700;color:var(--np-ink);line-height:1.25;">Traceerbaar van sectorwens tot koppelvlak</div></div></div>
<div style="display:flex;align-items:center;gap:0.9rem;background:#fff;border-left:6px solid #2D5B8A;box-shadow:0 1px 3px rgba(0,0,0,0.08);padding:0.55rem 0.9rem;"><span style="font-size:1.7rem;color:#2D5B8A;display:flex;flex:none;"><carbon-arrows-vertical /></span><div><div style="font-size:0.62rem;font-weight:700;letter-spacing:0.06em;text-transform:uppercase;color:#2D5B8A;">aanpak</div><div style="font-size:1.25rem;font-weight:700;color:var(--np-ink);line-height:1.25;">Pragmatisch: top down en bottom up</div></div></div>
<div style="display:flex;align-items:center;gap:0.9rem;background:#fff;border-left:6px solid #0F7A5C;box-shadow:0 1px 3px rgba(0,0,0,0.08);padding:0.55rem 0.9rem;"><span style="font-size:1.7rem;color:#0F7A5C;display:flex;flex:none;"><carbon-code /></span><div><div style="font-size:0.62rem;font-weight:700;letter-spacing:0.06em;text-transform:uppercase;color:#0F7A5C;">werkwijze</div><div style="font-size:1.25rem;font-weight:700;color:var(--np-ink);line-height:1.25;">Architecture as code door agentisch werken</div></div></div>
<div style="display:flex;align-items:center;gap:0.9rem;background:#fff;border-left:6px solid #DD784B;box-shadow:0 1px 3px rgba(0,0,0,0.08);padding:0.55rem 0.9rem;"><span style="font-size:1.7rem;color:#DD784B;display:flex;flex:none;"><carbon-growth /></span><div><div style="font-size:0.62rem;font-weight:700;letter-spacing:0.06em;text-transform:uppercase;color:#DD784B;">kansen</div><div style="font-size:1.25rem;font-weight:700;color:var(--np-ink);line-height:1.25;">Architectuurlagen verbinden, door Npuls en over pijlers heen</div></div></div>
</div>

<div class="np-bottomline">Zo werken wij, en het kan breder</div>

</div>

<!--
Kernzin: Zo werken wij, en het kan breder
Sleutelwoorden: aanpak, top down, bottom up, architecture as code, kansen
### Pitch (Hans)
Vier dingen om mee te nemen. Wij hebben een aanpak die van sectorwens tot koppelvlak loopt, en waarin elke stap traceerbaar blijft. Onze aanpak is pragmatisch: van boven wat de sector wil, van onder wat er al draait, en omdat die twee samenkomen in het koppelvlakontwerp kunnen we snel reageren als er iets verandert. Zo werken wij: alles open in GitHub, uitgewerkt met agents en getoetst door mensen. En we zien kansen voor het bredere programma: met deze werkwijze verbind je de architectuurlagen door heel Npuls en over de pijlers heen, want zij is niet aan OKx gebonden.
### Inhoud (Niek)
De vier punten volgen de delen van het deck: de route door de product breakdown (slide 6 tot en met 17), bottom up (slide 18 tot en met 23), de werkwijze (slide 25 tot en met 27) en de afsluitende vraag.
Bron: dit deck
-->

---

<!-- 3. AGENDA -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<div class="fill">

# Agenda

<div style="display:flex;justify-content:flex-end;gap:0.9rem;font-size:0.62rem;font-weight:700;letter-spacing:0.06em;text-transform:uppercase;color:var(--np-dark-gray);margin:0.2rem 0.9rem 0.2rem 0;"><span>volledige uitleg</span></div>
<div style="display:flex;flex-direction:column;gap:0.4rem;">
<div style="display:grid;grid-template-columns:auto 1fr auto auto;align-items:center;gap:0.9rem;background:#fff;border-left:6px solid #874B83;box-shadow:0 1px 3px rgba(0,0,0,0.08);padding:0.4rem 0.9rem;"><span style="font-size:1.5rem;color:#874B83;display:flex;"><carbon-link /></span><div><div style="font-size:0.62rem;font-weight:700;letter-spacing:0.06em;text-transform:uppercase;color:#874B83;">ontwerp</div><div style="font-size:1rem;font-weight:700;color:var(--np-ink);">De route door de product breakdown</div></div><div style="font-size:0.7rem;color:var(--np-dark-gray);">14 slides</div><div style="font-size:0.9rem;font-weight:700;color:#874B83;min-width:4.2rem;text-align:right;">ca. 20 min</div></div>
<div style="display:grid;grid-template-columns:auto 1fr auto auto;align-items:center;gap:0.9rem;background:#fff;border-left:6px solid #2D5B8A;box-shadow:0 1px 3px rgba(0,0,0,0.08);padding:0.4rem 0.9rem;"><span style="font-size:1.5rem;color:#2D5B8A;display:flex;"><carbon-arrows-vertical /></span><div><div style="font-size:0.62rem;font-weight:700;letter-spacing:0.06em;text-transform:uppercase;color:#2D5B8A;">aanpak</div><div style="font-size:1rem;font-weight:700;color:var(--np-ink);">Bottom up en de gap-fit</div></div><div style="font-size:0.7rem;color:var(--np-dark-gray);">6 slides</div><div style="font-size:0.9rem;font-weight:700;color:#2D5B8A;min-width:4.2rem;text-align:right;">ca. 8 min</div></div>
<div style="display:grid;grid-template-columns:auto 1fr auto auto;align-items:center;gap:0.9rem;background:#fff;border-left:6px solid #0F7A5C;box-shadow:0 1px 3px rgba(0,0,0,0.08);padding:0.4rem 0.9rem;"><span style="font-size:1.5rem;color:#0F7A5C;display:flex;"><carbon-code /></span><div><div style="font-size:0.62rem;font-weight:700;letter-spacing:0.06em;text-transform:uppercase;color:#0F7A5C;">werkwijze<span style="margin-left:0.5rem;padding:0 0.45rem;border-radius:999px;background:#DD784B;color:#fff;font-size:0.58rem;font-weight:700;letter-spacing:0.05em;text-transform:uppercase;vertical-align:middle;">voorstel</span></div><div style="font-size:1rem;font-weight:700;color:var(--np-ink);">Agentisch werken in GitHub</div></div><div style="font-size:0.7rem;color:var(--np-dark-gray);">3 slides</div><div style="font-size:0.9rem;font-weight:700;color:#0F7A5C;min-width:4.2rem;text-align:right;">ca. 6 min</div></div>
<div style="display:grid;grid-template-columns:auto 1fr auto auto;align-items:center;gap:0.9rem;background:#fff;border-left:6px solid #DD784B;box-shadow:0 1px 3px rgba(0,0,0,0.08);padding:0.4rem 0.9rem;"><span style="font-size:1.5rem;color:#DD784B;display:flex;"><carbon-growth /></span><div><div style="font-size:0.62rem;font-weight:700;letter-spacing:0.06em;text-transform:uppercase;color:#DD784B;">kansen<span style="margin-left:0.5rem;padding:0 0.45rem;border-radius:999px;background:#DD784B;color:#fff;font-size:0.58rem;font-weight:700;letter-spacing:0.05em;text-transform:uppercase;vertical-align:middle;">voorstel</span></div><div style="font-size:1rem;font-weight:700;color:var(--np-ink);">Uitdagingen, kansen en de vraag aan jullie</div></div><div style="font-size:0.7rem;color:var(--np-dark-gray);">3 slides</div><div style="font-size:0.9rem;font-weight:700;color:#DD784B;min-width:4.2rem;text-align:right;">ca. 5 min</div></div>
</div>

<div style="display:grid;grid-template-columns:auto 1fr;gap:0.9rem;align-items:center;margin-top:0.7rem;background:#F1F3F5;border-left:6px solid var(--np-orange);padding:0.5rem 0.9rem;">
<div style="text-align:center;"><div style="font-size:1.5rem;font-weight:700;color:var(--np-orange);line-height:1;">15</div><div style="font-size:0.6rem;font-weight:700;color:var(--np-dark-gray);text-transform:uppercase;letter-spacing:0.05em;">min vandaag</div></div>
<div style="font-size:1rem;font-weight:700;color:var(--np-ink);">Waar willen jullie op inzoomen?</div>
</div>

<div class="np-bottomline">Ca. 40 minuten aan uitleg, 15 minuten tijd: jullie kiezen</div>

</div>

<!--
Kernzin: Ca. 40 minuten aan uitleg, 15 minuten tijd: jullie kiezen
Sleutelwoorden: agenda, inschatting, keuze van de groep
### Pitch (Hans)
Eerlijk gezegd: om alles goed uit te leggen hebben we zo'n veertig minuten nodig, en we hebben er vandaag vijftien. Daarom leggen we de keuze bij jullie. Ons voorstel is de werkwijze en de kansen voor de sector, met de route als bewijs. Maar waar willen jullie op inzoomen?
### Inhoud (Niek)
De inschatting is ongeveer anderhalve minuut per slide, met meer tijd voor de slides met klikstappen. Delen en slides: ontwerp slide 4 tot en met 17, aanpak slide 18 tot en met 23, werkwijze slide 24 tot en met 26, kansen slide 27 tot en met 29.
Kiest de groep voor het voorstel, dan loopt Hans het ontwerp door via slide 6 (product breakdown), 14 (van begrip tot bericht) en 15 (traceerbaarheid), de aanpak via slide 19 en 21, en neemt hij de tijd voor slide 24 tot en met 29.
-->

---

<!-- 4. CONTEXT -->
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

<!-- 5. DOMEINARCHITECTUUR -->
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
De trap volgt dezelfde indeling als slide 4. De domeinarchitectuur is gestippeld: zij ontbreekt in de sector, of is niet belegd. Zonder haar vult elke koppeling haar zelf in, met maatwerk als gevolg. OKx vult haar in zover de koppelvlakspecificaties dat nodig hebben; het beheer erna is een vraag aan de sector (zie het besluit in project/sectorketen-viewpoint.md).
Onderwijsflexibilisering: de negen Npuls-leerroutes in drie groepen, standaard route (regulier, temporiseren, versnellen), personaliseren diplomaroute (binnen de instelling, buiten de instelling binnen de sector, over sectoren heen) en modulair studeren (vrije keuze, bundelen, stapelen).
Elke wens brengt eisen mee die regulier onderwijs niet kent: een student bij meer dan een instelling, een resultaat per leeruitkomst, een rooster dat met de keuze meebeweegt.
Bron: presentaties/src/public/platen/leerroutes.png (Npuls)
Bron: architecture/product-breakdown/README.md, sectie Overzicht
-->

---

<!-- 6. PRODUCT BREAKDOWN -->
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
De route in zeven stappen, slide 7 tot en met 15: leerroutes en persona's, leerroute scenario, leerroute scenario uitwerking, informatiemodel met begrippenlijst, interactieketens, bouwblokken, koppelvlakspecificatie.
Plaat: presentaties/src/public/platen/product-breakdown.svg, versie 0.2.0 (gelijk aan architecture/product-breakdown/img/product-breakdown-v0.2.0.svg).
Bron: architecture/product-breakdown/README.md
-->

---

<!-- 7. LEERROUTES EN PERSONA'S -->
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
De instelling komt terug op slide 8, bij het leerroute scenario, met de detaillering van de intake.
Bron: architecture/docs/specificatie/leerroute-uitwerking/doc/persona_jochem.md
Bron: presentaties/src/public/platen/leerroutes.png, jochem.png (Npuls)
Uitsnede: python3 tools/scripts/snijd-product-breakdown.py --naam leerroutes-personas "Leerroutes+Persona's" --rand 70 50 --verhouding 4.6
Uitvoer: presentaties/src/public/platen/product-breakdown-leerroutes-personas.svg en -overzicht.svg
-->

---

<!-- 8. LEERROUTE SCENARIO -->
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
- Systeem: de voorziening voor centraal aanmelden, de intake en de kernregistratie (KRS); de KRS wordt bron voor persoon en plaatsing. De leerroute-uitwerking noemt hier nog het intakesysteem; in de interactieketen student-instroom (slide 11) is de intake een toestandswijziging binnen de KRS.
- Informatie: Persoon, opleidingsverbintenis en opleidingsprogramma-verbintenis, en een eerste plaatsingsgroep.
In de leerroute-uitwerking van leerroute 2 staat dezelfde indeling als tabel "Randvoorwaarden, negen concern-dimensies"; voor leerroute 1 is ze verdeeld over de fasen.
Bron: presentaties/src/261113_meekijksessie.md, slide "Jochem: één opleiding"
Bron: architecture/docs/specificatie/leerroute-uitwerking/doc/leerroute-uitwerking-lr1.md, secties "De procesbeleving achter 'regulier' onderwijs" en "Fase 3, Instroom, intake en plaatsing"
-->

---

<!-- 9. LEERROUTE SCENARIO UITWERKING -->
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
Rechts regel F3-07, een uitwisselingsstap: van de Voorziening Centraal Aanmelden (CAMBO) naar het Kernregistratie systeem studenten (KRS) gaan de inschrijving, de persoon Jochem (met de rol student) en zijn verbintenissen op opleiding en opleidingsprogramma, in de toestand ingeschreven. De stroom staat op hoofdplaat 1.7.2 zonder koppelingspecificatie. In de interactieketen student-instroom wordt dit IS-SI-01 (slide 11 en 13).
Op het beeld is de toelichting onder de regel weggesneden; die staat in de bron.
De uitwerking levert de functionele eisen per uitwisseling. Ze wordt getoetst tegen de informatiemodelplaat en de hoofdplaat (skill okx-leerroute-uitwerking-model).
Bron: presentaties/src/public/platen/jochem-f2-01-planbaar.png
Bron: architecture/model/informatiemodel/img/regels/f3-07-cambo-stuurt-inschrijving-en-verbintenissen-naar-de-kernregistratie.svg, gekopieerd als presentaties/src/public/platen/jochem-f3-07-uitwisseling.svg
-->

---

<!-- 10. INFORMATIEMODEL EN BEGRIPPENLIJST -->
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

<!-- 11. INTERACTIEKETENS: DE PLAAT -->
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

<!-- 12. INTERACTIEKETENS: DE VOLGORDE -->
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

<!-- 13. BOUWBLOKKEN: INTERACTIE, DIENST, OPERATIE -->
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

<!-- 14. VAN BEGRIP TOT BERICHT -->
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
De vier niveaus van MIM (Metamodel Informatiemodellering): 1 begrippen, 2 conceptueel informatiemodel, 3 logisch gegevensmodel, 4 technisch gegevensmodel. Het informatieobject (ArchiMate business object, geel) wordt gerealiseerd door een dataobject (ArchiMate data object, blauw) met de gegevenssettypes persoonsgegevens en instellingsregistratiegegevens; beide horen bij MIM 2. Dat dataobject krijgt in het logisch gegevensmodel (MIM 3) zijn velden en sleutels, en die gaan als JSON-schema in de OpenAPI-specificatie.
Het begrip op de slide is Student, met de definitie uit MORA. Persoon zelf staat in de begrippenlijst zonder eigen definitie: een open punt voor de begrippenlijst.
De gegevenssettypes zijn een voorbeeld; de indeling in gegevenssets ligt nog niet vast.
Bron: architecture/docs/specificatie/begrippen/begrippenlijst.md
Bron: architecture/docs/specificatie/interactieketen-student-instroom/is-si-01.md (branch 386), sectie 3
-->

---

<!-- 15. BOUWBLOKKEN: BERICHT EN INFORMATIEMODEL -->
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
<div style="margin-bottom: 0.2rem; display: flex; gap: 0.4rem; align-items: center;"><span style="padding:0.1rem 0.6rem;border-radius:999px;background:#0F7A5C;color:#fff;font-size:0.7rem;font-weight:700;white-space:nowrap;flex:none;">MIM 4</span><span style="font-size: 0.74rem; font-weight: 600; color: var(--np-dark-gray);">technisch gegevensmodel</span> <code style="font-size: 0.7rem;">application.json</code></div>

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

<div style="margin-top:0.9rem;display:grid;grid-template-columns:1.35fr 1fr;gap:0.7rem;">
<div style="background:#E1F5EE;border-left:5px solid #0F7A5C;padding:0.45rem 0.8rem;">
<div style="display:flex;align-items:center;gap:0.4rem;font-weight:700;font-size:0.84rem;color:var(--np-ink);"><span style="color:#0F7A5C;display:flex;font-size:1.1rem;"><carbon-link /></span>Sleutel: de hele keten blijft traceerbaar</div>
<div style="font-size:0.7rem;color:var(--np-dark-gray);line-height:1.3;margin-top:0.15rem;">Student, Persoon, <code>person</code>: dezelfde naam van begrip tot bericht, en relateerbaar aan MORA en de bredere architectuur</div>
</div>
<div style="background:#FBE5D8;border-left:5px solid #DD784B;padding:0.45rem 0.8rem;">
<div style="display:flex;align-items:center;gap:0.4rem;font-weight:700;font-size:0.84rem;color:var(--np-ink);"><span style="color:#DD784B;display:flex;font-size:1.1rem;"><carbon-help /></span>Open vraag: de binding</div>
<div style="font-size:0.7rem;color:var(--np-dark-gray);line-height:1.3;margin-top:0.15rem;">MIM 1 en 2 vast aan MIM 3 en 4: harde controle met scripts in de pijplijn (CI/CD)</div>
</div>
</div>

<div class="np-bottomline pb-kern">Het logisch gegevensmodel wordt het JSON-schema van het bericht</div>

</div>

<!--
Kernzin: Het logisch gegevensmodel wordt het JSON-schema van het bericht
Sleutelwoorden: MIM 3, logisch gegevensmodel, MIM 4, technisch gegevensmodel, JSON-schema
### Pitch (Hans)
De sleutel: de hele keten blijft traceerbaar. Een naam die in de begrippenlijst begint, komt ongewijzigd terug in het model, het gegevensmodel en het bericht, en blijft te relateren aan de referentiearchitectuur. Dat is precies wat OKx met deze werkwijze doet. De open vraag is hoe je de bovenste twee niveaus hard aan de onderste twee bindt; waarschijnlijk met controles die bij elke wijziging draaien.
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

<!-- 16. KOPPELVLAKSPECIFICATIE -->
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

<!-- 17. OEAPI-PROFIELEN -->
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

<!-- 18. TUSSENBLAD BOTTOM UP -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide6.PNG);"></div>

<div style="position:absolute;left:38%;right:5%;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center;z-index:1;color:#fff;">
<div style="font-size:2.6rem;font-weight:700;line-height:1.1;color:#fff;">Bottom up</div>
<div style="font-size:1.15rem;font-weight:600;margin-top:0.7rem;color:#fff;">Wat er al is bij instellingen en leveranciers</div>
</div>

<!--
Kernzin: Bottom up: wat er al is
Sleutelwoorden: tussenblad
### Pitch (Hans)
Tot nu toe de route van bovenaf. Nu de andere kant: wat er bij instellingen en leveranciers al draait.
-->

---

<!-- 19. DRUK VAN ONDEROP -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<div class="fill">

# Druk van onderop

<div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:0.6rem;margin-top:0.4rem;">
<div style="background:#fff;border-top:4px solid #4A5560;box-shadow:0 1px 3px rgba(0,0,0,0.08);padding:0.45rem 0.65rem;"><div style="display:flex;align-items:center;gap:0.45rem;"><span style="font-size:1.3rem;color:#4A5560;display:flex;"><carbon-building /></span><span style="font-weight:700;font-size:0.84rem;color:var(--np-ink);">Instellingen</span></div><div style="font-size:0.7rem;color:var(--np-dark-gray);line-height:1.3;margin-top:0.2rem;">draaien al systemen en koppelingen, vaak met omwegen</div></div>
<div style="background:#fff;border-top:4px solid #2D5B8A;box-shadow:0 1px 3px rgba(0,0,0,0.08);padding:0.45rem 0.65rem;"><div style="display:flex;align-items:center;gap:0.45rem;"><span style="font-size:1.3rem;color:#2D5B8A;display:flex;"><carbon-tools /></span><span style="font-weight:700;font-size:0.84rem;color:var(--np-ink);">Leveranciers</span></div><div style="font-size:0.7rem;color:var(--np-dark-gray);line-height:1.3;margin-top:0.2rem;">bouwen al, en willen niet eindeloos herbouwen</div></div>
<div style="background:#fff;border-top:4px solid #874B83;box-shadow:0 1px 3px rgba(0,0,0,0.08);padding:0.45rem 0.65rem;"><div style="display:flex;align-items:center;gap:0.45rem;"><span style="font-size:1.3rem;color:#874B83;display:flex;"><carbon-group /></span><span style="font-weight:700;font-size:0.84rem;color:var(--np-ink);">Sector</span></div><div style="font-size:0.7rem;color:var(--np-dark-gray);line-height:1.3;margin-top:0.2rem;">veel partijen, elk met een eigen tempo en eigen belang</div></div>
</div>

<div style="margin-top:1.1rem;background:#F1F3F5;border-left:6px solid var(--np-orange);padding:0.8rem 1.1rem;">
<div style="font-size:0.64rem;font-weight:700;letter-spacing:0.06em;text-transform:uppercase;color:var(--np-orange);">de dringende wens van onderop</div>
<div style="font-size:1.25rem;font-weight:700;color:var(--np-ink);line-height:1.3;margin-top:0.2rem;">"Kunnen we niet gewoon de huidige koppelingen op OEAPI richten?"</div>
</div>

<div style="margin-top:0.9rem;display:flex;align-items:center;gap:0.6rem;font-size:0.95rem;font-weight:600;color:var(--np-ink);"><span style="font-size:1.4rem;color:#0F7A5C;display:flex;"><carbon-scales /></span>Dat lost niet alles op, maar versnelt adoptie en werkende koppelingen. Wat kies je?</div>

<div class="np-bottomline">Snel werkende koppelingen en een goed ontwerp: balans zoeken</div>

</div>

<!--
Kernzin: Snel werkende koppelingen en een goed ontwerp: balans zoeken
Sleutelwoorden: stakeholderveld, instellingen, leveranciers, bestaande koppelingen, OEAPI
### Pitch (Hans)
Tot hier liepen we de keten van boven naar beneden. Maar het stakeholderveld is complex. Instellingen en leveranciers bouwen nu al, en ze willen niet eindeloos ontwikkelen en herbouwen. Dus er wordt ook van onderop geduwd, met een dringende wens: kunnen we niet gewoon de huidige koppelingen op OEAPI richten? Dat lost het hele probleem niet op. Maar het versnelt de adoptie, en mensen ervaren dat koppelingen werken. Wat kies je dan? Je zoekt de balans.
### Inhoud (Niek)
De vraag in het kader is een samenvatting van wat we horen in werkgroepen en gesprekken, geen citaat van een partij. Bestaande koppelingen op OEAPI richten raakt de vorm van de uitwisseling; wat de sector wil (domeinarchitectuur) en hoe systemen elkaars gegevens begrijpen (informatiemodel) blijft dan open.
Bron: gesprekken werkgroep en kerngroep techniek; architecture/docs/leveranciersinbreng/README.md
-->

---

<!-- 20. BOTTOM UP IN DE WERKWIJZE -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<div class="fill">

# Bottom up in de werkwijze

<div style="display:grid;grid-template-columns:1fr auto 1fr auto 1fr auto 1fr;gap:0.45rem;margin-top:0.5rem;"><div style="background:#fff;border-top:4px solid #874B83;box-shadow:0 1px 3px rgba(0,0,0,0.08);padding:0.45rem 0.65rem;"><div style="display:flex;align-items:center;gap:0.45rem;"><span style="font-size:1.3rem;color:#874B83;display:flex;"><carbon-book /></span><span style="font-weight:700;font-size:0.84rem;color:var(--np-ink);">Publieke kennisbank</span></div><div style="font-size:0.7rem;color:var(--np-dark-gray);line-height:1.3;margin-top:0.2rem;">ontwerp, model en specificaties open in GitHub</div></div><div style="font-size:1.4rem;color:var(--np-orange);align-self:center;"><carbon-arrow-right /></div><div style="background:#fff;border-top:4px solid #2D5B8A;box-shadow:0 1px 3px rgba(0,0,0,0.08);padding:0.45rem 0.65rem;"><div style="display:flex;align-items:center;gap:0.45rem;"><span style="font-size:1.3rem;color:#2D5B8A;display:flex;"><carbon-chat /></span><span style="font-weight:700;font-size:0.84rem;color:var(--np-ink);">Prompt naar de bron</span></div><div style="font-size:0.7rem;color:var(--np-dark-gray);line-height:1.3;margin-top:0.2rem;">drie prompts: product en ketens, koppelvlak, datamodel</div></div><div style="font-size:1.4rem;color:var(--np-orange);align-self:center;"><carbon-arrow-right /></div><div style="background:#fff;border-top:4px solid #DD784B;box-shadow:0 1px 3px rgba(0,0,0,0.08);padding:0.45rem 0.65rem;"><div style="display:flex;align-items:center;gap:0.45rem;"><span style="font-size:1.3rem;color:#DD784B;display:flex;"><carbon-machine-learning-model /></span><span style="font-weight:700;font-size:0.84rem;color:var(--np-ink);">Agent bij de bron</span></div><div style="font-size:0.7rem;color:var(--np-dark-gray);line-height:1.3;margin-top:0.2rem;">de eigen AI-agent legt de eigen implementatie naast ons ontwerp</div></div><div style="font-size:1.4rem;color:var(--np-orange);align-self:center;"><carbon-arrow-right /></div><div style="background:#fff;border-top:4px solid #0F7A5C;box-shadow:0 1px 3px rgba(0,0,0,0.08);padding:0.45rem 0.65rem;"><div style="display:flex;align-items:center;gap:0.45rem;"><span style="font-size:1.3rem;color:#0F7A5C;display:flex;"><carbon-compare /></span><span style="font-weight:700;font-size:0.84rem;color:var(--np-ink);">Gap-fit</span></div><div style="font-size:0.7rem;color:var(--np-dark-gray);line-height:1.3;margin-top:0.2rem;">per interactie: past, deels of gat</div></div></div>

<div style="display:grid;grid-template-columns:1fr 1fr;gap:0.7rem;margin-top:1.1rem;">
<div style="background:#E3ECF6;padding:0.55rem 0.8rem;"><div style="display:flex;align-items:center;gap:0.4rem;font-weight:700;font-size:0.84rem;color:var(--np-ink);"><span style="color:#2D5B8A;display:flex;font-size:1.1rem;"><carbon-flash /></span>Snel</div><div style="font-size:0.72rem;color:var(--np-dark-gray);margin-top:0.15rem;">architecture as code: het ontwerp is leesbaar voor elke agent, dus een gap-fit kost uren in plaats van maanden</div></div>
<div style="background:#E1F5EE;padding:0.55rem 0.8rem;"><div style="display:flex;align-items:center;gap:0.4rem;font-weight:700;font-size:0.84rem;color:var(--np-ink);"><span style="color:#0F7A5C;display:flex;font-size:1.1rem;"><carbon-locked /></span>Vertrouwelijk</div><div style="font-size:0.72rem;color:var(--np-dark-gray);margin-top:0.15rem;">het antwoord blijft buiten GitHub; in de kennisbank komt alleen een samenvatting zonder naam</div></div>
</div>

<div class="np-bottomline">AI legt het ontwerp tegen elke bestaande implementatie aan</div>

</div>

<!--
Kernzin: AI legt het ontwerp tegen elke bestaande implementatie aan
Sleutelwoorden: publieke kennisbank, architecture as code, prompts, AI-agent, gap-fit, vertrouwelijkheid
### Pitch (Hans)
Hoe nemen we die eis mee? Via onze werkwijze. Ons ontwerp staat open in een publieke kennisbank, en is zo vastgelegd dat een agent het kan lezen. We sturen een prompt naar de leverancier of instelling. Hun eigen AI-agent legt hun implementatie naast ons ontwerp en geeft per interactie terug wat past, wat deels past en wat ontbreekt. Dat is de superkracht van AI hier: een gap-fit die vroeger maanden kostte, kost nu uren.
### Inhoud (Niek)
Drie prompts uit PR 616: product en ketens, koppelvlak, datamodel. De leverancier of instelling draait ze in de eigen omgeving; de agent leest de eigen documentatie en data en onze openbare repositories. Het antwoord gaat nooit een repository in; wat als "alleen voor OKx" is gemarkeerd blijft in het team. In de kennisbank komt alleen een samenvatting zonder naam, bij voorkeur samengevoegd over meer partijen.
"Uren in plaats van maanden" is een inschatting op basis van de eerste antwoorden, geen meting.
Bron: architecture/docs/leveranciersinbreng/README.md en prompt-1/2/3
-->

---

<!-- 21. GAP-FIT VOORBEELD -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<div class="fill">

# Gap-fit: voorbeeld

<div style="font-size:0.7rem;color:var(--np-dark-gray);margin-top:-0.2rem;">Verzonnen: studentinformatiesysteem van leverancier A, gelegd tegen de interactieketen student-instroom</div>

<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:0.6rem;margin-top:0.5rem;">
<div style="background:#fff;box-shadow:0 1px 3px rgba(0,0,0,0.08);border-top:4px solid #0F7A5C;padding:0.45rem 0.65rem;">
<div style="font-size:0.6rem;font-weight:700;letter-spacing:0.06em;text-transform:uppercase;color:#0F7A5C;">prompt 1 · product en ketens</div>
<div style="font-weight:700;font-size:0.8rem;color:var(--np-ink);line-height:1.25;margin:0.2rem 0 0.3rem;">Keuze van de student loopt via CSV buiten elke keten</div>
<div style="border-top:1px solid #E5E7EB;padding:0.35rem 0;">
<div style="display:flex;align-items:center;gap:0.35rem;"><span style="padding:0 0.45rem;border-radius:999px;background:#DD784B;color:#fff;font-weight:700;font-size:0.6rem;">gat</span><span style="font-weight:700;font-size:0.7rem;color:var(--np-ink);">IS-SI-02 verbintenis naar keuzesysteem</span></div>
<div style="font-size:0.64rem;color:var(--np-dark-gray);line-height:1.25;margin-top:0.15rem;">vandaag: formulier, spreadsheet en CSV-import in het SIS</div>
<div style="font-size:0.64rem;line-height:1.25;margin-top:0.15rem;color:#874B83;"><span style="font-weight:700;">&rarr; domeinarchitectuur:</span> scenario fase 3 aanpassen aan de keuze zoals die vandaag loopt</div>
</div><div style="border-top:1px solid #E5E7EB;padding:0.35rem 0;">
<div style="display:flex;align-items:center;gap:0.35rem;"><span style="padding:0 0.45rem;border-radius:999px;background:#E0A800;color:#fff;font-weight:700;font-size:0.6rem;">deels</span><span style="font-weight:700;font-size:0.7rem;color:var(--np-ink);">IS-SI-01 aanmelding naar kernregistratie</span></div>
<div style="font-size:0.64rem;color:var(--np-dark-gray);line-height:1.25;margin-top:0.15rem;">vandaag: nachtelijk bestand uit de aanmeldvoorziening</div>
<div style="font-size:0.64rem;line-height:1.25;margin-top:0.15rem;color:#2D5B8A;"><span style="font-weight:700;">&rarr; solutionarchitectuur:</span> bestandsvariant als overgangsroute</div>
</div>
</div>
<div style="background:#fff;box-shadow:0 1px 3px rgba(0,0,0,0.08);border-top:4px solid #0F7A5C;padding:0.45rem 0.65rem;">
<div style="font-size:0.6rem;font-weight:700;letter-spacing:0.06em;text-transform:uppercase;color:#0F7A5C;">prompt 2 · koppelvlak</div>
<div style="font-weight:700;font-size:0.8rem;color:var(--np-ink);line-height:1.25;margin:0.2rem 0 0.3rem;">Bestaande koppelingen draaien op batch; melden is nieuw</div>
<div style="border-top:1px solid #E5E7EB;padding:0.35rem 0;">
<div style="display:flex;align-items:center;gap:0.35rem;"><span style="padding:0 0.45rem;border-radius:999px;background:#00AF81;color:#fff;font-weight:700;font-size:0.6rem;">past</span><span style="font-weight:700;font-size:0.7rem;color:var(--np-ink);">OAuth 2.0 client credentials</span></div>
<div style="font-size:0.64rem;color:var(--np-dark-gray);line-height:1.25;margin-top:0.15rem;">vandaag: zelfde, op de OOAPI v5-koppeling</div>
<div style="font-size:0.64rem;line-height:1.25;margin-top:0.15rem;color:#00AF81;"><span style="font-weight:700;">&rarr; bevestigt ontwerp:</span> bevestigt de auth-standaard</div>
</div><div style="border-top:1px solid #E5E7EB;padding:0.35rem 0;">
<div style="display:flex;align-items:center;gap:0.35rem;"><span style="padding:0 0.45rem;border-radius:999px;background:#DD784B;color:#fff;font-weight:700;font-size:0.6rem;">gat</span><span style="font-weight:700;font-size:0.7rem;color:var(--np-ink);">Webhook met notify-then-pull</span></div>
<div style="font-size:0.64rem;color:var(--np-dark-gray);line-height:1.25;margin-top:0.15rem;">vandaag: geen melding; afnemers vragen elk kwartier op</div>
<div style="font-size:0.64rem;line-height:1.25;margin-top:0.15rem;color:#2D5B8A;"><span style="font-weight:700;">&rarr; solutionarchitectuur:</span> ophalen op wijzigingsdatum als terugvaloptie</div>
</div><div style="border-top:1px solid #E5E7EB;padding:0.35rem 0;">
<div style="display:flex;align-items:center;gap:0.35rem;"><span style="padding:0 0.45rem;border-radius:999px;background:#DD784B;color:#fff;font-weight:700;font-size:0.6rem;">gat</span><span style="font-weight:700;font-size:0.7rem;color:var(--np-ink);">POST /abonnementen met callbackUrl</span></div>
<div style="font-size:0.64rem;color:var(--np-dark-gray);line-height:1.25;margin-top:0.15rem;">vandaag: geen abonnementsdienst</div>
<div style="font-size:0.64rem;line-height:1.25;margin-top:0.15rem;color:#4A5560;"><span style="font-weight:700;">&rarr; signaal OEAPI:</span> abonnement op events hoort in de standaard</div>
</div>
</div>
<div style="background:#fff;box-shadow:0 1px 3px rgba(0,0,0,0.08);border-top:4px solid #0F7A5C;padding:0.45rem 0.65rem;">
<div style="font-size:0.6rem;font-weight:700;letter-spacing:0.06em;text-transform:uppercase;color:#0F7A5C;">prompt 3 · datamodel</div>
<div style="font-weight:700;font-size:0.8rem;color:var(--np-ink);line-height:1.25;margin:0.2rem 0 0.3rem;">Aanbod draagt geen versie; offeringVersion blijft leeg</div>
<div style="border-top:1px solid #E5E7EB;padding:0.35rem 0;">
<div style="display:flex;align-items:center;gap:0.35rem;"><span style="padding:0 0.45rem;border-radius:999px;background:#E0A800;color:#fff;font-weight:700;font-size:0.6rem;">deels</span><span style="font-weight:700;font-size:0.7rem;color:var(--np-ink);">person.givenName, familyName</span></div>
<div style="font-size:0.64rem;color:var(--np-dark-gray);line-height:1.25;margin-top:0.15rem;">vandaag: voornamen, voorvoegsel en achternaam apart</div>
<div style="font-size:0.64rem;line-height:1.25;margin-top:0.15rem;color:#2D5B8A;"><span style="font-weight:700;">&rarr; solutionarchitectuur:</span> veld voor het voorvoegsel in het schema</div>
</div><div style="border-top:1px solid #E5E7EB;padding:0.35rem 0;">
<div style="display:flex;align-items:center;gap:0.35rem;"><span style="padding:0 0.45rem;border-radius:999px;background:#DD784B;color:#fff;font-weight:700;font-size:0.6rem;">gat</span><span style="font-weight:700;font-size:0.7rem;color:var(--np-ink);">offeringId plus offeringVersion</span></div>
<div style="font-size:0.64rem;color:var(--np-dark-gray);line-height:1.25;margin-top:0.15rem;">vandaag: opleiding als crebo plus cohort, zonder versie</div>
<div style="font-size:0.64rem;line-height:1.25;margin-top:0.15rem;color:#874B83;"><span style="font-weight:700;">&rarr; domeinarchitectuur:</span> scenario legt vast wanneer een aanbodversie ontstaat</div>
</div>
</div>
</div>

<div class="np-bottomline">Elke regel krijgt een oordeel en een plek in de keten</div>

</div>

<!--
Kernzin: Elke regel krijgt een oordeel en een plek in de keten
Sleutelwoorden: gap-fit, past, deels, gat, domeinarchitectuur, solutionarchitectuur, signaal OEAPI
### Pitch (Hans)
Zo ziet dat eruit. Dit is verzonnen, maar herkenbaar: een studentinformatiesysteem dat we naast de keten van aanmelden tot start leggen. Per prompt drie of vier regels. De keuze van de student loopt via een CSV-bestand, buiten elke keten: dat is een gat, en daar passen we het scenario op aan. Koppelingen draaien op batch, en melden is nieuw: daar krijgt de interactie een terugvaloptie. En het aanbod draagt geen versie: dat is een vraag voor het scenario. Elke regel krijgt een oordeel en een plek in de keten.
### Inhoud (Niek)
Mock op prompt 1, 2 en 3, gemaakt door een agent tegen IS-SI-01, -02, -04 en -07 van de interactieketen student-instroom (branch 386). Leverancier A, het systeem en de instelling zijn verzonnen; geen echte antwoorden. Volledig: 12 regels, 2 past, 6 deels, 4 gat; terugkoppeling 3 domein, 5 solution, 2 signaal OEAPI, 2 bevestiging. Op de slide 7 regels.
De keuze-regel haakt aan op de signalering in branch 386: de stroom terug van keuzesysteem naar kernregistratie hoort bij de keuzedeelketen. Ophalen op wijzigingsdatum gebruikt IS-SI-02 al met gewijzigdSinds.
Bron: architecture/docs/leveranciersinbreng/prompt-1/2/3; architecture/docs/specificatie/interactieketen-student-instroom/ (branch 386)
-->

---

<!-- 22. TERUGKOPPELING -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<div class="fill">

# Terugkoppeling

<div style="display:grid;grid-template-columns:1fr auto 1.4fr;gap:0.8rem;align-items:center;margin-top:0.5rem;">
<div style="background:#F1F3F5;padding:0.8rem;text-align:center;">
<div style="font-size:1.8rem;color:#0F7A5C;"><carbon-compare /></div>
<div style="font-weight:700;font-size:0.95rem;color:var(--np-ink);">Signalering uit de gap-fit</div>
<div style="font-size:0.72rem;color:var(--np-dark-gray);margin-top:0.2rem;">deels of gat, met de reden erbij</div>
</div>
<div style="font-size:1.8rem;color:var(--np-orange);"><carbon-arrow-right /></div>
<div style="display:flex;flex-direction:column;gap:0.45rem;">
<div style="background:#fff;border-left:5px solid #874B83;box-shadow:0 1px 3px rgba(0,0,0,0.08);padding:0.5rem 0.8rem;"><div style="display:flex;align-items:center;gap:0.45rem;font-weight:700;font-size:0.86rem;color:var(--np-ink);"><span style="color:#874B83;display:flex;font-size:1.2rem;"><carbon-arrow-up /></span>Domeinarchitectuur</div><div style="font-size:0.72rem;color:var(--np-dark-gray);line-height:1.3;margin-top:0.15rem;">scenario aanpassen; werkt door naar beneden, tot in de interactieketen</div></div>
<div style="background:#fff;border-left:5px solid #2D5B8A;box-shadow:0 1px 3px rgba(0,0,0,0.08);padding:0.5rem 0.8rem;"><div style="display:flex;align-items:center;gap:0.45rem;font-weight:700;font-size:0.86rem;color:var(--np-ink);"><span style="color:#2D5B8A;display:flex;font-size:1.2rem;"><carbon-flow /></span>Solutionarchitectuur</div><div style="font-size:0.72rem;color:var(--np-dark-gray);line-height:1.3;margin-top:0.15rem;">interactieketen of interactie direct aanpassen</div></div>
<div style="background:#fff;border-left:5px solid #4A5560;box-shadow:0 1px 3px rgba(0,0,0,0.08);padding:0.5rem 0.8rem;"><div style="display:flex;align-items:center;gap:0.45rem;font-weight:700;font-size:0.86rem;color:var(--np-ink);"><span style="color:#4A5560;display:flex;font-size:1.2rem;"><carbon-send /></span>Standaard</div><div style="font-size:0.72rem;color:var(--np-dark-gray);line-height:1.3;margin-top:0.15rem;">signaal naar OEAPI wanneer de standaard de eis niet toestaat</div></div>
</div>
</div>

<div style="margin-top:1rem;display:grid;grid-template-columns:1fr auto 1fr;gap:0.6rem;align-items:center;">
<div style="background:#E3ECF6;padding:0.5rem 0.8rem;text-align:center;"><div style="font-size:0.64rem;font-weight:700;letter-spacing:0.06em;text-transform:uppercase;color:#2D5B8A;">is</div><div style="font-size:0.8rem;font-weight:600;color:var(--np-ink);">wat er vandaag draait</div></div>
<div style="font-size:1.6rem;color:var(--np-orange);display:flex;"><carbon-scales /></div>
<div style="background:#F3E8F2;padding:0.5rem 0.8rem;text-align:center;"><div style="font-size:0.64rem;font-weight:700;letter-spacing:0.06em;text-transform:uppercase;color:#874B83;">should be</div><div style="font-size:0.8rem;font-weight:600;color:var(--np-ink);">wat de sector wil</div></div>
</div>

<div class="np-bottomline">De uitdaging is de balans tussen is en should be</div>

</div>

<!--
Kernzin: De uitdaging is de balans tussen is en should be
Sleutelwoorden: terugkoppeling, domeinarchitectuur, solutionarchitectuur, scenario, interactieketen, is en should be
### Pitch (Hans)
Wat doen we met de uitkomst? Elke signalering gaat terug de keten in. Soms ligt het antwoord in de domeinarchitectuur: dan passen we een scenario aan, en dat werkt door naar beneden. Soms passen we een interactieketen of een interactie direct aan. En soms ligt het bij de standaard, en geven we een signaal aan OEAPI. De uitdaging is de balans: te dicht bij wat er draait en je legt het verleden vast, te ver ervan af en niemand bouwt het.
### Inhoud (Niek)
Een eis sneuvelt niet omdat een standaard hem niet toestaat: zo een verschil is een signalering richting de standaard (AGENTS.md, principes). Een scenario-aanpassing loopt via de leerroute-uitwerking en de interactieketens weer naar de koppelvlakspecificatie; dankzij de traceerbaarheid van slide 15 is te zien welke specificaties een wijziging raakt.
Bron: AGENTS.md; architecture/docs/specificatie/leerroute-uitwerking/README.md
-->

---

<!-- 23. OPBRENGST -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<div class="fill">

# Opbrengst

<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:0.6rem;margin-top:0.5rem;"><div style="background:#fff;border-top:4px solid #874B83;box-shadow:0 1px 3px rgba(0,0,0,0.08);padding:0.45rem 0.65rem;"><div style="display:flex;align-items:center;gap:0.45rem;"><span style="font-size:1.3rem;color:#874B83;display:flex;"><carbon-link /></span><span style="font-weight:700;font-size:0.84rem;color:var(--np-ink);">Traceerbaar</span></div><div style="font-size:0.7rem;color:var(--np-dark-gray);line-height:1.3;margin-top:0.2rem;">van sectorwens tot veld in het bericht, elke stap herleidbaar</div></div><div style="background:#fff;border-top:4px solid #2D5B8A;box-shadow:0 1px 3px rgba(0,0,0,0.08);padding:0.45rem 0.65rem;"><div style="display:flex;align-items:center;gap:0.45rem;"><span style="font-size:1.3rem;color:#2D5B8A;display:flex;"><carbon-text-link /></span><span style="font-weight:700;font-size:0.84rem;color:var(--np-ink);">Consistente taal</span></div><div style="font-size:0.7rem;color:var(--np-dark-gray);line-height:1.3;margin-top:0.2rem;">een begrip, een naam, van begrippenlijst tot JSON</div></div><div style="background:#fff;border-top:4px solid #0F7A5C;box-shadow:0 1px 3px rgba(0,0,0,0.08);padding:0.45rem 0.65rem;"><div style="display:flex;align-items:center;gap:0.45rem;"><span style="font-size:1.3rem;color:#0F7A5C;display:flex;"><carbon-arrows-vertical /></span><span style="font-weight:700;font-size:0.84rem;color:var(--np-ink);">Top down en bottom up</span></div><div style="font-size:0.7rem;color:var(--np-dark-gray);line-height:1.3;margin-top:0.2rem;">sectorwens en bestaande praktijk in een ontwerp</div></div><div style="background:#fff;border-top:4px solid #DD784B;box-shadow:0 1px 3px rgba(0,0,0,0.08);padding:0.45rem 0.65rem;"><div style="display:flex;align-items:center;gap:0.45rem;"><span style="font-size:1.3rem;color:#DD784B;display:flex;"><carbon-version /></span><span style="font-weight:700;font-size:0.84rem;color:var(--np-ink);">Versie per product</span></div><div style="font-size:0.7rem;color:var(--np-dark-gray);line-height:1.3;margin-top:0.2rem;">elke specificatie een release, wijzigingen terug te vinden</div></div><div style="background:#fff;border-top:4px solid #3D68EC;box-shadow:0 1px 3px rgba(0,0,0,0.08);padding:0.45rem 0.65rem;"><div style="display:flex;align-items:center;gap:0.45rem;"><span style="font-size:1.3rem;color:#3D68EC;display:flex;"><carbon-template /></span><span style="font-weight:700;font-size:0.84rem;color:var(--np-ink);">Herbruikbaar</span></div><div style="font-size:0.7rem;color:var(--np-dark-gray);line-height:1.3;margin-top:0.2rem;">dezelfde mal voor elke keten, instelling en leverancier</div></div><div style="background:#fff;border-top:4px solid #4A5560;box-shadow:0 1px 3px rgba(0,0,0,0.08);padding:0.45rem 0.65rem;"><div style="display:flex;align-items:center;gap:0.45rem;"><span style="font-size:1.3rem;color:#4A5560;display:flex;"><carbon-view /></span><span style="font-weight:700;font-size:0.84rem;color:var(--np-ink);">Open en toetsbaar</span></div><div style="font-size:0.7rem;color:var(--np-dark-gray);line-height:1.3;margin-top:0.2rem;">alles in GitHub, een conformiteitstest per koppeling</div></div></div>

<div style="display:flex;align-items:center;gap:0.8rem;margin-top:0.9rem;">
<div style="flex:1;background:#F1F3F5;padding:0.45rem 0.8rem;"><div style="font-size:0.64rem;font-weight:700;letter-spacing:0.06em;text-transform:uppercase;color:#DD784B;">prijs</div><div style="font-size:0.8rem;font-weight:600;color:var(--np-ink);">veel werk: elke stap vastleggen, elke naam bewaken</div></div>
<div style="font-size:1.5rem;color:var(--np-orange);"><carbon-arrow-right /></div>
<div style="flex:1;background:#E1F5EE;padding:0.45rem 0.8rem;"><div style="font-size:0.64rem;font-weight:700;letter-spacing:0.06em;text-transform:uppercase;color:#0F7A5C;">opbrengst</div><div style="font-size:0.8rem;font-weight:600;color:var(--np-ink);">een ontwerp dat de eisen van een sectorbreed programma aankan</div></div>
</div>

<div class="np-bottomline">Veel werk, en het tikt alle eisen van een kolossaal project aan</div>

</div>

<!--
Kernzin: Veel werk, en het tikt alle eisen van een kolossaal project aan
Sleutelwoorden: traceerbaar, consistente taal, top down en bottom up, versie, herbruikbaar, open
### Pitch (Hans)
Wat levert dit op? Het is veel werk: elke stap vastleggen en elke naam bewaken. Maar je krijgt er een ontwerp voor terug dat traceerbaar is van sectorwens tot veld, met een taal, waarin wat er al is een plek krijgt, met een versie per product, herbruikbaar per keten, en open en toetsbaar voor iedereen. Dat zijn precies de eisen aan een project van deze omvang.
### Inhoud (Niek)
De zes kaarten vatten slide 6 tot en met 22 samen: traceerbaar (slide 14 en 15), consistente taal (begrippenlijst en informatiemodel, slide 10 en 14), top down en bottom up (slide 19 tot en met 22), versie per product (slide 16), herbruikbaar (de mal, slide 17), open en toetsbaar (GitHub en conformiteitstest).
-->

---

<!-- 24. TUSSENBLAD REALISATIE -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide6.PNG);"></div>

<div style="position:absolute;left:38%;right:5%;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center;z-index:1;color:#fff;">
<div style="font-size:2.6rem;font-weight:700;line-height:1.1;color:#fff;">Hoe realiseer je dit?</div>
<div style="font-size:1.15rem;font-weight:600;margin-top:0.7rem;color:#fff;">OKx als architecture as code platform, in ontwikkeling, voor alle projecten</div>
</div>

<!--
Kernzin: OKx als architecture as code platform
Sleutelwoorden: tussenblad
### Pitch (Hans)
Hoe realiseer je dit, voor alle projecten tegelijk? Wij noemen OKx een architecture as code platform. Het is in ontwikkeling, en dit is hoe het werkt.
-->

---

<!-- 25. AGENTISCH WERKEN -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<div class="fill">

# Agentisch werken

<div style="margin-top:0.1rem;position:relative;"><svg viewBox="0 0 800 226" style="width:100%;height:auto;display:block;"><rect x="6" y="140" width="688" height="12" rx="6" fill="#1F2937"/><circle cx="30" cy="158" r="6" fill="#fff" stroke="#1F2937" stroke-width="2.5"/><circle cx="70" cy="158" r="6" fill="#fff" stroke="#1F2937" stroke-width="2.5"/><circle cx="110" cy="158" r="6" fill="#fff" stroke="#1F2937" stroke-width="2.5"/><circle cx="150" cy="158" r="6" fill="#fff" stroke="#1F2937" stroke-width="2.5"/><circle cx="190" cy="158" r="6" fill="#fff" stroke="#1F2937" stroke-width="2.5"/><circle cx="230" cy="158" r="6" fill="#fff" stroke="#1F2937" stroke-width="2.5"/><circle cx="270" cy="158" r="6" fill="#fff" stroke="#1F2937" stroke-width="2.5"/><circle cx="310" cy="158" r="6" fill="#fff" stroke="#1F2937" stroke-width="2.5"/><circle cx="350" cy="158" r="6" fill="#fff" stroke="#1F2937" stroke-width="2.5"/><circle cx="390" cy="158" r="6" fill="#fff" stroke="#1F2937" stroke-width="2.5"/><circle cx="430" cy="158" r="6" fill="#fff" stroke="#1F2937" stroke-width="2.5"/><circle cx="470" cy="158" r="6" fill="#fff" stroke="#1F2937" stroke-width="2.5"/><circle cx="510" cy="158" r="6" fill="#fff" stroke="#1F2937" stroke-width="2.5"/><circle cx="550" cy="158" r="6" fill="#fff" stroke="#1F2937" stroke-width="2.5"/><circle cx="590" cy="158" r="6" fill="#fff" stroke="#1F2937" stroke-width="2.5"/><circle cx="630" cy="158" r="6" fill="#fff" stroke="#1F2937" stroke-width="2.5"/><circle cx="670" cy="158" r="6" fill="#fff" stroke="#1F2937" stroke-width="2.5"/><polygon points="94,126 106,132 94,138" fill="#DD784B"/><polygon points="194,126 206,132 194,138" fill="#DD784B"/><polygon points="294,126 306,132 294,138" fill="#DD784B"/><polygon points="394,126 406,132 394,138" fill="#DD784B"/><polygon points="494,126 506,132 494,138" fill="#DD784B"/><polygon points="594,126 606,132 594,138" fill="#DD784B"/><circle cx="50" cy="116" r="13" fill="#F4D35E" stroke="#1F2937" stroke-width="2"/><rect x="45" y="130" width="10" height="7" rx="1.5" fill="#1F2937"/><rect x="136" y="106" width="28" height="34" rx="3" fill="#fff" stroke="#1F2937" stroke-width="2" stroke-dasharray="4 3"/><rect x="236" y="106" width="28" height="34" rx="3" fill="#fff" stroke="#1F2937" stroke-width="2" /><line x1="241" y1="113" x2="259" y2="113" stroke="#9AA3AF" stroke-width="2"/><rect x="336" y="106" width="28" height="34" rx="3" fill="#fff" stroke="#1F2937" stroke-width="2" /><line x1="341" y1="113" x2="359" y2="113" stroke="#9AA3AF" stroke-width="2"/><circle cx="360" cy="132" r="8" fill="#3D68EC"/><polyline points="356,132 359,135 364,129" fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/><rect x="436" y="106" width="28" height="34" rx="3" fill="#fff" stroke="#1F2937" stroke-width="2" /><line x1="441" y1="113" x2="459" y2="113" stroke="#9AA3AF" stroke-width="2"/><line x1="441" y1="119" x2="454" y2="119" stroke="#9AA3AF" stroke-width="2"/><line x1="441" y1="125" x2="459" y2="125" stroke="#9AA3AF" stroke-width="2"/><line x1="441" y1="131" x2="454" y2="131" stroke="#9AA3AF" stroke-width="2"/><rect x="451" y="128" width="9" height="8" fill="#3D68EC"/><rect x="536" y="106" width="28" height="34" rx="3" fill="#fff" stroke="#1F2937" stroke-width="2" /><line x1="541" y1="113" x2="559" y2="113" stroke="#9AA3AF" stroke-width="2"/><line x1="541" y1="119" x2="554" y2="119" stroke="#9AA3AF" stroke-width="2"/><line x1="541" y1="125" x2="559" y2="125" stroke="#9AA3AF" stroke-width="2"/><line x1="541" y1="131" x2="554" y2="131" stroke="#9AA3AF" stroke-width="2"/><line x1="541" y1="137" x2="559" y2="137" stroke="#9AA3AF" stroke-width="2"/><rect x="551" y="128" width="9" height="8" fill="#3D68EC"/><rect x="636" y="106" width="28" height="34" rx="3" fill="#00AF81" stroke="#00AF81" stroke-width="2" /><polyline points="643,123 648,129 658,117" fill="none" stroke="#fff" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/><circle cx="50" cy="34" r="8" fill="#3D68EC"/><path d="M 36 60 a 14 14 0 0 1 28 0 z" fill="#3D68EC"/><circle cx="350" cy="34" r="8" fill="#3D68EC"/><path d="M 336 60 a 14 14 0 0 1 28 0 z" fill="#3D68EC"/><circle cx="650" cy="34" r="8" fill="#3D68EC"/><path d="M 636 60 a 14 14 0 0 1 28 0 z" fill="#3D68EC"/><g><rect x="135" y="34" width="30" height="24" rx="5" fill="#DD784B"/><line x1="150" y1="34" x2="150" y2="27" stroke="#DD784B" stroke-width="3"/><circle cx="150" cy="25" r="3.2" fill="#DD784B"/><circle cx="144" cy="45" r="3" fill="#fff"/><circle cx="156" cy="45" r="3" fill="#fff"/><line x1="150" y1="58" x2="150" y2="84" stroke="#DD784B" stroke-width="3" stroke-linecap="round"/><rect x="235" y="34" width="30" height="24" rx="5" fill="#DD784B"/><line x1="250" y1="34" x2="250" y2="27" stroke="#DD784B" stroke-width="3"/><circle cx="250" cy="25" r="3.2" fill="#DD784B"/><circle cx="244" cy="45" r="3" fill="#fff"/><circle cx="256" cy="45" r="3" fill="#fff"/><line x1="250" y1="58" x2="250" y2="84" stroke="#DD784B" stroke-width="3" stroke-linecap="round"/><rect x="435" y="34" width="30" height="24" rx="5" fill="#DD784B"/><line x1="450" y1="34" x2="450" y2="27" stroke="#DD784B" stroke-width="3"/><circle cx="450" cy="25" r="3.2" fill="#DD784B"/><circle cx="444" cy="45" r="3" fill="#fff"/><circle cx="456" cy="45" r="3" fill="#fff"/><line x1="450" y1="58" x2="450" y2="84" stroke="#DD784B" stroke-width="3" stroke-linecap="round"/><rect x="535" y="34" width="30" height="24" rx="5" fill="#DD784B"/><line x1="550" y1="34" x2="550" y2="27" stroke="#DD784B" stroke-width="3"/><circle cx="550" cy="25" r="3.2" fill="#DD784B"/><circle cx="544" cy="45" r="3" fill="#fff"/><circle cx="556" cy="45" r="3" fill="#fff"/><line x1="550" y1="58" x2="550" y2="84" stroke="#DD784B" stroke-width="3" stroke-linecap="round"/><path d="M 174 34 Q 200.0 14 221 32" fill="none" stroke="#1F2937" stroke-width="2.5"/><polygon points="226,35 215,33 221,25" fill="#1F2937"/><path d="M 226 46 Q 200.0 66 179 48" fill="none" stroke="#1F2937" stroke-width="2.5"/><polygon points="174,45 185,47 179,55" fill="#1F2937"/><path d="M 474 34 Q 500.0 14 521 32" fill="none" stroke="#1F2937" stroke-width="2.5"/><polygon points="526,35 515,33 521,25" fill="#1F2937"/><path d="M 526 46 Q 500.0 66 479 48" fill="none" stroke="#1F2937" stroke-width="2.5"/><polygon points="474,45 485,47 479,55" fill="#1F2937"/></g><g><rect x="726" y="100" width="13" height="13" rx="2.5" fill="#DD784B"/><rect x="744" y="100" width="13" height="13" rx="2.5" fill="#DD784B"/><rect x="762" y="100" width="13" height="13" rx="2.5" fill="#DD784B"/><rect x="726" y="118" width="13" height="13" rx="2.5" fill="#DD784B"/><rect x="744" y="118" width="13" height="13" rx="2.5" fill="#DD784B"/><rect x="762" y="118" width="13" height="13" rx="2.5" fill="#DD784B"/><line x1="672" y1="122" x2="710" y2="122" stroke="#3D68EC" stroke-width="2.5"/><polygon points="720,122 709,116 709,128" fill="#3D68EC"/><path d="M 750 142 V 216 H 10 V 116 H 24" fill="none" stroke="#DD784B" stroke-width="2.5" stroke-dasharray="7 5"/><polygon points="33,116 22,110 22,122" fill="#DD784B"/></g></svg><div style="position:absolute;left:93.75%;top:33%;transform:translate(-50%,-50%);font-size:0.74rem;font-weight:700;color:var(--np-ink);white-space:nowrap;">Belanghebbenden</div></div>
<div style="display:grid;grid-template-columns:repeat(8,1fr);text-align:center;font-size:0.74rem;font-weight:700;color:var(--np-ink);margin-top:-2.05rem;position:relative;"><div>Idee</div><div>Plan</div><div>Tegenlezen</div><div>Akkoord</div><div>Uitwerken</div><div>Review</div><div>Product</div><div></div></div>
<div style="text-align:center;font-size:0.78rem;font-weight:700;color:var(--np-orange);margin-top:0.75rem;">nieuwe ideeën terug, tot het probleem is opgelost</div>


<div style="display:flex;gap:0.4rem;margin-top:0.5rem;">
<div style="flex:1;background:#3D68EC1A;padding:0.35rem 0.6rem;text-align:center;"><span style="font-size:1.25rem;font-weight:700;color:#3D68EC;">30</span> <span style="font-size:0.74rem;font-weight:600;color:var(--np-ink);">skills met de vakkennis</span></div>
<div style="flex:1;background:#DD784B1A;padding:0.35rem 0.6rem;text-align:center;"><span style="font-size:1.25rem;font-weight:700;color:#DD784B;">16</span> <span style="font-size:0.74rem;font-weight:600;color:var(--np-ink);">lezers om tegen te toetsen</span></div>
<div style="flex:1;background:#874B831A;padding:0.35rem 0.6rem;text-align:center;"><span style="font-size:1.25rem;font-weight:700;color:#874B83;">10</span> <span style="font-size:0.74rem;font-weight:600;color:var(--np-ink);">regels voor elke agent</span></div>
<div style="flex:1;background:#0F7A5C1A;padding:0.35rem 0.6rem;text-align:center;"><span style="font-size:1.25rem;font-weight:700;color:#0F7A5C;">1</span> <span style="font-size:0.74rem;font-weight:600;color:var(--np-ink);">aftekening voor elke pull request</span></div>
</div>

<div class="np-bottomline">Agents bouwen, mensen geven richting en oordeel</div>

</div>

<!--
Kernzin: Agents bouwen, mensen geven richting en oordeel
Sleutelwoorden: harnas, skills, lezers, regels, aftekening
### Pitch (Hans)
Hoe doen we dit met zo weinig mensen? Met agents. Een mens heeft een idee, agents maken een plan en lezen het tegen, een mens geeft akkoord, agents werken uit en reviewen, en een mens levert op aan de belanghebbenden. Die geven nieuwe ideeen terug. Alles wat de agents nodig hebben, ligt vast in het harnas: de vakkennis, de lezers, de regels en een aftekening die niet te omzeilen is.
### Inhoud (Niek)
De lopende band uit het deck van 13 november (slide Nou, gewoon... beginnen), ongewijzigd. Het harnas staat in .agents/: 30 skills (vakkennis en werkwijze), 16 persona's als lezers om tegen te toetsen, 10 rules die altijd of per pad gelden, hooks die een omweg weigeren, en aftekenen.py die voor elke pull request de controles lokaal draait en de status zet (#613). Werkt in VS Code en is tool-onafhankelijk waar dat kan.
Bron: presentaties/src/261113_meekijksessie.md; .agents/README.md; AGENTS.md
-->

---

<!-- 26. GITHUB -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<div class="fill">

# GitHub

<div style="display:flex;align-items:center;gap:0.35rem;margin-top:0.4rem;">
<div style="flex:1;text-align:center;background:#fff;border:1px solid #D1D5DB;padding:0.4rem 0.2rem;"><div style="font-size:1.4rem;color:#2D5B8A;"><carbon-task /></div><div style="font-weight:700;font-size:0.78rem;color:var(--np-ink);">Issues</div><div style="font-size:0.62rem;color:var(--np-dark-gray);">elke vraag of wens een issue</div></div><div style="color:var(--np-orange);font-size:1.1rem;"><carbon-arrow-right /></div><div style="flex:1;text-align:center;background:#fff;border:1px solid #D1D5DB;padding:0.4rem 0.2rem;"><div style="font-size:1.4rem;color:#2D5B8A;"><carbon-flag /></div><div style="font-weight:700;font-size:0.78rem;color:var(--np-ink);">Milestone</div><div style="font-size:0.62rem;color:var(--np-dark-gray);">gegroepeerd naar een release</div></div><div style="color:var(--np-orange);font-size:1.1rem;"><carbon-arrow-right /></div><div style="flex:1;text-align:center;background:#fff;border:1px solid #D1D5DB;padding:0.4rem 0.2rem;"><div style="font-size:1.4rem;color:#2D5B8A;"><carbon-edit /></div><div style="font-weight:700;font-size:0.78rem;color:var(--np-ink);">Uitwerken</div><div style="font-size:0.62rem;color:var(--np-dark-gray);">branch en pull request</div></div><div style="color:var(--np-orange);font-size:1.1rem;"><carbon-arrow-right /></div><div style="flex:1;text-align:center;background:#fff;border:1px solid #D1D5DB;padding:0.4rem 0.2rem;"><div style="font-size:1.4rem;color:#2D5B8A;"><carbon-view /></div><div style="font-weight:700;font-size:0.78rem;color:var(--np-ink);">Reviewen</div><div style="font-size:0.62rem;color:var(--np-dark-gray);">mens en agent toetsen</div></div><div style="color:var(--np-orange);font-size:1.1rem;"><carbon-arrow-right /></div><div style="flex:1;text-align:center;background:#fff;border:1px solid #D1D5DB;padding:0.4rem 0.2rem;"><div style="font-size:1.4rem;color:#2D5B8A;"><carbon-tag /></div><div style="font-weight:700;font-size:0.78rem;color:var(--np-ink);">Releasen</div><div style="font-size:0.62rem;color:var(--np-dark-gray);">product met versie</div></div>
</div>

<div style="display:grid;grid-template-columns:1fr 1fr;gap:0.8rem;margin-top:0.8rem;">
<div style="background:#FBE5D8;border-left:5px solid #DD784B;padding:0.5rem 0.8rem;">
<div style="font-size:0.62rem;font-weight:700;letter-spacing:0.06em;text-transform:uppercase;color:#DD784B;">voorbeeld: milestone</div>
<div style="font-weight:700;font-size:0.95rem;color:var(--np-ink);">Leerroute-uitwerking v0.1.0</div>
<div style="font-size:0.72rem;color:var(--np-dark-gray);margin-top:0.15rem;">de issues die samen deze release opleveren; 11 van 30 gesloten</div>
<div style="display:flex;align-items:center;gap:0.4rem;margin-top:0.5rem;font-size:0.76rem;font-weight:700;color:var(--np-ink);"><span style="color:#0F7A5C;display:flex;font-size:1.1rem;"><carbon-link /></span>Elke wijziging herleidbaar, opvraagbaar en traceerbaar</div>
</div>
<div>
<div class="eyebrow" style="margin:0 0 0.2rem;font-size:0.64rem;">Producten en versies</div>
<div style="display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid #E5E7EB;padding:0.18rem 0;"><span style="font-size:0.72rem;font-weight:600;color:var(--np-ink);">Product breakdown</span><span style="font-family:monospace;font-size:0.68rem;padding:0 0.45rem;border-radius:999px;background:#0F7A5C1F;color:#0F7A5C;font-weight:700;">v0.2.0</span></div><div style="display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid #E5E7EB;padding:0.18rem 0;"><span style="font-size:0.72rem;font-weight:600;color:var(--np-ink);">Hoofdplaat informatiestromen</span><span style="font-family:monospace;font-size:0.68rem;padding:0 0.45rem;border-radius:999px;background:#0F7A5C1F;color:#0F7A5C;font-weight:700;">v1.7.2</span></div><div style="display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid #E5E7EB;padding:0.18rem 0;"><span style="font-size:0.72rem;font-weight:600;color:var(--np-ink);">Informatiemodel</span><span style="font-family:monospace;font-size:0.68rem;padding:0 0.45rem;border-radius:999px;background:#0F7A5C1F;color:#0F7A5C;font-weight:700;">v0.3.0</span></div><div style="display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid #E5E7EB;padding:0.18rem 0;"><span style="font-size:0.72rem;font-weight:600;color:var(--np-ink);">Mapping op OEAPI</span><span style="font-family:monospace;font-size:0.68rem;padding:0 0.45rem;border-radius:999px;background:#0F7A5C1F;color:#0F7A5C;font-weight:700;">v0.3.0</span></div><div style="display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid #E5E7EB;padding:0.18rem 0;"><span style="font-size:0.72rem;font-weight:600;color:var(--np-ink);">Koppelvlakspecificatie</span><span style="font-family:monospace;font-size:0.68rem;padding:0 0.45rem;border-radius:999px;background:#0F7A5C1F;color:#0F7A5C;font-weight:700;">v0.0.1</span></div><div style="display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid #E5E7EB;padding:0.18rem 0;"><span style="font-size:0.72rem;font-weight:600;color:var(--np-ink);">Leerroute-uitwerking</span><span style="font-family:monospace;font-size:0.68rem;padding:0 0.45rem;border-radius:999px;background:#DD784B1F;color:#DD784B;font-weight:700;">v0.1.0 in uitwerking</span></div>
</div>
</div>

<div class="np-bottomline">Van issue tot release, en elke wijziging blijft terug te vinden</div>

</div>

<!--
Kernzin: Van issue tot release, en elke wijziging blijft terug te vinden
Sleutelwoorden: issue, milestone, release, review, versie, traceerbaar
### Pitch (Hans)
Hoe ziet dat er in GitHub uit? We beginnen met issues: elke vraag, wens of bevinding wordt er een. Die groeperen we tot milestones, meestal rond de release van een van onze producten. Het doel nu is de leerroute-uitwerking versie 0.1.0. Die werken we uit, we reviewen, en we brengen hem uit. Elke wijziging is daardoor herleidbaar, op te vragen en traceerbaar. Rechts de producten die al een versie hebben.
### Inhoud (Niek)
Milestone "Leerroute-uitwerking v0.1.0" in Npuls-OKx/meta: 30 issues, 11 gesloten op 15 december 2026. Versies: product breakdown v0.2.0 (architecture/product-breakdown), hoofdplaat v1.7.2, informatiemodel v0.3.0 en mapping op OEAPI v0.3.0 (architecture/model/bron/versiemanifest.json), koppelvlakspecificatie v0.0.1 in Public (augustus 2026; v0.0.2 staat als concept). Versiebeleid: alles blijft 0.0.x of 0.x tot de eerste beta.
Bron: gh issue list --milestone; architecture/model/bron/versiemanifest.json; Npuls-OKx/Public releases
-->

---

<!-- 27. UITDAGINGEN -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<div class="fill">

# Uitdagingen

<div style="display:grid;grid-template-columns:1.25fr 1fr;gap:0.8rem;margin-top:0.3rem;align-items:start;">
<div><img src="/platen/status-nu.svg" style="width:100%;border:1px solid #E5E7EB;" /><div style="font-size:0.6rem;color:var(--np-dark-gray);margin-top:0.15rem;">Stand 30 oktober 2026, uit project/status.md</div></div>
<div style="display:flex;flex-direction:column;gap:0.35rem;"><div style="background:#fff;border-left:4px solid #DD784B;box-shadow:0 1px 3px rgba(0,0,0,0.08);padding:0.3rem 0.6rem;"><div style="display:flex;align-items:center;gap:0.4rem;"><span style="font-size:1.1rem;color:#DD784B;display:flex;"><carbon-stamp /></span><span style="font-weight:700;font-size:0.78rem;color:var(--np-ink);">Bekrachtiging</span></div><div style="font-size:0.64rem;color:var(--np-dark-gray);line-height:1.25;margin-top:0.1rem;">nog niets bekrachtigd; het werk beweegt tussen status 1 en 4</div></div><div style="background:#fff;border-left:4px solid #874B83;box-shadow:0 1px 3px rgba(0,0,0,0.08);padding:0.3rem 0.6rem;"><div style="display:flex;align-items:center;gap:0.4rem;"><span style="font-size:1.1rem;color:#874B83;display:flex;"><carbon-help /></span><span style="font-weight:700;font-size:0.78rem;color:var(--np-ink);">Domeinarchitectuur</span></div><div style="font-size:0.64rem;color:var(--np-dark-gray);line-height:1.25;margin-top:0.1rem;">wat de sector wil is vaak niet gedefinieerd, terwijl alles daarop leunt</div></div><div style="background:#fff;border-left:4px solid #E0A800;box-shadow:0 1px 3px rgba(0,0,0,0.08);padding:0.3rem 0.6rem;"><div style="display:flex;align-items:center;gap:0.4rem;"><span style="font-size:1.1rem;color:#E0A800;display:flex;"><carbon-group /></span><span style="font-weight:700;font-size:0.78rem;color:var(--np-ink);">Mobilisatie van het programma</span></div><div style="font-size:0.64rem;color:var(--np-dark-gray);line-height:1.25;margin-top:0.1rem;">veel werk ligt buiten OKx; zonder dat varen we op aannames</div></div><div style="background:#fff;border-left:4px solid #2D5B8A;box-shadow:0 1px 3px rgba(0,0,0,0.08);padding:0.3rem 0.6rem;"><div style="display:flex;align-items:center;gap:0.4rem;"><span style="font-size:1.1rem;color:#2D5B8A;display:flex;"><carbon-education /></span><span style="font-weight:700;font-size:0.78rem;color:var(--np-ink);">Onboarding</span></div><div style="font-size:0.64rem;color:var(--np-dark-gray);line-height:1.25;margin-top:0.1rem;">een nieuwe werkwijze met agents en GitHub vraagt tijd van iedereen die meedoet</div></div><div style="background:#fff;border-left:4px solid #0F7A5C;box-shadow:0 1px 3px rgba(0,0,0,0.08);padding:0.3rem 0.6rem;"><div style="display:flex;align-items:center;gap:0.4rem;"><span style="font-size:1.1rem;color:#0F7A5C;display:flex;"><carbon-locked /></span><span style="font-weight:700;font-size:0.78rem;color:var(--np-ink);">Vertrouwelijkheid</span></div><div style="font-size:0.64rem;color:var(--np-dark-gray);line-height:1.25;margin-top:0.1rem;">bottom up werkt alleen als partijen erop vertrouwen dat hun gegevens veilig zijn</div></div></div>
</div>

<div class="np-bottomline">Zo doen wij het, en hier lopen we tegenaan</div>

</div>

<!--
Kernzin: Zo doen wij het, en hier lopen we tegenaan
Sleutelwoorden: bekrachtiging, statusladder, domeinarchitectuur, mobilisatie, onboarding, vertrouwelijkheid
### Pitch (Hans)
Zo doen wij het. Vijf dingen waar we tegenaan lopen. Bekrachtiging: links staat waar onze producten staan, en niets is nog door de sector bekrachtigd. De domeinarchitectuur: wat de sector wil is vaak niet vastgelegd, en alles leunt erop. Mobilisatie: veel werk is niet onze verantwoordelijkheid, maar zonder dat werk kunnen we geen kwaliteit leveren of garanderen, en varen we op aannames. Wat nodig is: dat het programma wordt gemobiliseerd om hier invulling aan te geven, volgens deze aanpak. Onboarding: deze manier van werken is nieuw, en iedereen die meedoet moet hem leren. En vertrouwelijkheid: bottom up werkt alleen als partijen ons vertrouwen.
### Inhoud (Niek)
Mobilisatie: het werk buiten OKx is onder meer de domeinarchitectuur (wat de sector wil, per leerroute) en de inbreng van instellingen en leveranciers. Zonder dat werk kan het SI-team (systeem en informatie) de kwaliteit van de specificaties niet garanderen.
De slide sluit af met de stand van zaken. Bekrachtiging: de statusladder uit project/status.md, stand 30 oktober 2026. Status 7, bekrachtigd, is leeg; release 0.0.1 kreeg geen review en is uit gebruik.
Bron: project/status.md
-->

---

<!-- 28. KANSEN -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<div class="fill">

# Kansen

<div style="display:grid;grid-template-columns:1fr auto 1.15fr;gap:0.9rem;align-items:center;margin-top:0.4rem;">
<div style="background:#F3E8F2;border:2px solid #874B83;padding:0.7rem 0.8rem;">
<div style="display:flex;align-items:center;gap:0.5rem;"><span style="font-size:1.6rem;color:#874B83;display:flex;"><carbon-book /></span><div><div style="font-weight:700;font-size:1rem;color:var(--np-ink);">Kennisbank voor de sector</div><div style="font-size:0.68rem;color:var(--np-dark-gray);">architecture as code, open en geversioneerd</div></div></div>
<div style="display:flex;flex-direction:column;gap:0.3rem;margin-top:0.6rem;"><div style="background:#874B83;color:#fff;padding:0.25rem 0.6rem;font-size:0.76rem;font-weight:700;">Domeinarchitectuur</div><div style="background:#874B83;color:#fff;padding:0.25rem 0.6rem;font-size:0.76rem;font-weight:700;">Informatiemodel en begrippenlijst</div><div style="background:#fff;color:var(--np-ink);border:1px solid #D1D5DB;padding:0.25rem 0.6rem;font-size:0.76rem;font-weight:700;">Leerroutes en scenario's</div><div style="background:#fff;color:var(--np-ink);border:1px solid #D1D5DB;padding:0.25rem 0.6rem;font-size:0.76rem;font-weight:700;">Interactieketens</div><div style="background:#fff;color:var(--np-ink);border:1px solid #D1D5DB;padding:0.25rem 0.6rem;font-size:0.76rem;font-weight:700;">Koppelvlakspecificaties</div></div>
</div>
<div style="display:flex;flex-direction:column;align-items:center;gap:0.2rem;color:var(--np-orange);"><span style="font-size:2rem;display:flex;"><carbon-arrow-right /></span><span style="font-size:0.62rem;font-weight:700;letter-spacing:0.06em;text-transform:uppercase;">traceerbaar</span></div>
<div style="display:flex;flex-direction:column;gap:0.4rem;"><div style="background:#fff;border-left:5px solid #874B83;box-shadow:0 1px 3px rgba(0,0,0,0.08);padding:0.4rem 0.75rem;"><div style="display:flex;align-items:center;gap:0.45rem;font-weight:700;font-size:0.88rem;color:var(--np-ink);"><span style="color:#874B83;display:flex;font-size:1.2rem;"><carbon-category /></span>Pijlers</div><div style="font-size:0.68rem;color:var(--np-dark-gray);line-height:1.25;margin-top:0.1rem;">dezelfde begrippen en hetzelfde informatiemodel per pijler</div></div><div style="background:#fff;border-left:5px solid #2D5B8A;box-shadow:0 1px 3px rgba(0,0,0,0.08);padding:0.4rem 0.75rem;"><div style="display:flex;align-items:center;gap:0.45rem;font-weight:700;font-size:0.88rem;color:var(--np-ink);"><span style="color:#2D5B8A;display:flex;font-size:1.2rem;"><carbon-application /></span>Solutions</div><div style="font-size:0.68rem;color:var(--np-dark-gray);line-height:1.25;margin-top:0.1rem;">solutionarchitectuur herleidbaar naar het domein</div></div><div style="background:#fff;border-left:5px solid #0F7A5C;box-shadow:0 1px 3px rgba(0,0,0,0.08);padding:0.4rem 0.75rem;"><div style="display:flex;align-items:center;gap:0.45rem;font-weight:700;font-size:0.88rem;color:var(--np-ink);"><span style="color:#0F7A5C;display:flex;font-size:1.2rem;"><carbon-folders /></span>Programma's</div><div style="font-size:0.68rem;color:var(--np-dark-gray);line-height:1.25;margin-top:0.1rem;">hergebruik in plaats van opnieuw beginnen</div></div><div style="background:#fff;border-left:5px solid #DD784B;box-shadow:0 1px 3px rgba(0,0,0,0.08);padding:0.4rem 0.75rem;"><div style="display:flex;align-items:center;gap:0.45rem;font-weight:700;font-size:0.88rem;color:var(--np-ink);"><span style="color:#DD784B;display:flex;font-size:1.2rem;"><carbon-tools /></span>Projecten</div><div style="font-size:0.68rem;color:var(--np-dark-gray);line-height:1.25;margin-top:0.1rem;">implementatie traceerbaar tot de sectorwens</div></div></div>
</div>

<div class="np-bottomline">Een kennisbank voor de sector, traceerbaar tot in elk project</div>

</div>

<!--
Kernzin: Een kennisbank voor de sector, traceerbaar tot in elk project
Sleutelwoorden: kennisbank, sector, architecture as code, domeinarchitectuur, informatiemodel, pijlers, solutions, programma's, projecten
### Pitch (Hans)
Hier zien wij de kans. De werkwijze met een kennisbank hoeft niet bij OKx te blijven, en ook niet bij Npuls. Als de sector de producten centraal vastlegt, met Npuls als aanjager, vooral de domeinarchitectuur en het informatiemodel, dan kan elke pijler, elke solution, elk programma en elk project ze traceerbaar gebruiken. Dezelfde begrippen, hetzelfde model, en van elk project terug te volgen tot de sectorwens.
### Inhoud (Niek)
De kennisbank is de vorm van OKx-meta en Public: architecture as code, open in GitHub, met versies per product. Het accent ligt op domeinarchitectuur en informatiemodel met begrippenlijst, omdat die over pijlers heen gelden; leerroutes, interactieketens en koppelvlakspecificaties zijn de OKx-invulling erop. De traceerbaarheid komt uit dezelfde naamgeving door de keten (slide 15) en de releases per product (slide 26).
Bron: AGENTS.md; project/status.md
-->

---

<!-- 29. AFSLUITER -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide1.PNG);"></div>

<div style="position:absolute;inset:0;display:flex;flex-direction:column;justify-content:center;align-items:center;padding:2rem 3rem;z-index:1;">
<div style="font-size:2.2rem;font-weight:700;line-height:1.2;color:var(--np-ink);text-align:center;margin-bottom:1.6rem;">Hoe kan deze werkwijze jouw dagelijkse werk ondersteunen?</div>
<img src="/platen/okx-banner.png" style="width:100%;border-radius:24px;box-shadow:0 2px 10px rgba(0,0,0,0.08);" />
</div>

<!--
Kernzin: Hoe kan deze werkwijze jouw dagelijkse werk ondersteunen?
Sleutelwoorden: vraag aan de zaal, leesroute
### Pitch (Hans)
Tot slot de vraag aan jullie. Dit is hoe wij werken. Hoe kan deze werkwijze jouw dagelijkse werk ondersteunen? Wil je verder lezen: de QR-code rechts brengt je naar de leesroute van OKx.
### Inhoud (Niek)
De banner is de OKx-banner: gestandaardiseerde gegevensuitwisseling in het onderwijs, met de QR-code naar de leesroute (project/leesroute.md). Ook bruikbaar als plaat: presentaties/src/public/platen/okx-banner.png.
Bron: project/leesroute.md
-->
