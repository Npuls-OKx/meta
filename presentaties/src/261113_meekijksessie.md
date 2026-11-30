---
theme: default
title: "Meekijken bij OKx"
info: "Meekijksessie voor collega's: wat OKx oplost, welke producten daarvoor nodig zijn, en hoe die met agents in GitHub ontstaan."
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
  <h1 style="font-size: 3rem; line-height: 1.15; margin-bottom: 0.6rem; color: var(--np-ink);">Meekijken bij OKx</h1>
  <div style="font-size: 1.2rem; color: var(--np-ink); margin-bottom: 0.9rem;">Wat OKx oplost, en hoe het ontstaat</div>
  <div style="font-size: 0.95rem; color: var(--np-mid-gray);">Niek Derksen &middot; solution architect OKx &middot; 2026</div>
</div>

<!--
Hybride: een gedeeld scherm, alle interactie via de chat. Vraag de online deelnemers nu al om
vragen in de chat te zetten.

De richttijden staan in de notitie bij het programma.

-->

---

<!-- AGENDA -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide2.PNG);"></div>

<div style="margin-left: 42%; height: 100%; display: flex; flex-direction: column; justify-content: center; padding-right: 3rem;">
<h1 style="font-size: 2.2rem !important; margin-bottom: 1rem;">Programma</h1>
<div style="display:flex;flex-direction:column;gap:0.75rem;"><div style="display:flex;align-items:center;gap:0.8rem;"><span class="np-num" style="background:var(--np-blue);">1</span><div style="flex:1;"><strong>Casus: drie studentreizen</strong><br/><span class="muted" style="font-size:0.82rem;">Hoe bedien jij deze student?</span></div><span style="display:flex;font-size:1.3rem;color:var(--np-orange);"><carbon-chat /></span></div><div style="display:flex;align-items:center;gap:0.8rem;"><span class="np-num" style="background:var(--np-orange);">2</span><div style="flex:1;"><strong>Wat OKx oplost</strong><br/><span class="muted" style="font-size:0.82rem;">Eén afspraak voor gegevensuitwisseling</span></div><span style="display:flex;font-size:1.3rem;color:var(--np-blue);"><carbon-presentation-file /></span></div><div style="display:flex;align-items:center;gap:0.8rem;"><span class="np-num" style="background:var(--np-green);">3</span><div style="flex:1;"><strong>Wat daarvoor nodig is</strong><br/><span class="muted" style="font-size:0.82rem;">De producten, en mijn rol daarin</span></div><span style="display:flex;font-size:1.3rem;color:var(--np-blue);"><carbon-presentation-file /></span></div><div style="display:flex;align-items:center;gap:0.8rem;"><span class="np-num" style="background:var(--np-blue);">4</span><div style="flex:1;"><strong>Hoe het ontstaat</strong><br/><span class="muted" style="font-size:0.82rem;">Werken met agents in GitHub</span></div><span style="display:flex;font-size:1.3rem;color:var(--np-green);"><carbon-laptop /></span></div><div style="display:flex;align-items:center;gap:0.8rem;"><span class="np-num" style="background:var(--np-orange);">5</span><div style="flex:1;"><strong>Stand en vragen</strong><br/><span class="muted" style="font-size:0.82rem;">Wat er ligt, en waar de werkwijze past</span></div><span style="display:flex;font-size:1.3rem;color:var(--np-orange);"><carbon-chat /></span></div></div>
<div style="display:flex;gap:1.2rem;margin-top:1.1rem;padding-top:0.6rem;border-top:1px solid var(--np-light-gray);font-size:0.74rem;color:var(--np-dark-gray);"><span style="display:flex;align-items:center;gap:0.3rem;"><span style="display:flex;font-size:1.3rem;color:var(--np-orange);"><carbon-chat /></span>interactief</span><span style="display:flex;align-items:center;gap:0.3rem;"><span style="display:flex;font-size:1.3rem;color:var(--np-blue);"><carbon-presentation-file /></span>presentatie</span><span style="display:flex;align-items:center;gap:0.3rem;"><span style="display:flex;font-size:1.3rem;color:var(--np-green);"><carbon-laptop /></span>demo</span></div>
</div>

<!--
Richttijden: deel 1 tot minuut 14, deel 2 tot 18, deel 3 tot 26, de demo tot 44, het slot tot 60.
-->

---

<!-- JOCHEM -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<div class="fill">

# Jochem volgt een reguliere opleiding

<img src="/platen/jochem.png" style="width: 100%; max-height: 270px; object-fit: contain; margin-top: 0.2rem;" />

<div style="display:flex;align-items:center;gap:0.9rem;background:#fff;border:1px solid var(--np-light-gray);border-left:5px solid var(--np-orange);padding:0.8rem 1.1rem;margin-top:0.9rem;"><svg width="40" height="40" viewBox="0 0 44 44" style="flex:none;"><circle cx="22" cy="22" r="21" fill="#E9A27F"/><path d="M16 17 a6 6 0 1 1 9 5 c-2 1.5 -3 2.5 -3 5" fill="none" stroke="#fff" stroke-width="3.2" stroke-linecap="round"/><circle cx="22" cy="33" r="2.1" fill="#fff"/></svg><div><div class="eyebrow" style="margin:0;">Vraag aan de zaal</div><div style="font-size:1.05rem;font-weight:600;color:var(--np-ink);">Wat moet een school over Jochem regelen en weten, van aanmelding tot diploma?</div></div></div>

</div>

<!--
Leerroute 1 van Npuls, persona Jochem: apothekersassistent, voltijd mbo-4, drie jaar. Geen maatwerk.

Online deelnemers typen een ding in de chat, de zaal zegt het hardop. Voorlezen en groeperen.
Verwachte antwoorden: inschrijven, rooster, stage (BPV), keuzedelen, cijfers, examen, diploma.
Elk antwoord is een gegeven dat van het ene systeem naar het andere moet.

Bron: de persona in architecture/docs/specificatie/leerroute-uitwerking/doc/persona_jochem.md.
-->

---

<!-- REIS -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<div class="fill">

# Jochem: één opleiding

<div style="display:flex;flex-direction:column;gap:0.3rem;margin-top:0.2rem;">
<div style="display:flex;align-items:center;gap:0.6rem;background:#E1E9F5;padding:0.42rem 0.8rem;"><div style="width:104px;flex:none;font-weight:700;color:var(--np-ink);font-size:0.8rem;">Instelling</div><div style="flex:1;display:flex;align-items:flex-start;"><div v-click="1" style="flex:1;display:flex;flex-direction:column;align-items:center;gap:0.15rem;min-width:0;"><div style="position:relative;width:2rem;height:2rem;border-radius:50%;background:#fff;border:2px solid #3D68EC;color:#3D68EC;display:flex;align-items:center;justify-content:center;font-size:1.1rem;"><carbon-pen /></div><div style="font-size:0.64rem;font-weight:600;color:var(--np-ink);text-align:center;">Ontwerpen</div></div><div v-click="2" style="flex:1;display:flex;flex-direction:column;align-items:center;gap:0.15rem;min-width:0;"><div style="position:relative;width:2rem;height:2rem;border-radius:50%;background:#fff;border:2px solid #00AF81;color:#00AF81;display:flex;align-items:center;justify-content:center;font-size:1.1rem;"><carbon-event-schedule /><span style="position:absolute;left:-1.75rem;top:0.4rem;color:var(--np-ink);font-size:1rem;display:flex;"><carbon-arrows-horizontal /></span></div><div style="font-size:0.64rem;font-weight:600;color:var(--np-ink);text-align:center;">Plannen</div></div><div v-click="1" style="flex:1;display:flex;flex-direction:column;align-items:center;gap:0.15rem;min-width:0;"><div style="position:relative;width:2rem;height:2rem;border-radius:50%;background:#fff;border:2px solid #3D68EC;color:#3D68EC;display:flex;align-items:center;justify-content:center;font-size:1.1rem;"><carbon-catalog /></div><div style="font-size:0.64rem;font-weight:600;color:var(--np-ink);text-align:center;">Publiceren</div></div><div v-click="4" style="flex:1;display:flex;flex-direction:column;align-items:center;gap:0.15rem;min-width:0;"><div style="position:relative;width:2rem;height:2rem;border-radius:50%;background:#fff;border:2px solid #DD784B;color:#DD784B;display:flex;align-items:center;justify-content:center;font-size:1.1rem;"><carbon-user-follow /></div><div style="font-size:0.64rem;font-weight:600;color:var(--np-ink);text-align:center;">Intake en plaatsen</div></div><div v-click="2" style="flex:1;display:flex;flex-direction:column;align-items:center;gap:0.15rem;min-width:0;"><div style="position:relative;width:2rem;height:2rem;border-radius:50%;background:#fff;border:2px solid #00AF81;color:#00AF81;display:flex;align-items:center;justify-content:center;font-size:1.1rem;"><carbon-calendar /></div><div style="font-size:0.64rem;font-weight:600;color:var(--np-ink);text-align:center;">Roosteren</div></div><div v-click="5" style="flex:1;display:flex;flex-direction:column;align-items:center;gap:0.15rem;min-width:0;"><div style="position:relative;width:2rem;height:2rem;border-radius:50%;background:#fff;border:2px solid #C9A400;color:#C9A400;display:flex;align-items:center;justify-content:center;font-size:1.1rem;"><carbon-education /></div><div style="font-size:0.64rem;font-weight:600;color:var(--np-ink);text-align:center;">Uitvoeren</div></div><div v-click="4" style="flex:1;display:flex;flex-direction:column;align-items:center;gap:0.15rem;min-width:0;"><div style="position:relative;width:2rem;height:2rem;border-radius:50%;background:#fff;border:2px solid #DD784B;color:#DD784B;display:flex;align-items:center;justify-content:center;font-size:1.1rem;"><carbon-user-favorite /></div><div style="font-size:0.64rem;font-weight:600;color:var(--np-ink);text-align:center;">Keuzemomenten</div></div><div v-click="2" style="flex:1;display:flex;flex-direction:column;align-items:center;gap:0.15rem;min-width:0;"><div style="position:relative;width:2rem;height:2rem;border-radius:50%;background:#fff;border:2px solid #00AF81;color:#00AF81;display:flex;align-items:center;justify-content:center;font-size:1.1rem;"><carbon-settings-adjust /></div><div style="font-size:0.64rem;font-weight:600;color:var(--np-ink);text-align:center;">Bijsturen</div></div><div v-click="5" style="flex:1;display:flex;flex-direction:column;align-items:center;gap:0.15rem;min-width:0;"><div style="position:relative;width:2rem;height:2rem;border-radius:50%;background:#fff;border:2px solid #C9A400;color:#C9A400;display:flex;align-items:center;justify-content:center;font-size:1.1rem;"><carbon-certificate /></div><div style="font-size:0.64rem;font-weight:600;color:var(--np-ink);text-align:center;">Diplomeren</div></div></div></div>
<div style="display:flex;align-items:center;gap:0.6rem;background:#EEF1F6;padding:0.42rem 0.8rem;"><div style="width:104px;flex:none;font-weight:700;color:var(--np-ink);font-size:0.8rem;">Student</div><div style="flex:3;"></div><div style="flex:6;display:flex;align-items:flex-start;"><div v-click="3" style="flex:1;display:flex;flex-direction:column;align-items:center;gap:0.15rem;min-width:0;"><div style="position:relative;width:2rem;height:2rem;border-radius:50%;background:#fff;border:2px solid #3D68EC;color:#3D68EC;display:flex;align-items:center;justify-content:center;font-size:1.1rem;"><carbon-search /></div><div style="font-size:0.64rem;font-weight:600;color:var(--np-ink);text-align:center;">Oriënteren</div></div><div v-click="4" style="flex:1;display:flex;flex-direction:column;align-items:center;gap:0.15rem;min-width:0;"><div style="position:relative;width:2rem;height:2rem;border-radius:50%;background:#fff;border:2px solid #DD784B;color:#DD784B;display:flex;align-items:center;justify-content:center;font-size:1.1rem;"><carbon-user-follow /></div><div style="font-size:0.64rem;font-weight:600;color:var(--np-ink);text-align:center;">Aanmelden</div></div><div v-click="4" style="flex:1;display:flex;flex-direction:column;align-items:center;gap:0.15rem;min-width:0;"><div style="position:relative;width:2rem;height:2rem;border-radius:50%;background:#fff;border:2px solid #DD784B;color:#DD784B;display:flex;align-items:center;justify-content:center;font-size:1.1rem;"><carbon-identification /></div><div style="font-size:0.64rem;font-weight:600;color:var(--np-ink);text-align:center;">Inschrijven</div></div><div v-click="5" style="flex:1;display:flex;flex-direction:column;align-items:center;gap:0.15rem;min-width:0;"><div style="position:relative;width:2rem;height:2rem;border-radius:50%;background:#fff;border:2px solid #C9A400;color:#C9A400;display:flex;align-items:center;justify-content:center;font-size:1.1rem;"><carbon-education /></div><div style="font-size:0.64rem;font-weight:600;color:var(--np-ink);text-align:center;">Studeren</div></div><div v-click="4" style="flex:1;display:flex;flex-direction:column;align-items:center;gap:0.15rem;min-width:0;"><div style="position:relative;width:2rem;height:2rem;border-radius:50%;background:#fff;border:2px solid #DD784B;color:#DD784B;display:flex;align-items:center;justify-content:center;font-size:1.1rem;"><carbon-user-favorite /></div><div style="font-size:0.64rem;font-weight:600;color:var(--np-ink);text-align:center;">Kiezen</div></div><div v-click="5" style="flex:1;display:flex;flex-direction:column;align-items:center;gap:0.15rem;min-width:0;"><div style="position:relative;width:2rem;height:2rem;border-radius:50%;background:#fff;border:2px solid #C9A400;color:#C9A400;display:flex;align-items:center;justify-content:center;font-size:1.1rem;"><carbon-task-complete /></div><div style="font-size:0.64rem;font-weight:600;color:var(--np-ink);text-align:center;">Examineren</div></div><div v-click="5" style="flex:1;display:flex;flex-direction:column;align-items:center;gap:0.15rem;min-width:0;"><div style="position:relative;width:2rem;height:2rem;border-radius:50%;background:#fff;border:2px solid #C9A400;color:#C9A400;display:flex;align-items:center;justify-content:center;font-size:1.1rem;"><carbon-certificate /></div><div style="font-size:0.64rem;font-weight:600;color:var(--np-ink);text-align:center;">Diploma</div></div></div></div>
</div>
<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:0.5rem;margin-top:0.45rem;"><div v-click="1" style="background:#fff;border:1px solid var(--np-light-gray);border-top:4px solid #3D68EC;padding:0.5rem 0.65rem;display:flex;gap:0.5rem;align-items:flex-start;"><div style="color:#3D68EC;font-size:1.45rem;line-height:1;flex:none;margin-top:0.1rem;"><carbon-document /></div><div><div style="font-size:0.64rem;letter-spacing:0.08em;text-transform:uppercase;color:var(--np-mid-gray);">Wat</div><div style="font-weight:700;color:var(--np-ink);font-size:0.9rem;">Specificatie</div><div style="font-size:0.78rem;color:var(--np-dark-gray);margin-top:0.1rem;">Eén opleiding</div></div></div><div v-click="2" style="background:#fff;border:1px solid var(--np-light-gray);border-top:4px solid #00AF81;padding:0.5rem 0.65rem;display:flex;gap:0.5rem;align-items:flex-start;"><div style="color:#00AF81;font-size:1.45rem;line-height:1;flex:none;margin-top:0.1rem;"><carbon-calendar /></div><div><div style="font-size:0.64rem;letter-spacing:0.08em;text-transform:uppercase;color:var(--np-mid-gray);">Wanneer</div><div style="font-weight:700;color:var(--np-ink);font-size:0.9rem;">Aanbod</div><div style="font-size:0.78rem;color:var(--np-dark-gray);margin-top:0.1rem;">Eén rooster</div></div></div><div v-click="4" style="background:#fff;border:1px solid var(--np-light-gray);border-top:4px solid #DD784B;padding:0.5rem 0.65rem;display:flex;gap:0.5rem;align-items:flex-start;"><div style="color:#DD784B;font-size:1.45rem;line-height:1;flex:none;margin-top:0.1rem;"><carbon-link /></div><div><div style="font-size:0.64rem;letter-spacing:0.08em;text-transform:uppercase;color:var(--np-mid-gray);">Wie</div><div style="font-weight:700;color:var(--np-ink);font-size:0.9rem;">Verbintenis</div><div style="font-size:0.78rem;color:var(--np-dark-gray);margin-top:0.1rem;">Eén inschrijving</div></div></div><div v-click="5" style="background:#fff;border:1px solid var(--np-light-gray);border-top:4px solid #C9A400;padding:0.5rem 0.65rem;display:flex;gap:0.5rem;align-items:flex-start;"><div style="color:#C9A400;font-size:1.45rem;line-height:1;flex:none;margin-top:0.1rem;"><carbon-result /></div><div><div style="font-size:0.64rem;letter-spacing:0.08em;text-transform:uppercase;color:var(--np-mid-gray);">Behaald</div><div style="font-weight:700;color:var(--np-ink);font-size:0.9rem;">Resultaat</div><div style="font-size:0.78rem;color:var(--np-dark-gray);margin-top:0.1rem;">Eén diploma</div></div></div></div>
<div v-click="6" style="margin-top:0.45rem;padding:0.55rem 1rem;background:var(--np-green);color:#fff;font-weight:600;font-size:0.95rem;text-align:center;">Dit doet elke instelling al, en het gaat redelijk goed</div>

</div>

<!--
Zes klikken, in deze volgorde.
1. Wat (blauw): de instelling ontwerpt en publiceert. Daarmee ontstaat de specificatie.
2. Wanneer (groen): plannen, roosteren en bijsturen. Ontwerpen en plannen gaan heen en weer: wat
   bieden we aan, en kan dat in het geheel. Daarmee ontstaat het aanbod.
3. De student begint pas hier: oriënteren kan pas na publiceren. Oriënteren heeft de kleur van de
   specificatie, want de student kijkt naar het wat.
4. Wie (oranje): plaatsen en keuzemomenten bij de instelling, aanmelden en inschrijven bij de
   student. Daarmee ontstaat de verbintenis.
5. Behaald (geel): uitvoeren en diplomeren. Daarmee ontstaat het resultaat.
6. De slotregel.

De stappen van de instelling zijn de acht fasen uit "De opleiding van Jochem in het
informatiemodel", met ingekorte namen. Plannen staat er als negende stap bij om de wisselwerking
met ontwerpen te tonen; in de bron hoort planbaar maken bij fase 2. Welke stap bij welke laag
hoort is een indeling van de maker, te overrulen.

Van elke laag is er voor Jochem precies een. Daarom gaat regulier onderwijs redelijk goed: elk
systeem weet waar het aan toe is.

De studentreis komt uit de persona (daar elf stappen, hier zeven).
-->
---

<!-- TEAMS -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<div class="fill">

# Elk team verantwoordt zijn eigen opleiding

<div style="display:grid;grid-template-columns:96px 88px 1fr 110px;gap:0.3rem 0.4rem;margin-top:0.1rem;align-items:stretch;">
<div></div><div></div><div style="position:relative;height:1.5rem;"><div style="position:absolute;left:7.6%;transform:translateX(-50%);display:flex;align-items:center;gap:0.3rem;font-weight:700;font-size:0.78rem;color:var(--np-ink);white-space:nowrap;"><span style="font-size:1.1rem;display:flex;color:var(--np-blue);"><carbon-flow /></span>Vertalen</div><div style="position:absolute;left:24.2%;transform:translateX(-50%);display:flex;align-items:center;gap:0.3rem;font-weight:700;font-size:0.78rem;color:var(--np-ink);white-space:nowrap;"><span style="font-size:1.1rem;display:flex;color:var(--np-blue);"><carbon-pen /></span>Ontwerpen</div><div style="position:absolute;left:49.3%;transform:translateX(-50%);display:flex;align-items:center;gap:0.3rem;font-weight:700;font-size:0.78rem;color:var(--np-ink);white-space:nowrap;"><span style="font-size:1.1rem;display:flex;color:var(--np-blue);"><carbon-result /></span>Resultaat</div><div style="position:absolute;left:75.7%;transform:translateX(-50%);display:flex;align-items:center;gap:0.3rem;font-weight:700;font-size:0.78rem;color:var(--np-ink);white-space:nowrap;"><span style="font-size:1.1rem;display:flex;color:var(--np-blue);"><carbon-certificate /></span>Diploma</div></div><div></div>
<div style="background:#fff;border:1px solid var(--np-light-gray);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:0.3rem;padding:0.4rem;text-align:center;font-weight:700;font-size:0.74rem;color:var(--np-ink);"><span style="font-size:1.5rem;display:flex;color:var(--np-ink);"><carbon-document /></span>Kwalificatie&shy;kader</div>
<div style="display:grid;grid-template-rows:1fr 1fr;align-items:center;"><div style="display:flex;flex-direction:column;align-items:center;gap:0.15rem;color:#3D68EC;font-weight:700;font-size:0.74rem;"><span style="font-size:1.4rem;display:flex;"><carbon-user-multiple /></span>Mechatronica</div><div style="display:flex;flex-direction:column;align-items:center;gap:0.15rem;color:#00AF81;font-weight:700;font-size:0.74rem;"><span style="font-size:1.4rem;display:flex;"><carbon-user-multiple /></span>Drone engineering</div></div>
<div><svg viewBox="0 0 760 210" style="width:100%;height:auto;display:block;"><rect x="0" y="8" width="760" height="84" rx="6" fill="#EEF2FE"/><rect x="0" y="118" width="760" height="84" rx="6" fill="#E6F6F1"/><path d="M 10 62 H 34 V 50 H 60 V 38 H 86 V 50 H 104" fill="none" stroke="#3D68EC" stroke-width="2.5" stroke-linejoin="round"/><polygon points="112,50 104,45 104,55" fill="#3D68EC"/><rect x="30.5" y="58.5" width="7" height="7" rx="3" fill="#3D68EC" /><rect x="56.5" y="46.5" width="7" height="7" rx="3" fill="#3D68EC" /><rect x="82.5" y="34.5" width="7" height="7" rx="3" fill="#3D68EC" /><path d="M 10 160 C 26 134, 34 134, 48 154 C 66 182, 40 186, 58 168 C 74 152, 86 156, 104 160" fill="none" stroke="#00AF81" stroke-width="2.5" stroke-linecap="round"/><polygon points="112,160 104,155 104,165" fill="#00AF81"/><rect x="131.0" y="39.0" width="22" height="22" rx="3" fill="#3D68EC" /><rect x="159.0" y="39.0" width="22" height="22" rx="3" fill="#3D68EC" /><rect x="187.0" y="39.0" width="22" height="22" rx="3" fill="#3D68EC" /><rect x="215.0" y="39.0" width="22" height="22" rx="3" fill="#3D68EC" /><circle cx="140" cy="160" r="11" fill="#00AF81" /><polygon points="168.0,154.0 202.0,154.0 188.0,174.0 154.0,174.0" fill="#00AF81"/><polygon points="226,141.0 204.0,179.0 248.0,179.0" fill="#00AF81"/><line x1="262" y1="50" x2="333" y2="50" stroke="#9AA3AF" stroke-width="2"/><polygon points="340,50 332,45 332,55" fill="#9AA3AF"/><rect x="358.0" y="33.0" width="34" height="34" rx="3" fill="#3D68EC" /><polyline points="369,50 373,55 382,45" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><line x1="410" y1="50" x2="483" y2="50" stroke="#9AA3AF" stroke-width="2"/><polygon points="490,50 482,45 482,55" fill="#9AA3AF"/><rect x="500" y="25" width="150" height="50" rx="6" fill="#fff" stroke="#3D68EC" stroke-width="2"/><line x1="660" y1="50" x2="745" y2="50" stroke="#9AA3AF" stroke-width="2"/><polygon points="752,50 744,45 744,55" fill="#9AA3AF"/><line x1="262" y1="160" x2="333" y2="160" stroke="#9AA3AF" stroke-width="2"/><polygon points="340,160 332,155 332,165" fill="#9AA3AF"/><circle cx="375" cy="160" r="18" fill="#00AF81" /><polyline points="369,160 373,165 382,155" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><line x1="410" y1="160" x2="483" y2="160" stroke="#9AA3AF" stroke-width="2"/><polygon points="490,160 482,155 482,165" fill="#9AA3AF"/><rect x="500" y="135" width="150" height="50" rx="6" fill="#fff" stroke="#00AF81" stroke-width="2"/><line x1="660" y1="160" x2="745" y2="160" stroke="#9AA3AF" stroke-width="2"/><polygon points="752,160 744,155 744,165" fill="#9AA3AF"/><rect x="523.0" y="38.0" width="24" height="24" rx="3" fill="#B9C8F8" /><rect x="563.0" y="38.0" width="24" height="24" rx="3" fill="#B9C8F8" /><rect x="603.0" y="38.0" width="24" height="24" rx="3" fill="#3D68EC" /><polygon points="530.0,152.0 556.0,152.0 542.0,168.0 516.0,168.0" fill="#A8E0CC"/><polygon points="575,149.0 562.0,171.0 588.0,171.0" fill="#A8E0CC"/><circle cx="615" cy="160" r="13" fill="#fff" stroke="#00AF81" stroke-width="2" stroke-dasharray="4 3"/><g v-click="1"><polygon points="226,141 218.5,154 233.5,154" fill="#DD784B"/><rect x="211" y="35" width="30" height="30" rx="5" fill="none" stroke="#DD784B" stroke-width="3"/><rect x="220" y="52" width="12" height="9" rx="2" fill="#DD784B"/><line x1="226" y1="67" x2="226" y2="138" stroke="#DD784B" stroke-width="2.5" stroke-dasharray="5 4"/></g><g v-click="2"><path d="M 388 70 C 416 118, 516 95, 603 140" fill="none" stroke="#DD784B" stroke-width="2.5" stroke-dasharray="6 5"/><rect x="608" y="130" width="24" height="24" rx="3" fill="#3D68EC" fill-opacity="0.85" transform="rotate(14 620 142)"/><circle cx="486" cy="104" r="16" fill="#DD784B"/><path d="M480.5 99.5 a5.5 5.5 0 1 1 8.2 4.6 c-1.8 1.4 -2.7 2.3 -2.7 4.5" fill="none" stroke="#fff" stroke-width="2.8" stroke-linecap="round"/><circle cx="486" cy="114" r="1.9" fill="#fff"/></g></svg></div>
<div style="background:#fff;border:1px solid var(--np-light-gray);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:0.3rem;padding:0.4rem;text-align:center;font-weight:700;font-size:0.74rem;color:var(--np-ink);"><span style="font-size:1.5rem;display:flex;color:var(--np-ink);"><carbon-building /></span>RIO en Onderwijs&shy;inspectie</div>
</div>
<div v-click="1" style="display:flex;align-items:center;justify-content:center;gap:0.45rem;margin-top:0.35rem;font-size:0.8rem;font-weight:600;color:var(--np-ink);"><span style="display:inline-block;width:0.9rem;height:0.9rem;border:3px solid var(--np-orange);border-radius:3px;"></span>Overlap: dezelfde inhoud, twee vormen</div>
<div v-click="3" style="display:flex;align-items:center;gap:0.5rem;margin-top:0.4rem;"><div style="flex:1;background:#fff;border:1px solid var(--np-light-gray);padding:0.4rem 0.7rem;display:flex;align-items:center;justify-content:center;gap:0.5rem;font-weight:600;font-size:0.84rem;color:var(--np-ink);"><span style="color:var(--np-orange);font-size:1.15rem;display:flex;"><carbon-machine-learning-model /></span>Het systeem begrijpt het niet</div><div class="np-arrow">&#8594;</div><div style="flex:1;background:#fff;border:1px solid var(--np-light-gray);padding:0.4rem 0.7rem;display:flex;align-items:center;justify-content:center;gap:0.5rem;font-weight:600;font-size:0.84rem;color:var(--np-ink);"><span style="color:var(--np-orange);font-size:1.15rem;display:flex;"><carbon-tools /></span>Handwerk per student</div></div>
<div v-click="3" style="margin-top:0.4rem;padding:0.55rem 1rem;background:var(--np-orange);color:#fff;font-weight:600;font-size:0.95rem;text-align:center;">Past een resultaat van de ene opleiding in de andere?</div>

</div>

<style>
svg .slidev-vclick-hidden, svg.slidev-vclick-hidden { display: none !important; }
</style>

<!--
Twee opleidingen in de techniek binnen dezelfde instelling, elk met een eigen onderwijsteam. Een
team is verantwoordelijk voor zijn eigen opleiding, van begin tot eind. Beide vertrekken uit het
kwalificatiekader en beide verantwoorden aan het eind naar RIO en de Onderwijsinspectie.

Vertalen: het kwalificatiekader vertalen naar een onderwijsontwerp doet elk team op zijn eigen
manier. Bij het ene team is dat een trap van vaste stappen, bij het andere een zoekende lijn. Twee
processen, dus twee uitkomsten.

Ontwerpen: Mechatronica komt uit op vier gelijke blokken. Drone engineering op een bol, een
parallellogram en een driehoek, elk van een andere grootte: een andere onderwijskundige methode,
en zo staat het ook in de systemen. Of het staat er niet in. Binnen de eigen baan past alles in
het eigen diploma.

Klik 1, de crux: er zit overlap in het wat. Een klein deel van de driehoek is dezelfde inhoud als
een deel van een blok. Het is niet een heel onderdeel dat overeenkomt maar een stukje ervan, en
door de verschillende vormen ziet niemand het.

Klik 2, de uitwisseling: een resultaat uit de ene opleiding moet meetellen in de andere. Het blok
past niet in het ronde vak. Computer says no.

Klik 3, het gevolg: handwerk. Mensen gaan zitten rekenen en snoeien, per student.

Het beeld dat de spreker erbij vertelt: het ene team heeft zijn onderwijs in het Frans beschreven.

Brug naar de volgende slide: en zo zijn er bij een instelling nog 150 opleidingen.

Zelf getekend, geen bestaande plaat. De twee opleidingsnamen zijn een voorbeeld van de spreker.
-->
---

<!-- INSTELLING: SCHAARSTE -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<div class="fill">

# Het wat is voor 70 procent hetzelfde

<div style="display:grid;grid-template-columns:104px 1fr;gap:0 0.5rem;margin-top:0.1rem;align-items:stretch;">
<div style="display:grid;grid-template-rows:80fr 80fr 80fr 64fr;"><div style="display:flex;flex-direction:column;align-items:center;justify-content:center;gap:0.05rem;color:#3D68EC;font-weight:700;font-size:0.7rem;text-align:center;line-height:1.2;"><span style="font-size:1.3rem;display:flex;"><carbon-user-multiple /></span>Mechatronica<span style="font-weight:600;color:var(--np-ink);font-size:0.7rem;">48 studenten</span></div><div style="display:flex;flex-direction:column;align-items:center;justify-content:center;gap:0.05rem;color:#00AF81;font-weight:700;font-size:0.7rem;text-align:center;line-height:1.2;"><span style="font-size:1.3rem;display:flex;"><carbon-user-multiple /></span>Drone engineering<span style="font-weight:600;color:var(--np-ink);font-size:0.7rem;">456 studenten</span></div><div v-click="2" style="display:flex;"><div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:0.05rem;color:#DD784B;font-weight:700;font-size:0.7rem;text-align:center;line-height:1.2;"><span style="font-size:1.3rem;display:flex;"><carbon-calendar /></span>Momenten</div></div><div v-click="3" style="display:flex;"><div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:0.05rem;color:#1F2937;font-weight:700;font-size:0.7rem;text-align:center;line-height:1.2;"><span style="font-size:1.3rem;display:flex;"><carbon-building /></span>Waar en met wie</div></div></div>
<div style="position:relative;"><svg viewBox="0 0 700 304" style="width:100%;height:auto;display:block;"><rect x="0" y="4" width="700" height="72" rx="6" fill="#EEF2FE"/><rect x="0" y="84" width="700" height="72" rx="6" fill="#E6F6F1"/><rect x="27.0" y="25.0" width="30" height="30" rx="4" fill="#3D68EC"/><rect x="93.0" y="25.0" width="30" height="30" rx="4" fill="#3D68EC"/><rect x="159.0" y="25.0" width="30" height="30" rx="4" fill="#3D68EC"/><rect x="225.0" y="25.0" width="30" height="30" rx="4" fill="#3D68EC"/><rect x="291.0" y="25.0" width="30" height="30" rx="4" fill="#3D68EC"/><rect x="357.0" y="25.0" width="30" height="30" rx="4" fill="#3D68EC"/><rect x="423.0" y="25.0" width="30" height="30" rx="4" fill="#3D68EC"/><rect x="489.0" y="25.0" width="30" height="30" rx="4" fill="#3D68EC"/><rect x="555.0" y="25.0" width="30" height="30" rx="4" fill="#3D68EC"/><rect x="621.0" y="25.0" width="30" height="30" rx="4" fill="#3D68EC"/><circle cx="42" cy="120" r="15" fill="#00AF81"/><polygon points="97.0,109.0 131.0,109.0 119.0,131.0 85.0,131.0" fill="#00AF81"/><polygon points="174,103.0 155.0,137.0 193.0,137.0" fill="#00AF81"/><circle cx="240" cy="120" r="10" fill="#00AF81"/><polygon points="306,108.0 292.0,132.0 320.0,132.0" fill="#00AF81"/><polygon points="358.0,111.0 398.0,111.0 386.0,129.0 346.0,129.0" fill="#00AF81"/><circle cx="438" cy="120" r="17" fill="#00AF81"/><polygon points="504,105.0 487.0,135.0 521.0,135.0" fill="#00AF81"/><polygon points="561.0,107.0 591.0,107.0 579.0,133.0 549.0,133.0" fill="#00AF81"/><circle cx="636" cy="120" r="12" fill="#00AF81"/><g v-click="1"><rect x="10" y="0" width="462" height="160" rx="8" fill="#DD784B" fill-opacity="0.13" stroke="#DD784B" stroke-width="2.5"/><line x1="42" y1="58" x2="42" y2="100" stroke="#DD784B" stroke-width="2.5" stroke-dasharray="4 4"/><line x1="108" y1="58" x2="108" y2="100" stroke="#DD784B" stroke-width="2.5" stroke-dasharray="4 4"/><line x1="174" y1="58" x2="174" y2="100" stroke="#DD784B" stroke-width="2.5" stroke-dasharray="4 4"/><line x1="240" y1="58" x2="240" y2="100" stroke="#DD784B" stroke-width="2.5" stroke-dasharray="4 4"/><line x1="306" y1="58" x2="306" y2="100" stroke="#DD784B" stroke-width="2.5" stroke-dasharray="4 4"/><line x1="372" y1="58" x2="372" y2="100" stroke="#DD784B" stroke-width="2.5" stroke-dasharray="4 4"/><line x1="438" y1="58" x2="438" y2="100" stroke="#DD784B" stroke-width="2.5" stroke-dasharray="4 4"/></g><g v-click="2"><rect x="16" y="176" width="52" height="52" rx="6" fill="#FBE5D8" stroke="#DD784B" stroke-width="2"/><circle cx="32" cy="202" r="7" fill="#3D68EC"/><circle cx="52" cy="202" r="7" fill="#00AF81"/><rect x="82" y="176" width="52" height="52" rx="6" fill="#FBE5D8" stroke="#DD784B" stroke-width="2"/><circle cx="98" cy="202" r="7" fill="#3D68EC"/><circle cx="118" cy="202" r="7" fill="#00AF81"/><rect x="148" y="176" width="52" height="52" rx="6" fill="#FBE5D8" stroke="#DD784B" stroke-width="2"/><circle cx="164" cy="202" r="7" fill="#3D68EC"/><circle cx="184" cy="202" r="7" fill="#00AF81"/><rect x="214" y="176" width="52" height="52" rx="6" fill="#FBE5D8" stroke="#DD784B" stroke-width="2"/><circle cx="230" cy="202" r="7" fill="#3D68EC"/><circle cx="250" cy="202" r="7" fill="#00AF81"/><rect x="280" y="176" width="52" height="52" rx="6" fill="#FBE5D8" stroke="#DD784B" stroke-width="2"/><circle cx="296" cy="202" r="7" fill="#3D68EC"/><circle cx="316" cy="202" r="7" fill="#00AF81"/><rect x="346" y="176" width="52" height="52" rx="6" fill="#FBE5D8" stroke="#DD784B" stroke-width="2"/><circle cx="362" cy="202" r="7" fill="#3D68EC"/><circle cx="382" cy="202" r="7" fill="#00AF81"/><rect x="412" y="176" width="52" height="52" rx="6" fill="#FBE5D8" stroke="#DD784B" stroke-width="2"/><circle cx="428" cy="202" r="7" fill="#3D68EC"/><circle cx="448" cy="202" r="7" fill="#00AF81"/><rect x="478" y="176" width="52" height="24" rx="5" fill="#EEF2FE" stroke="#3D68EC" stroke-width="1.5"/><circle cx="504" cy="188" r="6" fill="#3D68EC"/><rect x="478" y="204" width="52" height="24" rx="5" fill="#E6F6F1" stroke="#00AF81" stroke-width="1.5"/><circle cx="504" cy="216" r="6" fill="#00AF81"/><rect x="544" y="176" width="52" height="24" rx="5" fill="#EEF2FE" stroke="#3D68EC" stroke-width="1.5"/><circle cx="570" cy="188" r="6" fill="#3D68EC"/><rect x="544" y="204" width="52" height="24" rx="5" fill="#E6F6F1" stroke="#00AF81" stroke-width="1.5"/><circle cx="570" cy="216" r="6" fill="#00AF81"/><rect x="610" y="176" width="52" height="24" rx="5" fill="#EEF2FE" stroke="#3D68EC" stroke-width="1.5"/><circle cx="636" cy="188" r="6" fill="#3D68EC"/><rect x="610" y="204" width="52" height="24" rx="5" fill="#E6F6F1" stroke="#00AF81" stroke-width="1.5"/><circle cx="636" cy="216" r="6" fill="#00AF81"/></g><g v-click="3"><rect x="16" y="246" width="52" height="52" rx="6" fill="#fff" stroke="#1F2937" stroke-width="2"/><g transform="translate(32 272) scale(1.0)"><circle cx="0" cy="-5" r="4.2" fill="#1F2937"/><path d="M -7.5 9 a 7.5 7.5 0 0 1 15 0 z" fill="#1F2937"/></g><g transform="translate(53 272) scale(1.0)"><rect x="-8" y="-8" width="16" height="16" rx="1.5" fill="none" stroke="#1F2937" stroke-width="2.4"/><rect x="-2.5" y="0" width="5" height="8" fill="#1F2937"/></g><rect x="82" y="246" width="52" height="52" rx="6" fill="#fff" stroke="#1F2937" stroke-width="2"/><g transform="translate(98 272) scale(1.0)"><circle cx="0" cy="-5" r="4.2" fill="#1F2937"/><path d="M -7.5 9 a 7.5 7.5 0 0 1 15 0 z" fill="#1F2937"/></g><g transform="translate(119 272) scale(1.0)"><rect x="-8" y="-8" width="16" height="16" rx="1.5" fill="none" stroke="#1F2937" stroke-width="2.4"/><rect x="-2.5" y="0" width="5" height="8" fill="#1F2937"/></g><rect x="148" y="246" width="52" height="52" rx="6" fill="#fff" stroke="#1F2937" stroke-width="2"/><g transform="translate(162 262) scale(0.78)"><circle cx="0" cy="-5" r="4.2" fill="#1F2937"/><path d="M -7.5 9 a 7.5 7.5 0 0 1 15 0 z" fill="#1F2937"/></g><g transform="translate(186 262) scale(0.78)"><rect x="-8" y="-8" width="16" height="16" rx="1.5" fill="none" stroke="#1F2937" stroke-width="2.4"/><rect x="-2.5" y="0" width="5" height="8" fill="#1F2937"/></g><g transform="translate(163 284) scale(0.82)"><polygon points="0,-8 7,-4 7,4 0,8 -7,4 -7,-4" fill="#3D68EC"/></g><g transform="translate(185 284) scale(0.82)"><polygon points="0,-8 8,0 0,8 -8,0" fill="#00AF81"/></g><rect x="214" y="246" width="52" height="52" rx="6" fill="#fff" stroke="#1F2937" stroke-width="2"/><g transform="translate(230 272) scale(1.0)"><circle cx="0" cy="-5" r="4.2" fill="#1F2937"/><path d="M -7.5 9 a 7.5 7.5 0 0 1 15 0 z" fill="#1F2937"/></g><g transform="translate(251 272) scale(1.0)"><rect x="-8" y="-8" width="16" height="16" rx="1.5" fill="none" stroke="#1F2937" stroke-width="2.4"/><rect x="-2.5" y="0" width="5" height="8" fill="#1F2937"/></g><rect x="280" y="246" width="52" height="52" rx="6" fill="#fff" stroke="#1F2937" stroke-width="2"/><g transform="translate(296 272) scale(1.0)"><circle cx="0" cy="-5" r="4.2" fill="#1F2937"/><path d="M -7.5 9 a 7.5 7.5 0 0 1 15 0 z" fill="#1F2937"/></g><g transform="translate(317 272) scale(1.0)"><rect x="-8" y="-8" width="16" height="16" rx="1.5" fill="none" stroke="#1F2937" stroke-width="2.4"/><rect x="-2.5" y="0" width="5" height="8" fill="#1F2937"/></g><rect x="346" y="246" width="52" height="52" rx="6" fill="#fff" stroke="#1F2937" stroke-width="2"/><g transform="translate(360 262) scale(0.78)"><circle cx="0" cy="-5" r="4.2" fill="#1F2937"/><path d="M -7.5 9 a 7.5 7.5 0 0 1 15 0 z" fill="#1F2937"/></g><g transform="translate(384 262) scale(0.78)"><rect x="-8" y="-8" width="16" height="16" rx="1.5" fill="none" stroke="#1F2937" stroke-width="2.4"/><rect x="-2.5" y="0" width="5" height="8" fill="#1F2937"/></g><g transform="translate(361 284) scale(0.82)"><polygon points="0,-8 7,-4 7,4 0,8 -7,4 -7,-4" fill="#3D68EC"/></g><g transform="translate(383 284) scale(0.82)"><polygon points="0,-8 8,0 0,8 -8,0" fill="#00AF81"/></g><rect x="412" y="246" width="52" height="52" rx="6" fill="#fff" stroke="#1F2937" stroke-width="2"/><g transform="translate(428 272) scale(1.0)"><circle cx="0" cy="-5" r="4.2" fill="#1F2937"/><path d="M -7.5 9 a 7.5 7.5 0 0 1 15 0 z" fill="#1F2937"/></g><g transform="translate(449 272) scale(1.0)"><rect x="-8" y="-8" width="16" height="16" rx="1.5" fill="none" stroke="#1F2937" stroke-width="2.4"/><rect x="-2.5" y="0" width="5" height="8" fill="#1F2937"/></g><rect x="478" y="246" width="52" height="24" rx="5" fill="#fff" stroke="#1F2937" stroke-width="1.5"/><g transform="translate(495 258) scale(0.62)"><circle cx="0" cy="-5" r="4.2" fill="#1F2937"/><path d="M -7.5 9 a 7.5 7.5 0 0 1 15 0 z" fill="#1F2937"/></g><g transform="translate(513 258) scale(0.62)"><rect x="-8" y="-8" width="16" height="16" rx="1.5" fill="none" stroke="#1F2937" stroke-width="2.4"/><rect x="-2.5" y="0" width="5" height="8" fill="#1F2937"/></g><rect x="478" y="274" width="52" height="24" rx="5" fill="#fff" stroke="#1F2937" stroke-width="1.5"/><g transform="translate(495 286) scale(0.62)"><circle cx="0" cy="-5" r="4.2" fill="#1F2937"/><path d="M -7.5 9 a 7.5 7.5 0 0 1 15 0 z" fill="#1F2937"/></g><g transform="translate(513 286) scale(0.62)"><rect x="-8" y="-8" width="16" height="16" rx="1.5" fill="none" stroke="#1F2937" stroke-width="2.4"/><rect x="-2.5" y="0" width="5" height="8" fill="#1F2937"/></g><rect x="544" y="246" width="52" height="24" rx="5" fill="#fff" stroke="#1F2937" stroke-width="1.5"/><g transform="translate(555 258) scale(0.62)"><circle cx="0" cy="-5" r="4.2" fill="#1F2937"/><path d="M -7.5 9 a 7.5 7.5 0 0 1 15 0 z" fill="#1F2937"/></g><g transform="translate(570 258) scale(0.62)"><rect x="-8" y="-8" width="16" height="16" rx="1.5" fill="none" stroke="#1F2937" stroke-width="2.4"/><rect x="-2.5" y="0" width="5" height="8" fill="#1F2937"/></g><g transform="translate(585 258) scale(0.7)"><polygon points="0,-8 7,-4 7,4 0,8 -7,4 -7,-4" fill="#3D68EC"/></g><rect x="544" y="274" width="52" height="24" rx="5" fill="#fff" stroke="#1F2937" stroke-width="1.5"/><g transform="translate(555 286) scale(0.62)"><circle cx="0" cy="-5" r="4.2" fill="#1F2937"/><path d="M -7.5 9 a 7.5 7.5 0 0 1 15 0 z" fill="#1F2937"/></g><g transform="translate(570 286) scale(0.62)"><rect x="-8" y="-8" width="16" height="16" rx="1.5" fill="none" stroke="#1F2937" stroke-width="2.4"/><rect x="-2.5" y="0" width="5" height="8" fill="#1F2937"/></g><g transform="translate(585 286) scale(0.7)"><polygon points="0,-8 8,0 0,8 -8,0" fill="#00AF81"/></g><rect x="610" y="246" width="52" height="24" rx="5" fill="#fff" stroke="#1F2937" stroke-width="1.5"/><g transform="translate(627 258) scale(0.62)"><circle cx="0" cy="-5" r="4.2" fill="#1F2937"/><path d="M -7.5 9 a 7.5 7.5 0 0 1 15 0 z" fill="#1F2937"/></g><g transform="translate(645 258) scale(0.62)"><rect x="-8" y="-8" width="16" height="16" rx="1.5" fill="none" stroke="#1F2937" stroke-width="2.4"/><rect x="-2.5" y="0" width="5" height="8" fill="#1F2937"/></g><rect x="610" y="274" width="52" height="24" rx="5" fill="#fff" stroke="#1F2937" stroke-width="1.5"/><g transform="translate(627 286) scale(0.62)"><circle cx="0" cy="-5" r="4.2" fill="#1F2937"/><path d="M -7.5 9 a 7.5 7.5 0 0 1 15 0 z" fill="#1F2937"/></g><g transform="translate(645 286) scale(0.62)"><rect x="-8" y="-8" width="16" height="16" rx="1.5" fill="none" stroke="#1F2937" stroke-width="2.4"/><rect x="-2.5" y="0" width="5" height="8" fill="#1F2937"/></g></g></svg><div v-click="1" style="position:absolute;left:34.5%;top:26.5%;transform:translate(-50%,-50%);font-weight:700;font-size:0.76rem;color:#DD784B;white-space:nowrap;background:#fff;padding:0 0.35rem;border-radius:999px;">70% hetzelfde</div><div v-click="1" style="position:absolute;left:85%;top:26.5%;transform:translate(-50%,-50%);font-weight:700;font-size:0.76rem;color:var(--np-ink);white-space:nowrap;background:#fff;padding:0 0.35rem;border-radius:999px;">30% eigen</div></div>
</div>
<div v-click="3" style="display:flex;align-items:center;gap:1rem;margin-top:0.3rem;background:#fff;border:1px solid var(--np-light-gray);border-left:5px solid var(--np-ink);padding:0.35rem 0.8rem;"><div style="font-weight:700;font-size:0.86rem;color:var(--np-ink);">Schaars</div><div style="display:flex;align-items:center;gap:0.3rem;font-size:0.8rem;font-weight:600;color:var(--np-ink);white-space:nowrap;"><svg width="20" height="20" viewBox="-11 -11 22 22" style="flex:none;"><g transform="translate(0 0) scale(1.0)"><circle cx="0" cy="-5" r="4.2" fill="#1F2937"/><path d="M -7.5 9 a 7.5 7.5 0 0 1 15 0 z" fill="#1F2937"/></g></svg>Docent</div><div style="display:flex;align-items:center;gap:0.3rem;font-size:0.8rem;font-weight:600;color:var(--np-ink);white-space:nowrap;"><svg width="20" height="20" viewBox="-11 -11 22 22" style="flex:none;"><g transform="translate(0 0) scale(1.0)"><rect x="-8" y="-8" width="16" height="16" rx="1.5" fill="none" stroke="#1F2937" stroke-width="2.4"/><rect x="-2.5" y="0" width="5" height="8" fill="#1F2937"/></g></svg>Lokaal</div><div style="display:flex;align-items:center;gap:0.3rem;font-size:0.8rem;font-weight:600;color:var(--np-ink);white-space:nowrap;"><svg width="20" height="20" viewBox="-11 -11 22 22" style="flex:none;"><g transform="translate(0 0) scale(1.0)"><polygon points="0,-8 7,-4 7,4 0,8 -7,4 -7,-4" fill="#3D68EC"/></g></svg><svg width="20" height="20" viewBox="-11 -11 22 22" style="flex:none;"><g transform="translate(0 0) scale(1.0)"><polygon points="0,-8 8,0 0,8 -8,0" fill="#00AF81"/></g></svg>Eigen middelen per opleiding</div></div>
<div v-click="4" style="margin-top:0.35rem;padding:0.5rem 1rem;background:var(--np-orange);color:#fff;font-weight:600;font-size:0.95rem;text-align:center;">Hoe weet de instelling dat dit hetzelfde is?</div>

</div>

<style>
svg .slidev-vclick-hidden, svg.slidev-vclick-hidden { display: none !important; }
</style>

<!--
Het instellingsperspectief. Twee opleidingen in de techniek: Mechatronica met 48 studenten, Drone
engineering met 456. En zo zijn er bij een instelling nog 150 andere opleidingen. Ze leggen
allemaal beslag op dezelfde schaarse middelen: docenten, lokalen, tijd in het rooster. De vraag
van de instelling: hoe ga ik met de beperkte middelen die ik heb zo effectief mogelijk om? Alles
apart organiseren? Nee, natuurlijk niet.

Zonder klik: elke rij is het wat van een opleiding, tien onderdelen. Het ene team beschrijft ze
als blokken, het andere als bollen, parallellogrammen en driehoeken. Zo naast elkaar lijkt het
twee keer iets heel anders.

Klik 1: zeven van de tien zijn inhoudelijk hetzelfde. Wat de studenten leren is voor 70 procent
gelijk, alleen is het anders beschreven. Dat zie je hier pas omdat het oranje kader het aanwijst.

Klik 2: wat gelijk is kan op gelijke momenten georganiseerd worden. Zeven momenten samen, met
studenten van beide opleidingen; drie momenten apart. De groepen, de voortgang en de toetsen
blijven per opleiding.

Klik 3: de laag waar en met wie. Elk moment vraagt een docent en een lokaal, en bepaald onderwijs
vraagt ook middelen: een practicumruimte, een machine, een drone. Die laag maakt het nog
complexer. Waar het onderwijs samen kan, is er per moment een docent en een lokaal nodig. Waar het
apart moet, alles dubbel. En van die middelen is er maar een beperkt aantal.

De twee gekleurde tekens: ook waar ze hetzelfde leren, kan elke opleiding net andere middelen
nodig hebben. Mechatronica werkt met stalen onderdelen, drones met kunststof of carbon; de een
heeft een oven nodig, de ander een soldeerbout. Hetzelfde moment, hetzelfde wat, andere spullen.

Klik 4: maar hoe weet de instelling dat dit hetzelfde is, als de twee teams hun onderwijs niet op
dezelfde manier hebben beschreven? Dat staat nergens. Brug naar de volgende slide: vandaag is dat
handwerk.

De aantallen (48, 456, 150) en de 70 procent zijn een voorbeeld van de spreker, geen gemeten
cijfers. Welke momenten eigen middelen vragen is een illustratie van de maker; de voorbeelden (staal,
carbon, oven, soldeerbout) zijn van de spreker.
-->
---

<!-- INSTELLING: HANDWERK -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<div class="fill">

# Vandaag gebeurt dat met de hand

<div style="display:flex;flex-direction:column;gap:0.4rem;margin-top:0.2rem;">
<div style="display:flex;align-items:stretch;gap:0.6rem;background:#FBE5D8;padding:0.5rem 0.7rem;"><div style="width:110px;flex:none;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:0.1rem;font-weight:700;font-size:0.76rem;color:#DD784B;text-align:center;line-height:1.2;"><span style="font-size:1.4rem;display:flex;"><carbon-tools /></span>Met de hand</div><div style="flex:1;display:flex;align-items:center;gap:0.4rem;"><div style="flex:1;background:#fff;border:1.5px solid #DD784B;padding:0.5rem 0.4rem;display:flex;flex-direction:column;align-items:center;gap:0.15rem;font-weight:700;font-size:0.8rem;color:var(--np-ink);text-align:center;"><span style="font-size:1.5rem;display:flex;color:#DD784B;"><carbon-compare /></span>Vergelijken</div><div class="np-arrow">&#8594;</div><div style="flex:1;background:#fff;border:1.5px solid #DD784B;padding:0.5rem 0.4rem;display:flex;flex-direction:column;align-items:center;gap:0.15rem;font-weight:700;font-size:0.8rem;color:var(--np-ink);text-align:center;"><span style="font-size:1.5rem;display:flex;color:#DD784B;"><carbon-chat /></span>Overleggen</div><div class="np-arrow">&#8594;</div><div style="flex:1;background:#fff;border:1.5px solid #DD784B;padding:0.5rem 0.4rem;display:flex;flex-direction:column;align-items:center;gap:0.15rem;font-weight:700;font-size:0.8rem;color:var(--np-ink);text-align:center;"><span style="font-size:1.5rem;display:flex;color:#DD784B;"><carbon-partnership /></span>Afstemmen</div><div class="np-arrow">&#8594;</div><div style="flex:1;background:#fff;border:1.5px solid #DD784B;padding:0.5rem 0.4rem;display:flex;flex-direction:column;align-items:center;gap:0.15rem;font-weight:700;font-size:0.8rem;color:var(--np-ink);text-align:center;"><span style="font-size:1.5rem;display:flex;color:#DD784B;"><carbon-calendar /></span>Samen plannen</div></div></div>
<div v-click="1" style="display:flex;align-items:stretch;gap:0.6rem;background:#EEF1F6;padding:0.5rem 0.7rem;"><div style="width:110px;flex:none;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:0.1rem;font-weight:700;font-size:0.76rem;color:#3D68EC;text-align:center;line-height:1.2;"><span style="font-size:1.4rem;display:flex;"><carbon-user /></span>Voor elke student</div><div style="flex:1;display:flex;align-items:center;gap:0.4rem;"><div style="flex:1;background:#fff;border:1.5px solid #C9CED6;padding:0.5rem 0.4rem;display:flex;flex-direction:column;align-items:center;gap:0.15rem;font-weight:700;font-size:0.8rem;color:var(--np-ink);text-align:center;"><span style="font-size:1.5rem;display:flex;color:var(--np-ink);"><carbon-user-multiple /></span>Regulier</div><div style="flex:1;background:#fff;border:1.5px solid #C9CED6;padding:0.5rem 0.4rem;display:flex;flex-direction:column;align-items:center;gap:0.15rem;font-weight:700;font-size:0.8rem;color:var(--np-ink);text-align:center;"><span style="font-size:1.5rem;display:flex;color:var(--np-ink);"><carbon-hourglass /></span>Vertragers</div><div style="flex:1;background:#fff;border:1.5px solid #C9CED6;padding:0.5rem 0.4rem;display:flex;flex-direction:column;align-items:center;gap:0.15rem;font-weight:700;font-size:0.8rem;color:var(--np-ink);text-align:center;"><span style="font-size:1.5rem;display:flex;color:var(--np-ink);"><carbon-rocket /></span>Versnellers</div></div></div>
<div v-click="2" style="display:flex;align-items:stretch;gap:0.6rem;background:#F1F3F5;padding:0.5rem 0.7rem;"><div style="width:110px;flex:none;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:0.1rem;font-weight:700;font-size:0.76rem;color:#9AA3AF;text-align:center;line-height:1.2;"><span style="font-size:1.4rem;display:flex;"><carbon-machine-learning-model /></span>Wat het systeem zou kunnen</div><div style="flex:1;display:flex;align-items:center;gap:0.4rem;"><div style="flex:1;background:#fff;border:1.5px dashed #9AA3AF;padding:0.5rem 0.4rem;display:flex;flex-direction:column;align-items:center;gap:0.15rem;font-weight:700;font-size:0.8rem;color:var(--np-ink);text-align:center;"><span style="font-size:1.5rem;display:flex;color:#9AA3AF;"><carbon-idea /></span>Voorstellen</div><div class="np-arrow">&#8594;</div><div style="flex:1;background:#fff;border:1.5px dashed #9AA3AF;padding:0.5rem 0.4rem;display:flex;flex-direction:column;align-items:center;gap:0.15rem;font-weight:700;font-size:0.8rem;color:var(--np-ink);text-align:center;"><span style="font-size:1.5rem;display:flex;color:#9AA3AF;"><carbon-task-complete /></span>Invullen</div><div class="np-arrow">&#8594;</div><div style="flex:1;background:#fff;border:1.5px dashed #9AA3AF;padding:0.5rem 0.4rem;display:flex;flex-direction:column;align-items:center;gap:0.15rem;font-weight:700;font-size:0.8rem;color:var(--np-ink);text-align:center;"><span style="font-size:1.5rem;display:flex;color:#9AA3AF;"><carbon-partnership /></span>Ondersteunen</div></div></div>
</div>
<div v-click="3" style="margin-top:0.4rem;padding:0.55rem 1rem;background:var(--np-orange);color:#fff;font-weight:600;font-size:0.95rem;text-align:center;">Wat als het systeem ziet wat hetzelfde is?</div>

</div>

<!--
De huidige oplossing. Omdat nergens staat welke onderdelen van twee opleidingen hetzelfde zijn,
gaan mensen het zelf uitzoeken: de ontwerpen naast elkaar leggen en vergelijken, overleggen,
afstemmen, en dan proberen samen te plannen in een systeem waarin de twee opleidingen ongelijk
beschreven staan.

Klik 1: en dat voor elke student. Niet alleen de reguliere groep, ook de vertragers en de
versnellers moeten met de hand in de aangeboden momenten met overlap worden gepast. Dat zijn in
de leerroutes van Npuls route 2, temporiseren, en route 3, versnellen.

Klik 2: wat er zou moeten kunnen. Een systeem dat de overlap kent, kan een indeling voorstellen,
de momenten invullen en de planner ondersteunen. Gestippeld, want dat kan vandaag niet: het
systeem weet niet wat hetzelfde is.

Klik 3: de vraag aan de zaal. Daarna naar Kyra, de student die dit meemaakt.

Inschatting van de maker, te overrulen: de vier stappen van het handwerk en de drie dingen die
het systeem zou kunnen zijn de woorden van de spreker, niet getoetst aan een uitwerking in OKx.
-->
---

<!-- KYRA -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<div class="fill">

# Kyra combineert twee opleidingen

<img src="/platen/kyra.png" style="width: 100%; max-height: 270px; object-fit: contain; margin-top: 0.2rem;" />

<div style="display:flex;align-items:center;gap:0.9rem;background:#fff;border:1px solid var(--np-light-gray);border-left:5px solid var(--np-blue);padding:0.8rem 1.1rem;margin-top:0.9rem;"><svg width="40" height="40" viewBox="0 0 44 44" style="flex:none;"><circle cx="22" cy="22" r="21" fill="#7A97F2"/><path d="M16 17 a6 6 0 1 1 9 5 c-2 1.5 -3 2.5 -3 5" fill="none" stroke="#fff" stroke-width="3.2" stroke-linecap="round"/><circle cx="22" cy="33" r="2.1" fill="#fff"/></svg><div><div class="eyebrow" style="margin:0;">Vraag aan de zaal</div><div style="font-size:1.05rem;font-weight:600;color:var(--np-ink);">Wat komt erbij als twee opleidingen binnen een instelling samen een student bedienen?</div></div></div>

</div>

<!--
Leerroute 4, personaliseren binnen de instelling. Kyra doet de dubbele bachelor Pabo-ALO en haalt
in 4,5 jaar twee diploma's. Let op: dit voorbeeld van Npuls komt uit het hbo; de leerroute zelf
geldt sectorbreed.

Wat erbij komt: twee teams die elk hun eigen beschrijving van onderwijs hebben, twee roosters die
op elkaar moeten passen, resultaten die voor twee diploma's tellen.

Voor leerroute 4 is in OKx nog niets uitgewerkt (meta issue 441).
-->

---

<!-- REIS -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<div class="fill">

# Kyra: van alles twee

<div style="display:flex;flex-direction:column;gap:0.3rem;margin-top:0.2rem;">
<div style="display:flex;align-items:center;gap:0.6rem;background:#E1E9F5;padding:0.42rem 0.8rem;"><div style="width:104px;flex:none;font-weight:700;color:var(--np-ink);font-size:0.8rem;">Instelling</div><div style="flex:1;display:flex;align-items:flex-start;"><div v-click="1" style="flex:1;display:flex;flex-direction:column;align-items:center;gap:0.15rem;min-width:0;"><div style="position:relative;width:2rem;height:2rem;border-radius:50%;background:#3D68EC;border:2px solid #3D68EC;color:#fff;display:flex;align-items:center;justify-content:center;font-size:1.1rem;"><carbon-pen /></div><div style="font-size:0.64rem;font-weight:700;color:var(--np-ink);text-align:center;">Ontwerpen</div></div><div v-click="2" style="flex:1;display:flex;flex-direction:column;align-items:center;gap:0.15rem;min-width:0;"><div style="position:relative;width:2rem;height:2rem;border-radius:50%;background:#fff;border:2px solid #00AF81;color:#00AF81;display:flex;align-items:center;justify-content:center;font-size:1.1rem;"><carbon-event-schedule /><span style="position:absolute;left:-1.75rem;top:0.4rem;color:var(--np-ink);font-size:1rem;display:flex;"><carbon-arrows-horizontal /></span></div><div style="font-size:0.64rem;font-weight:600;color:var(--np-ink);text-align:center;">Plannen</div></div><div v-click="1" style="flex:1;display:flex;flex-direction:column;align-items:center;gap:0.15rem;min-width:0;"><div style="position:relative;width:2rem;height:2rem;border-radius:50%;background:#fff;border:2px solid #3D68EC;color:#3D68EC;display:flex;align-items:center;justify-content:center;font-size:1.1rem;"><carbon-catalog /></div><div style="font-size:0.64rem;font-weight:600;color:var(--np-ink);text-align:center;">Publiceren</div></div><div v-click="4" style="flex:1;display:flex;flex-direction:column;align-items:center;gap:0.15rem;min-width:0;"><div style="position:relative;width:2rem;height:2rem;border-radius:50%;background:#fff;border:2px solid #DD784B;color:#DD784B;display:flex;align-items:center;justify-content:center;font-size:1.1rem;"><carbon-user-follow /></div><div style="font-size:0.64rem;font-weight:600;color:var(--np-ink);text-align:center;">Intake en plaatsen</div></div><div v-click="2" style="flex:1;display:flex;flex-direction:column;align-items:center;gap:0.15rem;min-width:0;"><div style="position:relative;width:2rem;height:2rem;border-radius:50%;background:#fff;border:2px solid #00AF81;color:#00AF81;display:flex;align-items:center;justify-content:center;font-size:1.1rem;"><carbon-calendar /></div><div style="font-size:0.64rem;font-weight:600;color:var(--np-ink);text-align:center;">Roosteren</div></div><div v-click="5" style="flex:1;display:flex;flex-direction:column;align-items:center;gap:0.15rem;min-width:0;"><div style="position:relative;width:2rem;height:2rem;border-radius:50%;background:#fff;border:2px solid #C9A400;color:#C9A400;display:flex;align-items:center;justify-content:center;font-size:1.1rem;"><carbon-education /></div><div style="font-size:0.64rem;font-weight:600;color:var(--np-ink);text-align:center;">Uitvoeren</div></div><div v-click="4" style="flex:1;display:flex;flex-direction:column;align-items:center;gap:0.15rem;min-width:0;"><div style="position:relative;width:2rem;height:2rem;border-radius:50%;background:#fff;border:2px solid #DD784B;color:#DD784B;display:flex;align-items:center;justify-content:center;font-size:1.1rem;"><carbon-user-favorite /></div><div style="font-size:0.64rem;font-weight:600;color:var(--np-ink);text-align:center;">Keuzemomenten</div></div><div v-click="2" style="flex:1;display:flex;flex-direction:column;align-items:center;gap:0.15rem;min-width:0;"><div style="position:relative;width:2rem;height:2rem;border-radius:50%;background:#fff;border:2px solid #00AF81;color:#00AF81;display:flex;align-items:center;justify-content:center;font-size:1.1rem;"><carbon-settings-adjust /></div><div style="font-size:0.64rem;font-weight:600;color:var(--np-ink);text-align:center;">Bijsturen</div></div><div v-click="5" style="flex:1;display:flex;flex-direction:column;align-items:center;gap:0.15rem;min-width:0;"><div style="position:relative;width:2rem;height:2rem;border-radius:50%;background:#C9A400;border:2px solid #C9A400;color:#fff;display:flex;align-items:center;justify-content:center;font-size:1.1rem;"><carbon-certificate /></div><div style="font-size:0.64rem;font-weight:700;color:var(--np-ink);text-align:center;">Diplomeren</div></div></div></div>
<div style="display:flex;align-items:center;gap:0.6rem;background:#EEF1F6;padding:0.42rem 0.8rem;"><div style="width:104px;flex:none;font-weight:700;color:var(--np-ink);font-size:0.8rem;">Student</div><div style="flex:3;"></div><div style="flex:6;display:flex;align-items:flex-start;"><div v-click="3" style="flex:1;display:flex;flex-direction:column;align-items:center;gap:0.15rem;min-width:0;"><div style="position:relative;width:2rem;height:2rem;border-radius:50%;background:#fff;border:2px solid #3D68EC;color:#3D68EC;display:flex;align-items:center;justify-content:center;font-size:1.1rem;"><carbon-search /></div><div style="font-size:0.64rem;font-weight:600;color:var(--np-ink);text-align:center;">Oriënteren</div></div><div v-click="4" style="flex:1;display:flex;flex-direction:column;align-items:center;gap:0.15rem;min-width:0;"><div style="position:relative;width:2rem;height:2rem;border-radius:50%;background:#fff;border:2px solid #DD784B;color:#DD784B;display:flex;align-items:center;justify-content:center;font-size:1.1rem;"><carbon-user-follow /></div><div style="font-size:0.64rem;font-weight:600;color:var(--np-ink);text-align:center;">Aanmelden</div></div><div v-click="4" style="flex:1;display:flex;flex-direction:column;align-items:center;gap:0.15rem;min-width:0;"><div style="position:relative;width:2rem;height:2rem;border-radius:50%;background:#fff;border:2px solid #DD784B;color:#DD784B;display:flex;align-items:center;justify-content:center;font-size:1.1rem;"><carbon-identification /><span style="position:absolute;top:-0.35rem;right:-0.45rem;background:var(--np-ink);color:#fff;border-radius:999px;font-size:0.56rem;font-weight:700;line-height:1;padding:0.14rem 0.28rem;">2</span></div><div style="font-size:0.64rem;font-weight:600;color:var(--np-ink);text-align:center;">Inschrijven</div></div><div v-click="5" style="flex:1;display:flex;flex-direction:column;align-items:center;gap:0.15rem;min-width:0;"><div style="position:relative;width:2rem;height:2rem;border-radius:50%;background:#fff;border:2px solid #C9A400;color:#C9A400;display:flex;align-items:center;justify-content:center;font-size:1.1rem;"><carbon-education /><span style="position:absolute;top:-0.35rem;right:-0.45rem;background:var(--np-ink);color:#fff;border-radius:999px;font-size:0.56rem;font-weight:700;line-height:1;padding:0.14rem 0.28rem;">2</span></div><div style="font-size:0.64rem;font-weight:600;color:var(--np-ink);text-align:center;">Studeren</div></div><div v-click="5" style="flex:1;display:flex;flex-direction:column;align-items:center;gap:0.15rem;min-width:0;"><div style="position:relative;width:2rem;height:2rem;border-radius:50%;background:#fff;border:2px solid #C9A400;color:#C9A400;display:flex;align-items:center;justify-content:center;font-size:1.1rem;"><carbon-task-complete /><span style="position:absolute;top:-0.35rem;right:-0.45rem;background:var(--np-ink);color:#fff;border-radius:999px;font-size:0.56rem;font-weight:700;line-height:1;padding:0.14rem 0.28rem;">2</span></div><div style="font-size:0.64rem;font-weight:600;color:var(--np-ink);text-align:center;">Examineren</div></div><div v-click="5" style="flex:1;display:flex;flex-direction:column;align-items:center;gap:0.15rem;min-width:0;"><div style="position:relative;width:2rem;height:2rem;border-radius:50%;background:#C9A400;border:2px solid #C9A400;color:#fff;display:flex;align-items:center;justify-content:center;font-size:1.1rem;"><carbon-certificate /><span style="position:absolute;top:-0.35rem;right:-0.45rem;background:var(--np-ink);color:#fff;border-radius:999px;font-size:0.56rem;font-weight:700;line-height:1;padding:0.14rem 0.28rem;">2</span></div><div style="font-size:0.64rem;font-weight:700;color:var(--np-ink);text-align:center;">Diploma</div></div></div></div>
</div>
<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:0.5rem;margin-top:0.45rem;"><div v-click="1" style="background:#fff;border:1px solid var(--np-light-gray);border-top:4px solid #3D68EC;padding:0.5rem 0.65rem;display:flex;gap:0.5rem;align-items:flex-start;"><div style="color:#3D68EC;font-size:1.45rem;line-height:1;flex:none;margin-top:0.1rem;"><carbon-document /></div><div><div style="font-size:0.64rem;letter-spacing:0.08em;text-transform:uppercase;color:var(--np-mid-gray);">Wat</div><div style="font-weight:700;color:var(--np-ink);font-size:0.9rem;">Specificatie</div><div style="font-size:0.78rem;color:var(--np-dark-gray);margin-top:0.1rem;">Twee beschrijvingen</div></div></div><div v-click="2" style="background:#fff;border:1px solid var(--np-light-gray);border-top:4px solid #00AF81;padding:0.5rem 0.65rem;display:flex;gap:0.5rem;align-items:flex-start;"><div style="color:#00AF81;font-size:1.45rem;line-height:1;flex:none;margin-top:0.1rem;"><carbon-calendar /></div><div><div style="font-size:0.64rem;letter-spacing:0.08em;text-transform:uppercase;color:var(--np-mid-gray);">Wanneer</div><div style="font-weight:700;color:var(--np-ink);font-size:0.9rem;">Aanbod</div><div style="font-size:0.78rem;color:var(--np-dark-gray);margin-top:0.1rem;">Twee roosters</div></div></div><div v-click="4" style="background:#fff;border:1px solid var(--np-light-gray);border-top:4px solid #DD784B;padding:0.5rem 0.65rem;display:flex;gap:0.5rem;align-items:flex-start;"><div style="color:#DD784B;font-size:1.45rem;line-height:1;flex:none;margin-top:0.1rem;"><carbon-link /></div><div><div style="font-size:0.64rem;letter-spacing:0.08em;text-transform:uppercase;color:var(--np-mid-gray);">Wie</div><div style="font-weight:700;color:var(--np-ink);font-size:0.9rem;">Verbintenis</div><div style="font-size:0.78rem;color:var(--np-dark-gray);margin-top:0.1rem;">Eén student</div></div></div><div v-click="5" style="background:#fff;border:1px solid var(--np-light-gray);border-top:4px solid #C9A400;padding:0.5rem 0.65rem;display:flex;gap:0.5rem;align-items:flex-start;"><div style="color:#C9A400;font-size:1.45rem;line-height:1;flex:none;margin-top:0.1rem;"><carbon-result /></div><div><div style="font-size:0.64rem;letter-spacing:0.08em;text-transform:uppercase;color:var(--np-mid-gray);">Behaald</div><div style="font-weight:700;color:var(--np-ink);font-size:0.9rem;">Resultaat</div><div style="font-size:0.78rem;color:var(--np-dark-gray);margin-top:0.1rem;">Voor hoeveel telt dit mee? En bij overlap?</div></div></div></div>
<div v-click="6" style="margin-top:0.45rem;padding:0.55rem 1rem;background:var(--np-blue);color:#fff;font-weight:600;font-size:0.95rem;text-align:center;">Elke instelling doet dit anders. Hoe lossen we dat op?</div>

</div>

<!--
Dezelfde zes klikken als bij Jochem. Gevulde stappen: waar het begint en waar het vastloopt.
De studentreis van Kyra: dezelfde stappen, met een 2 waar zij ze voor twee opleidingen doorloopt.

Het beeld: het team achter opleiding 1 heeft zijn onderwijs in het Frans beschreven. Het team
achter opleiding 2 deed dat bij het ontwerpen volgens een andere onderwijskundige methode, en zette
het zo in de systemen. Of zette het er niet in.

Dan wil de school weten: voor hoeveel telt dit deel mee in het examen van de andere opleiding? En
wat als opleiding 1 overlapt met opleiding 2? Computer says no. Het systeem begrijpt de vraag
niet.

Wat er dan gebeurt: handwerk. Mensen gaan zitten rekenen en snoeien, per student.

Dit speelt vandaag al in het mbo, bij keuzedelen: een student kiest een deel dat buiten de eigen
opleiding is beschreven.

Stel de vraag echt aan de zaal: hoe lossen we dit op?

Inschatting van de maker, te overrulen: leerroute 4 is in OKx nog niet uitgewerkt (meta issue
441). De vier regels en de vergelijking met keuzedelen zijn de woorden van de spreker, niet
getoetst aan een uitwerking.
-->
---

<!-- SINEAD -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<div class="fill">

# Sinead volgt één module, zonder opleiding

<img src="/platen/sinead.png" style="width: 100%; max-height: 270px; object-fit: contain; margin-top: 0.2rem;" />

<div style="display:flex;align-items:center;gap:0.9rem;background:#fff;border:1px solid var(--np-light-gray);border-left:5px solid var(--np-green);padding:0.8rem 1.1rem;margin-top:0.9rem;"><svg width="40" height="40" viewBox="0 0 44 44" style="flex:none;"><circle cx="22" cy="22" r="21" fill="#7CCBA8"/><path d="M16 17 a6 6 0 1 1 9 5 c-2 1.5 -3 2.5 -3 5" fill="none" stroke="#fff" stroke-width="3.2" stroke-linecap="round"/><circle cx="22" cy="33" r="2.1" fill="#fff"/></svg><div><div class="eyebrow" style="margin:0;">Vraag aan de zaal</div><div style="font-size:1.05rem;font-weight:600;color:var(--np-ink);">Wat blijft er over als de opleiding en het diploma wegvallen?</div></div></div>

</div>

<!--
Leerroute 7, vrije keuze. Sinead werkt als Threat Intelligence Specialist bij een
overheidsinstantie en schoolt een korte periode bij aan een hogeschool. Zij behaalt de
microcredential Cloud & Security. Let op: ook dit voorbeeld van Npuls komt uit het hbo.

De route is niet diploma- of leerlijngericht, maar gericht op leren aan de hand van
leeruitkomsten.

De opbouw over de drie studenten: een opleiding, twee opleidingen, geen opleiding.
-->
---

<!-- REIS -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<div class="fill">

# Sinead: geen opleiding, wel een bewijs

<div style="display:flex;flex-direction:column;gap:0.3rem;margin-top:0.2rem;">
<div style="display:flex;align-items:center;gap:0.6rem;background:#E1E9F5;padding:0.42rem 0.8rem;"><div style="width:104px;flex:none;font-weight:700;color:var(--np-ink);font-size:0.8rem;">Instelling</div><div style="flex:1;display:flex;align-items:flex-start;"><div v-click="1" style="flex:1;display:flex;flex-direction:column;align-items:center;gap:0.15rem;min-width:0;"><div style="position:relative;width:2rem;height:2rem;border-radius:50%;background:#fff;border:2px solid #3D68EC;color:#3D68EC;display:flex;align-items:center;justify-content:center;font-size:1.1rem;"><carbon-pen /></div><div style="font-size:0.64rem;font-weight:600;color:var(--np-ink);text-align:center;">Ontwerpen</div></div><div v-click="2" style="flex:1;display:flex;flex-direction:column;align-items:center;gap:0.15rem;min-width:0;"><div style="position:relative;width:2rem;height:2rem;border-radius:50%;background:#fff;border:2px solid #00AF81;color:#00AF81;display:flex;align-items:center;justify-content:center;font-size:1.1rem;"><carbon-event-schedule /><span style="position:absolute;left:-1.75rem;top:0.4rem;color:var(--np-ink);font-size:1rem;display:flex;"><carbon-arrows-horizontal /></span></div><div style="font-size:0.64rem;font-weight:600;color:var(--np-ink);text-align:center;">Plannen</div></div><div v-click="1" style="flex:1;display:flex;flex-direction:column;align-items:center;gap:0.15rem;min-width:0;"><div style="position:relative;width:2rem;height:2rem;border-radius:50%;background:#fff;border:2px solid #3D68EC;color:#3D68EC;display:flex;align-items:center;justify-content:center;font-size:1.1rem;"><carbon-catalog /></div><div style="font-size:0.64rem;font-weight:600;color:var(--np-ink);text-align:center;">Publiceren</div></div><div v-click="4" style="flex:1;display:flex;flex-direction:column;align-items:center;gap:0.15rem;min-width:0;"><div style="position:relative;width:2rem;height:2rem;border-radius:50%;background:#DD784B;border:2px solid #DD784B;color:#fff;display:flex;align-items:center;justify-content:center;font-size:1.1rem;"><carbon-user-follow /></div><div style="font-size:0.64rem;font-weight:700;color:var(--np-ink);text-align:center;">Intake en plaatsen</div></div><div v-click="2" style="flex:1;display:flex;flex-direction:column;align-items:center;gap:0.15rem;min-width:0;"><div style="position:relative;width:2rem;height:2rem;border-radius:50%;background:#fff;border:2px solid #00AF81;color:#00AF81;display:flex;align-items:center;justify-content:center;font-size:1.1rem;"><carbon-calendar /></div><div style="font-size:0.64rem;font-weight:600;color:var(--np-ink);text-align:center;">Roosteren</div></div><div v-click="5" style="flex:1;display:flex;flex-direction:column;align-items:center;gap:0.15rem;min-width:0;"><div style="position:relative;width:2rem;height:2rem;border-radius:50%;background:#fff;border:2px solid #C9A400;color:#C9A400;display:flex;align-items:center;justify-content:center;font-size:1.1rem;"><carbon-education /></div><div style="font-size:0.64rem;font-weight:600;color:var(--np-ink);text-align:center;">Uitvoeren</div></div><div v-click="4" style="flex:1;display:flex;flex-direction:column;align-items:center;gap:0.15rem;min-width:0;"><div style="position:relative;width:2rem;height:2rem;border-radius:50%;background:#fff;border:2px solid #DD784B;color:#DD784B;display:flex;align-items:center;justify-content:center;font-size:1.1rem;"><carbon-user-favorite /></div><div style="font-size:0.64rem;font-weight:600;color:var(--np-ink);text-align:center;">Keuzemomenten</div></div><div v-click="2" style="flex:1;display:flex;flex-direction:column;align-items:center;gap:0.15rem;min-width:0;"><div style="position:relative;width:2rem;height:2rem;border-radius:50%;background:#fff;border:2px solid #00AF81;color:#00AF81;display:flex;align-items:center;justify-content:center;font-size:1.1rem;"><carbon-settings-adjust /></div><div style="font-size:0.64rem;font-weight:600;color:var(--np-ink);text-align:center;">Bijsturen</div></div><div v-click="5" style="flex:1;display:flex;flex-direction:column;align-items:center;gap:0.15rem;min-width:0;"><div style="position:relative;width:2rem;height:2rem;border-radius:50%;background:#C9A400;border:2px solid #C9A400;color:#fff;display:flex;align-items:center;justify-content:center;font-size:1.1rem;"><carbon-certificate /></div><div style="font-size:0.64rem;font-weight:700;color:var(--np-ink);text-align:center;">Diplomeren</div></div></div></div>
<div style="display:flex;align-items:center;gap:0.6rem;background:#EEF1F6;padding:0.42rem 0.8rem;"><div style="width:104px;flex:none;font-weight:700;color:var(--np-ink);font-size:0.8rem;">Student</div><div style="flex:3;"></div><div style="flex:6;display:flex;align-items:flex-start;"><div v-click="3" style="flex:1;display:flex;flex-direction:column;align-items:center;gap:0.15rem;min-width:0;"><div style="position:relative;width:2rem;height:2rem;border-radius:50%;background:#fff;border:2px solid #3D68EC;color:#3D68EC;display:flex;align-items:center;justify-content:center;font-size:1.1rem;"><carbon-search /></div><div style="font-size:0.64rem;font-weight:600;color:var(--np-ink);text-align:center;">Oriënteren</div></div><div v-click="4" style="flex:1;display:flex;flex-direction:column;align-items:center;gap:0.15rem;min-width:0;"><div style="position:relative;width:2rem;height:2rem;border-radius:50%;background:#DD784B;border:2px solid #DD784B;color:#fff;display:flex;align-items:center;justify-content:center;font-size:1.1rem;"><carbon-user-follow /></div><div style="font-size:0.64rem;font-weight:700;color:var(--np-ink);text-align:center;">Aanmelden</div></div><div v-click="5" style="flex:1;display:flex;flex-direction:column;align-items:center;gap:0.15rem;min-width:0;"><div style="position:relative;width:2rem;height:2rem;border-radius:50%;background:#fff;border:2px solid #C9A400;color:#C9A400;display:flex;align-items:center;justify-content:center;font-size:1.1rem;"><carbon-education /></div><div style="font-size:0.64rem;font-weight:600;color:var(--np-ink);text-align:center;">Module volgen</div></div><div v-click="5" style="flex:1;display:flex;flex-direction:column;align-items:center;gap:0.15rem;min-width:0;"><div style="position:relative;width:2rem;height:2rem;border-radius:50%;background:#C9A400;border:2px solid #C9A400;color:#fff;display:flex;align-items:center;justify-content:center;font-size:1.1rem;"><carbon-badge /></div><div style="font-size:0.64rem;font-weight:700;color:var(--np-ink);text-align:center;">Microcredential</div></div></div></div>
</div>
<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:0.5rem;margin-top:0.45rem;"><div v-click="1" style="background:#fff;border:1px solid var(--np-light-gray);border-top:4px solid #3D68EC;padding:0.5rem 0.65rem;display:flex;gap:0.5rem;align-items:flex-start;"><div style="color:#3D68EC;font-size:1.45rem;line-height:1;flex:none;margin-top:0.1rem;"><carbon-document /></div><div><div style="font-size:0.64rem;letter-spacing:0.08em;text-transform:uppercase;color:var(--np-mid-gray);">Wat</div><div style="font-weight:700;color:var(--np-ink);font-size:0.9rem;">Specificatie</div><div style="font-size:0.78rem;color:var(--np-dark-gray);margin-top:0.1rem;">Eén module</div></div></div><div v-click="2" style="background:#fff;border:1px solid var(--np-light-gray);border-top:4px solid #00AF81;padding:0.5rem 0.65rem;display:flex;gap:0.5rem;align-items:flex-start;"><div style="color:#00AF81;font-size:1.45rem;line-height:1;flex:none;margin-top:0.1rem;"><carbon-calendar /></div><div><div style="font-size:0.64rem;letter-spacing:0.08em;text-transform:uppercase;color:var(--np-mid-gray);">Wanneer</div><div style="font-weight:700;color:var(--np-ink);font-size:0.9rem;">Aanbod</div><div style="font-size:0.78rem;color:var(--np-dark-gray);margin-top:0.1rem;">Naast werk</div></div></div><div v-click="4" style="background:#fff;border:1px solid var(--np-light-gray);border-top:4px solid #DD784B;padding:0.5rem 0.65rem;display:flex;gap:0.5rem;align-items:flex-start;"><div style="color:#DD784B;font-size:1.45rem;line-height:1;flex:none;margin-top:0.1rem;"><carbon-link /></div><div><div style="font-size:0.64rem;letter-spacing:0.08em;text-transform:uppercase;color:var(--np-mid-gray);">Wie</div><div style="font-weight:700;color:var(--np-ink);font-size:0.9rem;">Verbintenis</div><div style="font-size:0.78rem;color:var(--np-dark-gray);margin-top:0.1rem;">Kan en mag zij dit volgen?</div></div></div><div v-click="5" style="background:#fff;border:1px solid var(--np-light-gray);border-top:4px solid #C9A400;padding:0.5rem 0.65rem;display:flex;gap:0.5rem;align-items:flex-start;"><div style="color:#C9A400;font-size:1.45rem;line-height:1;flex:none;margin-top:0.1rem;"><carbon-result /></div><div><div style="font-size:0.64rem;letter-spacing:0.08em;text-transform:uppercase;color:var(--np-mid-gray);">Behaald</div><div style="font-weight:700;color:var(--np-ink);font-size:0.9rem;">Resultaat</div><div style="font-size:0.78rem;color:var(--np-dark-gray);margin-top:0.1rem;">Wat bewijst het?</div></div></div></div>
<div v-click="6" style="display:flex;align-items:center;gap:0.5rem;margin-top:0.45rem;"><div style="flex:1;background:#fff;border:1px solid var(--np-light-gray);padding:0.4rem 0.7rem;display:flex;align-items:center;justify-content:center;gap:0.5rem;font-weight:600;font-size:0.84rem;color:var(--np-ink);"><span style="color:var(--np-orange);font-size:1.15rem;display:flex;"><carbon-certificate /></span>Geen diploma als meetlat</div><div class="np-arrow">&#8594;</div><div style="flex:1;background:#fff;border:1px solid var(--np-light-gray);padding:0.4rem 0.7rem;display:flex;align-items:center;justify-content:center;gap:0.5rem;font-weight:600;font-size:0.84rem;color:var(--np-ink);"><span style="color:var(--np-orange);font-size:1.15rem;display:flex;"><carbon-tools /></span>Elk geval apart</div></div>
<div v-click="6" style="margin-top:0.45rem;padding:0.55rem 1rem;background:var(--np-orange);color:#fff;font-weight:600;font-size:0.95rem;text-align:center;">Hoe toont Sinead aan wat zij al kan?</div>

</div>

<!--
Dezelfde zes klikken. De studentreis van Sinead is korter: oriënteren, aanmelden, een module
volgen, een microcredential. Geen inschrijving op een opleiding, geen keuzemoment, geen diploma.
Gevuld: de toelating aan het begin en het bewijs aan het eind.

Dezelfde figuur, een derde keer. Oranje: de toelating aan het begin en het bewijs aan het eind.

Bij Jochem en Kyra hangt alles nog aan een opleiding met een diploma. Bij Sinead valt die kapstok
weg. Twee vragen blijven over.

Aan de voorkant: hoe weet de hogeschool of Sinead de juiste vaardigheden heeft om deze module te
volgen, als zij daarvoor geen onderwijs heeft gevolgd dat de hogeschool kent?

Aan de achterkant: wat bewijst de microcredential, en kan een andere aanbieder of werkgever dat
lezen? Hier raakt het aan lerend kwalificeren.

De crux: de leeruitkomst. Beschrijft elke aanbieder wat iemand na een onderdeel kan, in een
gedeelde vorm, dan is zowel de toelating als het bewijs te lezen zonder dat er een opleiding
omheen hoeft te staan. In het informatiemodel van OKx is de leeruitkomst de sleutel: specificaties
en de resultaatstructuur verwijzen ernaar. De leerroutetekening zegt het zelf: niet diploma- of
leerlijngericht, gericht op leren aan de hand van leeruitkomsten.

Brug naar de volgende slide: het antwoord is een keer vastleggen hoe die uitwisseling gaat.

Inschatting van de maker, te overrulen: leerroute 7 is in OKx nog niet uitgewerkt, wel als
prioriteit benoemd in de basisuitgangspunten (1, 2, 3, 4 en 7).
-->
---

<!-- LLO: ZIJ-INSTROMERS -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<div class="fill">

# Sinead schuift aan bij meer dan één groep

<div style="display:grid;grid-template-columns:104px 1fr;gap:0.2rem 0.5rem;margin-top:0.1rem;align-items:stretch;">
<div style="display:grid;grid-template-rows:1fr 1fr 1fr;"><div style="display:flex;flex-direction:column;align-items:center;justify-content:center;gap:0.05rem;color:#3D68EC;font-weight:700;font-size:0.7rem;text-align:center;line-height:1.2;"><span style="font-size:1.3rem;display:flex;"><carbon-user-multiple /></span>Groep Jochem<span style="font-weight:600;color:var(--np-ink);font-size:0.68rem;">regulier</span></div><div v-click="1" style="display:flex;justify-content:center;"><div style="display:flex;flex-direction:column;align-items:center;justify-content:center;gap:0.05rem;color:#DD784B;font-weight:700;font-size:0.7rem;text-align:center;line-height:1.2;"><span style="font-size:1.3rem;display:flex;"><carbon-user /></span>Sinead<span style="font-weight:600;color:var(--np-ink);font-size:0.68rem;">zij-instromer</span></div></div><div style="display:flex;flex-direction:column;align-items:center;justify-content:center;gap:0.05rem;color:#00AF81;font-weight:700;font-size:0.7rem;text-align:center;line-height:1.2;"><span style="font-size:1.3rem;display:flex;"><carbon-user-multiple /></span>Andere opleiding<span style="font-weight:600;color:var(--np-ink);font-size:0.68rem;">regulier</span></div></div>
<div><svg viewBox="0 0 700 250" style="width:100%;height:auto;display:block;"><rect x="10" y="4" width="105" height="58" rx="6" fill="#EEF2FE" stroke="#3D68EC" stroke-width="1.5"/><circle cx="32" cy="33" r="6" fill="#3D68EC"/><circle cx="52" cy="33" r="6" fill="#3D68EC"/><circle cx="72" cy="33" r="6" fill="#3D68EC"/><circle cx="92" cy="33" r="6" fill="#3D68EC"/><rect x="10" y="188" width="105" height="58" rx="6" fill="#E6F6F1" stroke="#00AF81" stroke-width="1.5"/><circle cx="32" cy="217" r="6" fill="#00AF81"/><circle cx="52" cy="217" r="6" fill="#00AF81"/><circle cx="72" cy="217" r="6" fill="#00AF81"/><circle cx="92" cy="217" r="6" fill="#00AF81"/><rect x="125" y="4" width="105" height="58" rx="6" fill="#EEF2FE" stroke="#3D68EC" stroke-width="1.5"/><circle cx="147" cy="33" r="6" fill="#3D68EC"/><circle cx="167" cy="33" r="6" fill="#3D68EC"/><circle cx="187" cy="33" r="6" fill="#3D68EC"/><circle cx="207" cy="33" r="6" fill="#3D68EC"/><rect x="125" y="188" width="105" height="58" rx="6" fill="#E6F6F1" stroke="#00AF81" stroke-width="1.5"/><circle cx="147" cy="217" r="6" fill="#00AF81"/><circle cx="167" cy="217" r="6" fill="#00AF81"/><circle cx="187" cy="217" r="6" fill="#00AF81"/><circle cx="207" cy="217" r="6" fill="#00AF81"/><rect x="240" y="4" width="105" height="58" rx="6" fill="#EEF2FE" stroke="#3D68EC" stroke-width="1.5"/><circle cx="262" cy="33" r="6" fill="#3D68EC"/><circle cx="282" cy="33" r="6" fill="#3D68EC"/><circle cx="302" cy="33" r="6" fill="#3D68EC"/><circle cx="322" cy="33" r="6" fill="#3D68EC"/><rect x="240" y="188" width="105" height="58" rx="6" fill="#E6F6F1" stroke="#00AF81" stroke-width="1.5"/><circle cx="262" cy="217" r="6" fill="#00AF81"/><circle cx="282" cy="217" r="6" fill="#00AF81"/><circle cx="302" cy="217" r="6" fill="#00AF81"/><circle cx="322" cy="217" r="6" fill="#00AF81"/><rect x="355" y="4" width="105" height="58" rx="6" fill="#EEF2FE" stroke="#3D68EC" stroke-width="1.5"/><circle cx="377" cy="33" r="6" fill="#3D68EC"/><circle cx="397" cy="33" r="6" fill="#3D68EC"/><circle cx="417" cy="33" r="6" fill="#3D68EC"/><circle cx="437" cy="33" r="6" fill="#3D68EC"/><rect x="355" y="188" width="105" height="58" rx="6" fill="#E6F6F1" stroke="#00AF81" stroke-width="1.5"/><circle cx="377" cy="217" r="6" fill="#00AF81"/><circle cx="397" cy="217" r="6" fill="#00AF81"/><circle cx="417" cy="217" r="6" fill="#00AF81"/><circle cx="437" cy="217" r="6" fill="#00AF81"/><rect x="470" y="4" width="105" height="58" rx="6" fill="#EEF2FE" stroke="#3D68EC" stroke-width="1.5"/><circle cx="492" cy="33" r="6" fill="#3D68EC"/><circle cx="512" cy="33" r="6" fill="#3D68EC"/><circle cx="532" cy="33" r="6" fill="#3D68EC"/><circle cx="552" cy="33" r="6" fill="#3D68EC"/><rect x="470" y="188" width="105" height="58" rx="6" fill="#E6F6F1" stroke="#00AF81" stroke-width="1.5"/><circle cx="492" cy="217" r="6" fill="#00AF81"/><circle cx="512" cy="217" r="6" fill="#00AF81"/><circle cx="532" cy="217" r="6" fill="#00AF81"/><circle cx="552" cy="217" r="6" fill="#00AF81"/><rect x="585" y="4" width="105" height="58" rx="6" fill="#EEF2FE" stroke="#3D68EC" stroke-width="1.5"/><circle cx="607" cy="33" r="6" fill="#3D68EC"/><circle cx="627" cy="33" r="6" fill="#3D68EC"/><circle cx="647" cy="33" r="6" fill="#3D68EC"/><circle cx="667" cy="33" r="6" fill="#3D68EC"/><rect x="585" y="188" width="105" height="58" rx="6" fill="#E6F6F1" stroke="#00AF81" stroke-width="1.5"/><circle cx="607" cy="217" r="6" fill="#00AF81"/><circle cx="627" cy="217" r="6" fill="#00AF81"/><circle cx="647" cy="217" r="6" fill="#00AF81"/><circle cx="667" cy="217" r="6" fill="#00AF81"/><path d="M 561 8 a 8 8 0 1 0 9 9 a 6.2 6.2 0 0 1 -9 -9 z" fill="#1F2937"/><g v-click="1"><rect x="10" y="96" width="105" height="58" rx="6" fill="#F1F3F5" stroke="#C9CED6" stroke-width="1.5" stroke-dasharray="5 4"/><rect x="50" y="119" width="24" height="16" rx="3" fill="#9AA3AF"/><path d="M 57 119 v -5 h 10 v 5" fill="none" stroke="#9AA3AF" stroke-width="2.4"/><rect x="125" y="96" width="105" height="58" rx="6" fill="#FBE5D8" stroke="#DD784B" stroke-width="1.5"/><circle cx="177" cy="125" r="9" fill="#DD784B"/><line x1="177" y1="154" x2="177" y2="178" stroke="#DD784B" stroke-width="2.5"/><polygon points="177,186 171,175 183,175" fill="#DD784B"/><rect x="240" y="96" width="105" height="58" rx="6" fill="#F1F3F5" stroke="#C9CED6" stroke-width="1.5" stroke-dasharray="5 4"/><rect x="280" y="119" width="24" height="16" rx="3" fill="#9AA3AF"/><path d="M 287 119 v -5 h 10 v 5" fill="none" stroke="#9AA3AF" stroke-width="2.4"/><rect x="355" y="96" width="105" height="58" rx="6" fill="#FBE5D8" stroke="#DD784B" stroke-width="1.5"/><polygon points="407,115 394,127 420,127" fill="#DD784B"/><rect x="398" y="127" width="18" height="12" fill="#DD784B"/><rect x="470" y="96" width="105" height="58" rx="6" fill="#FBE5D8" stroke="#DD784B" stroke-width="1.5"/><circle cx="522" cy="125" r="9" fill="#DD784B"/><line x1="522" y1="96" x2="522" y2="72" stroke="#DD784B" stroke-width="2.5"/><polygon points="522,64 516,75 528,75" fill="#DD784B"/><rect x="585" y="96" width="105" height="58" rx="6" fill="#FBE5D8" stroke="#DD784B" stroke-width="1.5"/><circle cx="637" cy="125" r="9" fill="#DD784B"/><line x1="637" y1="154" x2="637" y2="178" stroke="#DD784B" stroke-width="2.5"/><polygon points="637,186 631,175 643,175" fill="#DD784B"/></g><g v-click="2"><circle cx="199" cy="170" r="10" fill="#DD784B"/><path d="M 195.4 167.4 a3.6 3.6 0 1 1 5.4 3 c-1.2 0.9 -1.8 1.5 -1.8 3" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round"/><circle cx="199" cy="176.2" r="1.4" fill="#fff"/><circle cx="544" cy="80" r="10" fill="#DD784B"/><path d="M 540.4 77.4 a3.6 3.6 0 1 1 5.4 3 c-1.2 0.9 -1.8 1.5 -1.8 3" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round"/><circle cx="544" cy="86.2" r="1.4" fill="#fff"/><circle cx="659" cy="170" r="10" fill="#DD784B"/><path d="M 655.4 167.4 a3.6 3.6 0 1 1 5.4 3 c-1.2 0.9 -1.8 1.5 -1.8 3" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round"/><circle cx="659" cy="176.2" r="1.4" fill="#fff"/></g></svg></div>
</div>
<div style="display:flex;align-items:center;gap:1.1rem;margin-top:0.3rem;background:#fff;border:1px solid var(--np-light-gray);border-left:5px solid var(--np-orange);padding:0.35rem 0.8rem;"><span v-click="1" style="display:flex;gap:1.1rem;"><div style="display:flex;align-items:center;gap:0.3rem;font-size:0.8rem;font-weight:600;color:var(--np-ink);white-space:nowrap;"><svg width="22" height="22" viewBox="-16 -16 32 32" style="flex:none;"><rect x="-12" y="-6" width="24" height="16" rx="3" fill="#9AA3AF"/><path d="M -5 -6 v -5 h 10 v 5" fill="none" stroke="#9AA3AF" stroke-width="2.4"/></svg>Werk</div><div style="display:flex;align-items:center;gap:0.3rem;font-size:0.8rem;font-weight:600;color:var(--np-ink);white-space:nowrap;"><svg width="22" height="22" viewBox="-16 -16 32 32" style="flex:none;"><path d="M -1 -8 a 8 8 0 1 0 9 9 a 6.2 6.2 0 0 1 -9 -9 z" fill="#1F2937"/></svg>Alleen 's avonds</div><div style="display:flex;align-items:center;gap:0.3rem;font-size:0.8rem;font-weight:600;color:var(--np-ink);white-space:nowrap;"><svg width="22" height="22" viewBox="-16 -16 32 32" style="flex:none;"><polygon points="0,-7 -13,5 13,5" fill="#DD784B"/><rect x="-9" y="5" width="18" height="12" fill="#DD784B"/></svg>Thuis leren</div></span><span v-click="2" style="display:flex;"><div style="display:flex;align-items:center;gap:0.3rem;font-size:0.8rem;font-weight:600;color:var(--np-ink);white-space:nowrap;"><svg width="22" height="22" viewBox="-16 -16 32 32" style="flex:none;"><circle cx="0" cy="0" r="10" fill="#DD784B"/><path d="M -3.6 -2.6 a3.6 3.6 0 1 1 5.4 3 c-1.2 0.9 -1.8 1.5 -1.8 3" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round"/><circle cx="0" cy="6.2" r="1.4" fill="#fff"/></svg>Kan zij dit al?</div></span></div>
<div v-click="3" style="margin-top:0.35rem;padding:0.5rem 1rem;background:var(--np-orange);color:#fff;font-weight:600;font-size:0.95rem;text-align:center;">Hoe weet het systeem per blok of zij erbij kan, wanneer en hoe?</div>

</div>

<style>
svg .slidev-vclick-hidden, svg.slidev-vclick-hidden { display: none !important; }
</style>

<!--
Leven lang ontwikkelen, in dezelfde vormtaal als de slides over Mechatronica en Drone engineering.
Boven en onder: twee reguliere groepen die hun georganiseerde momenten volgen, de groep van Jochem
en een groep van een andere opleiding. Een van die momenten is in de avond gepland (het maantje).

Klik 1: Sinead in het midden. Zij neemt niet alleen deel aan blokken van de groep van Jochem, maar
ook aan blokken van een andere opleiding. Per moment iets anders:
- twee keer werkt zij (het koffertje) en kan zij er niet bij zijn;
- zij schuift aan bij de andere opleiding, en later nog een keer;
- zij schuift aan bij de groep van Jochem op het ene moment dat in de avond is gepland, want
  overdag kan zij niet;
- een blok volgt zij thuis, omdat een andere manier van leren beter bij haar past.

Klik 2: bij elk blok waar zij aanschuift staat dezelfde vraag. Hoe laat Sinead zien dat zij de
vaardigheden voor dit blok al heeft? Bij Jochem volgt dat uit zijn opleiding; bij Sinead moet het
per blok opnieuw blijken. Dit is de vraag van intake en plaatsen, maar dan bij elk blok.

Klik 3: de vraag aan de zaal. Om dit te kunnen plannen moet het systeem per blok weten wat het
vraagt aan voorkennis, wanneer het wordt aangeboden, in welke vorm, en wat Sinead al kan
aantonen. Daar komt de leeruitkomst als sleutel terug.

Inschatting van de maker, te overrulen: de zes momenten en wat Sinead op elk doet zijn een
illustratie. In OKx is dit niet uitgewerkt.
-->
---

<!-- VRAGEN PER LEERROUTE -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<div class="fill">

# Meer keuze, meer vragen

<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:0.9rem;margin-top:0.3rem;align-items:start;"><div style="display:flex;flex-direction:column;gap:0.3rem;"><div style="border-bottom:4px solid var(--np-green);padding-bottom:0.25rem;"><div style="font-weight:700;font-size:1.05rem;color:var(--np-ink);">Jochem</div><div style="font-size:0.78rem;color:var(--np-dark-gray);">één opleiding</div></div><div style="display:flex;align-items:center;gap:0.5rem;background:#fff;border:1px solid var(--np-light-gray);padding:0.38rem 0.6rem;font-size:0.84rem;font-weight:600;color:var(--np-ink);"><span style="font-size:1.25rem;display:flex;color:var(--np-green);flex:none;"><carbon-user-favorite /></span>Waarom zo weinig keuze?</div><div style="display:flex;align-items:center;gap:0.5rem;background:#fff;border:1px solid var(--np-light-gray);padding:0.38rem 0.6rem;font-size:0.84rem;font-weight:600;color:var(--np-ink);"><span style="font-size:1.25rem;display:flex;color:var(--np-green);flex:none;"><carbon-document /></span>Welke opleidingen overlappen?</div><div style="display:flex;align-items:center;gap:0.5rem;background:#fff;border:1px solid var(--np-light-gray);padding:0.38rem 0.6rem;font-size:0.84rem;font-weight:600;color:var(--np-ink);"><span style="font-size:1.25rem;display:flex;color:var(--np-green);flex:none;"><carbon-chart-line /></span>Aanbod houden bij krimp?</div><div style="display:flex;align-items:center;gap:0.5rem;background:#fff;border:1px solid var(--np-light-gray);padding:0.38rem 0.6rem;font-size:0.84rem;font-weight:600;color:var(--np-ink);"><span style="font-size:1.25rem;display:flex;color:var(--np-green);flex:none;"><carbon-time /></span>Wanneer een keuzedeel kiezen?</div></div><div v-click="1" style="display:flex;flex-direction:column;gap:0.3rem;"><div style="border-bottom:4px solid var(--np-blue);padding-bottom:0.25rem;"><div style="font-weight:700;font-size:1.05rem;color:var(--np-ink);">Kyra</div><div style="font-size:0.78rem;color:var(--np-dark-gray);">twee opleidingen</div></div><div style="display:flex;align-items:center;gap:0.5rem;background:#fff;border:1px solid var(--np-light-gray);padding:0.38rem 0.6rem;font-size:0.84rem;font-weight:600;color:var(--np-ink);"><span style="font-size:1.25rem;display:flex;color:var(--np-blue);flex:none;"><carbon-document /></span>Welke inhoud overlapt?</div><div style="display:flex;align-items:center;gap:0.5rem;background:#fff;border:1px solid var(--np-light-gray);padding:0.38rem 0.6rem;font-size:0.84rem;font-weight:600;color:var(--np-ink);"><span style="font-size:1.25rem;display:flex;color:var(--np-blue);flex:none;"><carbon-result /></span>Telt dit resultaat mee?</div><div style="display:flex;align-items:center;gap:0.5rem;background:#fff;border:1px solid var(--np-light-gray);padding:0.38rem 0.6rem;font-size:0.84rem;font-weight:600;color:var(--np-ink);"><span style="font-size:1.25rem;display:flex;color:var(--np-blue);flex:none;"><carbon-calendar /></span>Passen de roosters?</div><div style="display:flex;align-items:center;gap:0.5rem;background:#fff;border:1px solid var(--np-light-gray);padding:0.38rem 0.6rem;font-size:0.84rem;font-weight:600;color:var(--np-ink);"><span style="font-size:1.25rem;display:flex;color:var(--np-blue);flex:none;"><carbon-user-multiple /></span>Samen les, apart toetsen?</div></div><div v-click="2" style="display:flex;flex-direction:column;gap:0.3rem;"><div style="border-bottom:4px solid var(--np-orange);padding-bottom:0.25rem;"><div style="font-weight:700;font-size:1.05rem;color:var(--np-ink);">Sinead</div><div style="font-size:0.78rem;color:var(--np-dark-gray);">geen opleiding</div></div><div style="display:flex;align-items:center;gap:0.5rem;background:#fff;border:1px solid var(--np-light-gray);padding:0.38rem 0.6rem;font-size:0.84rem;font-weight:600;color:var(--np-ink);"><span style="font-size:1.25rem;display:flex;color:var(--np-orange);flex:none;"><carbon-user-follow /></span>Mag zij instromen?</div><div style="display:flex;align-items:center;gap:0.5rem;background:#fff;border:1px solid var(--np-light-gray);padding:0.38rem 0.6rem;font-size:0.84rem;font-weight:600;color:var(--np-ink);"><span style="font-size:1.25rem;display:flex;color:var(--np-orange);flex:none;"><carbon-badge /></span>Wat bewijst het?</div><div style="display:flex;align-items:center;gap:0.5rem;background:#fff;border:1px solid var(--np-light-gray);padding:0.38rem 0.6rem;font-size:0.84rem;font-weight:600;color:var(--np-ink);"><span style="font-size:1.25rem;display:flex;color:var(--np-orange);flex:none;"><carbon-search /></span>Wie leest dat bewijs?</div><div style="display:flex;align-items:center;gap:0.5rem;background:#fff;border:1px solid var(--np-light-gray);padding:0.38rem 0.6rem;font-size:0.84rem;font-weight:600;color:var(--np-ink);"><span style="font-size:1.25rem;display:flex;color:var(--np-orange);flex:none;"><carbon-portfolio /></span>Past het naast werk?</div><div style="display:flex;align-items:center;gap:0.5rem;background:#fff;border:1px solid var(--np-light-gray);padding:0.38rem 0.6rem;font-size:0.84rem;font-weight:600;color:var(--np-ink);"><span style="font-size:1.25rem;display:flex;color:var(--np-orange);flex:none;"><carbon-time /></span>Telt het later mee?</div></div></div>

</div>

<!--
De oogst van de sparronde, per student. Vul aan met wat de zaal zelf noemde.

Jochem: regulier doet elke instelling al, en het gaat redelijk goed. Maar ook daar zitten vragen:
weinig keuze voor de student, overlap tussen opleidingen die niemand ziet, aanbod overeind
houden in krimpregio's, en bij keuzedelen de vraag wanneer je kiest.

Klik 1, Kyra: zodra er twee opleidingen in het spel zijn, komen er vragen bij over overlap,
meetellen, roosters, en over wat samen kan en wat apart moet.

Klik 2, Sinead: zonder opleiding en diploma blijven de vragen over toelating en bewijs over, en
die zijn het lastigst.

De kolommen worden langer: met elke stap meer keuze komen er vragen bij. Brug naar de volgende
slide: op elk van deze vragen geeft elke school nu een eigen antwoord.

De vragen zijn een samenvatting van de maker uit de voorgaande slides en de woorden van de
spreker, geen lijst uit de repositories.
-->
---

<!-- SPANNING -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<div class="fill">

# Iedereen wil dit, de werkwijze zit in de weg

<div style="display:grid;grid-template-columns:1fr 0.8fr 1fr;gap:0.6rem;margin-top:0.3rem;align-items:stretch;"><div style="background:#fff;border:1px solid var(--np-light-gray);border-top:4px solid var(--np-green);padding:0.8rem 0.9rem;display:flex;flex-direction:column;align-items:center;text-align:center;gap:0.2rem;"><span style="font-size:2.2rem;display:flex;color:var(--np-green);"><carbon-user-favorite /></span><div style="font-weight:700;font-size:1rem;color:var(--np-ink);">De student</div><div style="font-size:0.84rem;color:var(--np-dark-gray);">Een leerroute die past</div></div><div style="background:#FBE5D8;border:2px dashed var(--np-orange);padding:0.8rem 0.7rem;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;gap:0.2rem;"><span style="font-size:2rem;display:flex;color:var(--np-orange);"><carbon-tools /></span><div style="font-weight:700;font-size:0.95rem;color:var(--np-ink);">Hoe we nu werken</div><div style="font-size:0.82rem;color:var(--np-dark-gray);">Elk team regelt het zelf</div></div><div style="background:#fff;border:1px solid var(--np-light-gray);border-top:4px solid var(--np-blue);padding:0.8rem 0.9rem;display:flex;flex-direction:column;align-items:center;text-align:center;gap:0.2rem;"><span style="font-size:2.2rem;display:flex;color:var(--np-blue);"><carbon-building /></span><div style="font-weight:700;font-size:1rem;color:var(--np-ink);">De instelling</div><div style="font-size:0.84rem;color:var(--np-dark-gray);">Tijd voor onderwijs</div></div></div>
<div v-click="1" style="display:flex;align-items:center;gap:1.1rem;margin-top:0.5rem;background:#fff;border:1px solid var(--np-light-gray);border-left:5px solid var(--np-ink);padding:0.5rem 0.9rem;"><div style="font-weight:700;font-size:0.9rem;color:var(--np-ink);">En bovenop</div><div style="display:flex;align-items:center;gap:0.35rem;font-size:0.82rem;font-weight:600;color:var(--np-ink);white-space:nowrap;"><span style="font-size:1.25rem;display:flex;color:var(--np-ink);"><carbon-chart-line /></span>Arbeidsmarkt verandert</div><div style="display:flex;align-items:center;gap:0.35rem;font-size:0.82rem;font-weight:600;color:var(--np-ink);white-space:nowrap;"><span style="font-size:1.25rem;display:flex;color:var(--np-ink);"><carbon-user-multiple /></span>Krimp</div><div style="display:flex;align-items:center;gap:0.35rem;font-size:0.82rem;font-weight:600;color:var(--np-ink);white-space:nowrap;"><span style="font-size:1.25rem;display:flex;color:var(--np-ink);"><carbon-time /></span>Docenttijd</div><div style="display:flex;align-items:center;gap:0.35rem;font-size:0.82rem;font-weight:600;color:var(--np-ink);white-space:nowrap;"><span style="font-size:1.25rem;display:flex;color:var(--np-ink);"><carbon-certificate /></span>Systemen rond diploma's</div></div>
<div v-click="2" style="margin-top:0.45rem;padding:0.55rem 1rem;background:var(--np-orange);color:#fff;font-weight:600;font-size:0.95rem;text-align:center;">Hoe brengen we die twee belevingen samen?</div>

</div>

<!--
De stap terug na de casus. Onderwijskundig is het geen discussie: een persoonlijke leerroute is
goed voor de student. En aan de andere kant wil niemand bezig zijn met administratie; een
instelling wil tijd voor onderwijs. Die twee wensen spreken elkaar niet tegen.

Wat ertussen staat is de manier waarop we nu werken. Elk team beschrijft en regelt het zelf, en
dus is het bij elke stap meer keuze opnieuw handwerk. Dat is wat de casus net liet zien.

Klik 1: en bovenop alles wat we net blootlegden komt de sector zelf. De arbeidsmarkt verandert
sneller dan het onderwijsontwerp. Krimp: minder studenten en meer uitval, vooral in de regio.
Persoonlijke leerroutes kosten docenttijd die er niet is. En de systemen zijn gebouwd rond
diploma's, niet rond de student.

Klik 2: de vraag. Hoe brengen we de beleving van de student en die van de instelling samen?

Bron: de waarde voor student en instelling staat zo in de aanleiding, project/context.md
("een leerroute die bij hem past", "onderwijs dat te plannen en te roosteren valt, met minder
overtypen"). De vier thema's zijn de formulering van de spreker.
-->
---

<!-- WAT OKX DOET, plaat bijgesneden -->
<div style="position:absolute;inset:0;background:#fff;display:flex;flex-direction:column;justify-content:center;padding:1.4rem 1.2rem;">
<h1 style="font-size:1.9rem;margin:0 0 0.6rem 0.4rem;">Negentien eigen afspraken, of steeds dezelfde</h1>
<img src="/platen/wat-okx-doet-panelen.svg" style="width:100%;object-fit:contain;" />
</div>

<!--
De twee panelen uit de plaat in de README van Npuls-OKx/meta; de onderste helft van die plaat is
hier weggelaten om de panelen groot te tonen.

Leeswijzer: links vandaag, rechts met het OKx-profiel. Dezelfde twee teams, dezelfde zes systemen.
Links negentien eigen afspraken, met een vraagteken tussen de teams en op de grens naar een andere
instelling. Rechts op elke lijn dezelfde afspraak.

Koppel terug naar de casus: de twee teams bovenin zijn Mechatronica en Drone engineering, het
vraagteken ertussen is het blok dat niet in het ronde vak past, en de grens onderin is waar
Sinead vandaan komt.

Kernzin: dit is wat OKx doet. Een keer vastleggen hoe die uitwisseling gaat.
-->
---

<!-- ECOSYSTEEM -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<div class="fill">

# Van één afspraak naar een ecosysteem

<div class="np-pipeline" style="margin-top:0.3rem;align-items:stretch;"><div class="np-step" style="flex:1;border-top:4px solid var(--np-blue);border-radius:0;"><span style="font-size:1.6rem;display:flex;justify-content:center;color:var(--np-blue);"><carbon-document /></span><strong style="font-size:0.9rem;">Dezelfde beschrijving</strong><small>Wat, wanneer, wie, behaald</small></div><div class="np-arrow">&#8594;</div><div class="np-step" style="flex:1;border-top:4px solid var(--np-orange);border-radius:0;"><span style="font-size:1.6rem;display:flex;justify-content:center;color:var(--np-orange);"><carbon-network-3 /></span><strong style="font-size:0.9rem;">Systemen begrijpen elkaar</strong><small>Binnen en tussen scholen</small></div><div class="np-arrow">&#8594;</div><div class="np-step" style="flex:1;border-top:4px solid var(--np-green);border-radius:0;"><span style="font-size:1.6rem;display:flex;justify-content:center;color:var(--np-green);"><carbon-flow /></span><strong style="font-size:0.9rem;">Vraag en aanbod bewegen mee</strong><small>Per instelling, per regio</small></div></div>
<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:0.5rem;margin-top:0.55rem;"><div v-click="1" style="background:#fff;border:1px solid var(--np-light-gray);border-top:4px solid var(--np-blue);padding:0.55rem 0.7rem;display:flex;gap:0.5rem;align-items:flex-start;"><span style="font-size:1.5rem;display:flex;color:var(--np-blue);flex:none;"><carbon-compare /></span><div><div style="font-weight:700;font-size:0.88rem;color:var(--np-ink);">Overlap zichtbaar</div><div style="font-size:0.76rem;color:var(--np-dark-gray);">Samen organiseren</div></div></div><div v-click="1" style="background:#fff;border:1px solid var(--np-light-gray);border-top:4px solid var(--np-green);padding:0.55rem 0.7rem;display:flex;gap:0.5rem;align-items:flex-start;"><span style="font-size:1.5rem;display:flex;color:var(--np-green);flex:none;"><carbon-idea /></span><div><div style="font-weight:700;font-size:0.88rem;color:var(--np-ink);">Systeem stelt voor</div><div style="font-size:0.76rem;color:var(--np-dark-gray);">Minder handwerk</div></div></div><div v-click="1" style="background:#fff;border:1px solid var(--np-light-gray);border-top:4px solid var(--np-orange);padding:0.55rem 0.7rem;display:flex;gap:0.5rem;align-items:flex-start;"><span style="font-size:1.5rem;display:flex;color:var(--np-orange);flex:none;"><carbon-badge /></span><div><div style="font-weight:700;font-size:0.88rem;color:var(--np-ink);">Bewijs leesbaar</div><div style="font-size:0.76rem;color:var(--np-dark-gray);">Instromen en stapelen</div></div></div><div v-click="1" style="background:#fff;border:1px solid var(--np-light-gray);border-top:4px solid #C9A400;padding:0.55rem 0.7rem;display:flex;gap:0.5rem;align-items:flex-start;"><span style="font-size:1.5rem;display:flex;color:#C9A400;flex:none;"><carbon-partnership /></span><div><div style="font-weight:700;font-size:0.88rem;color:var(--np-ink);">Aanbod deelbaar</div><div style="font-size:0.76rem;color:var(--np-dark-gray);">Tussen teams en scholen</div></div></div></div>
<div v-click="2" style="margin-top:0.5rem;padding:0.55rem 1rem;background:var(--np-ink);color:#fff;font-weight:600;font-size:0.92rem;text-align:center;">OKx legt de afspraak vast; de systemen blijven van instelling en leverancier</div>

</div>

<!--
Wat de afspraak mogelijk maakt, in drie stappen.

1. Dezelfde beschrijving: elk team en elke instelling legt het wat, wanneer, wie en behaald op
   dezelfde manier vast. Dat zijn de vier lagen uit de reisslides.
2. Systemen begrijpen elkaar: binnen een instelling, en daarna tussen instellingen.
3. Vraag en aanbod bewegen mee: een ecosysteem dat flexibel kan omspringen met vraag en aanbod,
   per instelling en per regio.

Klik 1: wat dat oplevert, en voor wie uit de casus.
- Overlap wordt zichtbaar: Mechatronica en Drone engineering kunnen samen organiseren wat gelijk
  is. Raakt het thema krimp.
- Het systeem stelt voor: de planner hoeft niet met de hand te vergelijken en in te passen. Raakt
  docenttijd.
- Bewijs is leesbaar: Sinead kan laten zien wat zij al kan, en Kyra's resultaat telt mee. Raakt
  systemen rond diploma's.
- Aanbod is te delen: tussen teams en scholen, en mee te bewegen met de arbeidsmarkt.

Klik 2: de afbakening. OKx bouwt geen centrale voorziening; het legt vast hoe de uitwisseling
gaat. De applicatie is van de leverancier, het onderwijs van de instelling.

Dit is een streefbeeld. Inschatting van de maker, te overrulen: de README zegt dat OKx vastlegt
hoe de uitwisseling gaat "zodat het onderwijsaanbod overzichtelijk wordt en de onderwijslogistiek
haalbaar en betaalbaar blijft". De vier opbrengsten zijn daaruit en uit de casus afgeleid, en
"het systeem stelt voor" is een ambitie van de spreker, geen toezegging van het project.
-->
---

<!-- DIVIDER REALISATIE -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide14.PNG);"></div>

<div class="flex items-center justify-center h-full">
  <div style="text-align: center;">
    <p class="eyebrow" style="color: rgba(255,255,255,0.85);">Deel 3</p>
    <h1 style="color: #FFFFFF !important; font-size: 2.8rem;">Hoe realiseert OKx dit doel?</h1>
  </div>
</div>

<!--
Van het waarom naar het hoe. Vanaf hier gaat het over de opdracht van de spreker.
-->
---

<!-- VRAAG: PROBLEEM OPLOSSEN -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<div class="fill">

# Hoe los je een groot probleem op?

<div style="display:flex;align-items:center;gap:1rem;background:#fff;border:1px solid var(--np-light-gray);border-left:5px solid var(--np-blue);padding:1.2rem 1.4rem;margin-top:1rem;"><svg width="56" height="56" viewBox="0 0 44 44" style="flex:none;"><circle cx="22" cy="22" r="21" fill="#7A97F2"/><path d="M16 17 a6 6 0 1 1 9 5 c-2 1.5 -3 2.5 -3 5" fill="none" stroke="#fff" stroke-width="3.2" stroke-linecap="round"/><circle cx="22" cy="33" r="2.1" fill="#fff"/></svg><div><div class="eyebrow" style="margin:0;">Vraag aan de zaal</div><div style="font-size:1.25rem;font-weight:600;color:var(--np-ink);line-height:1.4;">Wat moet je weten voordat je gaat bouwen?</div></div></div>

</div>

<!--
Stel de vraag open, los van OKx. Er is een oplossing nodig en die moet ontwikkeld worden: waar
begin je?

Verzamel een paar antwoorden uit de zaal en de chat. Verwacht: wat het probleem precies is, wie
het heeft, wat het mag kosten, wie het gaat maken.

Brug naar de volgende slide: zo zie ik het zelf.
-->
---

<!-- PROBLEEM OPLOSSEN -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<div class="fill">

# Zo zie ik het: van probleem naar oplossing

<div style="display:flex;flex-direction:column;gap:0.1rem;margin-top:0.15rem;"><div style="display:flex;align-items:stretch;gap:0.2rem;"><div style="flex:1;min-width:0;background:#fff;border:1px solid var(--np-light-gray);border-top:4px solid #3D68EC;padding:0.38rem 0.3rem;display:flex;flex-direction:column;align-items:center;text-align:center;gap:0.05rem;"><div style="display:flex;align-items:center;gap:0.3rem;"><span style="width:1.15rem;height:1.15rem;border-radius:50%;background:#3D68EC;color:#fff;font-size:0.64rem;font-weight:700;display:flex;align-items:center;justify-content:center;">1</span><span style="font-size:1.3rem;display:flex;color:#3D68EC;"><carbon-help /></span></div><div style="font-weight:700;font-size:0.8rem;color:var(--np-ink);">Probleem</div><div style="font-size:0.7rem;color:var(--np-dark-gray);line-height:1.25;">Wat, voor wie, waarom</div><div v-click="1" style="margin-top:0.12rem;font-size:0.68rem;font-weight:600;color:var(--np-orange);line-height:1.25;">Overlap blijft onzichtbaar</div></div><div style="display:flex;align-items:center;color:var(--np-orange);font-size:1.05rem;"><carbon-arrows-horizontal /></div><div style="flex:1;min-width:0;background:#fff;border:1px solid var(--np-light-gray);border-top:4px solid #3D68EC;padding:0.38rem 0.3rem;display:flex;flex-direction:column;align-items:center;text-align:center;gap:0.05rem;"><div style="display:flex;align-items:center;gap:0.3rem;"><span style="width:1.15rem;height:1.15rem;border-radius:50%;background:#3D68EC;color:#fff;font-size:0.64rem;font-weight:700;display:flex;align-items:center;justify-content:center;">2</span><span style="font-size:1.3rem;display:flex;color:#3D68EC;"><carbon-user-favorite /></span></div><div style="font-weight:700;font-size:0.8rem;color:var(--np-ink);">User story</div><div style="font-size:0.7rem;color:var(--np-dark-gray);line-height:1.25;">De gewenste oplossing</div><div v-click="1" style="margin-top:0.12rem;font-size:0.68rem;font-weight:600;color:var(--np-orange);line-height:1.25;">Planner wil overlap zien</div></div><div style="display:flex;align-items:center;color:var(--np-orange);font-size:1.05rem;"><carbon-arrows-horizontal /></div><div style="flex:1;min-width:0;background:#fff;border:1px solid var(--np-light-gray);border-top:4px solid #3D68EC;padding:0.38rem 0.3rem;display:flex;flex-direction:column;align-items:center;text-align:center;gap:0.05rem;"><div style="display:flex;align-items:center;gap:0.3rem;"><span style="width:1.15rem;height:1.15rem;border-radius:50%;background:#3D68EC;color:#fff;font-size:0.64rem;font-weight:700;display:flex;align-items:center;justify-content:center;">3</span><span style="font-size:1.3rem;display:flex;color:#3D68EC;"><carbon-list-checked /></span></div><div style="font-weight:700;font-size:0.8rem;color:var(--np-ink);">Acceptatiecriteria</div><div style="font-size:0.7rem;color:var(--np-dark-gray);line-height:1.25;">Waaraan de oplossing voldoet</div><div v-click="1" style="margin-top:0.12rem;font-size:0.68rem;font-weight:600;color:var(--np-orange);line-height:1.25;">Zichtbaar zonder handwerk</div></div><div style="display:flex;align-items:center;color:var(--np-orange);font-size:1.05rem;"><carbon-arrows-horizontal /></div><div style="flex:1;min-width:0;background:#fff;border:1px solid var(--np-light-gray);border-top:4px solid #3D68EC;padding:0.38rem 0.3rem;display:flex;flex-direction:column;align-items:center;text-align:center;gap:0.05rem;"><div style="display:flex;align-items:center;gap:0.3rem;"><span style="width:1.15rem;height:1.15rem;border-radius:50%;background:#3D68EC;color:#fff;font-size:0.64rem;font-weight:700;display:flex;align-items:center;justify-content:center;">4</span><span style="font-size:1.3rem;display:flex;color:#3D68EC;"><carbon-document /></span></div><div style="font-weight:700;font-size:0.8rem;color:var(--np-ink);">Requirements</div><div style="font-size:0.7rem;color:var(--np-dark-gray);line-height:1.25;">Wat de oplossing moet kunnen</div><div v-click="1" style="margin-top:0.12rem;font-size:0.68rem;font-weight:600;color:var(--np-orange);line-height:1.25;">Onderwijs eenduidig beschrijven</div></div></div><div style="display:grid;grid-template-columns:1fr auto 1fr;align-items:center;gap:1rem;padding:0.1rem 6%;"><div style="display:flex;align-items:center;justify-content:space-between;gap:0.8rem;"><div style="display:flex;align-items:center;gap:0.3rem;font-size:0.72rem;font-weight:700;color:var(--np-orange);"><span style="display:flex;color:var(--np-orange);font-size:1.25rem;"><carbon-arrows-vertical /></span>volgende ronde</div><span style="display:flex;align-items:center;gap:0.3rem;font-size:0.76rem;font-weight:700;color:var(--np-ink);white-space:nowrap;"><span style="display:inline-block;width:0.75rem;height:0.75rem;border-radius:3px;background:#3D68EC;"></span>Onderzoeksfase</span></div><span style="display:flex;color:var(--np-orange);font-size:2.8rem;"><carbon-renew /></span><div style="display:flex;align-items:center;justify-content:space-between;gap:0.8rem;"><span style="display:flex;align-items:center;gap:0.3rem;font-size:0.76rem;font-weight:700;color:var(--np-ink);white-space:nowrap;"><span style="display:inline-block;width:0.75rem;height:0.75rem;border-radius:3px;background:#00AF81;"></span>Ontwerpfase</span><span style="display:flex;align-items:center;gap:0.3rem;font-size:0.76rem;font-weight:700;color:var(--np-ink);white-space:nowrap;"><span style="display:inline-block;width:0.75rem;height:0.75rem;border-radius:3px;background:#DD784B;"></span>Realisatiefase</span><span style="display:flex;color:var(--np-orange);font-size:1.25rem;"><carbon-arrows-vertical /></span></div></div><div style="display:flex;align-items:stretch;gap:0.2rem;"><div style="flex:1;min-width:0;background:#fff;border:1px solid var(--np-light-gray);border-top:4px solid #DD784B;padding:0.38rem 0.3rem;display:flex;flex-direction:column;align-items:center;text-align:center;gap:0.05rem;"><div style="display:flex;align-items:center;gap:0.3rem;"><span style="width:1.15rem;height:1.15rem;border-radius:50%;background:#DD784B;color:#fff;font-size:0.64rem;font-weight:700;display:flex;align-items:center;justify-content:center;">9</span><span style="font-size:1.3rem;display:flex;color:#DD784B;"><carbon-locked /></span></div><div style="font-weight:700;font-size:0.8rem;color:var(--np-ink);">Borgen</div><div style="font-size:0.7rem;color:var(--np-dark-gray);line-height:1.25;">Blijft de oplossing werken?</div><div v-click="1" style="margin-top:0.12rem;font-size:0.68rem;font-weight:600;color:var(--np-orange);line-height:1.25;">Opname in MORA</div></div><div style="display:flex;align-items:center;color:var(--np-orange);font-size:1.05rem;"><carbon-arrows-horizontal /></div><div style="flex:1;min-width:0;background:#fff;border:1px solid var(--np-light-gray);border-top:4px solid #DD784B;padding:0.38rem 0.3rem;display:flex;flex-direction:column;align-items:center;text-align:center;gap:0.05rem;"><div style="display:flex;align-items:center;gap:0.3rem;"><span style="width:1.15rem;height:1.15rem;border-radius:50%;background:#DD784B;color:#fff;font-size:0.64rem;font-weight:700;display:flex;align-items:center;justify-content:center;">8</span><span style="font-size:1.3rem;display:flex;color:#DD784B;"><carbon-checkmark-outline /></span></div><div style="font-weight:700;font-size:0.8rem;color:var(--np-ink);">Testen</div><div style="font-size:0.7rem;color:var(--np-dark-gray);line-height:1.25;">Werkt de oplossing?</div><div v-click="1" style="margin-top:0.12rem;font-size:0.68rem;font-weight:600;color:var(--np-orange);line-height:1.25;">Jochem door het model</div></div><div style="display:flex;align-items:center;color:var(--np-orange);font-size:1.05rem;"><carbon-arrows-horizontal /></div><div style="flex:1;min-width:0;background:#fff;border:1px solid var(--np-light-gray);border-top:4px solid #DD784B;padding:0.38rem 0.3rem;display:flex;flex-direction:column;align-items:center;text-align:center;gap:0.05rem;"><div style="display:flex;align-items:center;gap:0.3rem;"><span style="width:1.15rem;height:1.15rem;border-radius:50%;background:#DD784B;color:#fff;font-size:0.64rem;font-weight:700;display:flex;align-items:center;justify-content:center;">7</span><span style="font-size:1.3rem;display:flex;color:#DD784B;"><carbon-build-tool /></span></div><div style="font-weight:700;font-size:0.8rem;color:var(--np-ink);">Uitvoeren</div><div style="font-size:0.7rem;color:var(--np-dark-gray);line-height:1.25;">De producten maken</div><div v-click="1" style="margin-top:0.12rem;font-size:0.68rem;font-weight:600;color:var(--np-orange);line-height:1.25;">Specificaties schrijven, met agents</div></div><div style="display:flex;align-items:center;color:var(--np-orange);font-size:1.05rem;"><carbon-arrows-horizontal /></div><div style="flex:1;min-width:0;background:#fff;border:1px solid var(--np-light-gray);border-top:4px solid #00AF81;padding:0.38rem 0.3rem;display:flex;flex-direction:column;align-items:center;text-align:center;gap:0.05rem;"><div style="display:flex;align-items:center;gap:0.3rem;"><span style="width:1.15rem;height:1.15rem;border-radius:50%;background:#00AF81;color:#fff;font-size:0.64rem;font-weight:700;display:flex;align-items:center;justify-content:center;">6</span><span style="font-size:1.3rem;display:flex;color:#00AF81;"><carbon-map /></span></div><div style="font-weight:700;font-size:0.8rem;color:var(--np-ink);">Implementatieplan</div><div style="font-size:0.7rem;color:var(--np-dark-gray);line-height:1.25;">Wie bouwt wat, wanneer</div><div v-click="1" style="margin-top:0.12rem;font-size:0.68rem;font-weight:600;color:var(--np-orange);line-height:1.25;">Eerst leerroute 1</div></div><div style="display:flex;align-items:center;color:var(--np-orange);font-size:1.05rem;"><carbon-arrows-horizontal /></div><div style="flex:1;min-width:0;background:#fff;border:1px solid var(--np-light-gray);border-top:4px solid #00AF81;padding:0.38rem 0.3rem;display:flex;flex-direction:column;align-items:center;text-align:center;gap:0.05rem;"><div style="display:flex;align-items:center;gap:0.3rem;"><span style="width:1.15rem;height:1.15rem;border-radius:50%;background:#00AF81;color:#fff;font-size:0.64rem;font-weight:700;display:flex;align-items:center;justify-content:center;">5</span><span style="font-size:1.3rem;display:flex;color:#00AF81;"><carbon-assembly-cluster /></span></div><div style="font-weight:700;font-size:0.8rem;color:var(--np-ink);">Producten</div><div style="font-size:0.7rem;color:var(--np-dark-gray);line-height:1.25;">Met hun afhankelijkheden</div><div v-click="1" style="margin-top:0.12rem;font-size:0.68rem;font-weight:600;color:var(--np-orange);line-height:1.25;">Informatiemodel, koppelvlakspecificatie</div></div></div></div>
<div v-click="2" style="display:flex;align-items:center;gap:0.9rem;margin-top:0.3rem;background:#fff;border:1px solid var(--np-light-gray);border-left:5px solid var(--np-ink);padding:0.38rem 0.9rem;"><div style="font-weight:700;font-size:0.86rem;color:var(--np-ink);">Dan pas te schatten</div><div style="display:flex;align-items:center;gap:0.35rem;font-size:0.8rem;font-weight:600;color:var(--np-ink);white-space:nowrap;"><span style="font-size:1.2rem;display:flex;color:var(--np-ink);"><carbon-user-multiple /></span>Expertise</div><div style="display:flex;align-items:center;gap:0.35rem;font-size:0.8rem;font-weight:600;color:var(--np-ink);white-space:nowrap;"><span style="font-size:1.2rem;display:flex;color:var(--np-ink);"><carbon-time /></span>Tijd</div><div style="display:flex;align-items:center;gap:0.35rem;font-size:0.8rem;font-weight:600;color:var(--np-ink);white-space:nowrap;"><span style="font-size:1.2rem;display:flex;color:var(--np-ink);"><carbon-currency-euro /></span>Budget</div><div class="np-arrow" style="font-size:1rem;">&#8594;</div><div style="display:flex;align-items:center;gap:0.35rem;font-size:0.8rem;font-weight:600;color:var(--np-ink);white-space:nowrap;"><span style="font-size:1.2rem;display:flex;color:var(--np-orange);"><carbon-flow /></span>Een serie projecten</div></div>

</div>

<!--
Hoe de spreker het ziet. Lees de ring met de klok mee: bovenaan van links naar rechts, onderaan
terug. Drie fasen, in drie kleuren.

Onderzoeksfase, blauw:
1. Het probleem: wat is het, voor wie, en waarom.
2. De gewenste oplossing, als user story.
3. Waaraan de oplossing moet voldoen: de acceptatiecriteria.
4. Wat de oplossing moet kunnen: requirements engineering.

Ontwerpfase, groen:
5. Welke producten de oplossing bevat, en hoe die van elkaar afhangen.
6. Een implementatieplan: wie bouwt wat, en wanneer.

Realisatiefase, oranje:
7. Uitvoeren: de producten daadwerkelijk maken.
8. Testen of de oplossing werkt.
9. Zorgen dat de oplossing blijft werken: borgen.

De dubbele pijlen: tussen elke twee stappen kan het terug. Een test die faalt stuurt terug naar
het uitvoeren of het plan, een requirement dat niet te bouwen blijkt naar de criteria. En na
borgen begint de volgende ronde bij een nieuw probleem. Een cyclus van cycli.

Klik 1: per stap een voorbeeld uit OKx, in oranje.
1. Overlap tussen opleidingen blijft onzichtbaar, zoals bij Mechatronica en Drone engineering.
2. Als planner van een instelling wil ik zien welk onderwijs overlapt.
3. De overlap is zichtbaar zonder dat iemand met de hand hoeft te vergelijken.
4. Onderwijs is door elk team op dezelfde manier beschreven.
5. Het informatiemodel en de koppelvlakspecificatie, waarbij de tweede op de eerste leunt.
6. Eerst leerroute 1, daarna de volgende.
7. De specificaties schrijven, met agents in GitHub. Dat is de demo van straks.
8. Jochem stap voor stap door het informatiemodel.
9. Opname in MORA, de referentiearchitectuur van het mbo.

Klik 2: pas als dat allemaal bekend is, valt te schatten welke expertise nodig is, hoeveel tijd
het kost en welk budget erbij hoort. Dan kan er een serie projecten starten, opgehangen aan die
producten.

De voorbeelden bij stap 1 tot en met 4 zijn door de maker geformuleerd uit de casus van dit deck;
ze staan niet letterlijk zo in de requirementsboom.
-->
---

<!-- TRAP VAN ROLLEN -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<div class="fill">

# Groter probleem, meer lagen

<div style="position:relative;display:flex;align-items:flex-end;gap:0.4rem;margin-top:2rem;"><div style="position:absolute;left:0;top:-1.75rem;display:flex;align-items:center;gap:0.4rem;background:#3D68EC;color:#fff;font-weight:700;font-size:0.86rem;border-radius:999px;padding:0.2rem 0.9rem 0.2rem 0.35rem;"><svg width="22" height="22" viewBox="0 0 44 44" style="flex:none;"><circle cx="22" cy="22" r="20" fill="#fff"/><path d="M16 17 a6 6 0 1 1 9 5 c-2 1.5 -3 2.5 -3 5" fill="none" stroke="#3D68EC" stroke-width="3.6" stroke-linecap="round"/><circle cx="22" cy="33" r="2.4" fill="#3D68EC"/></svg>Waar zit OKx?</div><div style="flex:1;min-width:0;position:relative;height:7.35rem;background:#fff;border:1px solid var(--np-light-gray);border-top:5px solid #7A97F2;padding:0.4rem 0.35rem;display:flex;flex-direction:column;align-items:center;justify-content:flex-start;text-align:center;gap:0.1rem;"><svg viewBox="0 0 120 62" style="width:100%;max-width:150px;height:auto;display:block;"><line x1="60" y1="7" x2="60" y2="32" stroke="#F0C3AD" stroke-width="1.5"/><rect x="56.0" y="3.0" width="8" height="8" rx="1.5" fill="#DD784B"/><circle cx="60" cy="36" r="6" fill="#9AA3AF"/></svg><div style="font-weight:700;font-size:0.82rem;color:var(--np-ink);line-height:1.2;">Programmeur</div><div style="font-size:0.72rem;color:var(--np-dark-gray);line-height:1.25;">Een knop werkt niet</div></div><div v-click="1" style="flex:1;min-width:0;position:relative;height:8.70rem;background:#fff;border:1px solid var(--np-light-gray);border-top:5px solid #3D68EC;padding:0.4rem 0.35rem;display:flex;flex-direction:column;align-items:center;justify-content:flex-start;text-align:center;gap:0.1rem;"><svg viewBox="0 0 120 62" style="width:100%;max-width:150px;height:auto;display:block;"><line x1="48" y1="7" x2="60" y2="32" stroke="#F0C3AD" stroke-width="1.5"/><line x1="72" y1="7" x2="60" y2="32" stroke="#F0C3AD" stroke-width="1.5"/><rect x="44" y="3" width="8" height="8" rx="1.5" fill="#DD784B"/><rect x="68" y="3" width="8" height="8" rx="1.5" fill="#DD784B"/><circle cx="60" cy="36" r="7" fill="#9AA3AF"/></svg><div style="font-weight:700;font-size:0.82rem;color:var(--np-ink);line-height:1.2;">Software engineer</div><div style="font-size:0.72rem;color:var(--np-dark-gray);line-height:1.25;">Een app die onderwijsontwerp beschrijft</div></div><div v-click="2" style="flex:1;min-width:0;position:relative;height:10.05rem;background:#fff;border:1px solid var(--np-light-gray);border-top:5px solid #00AF81;padding:0.4rem 0.35rem;display:flex;flex-direction:column;align-items:center;justify-content:flex-start;text-align:center;gap:0.1rem;"><svg viewBox="0 0 120 62" style="width:100%;max-width:150px;height:auto;display:block;"><line x1="40" y1="7" x2="60" y2="30" stroke="#F0C3AD" stroke-width="1.5"/><line x1="60" y1="7" x2="60" y2="30" stroke="#F0C3AD" stroke-width="1.5"/><line x1="80" y1="7" x2="60" y2="30" stroke="#F0C3AD" stroke-width="1.5"/><rect x="36.0" y="3.0" width="8" height="8" rx="1.5" fill="#DD784B"/><rect x="56.0" y="3.0" width="8" height="8" rx="1.5" fill="#DD784B"/><rect x="76.0" y="3.0" width="8" height="8" rx="1.5" fill="#DD784B"/><line x1="60" y1="30" x2="36" y2="52" stroke="#C9CED6" stroke-width="1.5"/><line x1="60" y1="30" x2="60" y2="52" stroke="#C9CED6" stroke-width="1.5"/><line x1="60" y1="30" x2="84" y2="52" stroke="#C9CED6" stroke-width="1.5"/><circle cx="60" cy="30" r="6" fill="#1F2937"/><circle cx="36" cy="52" r="5" fill="#9AA3AF"/><circle cx="60" cy="52" r="5" fill="#9AA3AF"/><circle cx="84" cy="52" r="5" fill="#9AA3AF"/></svg><div style="font-weight:700;font-size:0.82rem;color:var(--np-ink);line-height:1.2;">Architect met team</div><div style="font-size:0.72rem;color:var(--np-dark-gray);line-height:1.25;">Een catalogus voor ontwerp en planning</div></div><div v-click="3" style="flex:1;min-width:0;position:relative;height:11.40rem;background:#fff;border:1px solid var(--np-light-gray);border-top:5px solid #C9A400;padding:0.4rem 0.35rem;display:flex;flex-direction:column;align-items:center;justify-content:flex-start;text-align:center;gap:0.1rem;"><svg viewBox="0 0 120 62" style="width:100%;max-width:150px;height:auto;display:block;"><line x1="20" y1="7" x2="26" y2="30" stroke="#F0C3AD" stroke-width="1.5"/><line x1="40" y1="7" x2="26" y2="30" stroke="#F0C3AD" stroke-width="1.5"/><line x1="60" y1="7" x2="60" y2="30" stroke="#F0C3AD" stroke-width="1.5"/><line x1="80" y1="7" x2="94" y2="30" stroke="#F0C3AD" stroke-width="1.5"/><line x1="100" y1="7" x2="94" y2="30" stroke="#F0C3AD" stroke-width="1.5"/><rect x="16.0" y="3.0" width="8" height="8" rx="1.5" fill="#DD784B"/><rect x="36.0" y="3.0" width="8" height="8" rx="1.5" fill="#DD784B"/><rect x="56.0" y="3.0" width="8" height="8" rx="1.5" fill="#DD784B"/><rect x="76.0" y="3.0" width="8" height="8" rx="1.5" fill="#DD784B"/><rect x="96.0" y="3.0" width="8" height="8" rx="1.5" fill="#DD784B"/><line x1="26" y1="30" x2="94" y2="30" stroke="#C9CED6" stroke-width="1.5"/><line x1="26" y1="30" x2="17" y2="52" stroke="#C9CED6" stroke-width="1.5"/><line x1="26" y1="30" x2="35" y2="52" stroke="#C9CED6" stroke-width="1.5"/><line x1="60" y1="30" x2="51" y2="52" stroke="#C9CED6" stroke-width="1.5"/><line x1="60" y1="30" x2="69" y2="52" stroke="#C9CED6" stroke-width="1.5"/><line x1="94" y1="30" x2="85" y2="52" stroke="#C9CED6" stroke-width="1.5"/><line x1="94" y1="30" x2="103" y2="52" stroke="#C9CED6" stroke-width="1.5"/><circle cx="26" cy="30" r="6" fill="#1F2937"/><circle cx="17" cy="52" r="4.5" fill="#9AA3AF"/><circle cx="35" cy="52" r="4.5" fill="#9AA3AF"/><circle cx="60" cy="30" r="6" fill="#1F2937"/><circle cx="51" cy="52" r="4.5" fill="#9AA3AF"/><circle cx="69" cy="52" r="4.5" fill="#9AA3AF"/><circle cx="94" cy="30" r="6" fill="#1F2937"/><circle cx="85" cy="52" r="4.5" fill="#9AA3AF"/><circle cx="103" cy="52" r="4.5" fill="#9AA3AF"/></svg><div style="font-weight:700;font-size:0.82rem;color:var(--np-ink);line-height:1.2;">Team van architecten</div><div style="font-size:0.72rem;color:var(--np-dark-gray);line-height:1.25;">Alle applicaties van een instelling</div></div><div v-click="4" style="flex:1;min-width:0;position:relative;height:12.75rem;background:#fff;border:1px solid var(--np-light-gray);border-top:5px solid #DD784B;padding:0.4rem 0.35rem;display:flex;flex-direction:column;align-items:center;justify-content:flex-start;text-align:center;gap:0.1rem;"><div v-click="5" style="position:absolute;top:-1.55rem;left:50%;transform:translateX(-50%);background:#3D68EC;color:#fff;font-weight:700;font-size:0.82rem;border-radius:999px;padding:0.15rem 0.9rem;white-space:nowrap;">Hier</div><svg viewBox="0 0 120 62" style="width:100%;max-width:150px;height:auto;display:block;"><line x1="12" y1="6" x2="22" y2="31" stroke="#F0C3AD" stroke-width="1.5"/><line x1="24" y1="6" x2="22" y2="31" stroke="#F0C3AD" stroke-width="1.5"/><line x1="36" y1="6" x2="22" y2="31" stroke="#F0C3AD" stroke-width="1.5"/><line x1="48" y1="6" x2="60" y2="31" stroke="#F0C3AD" stroke-width="1.5"/><line x1="60" y1="6" x2="60" y2="31" stroke="#F0C3AD" stroke-width="1.5"/><line x1="72" y1="6" x2="60" y2="31" stroke="#F0C3AD" stroke-width="1.5"/><line x1="84" y1="6" x2="98" y2="31" stroke="#F0C3AD" stroke-width="1.5"/><line x1="96" y1="6" x2="98" y2="31" stroke="#F0C3AD" stroke-width="1.5"/><line x1="108" y1="6" x2="98" y2="31" stroke="#F0C3AD" stroke-width="1.5"/><rect x="8.5" y="2.5" width="7" height="7" rx="1.5" fill="#DD784B"/><rect x="20.5" y="2.5" width="7" height="7" rx="1.5" fill="#DD784B"/><rect x="32.5" y="2.5" width="7" height="7" rx="1.5" fill="#DD784B"/><rect x="44.5" y="2.5" width="7" height="7" rx="1.5" fill="#DD784B"/><rect x="56.5" y="2.5" width="7" height="7" rx="1.5" fill="#DD784B"/><rect x="68.5" y="2.5" width="7" height="7" rx="1.5" fill="#DD784B"/><rect x="80.5" y="2.5" width="7" height="7" rx="1.5" fill="#DD784B"/><rect x="92.5" y="2.5" width="7" height="7" rx="1.5" fill="#DD784B"/><rect x="104.5" y="2.5" width="7" height="7" rx="1.5" fill="#DD784B"/><path d="M 22 26 V 21 H 98 V 26" fill="none" stroke="#1F2937" stroke-width="1.5" stroke-dasharray="3 3"/><line x1="13" y1="31" x2="31" y2="31" stroke="#C9CED6" stroke-width="1.5"/><line x1="13" y1="31" x2="13" y2="54" stroke="#C9CED6" stroke-width="1.5"/><line x1="22" y1="31" x2="22" y2="54" stroke="#C9CED6" stroke-width="1.5"/><line x1="31" y1="31" x2="31" y2="54" stroke="#C9CED6" stroke-width="1.5"/><circle cx="13" cy="31" r="4.2" fill="#1F2937"/><circle cx="22" cy="31" r="4.2" fill="#1F2937"/><circle cx="31" cy="31" r="4.2" fill="#1F2937"/><circle cx="13" cy="45" r="3.2" fill="#9AA3AF"/><circle cx="13" cy="55" r="3.2" fill="#9AA3AF"/><circle cx="22" cy="45" r="3.2" fill="#9AA3AF"/><circle cx="22" cy="55" r="3.2" fill="#9AA3AF"/><circle cx="31" cy="45" r="3.2" fill="#9AA3AF"/><circle cx="31" cy="55" r="3.2" fill="#9AA3AF"/><line x1="51" y1="31" x2="69" y2="31" stroke="#C9CED6" stroke-width="1.5"/><line x1="51" y1="31" x2="51" y2="54" stroke="#C9CED6" stroke-width="1.5"/><line x1="60" y1="31" x2="60" y2="54" stroke="#C9CED6" stroke-width="1.5"/><line x1="69" y1="31" x2="69" y2="54" stroke="#C9CED6" stroke-width="1.5"/><circle cx="51" cy="31" r="4.2" fill="#1F2937"/><circle cx="60" cy="31" r="4.2" fill="#1F2937"/><circle cx="69" cy="31" r="4.2" fill="#1F2937"/><circle cx="51" cy="45" r="3.2" fill="#9AA3AF"/><circle cx="51" cy="55" r="3.2" fill="#9AA3AF"/><circle cx="60" cy="45" r="3.2" fill="#9AA3AF"/><circle cx="60" cy="55" r="3.2" fill="#9AA3AF"/><circle cx="69" cy="45" r="3.2" fill="#9AA3AF"/><circle cx="69" cy="55" r="3.2" fill="#9AA3AF"/><line x1="89" y1="31" x2="107" y2="31" stroke="#C9CED6" stroke-width="1.5"/><line x1="89" y1="31" x2="89" y2="54" stroke="#C9CED6" stroke-width="1.5"/><line x1="98" y1="31" x2="98" y2="54" stroke="#C9CED6" stroke-width="1.5"/><line x1="107" y1="31" x2="107" y2="54" stroke="#C9CED6" stroke-width="1.5"/><circle cx="89" cy="31" r="4.2" fill="#1F2937"/><circle cx="98" cy="31" r="4.2" fill="#1F2937"/><circle cx="107" cy="31" r="4.2" fill="#1F2937"/><circle cx="89" cy="45" r="3.2" fill="#9AA3AF"/><circle cx="89" cy="55" r="3.2" fill="#9AA3AF"/><circle cx="98" cy="45" r="3.2" fill="#9AA3AF"/><circle cx="98" cy="55" r="3.2" fill="#9AA3AF"/><circle cx="107" cy="45" r="3.2" fill="#9AA3AF"/><circle cx="107" cy="55" r="3.2" fill="#9AA3AF"/></svg><div style="font-weight:700;font-size:0.82rem;color:var(--np-ink);line-height:1.2;">Teams van architecten</div><div style="font-size:0.72rem;color:var(--np-dark-gray);line-height:1.25;">Ecosystemen die op elkaar aansluiten</div></div></div>
<div style="display:flex;align-items:center;gap:0.5rem;margin-top:0.3rem;font-size:0.74rem;font-weight:700;color:var(--np-dark-gray);"><span>Klein probleem</span><div style="flex:1;height:2px;background:#C9CED6;"></div><span style="display:flex;align-items:center;gap:0.25rem;"><span style="display:inline-block;width:0.6rem;height:0.6rem;border-radius:2px;background:#DD784B;"></span>belanghebbende</span><span style="display:flex;align-items:center;gap:0.25rem;"><span style="display:inline-block;width:0.6rem;height:0.6rem;border-radius:50%;background:#1F2937;"></span>architect</span><span style="display:flex;align-items:center;gap:0.25rem;"><span style="display:inline-block;width:0.6rem;height:0.6rem;border-radius:50%;background:#9AA3AF;"></span>engineer</span><div style="flex:1;height:2px;background:#C9CED6;"></div><span>Groot probleem, veel belanghebbenden</span></div>
<div v-click="6" style="display:flex;align-items:center;justify-content:center;gap:0.5rem;margin-top:0.4rem;padding:0.5rem 1rem;background:var(--np-ink);color:#fff;font-weight:600;font-size:0.92rem;text-align:center;"><span style="display:flex;font-size:1.2rem;"><carbon-renew /></span>Elke trede dezelfde ring</div>

</div>

<!--
De ring van de vorige slide geldt voor elk probleem, maar wie hem doorloopt hangt af van hoe groot
het probleem is. De vraag aan de zaal staat er vanaf het begin: waar zit OKx? De trap bouwt op,
een trede per klik, met per trede een voorbeeld uit het onderwijs en een klein organogram: donker
is een architect, grijs een engineer, en de oranje blokjes erboven zijn de belanghebbenden met
wie het team moet afstemmen. Die groeien mee: een engineer heeft een klant, een architect meestal
meerdere klanten en belanghebbenden, een team van architecten nog meer, en op de hoogste trede
is het een heel veld: instellingen, leveranciers, de beheerders van standaarden, het programma.

Trede 1, zonder klik: een klein probleem met een IT-oplossing. Een knop in een app werkt niet, een
bepaald bestand moet worden ingelezen. Dat geef je aan een programmeur, die het met een
belanghebbende afstemt: degene die het meldde.

Klik 1: groter en structureel. Bouw een app die een onderwijsontwerp beschrijft. Dat vraagt een
software engineer.

Klik 2: er zijn meerdere deeloplossingen, en iemand moet de samenhang bepalen. Maak een
onderwijscatalogus die onderwijsontwerp en planning verbindt. Dat is een architect, met een team
van engineers.

Klik 3: maak een werkend ecosysteem van applicaties waarmee een instelling regulier onderwijs kan
aanbieden. Een team van architecten, met teams van engineers.

Klik 4: zorg dat een heel ecosysteem van ecosystemen op elkaar te integreren is. Teams van
architecten, over organisaties heen. Een groot samenhangend probleem, met een groot veld van
belanghebbenden.

Laat de zaal nu antwoorden op de vraag. Klik 5: hier. Alle mbo-instellingen, hun leveranciers, en
de standaarden en referentiearchitecturen daarboven. De leesroute noemt zeven lagen van
overheidsbreed kader tot koppelingimplementatie; OKx werkt op laag zes en gebruikt alles wat
daarboven ligt.

Klik 6: op elke trede draait dezelfde ring van probleem tot borgen, alleen op een andere schaal.
Een cyclus van cycli. Dat is waarom de rol van de spreker zo breed is: van domeinarchitect tot
bouwer, omdat de lagen eronder en erboven nog niet waren ingevuld.

De vijf treden en de organogrammen zijn een vereenvoudiging van de spreker, geen indeling uit de
repositories.
-->
---

<!-- HOOFDPLAAT: EEN INSTELLING -->
<div style="position:absolute;inset:0;background:#fff;display:flex;flex-direction:column;padding:1rem 1.2rem;">
<div style="display:flex;align-items:center;gap:0.8rem;margin-bottom:0.5rem;"><h1 style="font-size:1.7rem;margin:0;">Eén instelling, alle applicaties</h1><span style="background:#C9A400;color:#fff;font-weight:700;font-size:0.8rem;border-radius:999px;padding:0.2rem 0.9rem;white-space:nowrap;">trede 4: team van architecten</span></div>
<div style="flex:1;min-height:0;border:5px solid #C9A400;padding:0.4rem;display:flex;align-items:center;justify-content:center;"><img src="/platen/hoofdplaat-informatiestromen-v1.7.2.svg" style="width:100%;height:100%;object-fit:contain;" /></div>
</div>

<!--
De vierde trede van de vorige slide, in het echt. Dit is de hoofdplaat informatiestromen, versie
1.7.2, getekend uit het ArchiMate-model: de applicatiecomponenten van een instelling en de
gegevens die tussen hen bewegen. Links de onderwijsontwikkeling, rechts de onderwijsuitvoering.
Elke pijl is een kandidaat voor een afspraak.

Het gele kader is de kleur van trede 4: alle applicaties van een instelling. Dit is al werk voor
een team van architecten.

Niet om te lezen. De boodschap is de dichtheid: dit is een school.

Brug naar de volgende slide: en dit is er een.

De plaat komt uit de README en de leesroute; het landschap bestaat al bij elke instelling, het is
geen voorziening die OKx bouwt.
-->
---

<!-- HOOFDPLAAT: EEN SECTOR -->
<div style="position:absolute;inset:0;background:#fff;display:flex;flex-direction:column;padding:1rem 1.2rem;">
<div style="display:flex;align-items:center;gap:0.8rem;margin-bottom:0.5rem;"><h1 style="font-size:1.7rem;margin:0;">Een sector, alle instellingen</h1><span style="background:#DD784B;color:#fff;font-weight:700;font-size:0.8rem;border-radius:999px;padding:0.2rem 0.9rem;white-space:nowrap;">trede 5: teams van architecten</span></div>
<div style="flex:1;min-height:0;position:relative;border:5px solid #DD784B;">
<svg viewBox="0 0 100 100" preserveAspectRatio="none" style="position:absolute;inset:0;width:100%;height:100%;"><line x1="16" y1="24" x2="50" y2="50" stroke="#DD784B" stroke-width="0.7"/><line x1="50" y1="15" x2="50" y2="50" stroke="#DD784B" stroke-width="0.7"/><line x1="84" y1="24" x2="50" y2="50" stroke="#DD784B" stroke-width="0.7"/><line x1="16" y1="76" x2="50" y2="50" stroke="#DD784B" stroke-width="0.7"/><line x1="50" y1="85" x2="50" y2="50" stroke="#DD784B" stroke-width="0.7"/><line x1="84" y1="76" x2="50" y2="50" stroke="#DD784B" stroke-width="0.7"/></svg>
<div style="position:absolute;left:16%;top:24%;width:23%;height:27%;transform:translate(-50%,-50%);border:4px solid #C9A400;background:#fff;overflow:hidden;"><img src="/platen/hoofdplaat-informatiestromen-v1.7.2.svg" style="width:100%;height:100%;object-fit:cover;display:block;" /></div><div style="position:absolute;left:50%;top:15%;width:23%;height:27%;transform:translate(-50%,-50%);border:4px solid #C9A400;background:#fff;overflow:hidden;"><img src="/platen/hoofdplaat-informatiestromen-v1.7.2.svg" style="width:100%;height:100%;object-fit:cover;display:block;" /></div><div style="position:absolute;left:84%;top:24%;width:23%;height:27%;transform:translate(-50%,-50%);border:4px solid #C9A400;background:#fff;overflow:hidden;"><img src="/platen/hoofdplaat-informatiestromen-v1.7.2.svg" style="width:100%;height:100%;object-fit:cover;display:block;" /></div><div style="position:absolute;left:16%;top:76%;width:23%;height:27%;transform:translate(-50%,-50%);border:4px solid #C9A400;background:#fff;overflow:hidden;"><img src="/platen/hoofdplaat-informatiestromen-v1.7.2.svg" style="width:100%;height:100%;object-fit:cover;display:block;" /></div><div style="position:absolute;left:50%;top:85%;width:23%;height:27%;transform:translate(-50%,-50%);border:4px solid #C9A400;background:#fff;overflow:hidden;"><img src="/platen/hoofdplaat-informatiestromen-v1.7.2.svg" style="width:100%;height:100%;object-fit:cover;display:block;" /></div><div style="position:absolute;left:84%;top:76%;width:23%;height:27%;transform:translate(-50%,-50%);border:4px solid #C9A400;background:#fff;overflow:hidden;"><img src="/platen/hoofdplaat-informatiestromen-v1.7.2.svg" style="width:100%;height:100%;object-fit:cover;display:block;" /></div>
<div style="position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:6.2rem;height:6.2rem;border-radius:50%;background:#DD784B;color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;outline:6px solid #fff;"><div style="font-weight:700;font-size:1.5rem;line-height:1;">OKx</div><div style="font-size:0.68rem;font-weight:600;margin-top:0.15rem;">één afspraak</div></div>
</div>
</div>

<!--
De vijfde trede. Elk geel vak is een instelling met haar eigen hoofdplaat: dezelfde soorten
applicaties, elk op haar eigen manier ingericht. Het oranje kader is de kleur van trede 5: een
ecosysteem van ecosystemen, met een groot veld van belanghebbenden.

In het midden staat OKx, als verbindende knoop. Dat is geen systeem waar het verkeer doorheen
gaat: OKx legt de afspraak vast waarmee de instellingen op elkaar aansluiten. De systemen blijven
van de instelling en de leverancier.

Dit verbindt twee eerdere slides: de trap van rollen (waar zit OKx?) en "van een afspraak naar een
ecosysteem". Hier zit OKx, en dit is het ecosysteem.

Zes instellingen is een illustratie; het mbo telt er tientallen, met hun leveranciers erbij.
Volgens de aannames in de repository begint OKx binnen een instelling en volgt de federatie
tussen instellingen gefaseerd (ADR 0008).

Zelf samengesteld uit de hoofdplaat 1.7.2; geen bestaande plaat.
-->
---

<!-- TOEN EN NU -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<div class="fill">

# Gestart als solution architect, augustus 2025

<div style="display:grid;grid-template-columns:1fr auto 1.25fr;gap:0.7rem;margin-top:0.3rem;align-items:stretch;"><div style="background:#fff;border:1px solid var(--np-light-gray);border-top:4px solid var(--np-orange);padding:0.6rem 0.9rem;"><div style="font-size:0.7rem;letter-spacing:0.08em;text-transform:uppercase;font-weight:700;color:var(--np-orange);">Toen</div><div style="font-size:0.98rem;font-weight:600;color:var(--np-ink);line-height:1.5;">Een omarmde ambitie</div><div style="font-size:0.98rem;font-weight:600;color:var(--np-ink);line-height:1.5;">Losse haakjes, nog geen overzicht</div></div><div class="np-arrow" style="display:flex;align-items:center;font-size:1.6rem;">&#8594;</div><div style="background:#fff;border:1px solid var(--np-light-gray);border-top:4px solid var(--np-green);padding:0.6rem 0.9rem;"><div style="font-size:0.7rem;letter-spacing:0.08em;text-transform:uppercase;font-weight:700;color:var(--np-green);">Nu</div><div style="font-size:0.98rem;font-weight:600;color:var(--np-ink);line-height:1.5;">Onderzoek voor het eerste deel</div><div style="font-size:0.98rem;font-weight:600;color:var(--np-ink);line-height:1.5;">Uitwerkingen die steeds stabieler worden</div></div></div>
<div v-click="1" style="margin-top:1.4rem;background:#F7F8FB;padding:0.9rem 0.6rem 0.5rem;"><div style="display:flex;align-items:flex-end;gap:0.1rem;"><div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;gap:0.2rem;"><div style="display:flex;align-items:center;height:3rem;"><div style="width:2.3rem;height:2.3rem;border-radius:50%;background:#3D68EC;color:#fff;display:flex;align-items:center;justify-content:center;font-size:1.25rem;"><carbon-help /></div></div><div style="font-size:0.68rem;font-weight:700;color:var(--np-ink);">1. Probleem</div></div><div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;gap:0.2rem;"><div style="display:flex;align-items:center;height:3rem;"><div style="width:2.3rem;height:2.3rem;border-radius:50%;background:#3D68EC;color:#fff;display:flex;align-items:center;justify-content:center;font-size:1.25rem;"><carbon-user-favorite /></div></div><div style="font-size:0.68rem;font-weight:700;color:var(--np-ink);">2. User story</div></div><div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;gap:0.2rem;"><div style="display:flex;align-items:center;height:3rem;"><div style="width:2.3rem;height:2.3rem;border-radius:50%;background:#3D68EC;color:#fff;display:flex;align-items:center;justify-content:center;font-size:1.25rem;"><carbon-list-checked /></div></div><div style="font-size:0.68rem;font-weight:700;color:var(--np-ink);">3. Criteria</div></div><div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;gap:0.2rem;"><div style="display:flex;align-items:center;height:3rem;"><div style="width:2.3rem;height:2.3rem;border-radius:50%;background:#3D68EC;color:#fff;display:flex;align-items:center;justify-content:center;font-size:1.25rem;"><carbon-document /></div></div><div style="font-size:0.68rem;font-weight:700;color:var(--np-ink);">4. Requirements</div></div><div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;gap:0.2rem;"><div style="display:flex;align-items:center;height:3rem;"><div style="position:relative;width:2.9rem;height:2.9rem;border-radius:50%;background:#00AF81;color:#fff;display:flex;align-items:center;justify-content:center;font-size:1.55rem;outline:4px solid #A8E0CC;"><carbon-assembly-cluster /><span style="position:absolute;top:-1.35rem;left:50%;transform:translateX(-50%);background:var(--np-ink);color:#fff;font-size:0.68rem;font-weight:700;border-radius:999px;padding:0.1rem 0.6rem;">nu</span></div></div><div style="font-size:0.68rem;font-weight:700;color:var(--np-ink);">5. Producten</div></div><div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;gap:0.2rem;"><div style="display:flex;align-items:center;height:3rem;"><div style="width:1.7rem;height:1.7rem;border-radius:50%;background:#fff;border:2px solid #00AF81;color:#00AF81;display:flex;align-items:center;justify-content:center;font-size:0.95rem;"><carbon-map /></div></div><div style="font-size:0.68rem;font-weight:700;color:var(--np-ink);">6. Plan</div></div><div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;gap:0.2rem;"><div style="display:flex;align-items:center;height:3rem;"><div style="width:1.7rem;height:1.7rem;border-radius:50%;background:#fff;border:2px solid #DD784B;color:#DD784B;display:flex;align-items:center;justify-content:center;font-size:0.95rem;"><carbon-build-tool /></div></div><div style="font-size:0.68rem;font-weight:700;color:var(--np-ink);">7. Uitvoeren</div></div><div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;gap:0.2rem;"><div style="display:flex;align-items:center;height:3rem;"><div style="width:2.3rem;height:2.3rem;border-radius:50%;background:#fff;border:2px dashed #C9CED6;color:#9AA3AF;display:flex;align-items:center;justify-content:center;font-size:1.25rem;"><carbon-checkmark-outline /></div></div><div style="font-size:0.68rem;font-weight:600;color:#9AA3AF;">8. Testen</div></div><div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;gap:0.2rem;"><div style="display:flex;align-items:center;height:3rem;"><div style="width:2.3rem;height:2.3rem;border-radius:50%;background:#fff;border:2px dashed #C9CED6;color:#9AA3AF;display:flex;align-items:center;justify-content:center;font-size:1.25rem;"><carbon-locked /></div></div><div style="font-size:0.68rem;font-weight:600;color:#9AA3AF;">9. Borgen</div></div></div><div style="display:flex;margin-top:0.35rem;"><div style="flex:4;border-top:3px solid #3D68EC;margin:0 0.5rem;padding-top:0.2rem;text-align:center;font-size:0.72rem;font-weight:700;color:#3D68EC;">eerste deel van de scope</div><div style="flex:1;"></div><div style="flex:2;border-top:3px solid #DD784B;margin:0 0.5rem;padding-top:0.2rem;text-align:center;font-size:0.72rem;font-weight:700;color:#DD784B;">in het klein gedaan</div><div style="flex:2;"></div></div></div>
<div v-click="2" style="margin-top:0.45rem;padding:0.6rem 1rem;background:var(--np-ink);color:#fff;font-weight:600;font-size:0.98rem;text-align:center;">Geleerd door te doen</div>

</div>

<!--
De persoonlijke slide. In augustus 2025 begonnen als solution architect. Wat hadden we toen, en
wat hebben we nu?

Toen: alles wat hiervoor is uitgelegd, bestond nog niet. Het was niet beschreven wat het probleem
was, wie het ervoer en waarvoor een oplossing nodig was. Er waren wel kleine haakjes, maar geen
overzicht. Een enorme klus. Het beeld: een aannemer die hoort "bouw maar een huis", zonder te
weten waar, voor wie, hoe groot en met welk budget.

Dus zijn we gewoon begonnen met dat onderzoek.

Klik 1: de negen stappen van de ring, als een lijn.
- Stap 1 tot en met 4 zijn onderzocht voor het eerste deel van de scope. Niet alles is
  beschreven: de rest van de scope volgt nog.
- We zijn nu in stap 5: de producten, in een complexe, gelaagde structuur.
- Stap 6 en 7, plan en uitvoeren, zijn klein getekend: die zijn al in het klein gedaan. Voor het
  eerste deel van de scope liggen er uitwerkingen, en die worden steeds stabieler.

Klik 2: geleerd door te doen. Dit was op deze scope binnen de sector nog niet eerder gedaan, dus
het team heeft het al doende geleerd.

Wat dit vroeg: richting geven zonder kader, en tegelijk dat kader zelf maken.

Te controleren door de spreker: "nog niet eerder gedaan binnen de sector" staat alleen in deze
notitie, niet op de slide. OKE deed eerder iets vergelijkbaars voor de examenketen; het verschil
is de scope.
-->
---

<!-- 8. HET PRODUCTOVERZICHT, plaat beeldvullend -->
<div style="position:absolute;inset:0;background:#fff;display:flex;align-items:center;justify-content:center;padding:0.4rem;"><img src="/platen/productoverzicht-concept.png" style="width:100%;height:100%;object-fit:contain;" /></div>

<!--
Stap 5 uitgewerkt: het volledige productoverzicht, met per product de status en de
afhankelijkheden. Vier lagen: het kader dat er lag (leerroutes, persona's, MORA), de
domeinarchitectuur (de gedeelde taal), de solutionarchitectuur (hoe systemen uitwisselen) en het
eindproduct waar een leverancier tegen kan bouwen. Niet om te lezen: om te laten zien hoeveel er
nodig is voordat een instelling een leerroute kan realiseren.
Dit is wat er moet liggen voor Jochem, en daarna voor Kyra en Sinead.

Werkversie: deze plaat is aangeleverd als afbeelding en staat nog niet in het platenmanifest.
-->

---

<!-- WAT LAG ER -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<div class="fill">

# Wat lag er bij de start?

<div style="position:relative;width:100%;height:19.5rem;margin-top:0.1rem;"><div style="position:absolute;left:0;right:0;top:-1.351%;height:16.216%;background:#EEF1F6;"></div><div style="position:absolute;left:0.6rem;top:6.757%;transform:translateY(-50%);font-weight:700;font-size:0.76rem;color:var(--np-ink);">Kader</div><div style="position:absolute;left:0;right:0;top:18.919%;height:16.216%;background:#F3E4F1;"></div><div style="position:absolute;left:0.6rem;top:27.027%;transform:translateY(-50%);font-weight:700;font-size:0.76rem;color:var(--np-ink);">Domein</div><div style="position:absolute;left:0;right:0;top:39.189%;height:16.216%;background:#E1E9F5;"></div><div style="position:absolute;left:0.6rem;top:47.297%;transform:translateY(-50%);font-weight:700;font-size:0.76rem;color:var(--np-ink);">Solution</div><div style="position:absolute;left:0;right:0;top:60.811%;height:16.216%;background:#E3F0E4;"></div><div style="position:absolute;left:0.6rem;top:68.919%;transform:translateY(-50%);font-weight:700;font-size:0.76rem;color:var(--np-ink);">Eindproduct</div><div style="position:absolute;left:0;right:0;top:82.432%;height:16.216%;background:#FBF3D5;"></div><div style="position:absolute;left:0.6rem;top:90.541%;transform:translateY(-50%);font-weight:700;font-size:0.76rem;color:var(--np-ink);">Adoptie</div><svg v-click="1" viewBox="0 0 1000 370" preserveAspectRatio="none" style="position:absolute;inset:0;width:100%;height:100%;"><line x1="230" y1="42.0" x2="230" y2="76.0" stroke="#6B7280" stroke-width="1.6"/><polygon points="230,83.0 225,74.0 235,74.0" fill="#6B7280"/><line x1="400" y1="42.0" x2="230" y2="76.0" stroke="#6B7280" stroke-width="1.6"/><polygon points="230,83.0 225,74.0 235,74.0" fill="#6B7280"/><line x1="800" y1="42.0" x2="740" y2="76.0" stroke="#6B7280" stroke-width="1.6"/><polygon points="740,83.0 735,74.0 745,74.0" fill="#6B7280"/><line x1="800" y1="42.0" x2="910" y2="76.0" stroke="#6B7280" stroke-width="1.6"/><polygon points="910,83.0 905,74.0 915,74.0" fill="#6B7280"/><line x1="305.0" y1="100" x2="318.0" y2="100" stroke="#6B7280" stroke-width="1.6"/><polygon points="325.0,100 316.0,95 316.0,105" fill="#6B7280"/><line x1="475.0" y1="100" x2="488.0" y2="100" stroke="#6B7280" stroke-width="1.6"/><polygon points="495.0,100 486.0,95 486.0,105" fill="#6B7280"/><line x1="665.0" y1="100" x2="652.0" y2="100" stroke="#6B7280" stroke-width="1.6"/><polygon points="645.0,100 654.0,95 654.0,105" fill="#6B7280"/><line x1="230" y1="117.0" x2="230" y2="151.0" stroke="#6B7280" stroke-width="1.6"/><polygon points="230,158.0 225,149.0 235,149.0" fill="#6B7280"/><line x1="570" y1="117.0" x2="570" y2="151.0" stroke="#6B7280" stroke-width="1.6"/><polygon points="570,158.0 565,149.0 575,149.0" fill="#6B7280"/><line x1="910" y1="117.0" x2="910" y2="151.0" stroke="#6B7280" stroke-width="1.6"/><polygon points="910,158.0 905,149.0 915,149.0" fill="#6B7280"/><line x1="305.0" y1="175" x2="318.0" y2="175" stroke="#6B7280" stroke-width="1.6"/><polygon points="325.0,175 316.0,170 316.0,180" fill="#6B7280"/><line x1="230" y1="192.0" x2="394.0" y2="231.0" stroke="#6B7280" stroke-width="1.6"/><polygon points="394.0,238.0 389.0,229.0 399.0,229.0" fill="#6B7280"/><line x1="400" y1="192.0" x2="400" y2="231.0" stroke="#6B7280" stroke-width="1.6"/><polygon points="400,238.0 395,229.0 405,229.0" fill="#6B7280"/><line x1="570" y1="192.0" x2="570" y2="231.0" stroke="#6B7280" stroke-width="1.6"/><polygon points="570,238.0 565,229.0 575,229.0" fill="#6B7280"/><line x1="910" y1="192.0" x2="576.0" y2="231.0" stroke="#6B7280" stroke-width="1.6"/><polygon points="576.0,238.0 571.0,229.0 581.0,229.0" fill="#6B7280"/><line x1="380.0" y1="255" x2="312.0" y2="255" stroke="#6B7280" stroke-width="1.6"/><polygon points="305.0,255 314.0,250 314.0,260" fill="#6B7280"/><line x1="590.0" y1="255" x2="658.0" y2="255" stroke="#6B7280" stroke-width="1.6"/><polygon points="665.0,255 656.0,250 656.0,260" fill="#6B7280"/><line x1="815.0" y1="255" x2="828.0" y2="255" stroke="#6B7280" stroke-width="1.6"/><polygon points="835.0,255 826.0,250 826.0,260" fill="#6B7280"/><line x1="230" y1="272.0" x2="319.0" y2="311.0" stroke="#6B7280" stroke-width="1.6"/><polygon points="319.0,318.0 314.0,309.0 324.0,309.0" fill="#6B7280"/><line x1="485" y1="272.0" x2="481.0" y2="311.0" stroke="#6B7280" stroke-width="1.6"/><polygon points="481.0,318.0 476.0,309.0 486.0,309.0" fill="#6B7280"/><line x1="740" y1="272.0" x2="481.0" y2="311.0" stroke="#6B7280" stroke-width="1.6"/><polygon points="481.0,318.0 476.0,309.0 486.0,309.0" fill="#6B7280"/><line x1="495.0" y1="335" x2="598.0" y2="335" stroke="#6B7280" stroke-width="1.6"/><polygon points="605.0,335 596.0,330 596.0,340" fill="#6B7280"/></svg><div style="position:absolute;left:15.500%;top:2.162%;width:15.000%;height:9.189%;display:flex;align-items:center;justify-content:center;text-align:center;font-size:0.68rem;font-weight:700;line-height:1.1;background:#fff;border:1.5px solid #6B7280;color:var(--np-ink);">Leerroutes</div><div style="position:absolute;left:32.500%;top:2.162%;width:15.000%;height:9.189%;display:flex;align-items:center;justify-content:center;text-align:center;font-size:0.68rem;font-weight:700;line-height:1.1;background:#fff;border:1.5px solid #6B7280;color:var(--np-ink);">Persona's</div><div style="position:absolute;left:72.500%;top:2.162%;width:15.000%;height:9.189%;display:flex;align-items:center;justify-content:center;text-align:center;font-size:0.68rem;font-weight:700;line-height:1.1;background:#fff;border:1.5px solid #6B7280;color:var(--np-ink);">MORA</div><div style="position:absolute;left:15.500%;top:22.432%;width:15.000%;height:9.189%;display:flex;align-items:center;justify-content:center;text-align:center;font-size:0.68rem;font-weight:700;line-height:1.1;background:#fff;border:1.5px dashed #DD784B;color:var(--np-ink);"><span v-click.hide="1" style="position:absolute;color:#DD784B;font-size:1rem;">?</span><span v-click="1">Kaderscenario</span></div><div style="position:absolute;left:32.500%;top:22.432%;width:15.000%;height:9.189%;display:flex;align-items:center;justify-content:center;text-align:center;font-size:0.68rem;font-weight:700;line-height:1.1;background:#fff;border:1.5px dashed #DD784B;color:var(--np-ink);"><span v-click.hide="1" style="position:absolute;color:#DD784B;font-size:1rem;">?</span><span v-click="1">Leerroute-uitwerking</span></div><div style="position:absolute;left:49.500%;top:22.432%;width:15.000%;height:9.189%;display:flex;align-items:center;justify-content:center;text-align:center;font-size:0.68rem;font-weight:700;line-height:1.1;background:#fff;border:1.5px dashed #DD784B;color:var(--np-ink);"><span v-click.hide="1" style="position:absolute;color:#DD784B;font-size:1rem;">?</span><span v-click="1">Informatiemodel</span></div><div style="position:absolute;left:66.500%;top:22.432%;width:15.000%;height:9.189%;display:flex;align-items:center;justify-content:center;text-align:center;font-size:0.68rem;font-weight:700;line-height:1.1;background:#fff;border:1.5px dashed #DD784B;color:var(--np-ink);"><span v-click.hide="1" style="position:absolute;color:#DD784B;font-size:1rem;">?</span><span v-click="1">Begrippenlijst</span></div><div style="position:absolute;left:83.500%;top:22.432%;width:15.000%;height:9.189%;display:flex;align-items:center;justify-content:center;text-align:center;font-size:0.68rem;font-weight:700;line-height:1.1;background:#fff;border:1.5px dashed #DD784B;color:var(--np-ink);"><span v-click.hide="1" style="position:absolute;color:#DD784B;font-size:1rem;">?</span><span v-click="1">ArchiMate-model</span></div><div style="position:absolute;left:15.500%;top:42.703%;width:15.000%;height:9.189%;display:flex;align-items:center;justify-content:center;text-align:center;font-size:0.68rem;font-weight:700;line-height:1.1;background:#fff;border:1.5px dashed #DD784B;color:var(--np-ink);"><span v-click.hide="1" style="position:absolute;color:#DD784B;font-size:1rem;">?</span><span v-click="1">Interactieketens</span></div><div style="position:absolute;left:32.500%;top:42.703%;width:15.000%;height:9.189%;display:flex;align-items:center;justify-content:center;text-align:center;font-size:0.68rem;font-weight:700;line-height:1.1;background:#fff;border:1.5px dashed #DD784B;color:var(--np-ink);"><span v-click.hide="1" style="position:absolute;color:#DD784B;font-size:1rem;">?</span><span v-click="1">Interacties</span></div><div style="position:absolute;left:49.500%;top:42.703%;width:15.000%;height:9.189%;display:flex;align-items:center;justify-content:center;text-align:center;font-size:0.68rem;font-weight:700;line-height:1.1;background:#fff;border:1.5px dashed #DD784B;color:var(--np-ink);"><span v-click.hide="1" style="position:absolute;color:#DD784B;font-size:1rem;">?</span><span v-click="1">JSON-schema's</span></div><div style="position:absolute;left:83.500%;top:42.703%;width:15.000%;height:9.189%;display:flex;align-items:center;justify-content:center;text-align:center;font-size:0.68rem;font-weight:700;line-height:1.1;background:#fff;border:1.5px dashed #DD784B;color:var(--np-ink);"><span v-click.hide="1" style="position:absolute;color:#DD784B;font-size:1rem;">?</span><span v-click="1">Koppelvlakdiensten</span></div><div style="position:absolute;left:15.500%;top:64.324%;width:15.000%;height:9.189%;display:flex;align-items:center;justify-content:center;text-align:center;font-size:0.68rem;font-weight:700;line-height:1.1;background:#fff;border:2px solid #00AF81;color:var(--np-ink);">Adoptiedocumenten</div><div style="position:absolute;left:38.000%;top:64.324%;width:21.000%;height:9.189%;display:flex;align-items:center;justify-content:center;text-align:center;font-size:0.68rem;font-weight:700;line-height:1.1;background:#00AF81;border:1.5px solid #00AF81;color:#fff;font-size:0.76rem;">Koppelvlakspecificaties</div><div style="position:absolute;left:66.500%;top:64.324%;width:15.000%;height:9.189%;display:flex;align-items:center;justify-content:center;text-align:center;font-size:0.68rem;font-weight:700;line-height:1.1;background:#fff;border:2px solid #00AF81;color:var(--np-ink);">Conformiteitstesten</div><div style="position:absolute;left:83.500%;top:64.324%;width:15.000%;height:9.189%;display:flex;align-items:center;justify-content:center;text-align:center;font-size:0.68rem;font-weight:700;line-height:1.1;background:#fff;border:2px solid #00AF81;color:var(--np-ink);">OEAPI-profielen</div><div style="position:absolute;left:30.500%;top:85.946%;width:19.000%;height:9.189%;display:flex;align-items:center;justify-content:center;text-align:center;font-size:0.68rem;font-weight:700;line-height:1.1;background:#fff;border:2px solid #C9A400;color:var(--np-ink);">Pilots bij instellingen</div><div style="position:absolute;left:60.500%;top:85.946%;width:19.000%;height:9.189%;display:flex;align-items:center;justify-content:center;text-align:center;font-size:0.68rem;font-weight:700;line-height:1.1;background:#fff;border:2px solid #C9A400;color:var(--np-ink);">Borging bij instellingen</div></div>
<div v-click="2" style="margin-top:0.35rem;padding:0.5rem 1rem;background:var(--np-ink);color:#fff;font-weight:600;font-size:0.95rem;text-align:center;">Wat maken we, met wie en voor wie? Dat moest eerst helder worden</div>

</div>

<style>
svg .slidev-vclick-hidden, svg.slidev-vclick-hidden { display: none !important; }
</style>

<!--
Uitdaging: scope en verwachtingen.

Zonder klik: wat er lag. Bovenaan het kader, op hoofdlijnen: de leerroutes en persona's van Npuls
en MORA, de referentiearchitectuur van het mbo. Daaronder de opdracht, in groen: de koppelvlakspecificaties en de eindproducten ernaast.
Daartussen vraagtekens. We wisten gewoon niet precies genoeg wat we gingen maken, met wie en voor
wie.

Klik 1: wat er nodig bleek, met de afhankelijkheden. Elke pijl is "nodig voor". Het
kaderscenario volgt uit de leerroute en de persona; de leerroute-uitwerking volgt uit het
kaderscenario; het informatiemodel leunt op de begrippenlijst en op de uitwerking; de schema's
volgen uit het informatiemodel; de interactieketens uit het kaderscenario. Alles komt samen in de
koppelvlakspecificatie. Om die laatste laag goed te doen, zijn alle producten erboven nodig.

En het houdt niet op bij de specificatie. Uit de koppelvlakspecificaties volgen de
adoptiedocumenten, de conformiteitstesten en de OEAPI-profielen, en daaronder ligt nog een laag:
pilots bij instellingen, en de borging daar. Pas dan werkt een koppeling in een school.

Klik 2: de eerste vraag was dus niet hoe we gaan bouwen, maar wat, met wie en voor wie.

Dit is een selectie: zestien van de achtentwintig soorten producten uit het productoverzicht op
de vorige slide, met de hoofdlijnen van de afhankelijkheden daaruit. De leesroute zegt in deel 3
hetzelfde: OKx werkt onderaan de keten en legt het ontbrekende kader gaandeweg zelf.

De laag adoptie (pilots en borging bij instellingen) staat niet als vak op het productoverzicht;
de leesroute noemt adoptie via BOPSI als vierde laag van de productopdeling.

Toon: geen verwijt aan de partijen erboven. Het is de reden dat de rol zo breed werd.
-->
---

<!-- MIJN ROL -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<div class="fill">

# En wat doet de solution architect?

<div style="display:grid;grid-template-columns:1fr 150px;gap:0.5rem;margin-top:0.25rem;align-items:stretch;">
<div style="display:flex;flex-direction:column;gap:0.3rem;">
<div style="display:flex;align-items:center;gap:0.7rem;background:#EEF1F6;padding:0.36rem 0.8rem;"><div style="width:190px;flex:none;"><div style="font-weight:700;color:var(--np-ink);font-size:0.84rem;">Kader</div><div style="font-size:0.7rem;color:var(--np-dark-gray);">aansluiten op MORA</div></div><div style="flex:1;display:flex;flex-wrap:wrap;gap:0.35rem;"><span v-click="1" style="display:inline-flex;align-items:center;gap:0.3rem;background:#fff;color:var(--np-ink);border:2px solid #DD784B;border-radius:999px;padding:0.12rem 0.7rem;font-weight:700;font-size:0.8rem;"><span style="display:flex;font-size:1rem;"><carbon-user /></span>Lead architect</span><span v-click="1" style="display:inline-flex;align-items:center;gap:0.3rem;background:#fff;color:var(--np-ink);border:2px solid #DD784B;border-radius:999px;padding:0.12rem 0.7rem;font-weight:700;font-size:0.8rem;"><span style="display:flex;font-size:1rem;"><carbon-user /></span>Adviseur</span></div></div>
<div style="display:flex;align-items:center;gap:0.7rem;background:#F3E4F1;padding:0.36rem 0.8rem;"><div style="width:190px;flex:none;"><div style="font-weight:700;color:var(--np-ink);font-size:0.84rem;">Domein</div><div style="font-size:0.7rem;color:var(--np-dark-gray);">de gedeelde taal</div></div><div style="flex:1;display:flex;flex-wrap:wrap;gap:0.35rem;"><span v-click="1" style="display:inline-flex;align-items:center;gap:0.3rem;background:#fff;color:var(--np-ink);border:2px solid #DD784B;border-radius:999px;padding:0.12rem 0.7rem;font-weight:700;font-size:0.8rem;"><span style="display:flex;font-size:1rem;"><carbon-user /></span>Domeinarchitect</span><span v-click="1" style="display:inline-flex;align-items:center;gap:0.3rem;background:#fff;color:var(--np-ink);border:2px solid #DD784B;border-radius:999px;padding:0.12rem 0.7rem;font-weight:700;font-size:0.8rem;"><span style="display:flex;font-size:1rem;"><carbon-user /></span>Business analist</span></div></div>
<div style="display:flex;align-items:center;gap:0.7rem;background:#E1E9F5;padding:0.36rem 0.8rem;outline:3px solid #DD784B;"><div style="width:190px;flex:none;"><div style="font-weight:700;color:var(--np-ink);font-size:0.84rem;">Solution</div><div style="font-size:0.7rem;color:var(--np-dark-gray);">hoe systemen uitwisselen</div></div><div style="flex:1;display:flex;flex-wrap:wrap;gap:0.35rem;"><span style="display:inline-flex;align-items:center;gap:0.3rem;background:#DD784B;color:#fff;border:2px solid #DD784B;border-radius:999px;padding:0.12rem 0.7rem;font-weight:700;font-size:0.8rem;"><span style="display:flex;font-size:1rem;"><carbon-user /></span>Solution architect</span><span style="font-size:0.76rem;font-weight:700;color:#DD784B;">de rol op papier</span></div></div>
<div style="display:flex;align-items:center;gap:0.7rem;background:#E3F0E4;padding:0.36rem 0.8rem;"><div style="width:190px;flex:none;"><div style="font-weight:700;color:var(--np-ink);font-size:0.84rem;">Eindproduct</div><div style="font-size:0.7rem;color:var(--np-dark-gray);">de koppelvlakspecificatie</div></div><div style="flex:1;display:flex;flex-wrap:wrap;gap:0.35rem;"><span v-click="1" style="display:inline-flex;align-items:center;gap:0.3rem;background:#fff;color:var(--np-ink);border:2px solid #DD784B;border-radius:999px;padding:0.12rem 0.7rem;font-weight:700;font-size:0.8rem;"><span style="display:flex;font-size:1rem;"><carbon-user /></span>Solution architect</span><span v-click="1" style="display:inline-flex;align-items:center;gap:0.3rem;background:#fff;color:var(--np-ink);border:2px solid #DD784B;border-radius:999px;padding:0.12rem 0.7rem;font-weight:700;font-size:0.8rem;"><span style="display:flex;font-size:1rem;"><carbon-user /></span>Integratie</span></div></div>
<div style="display:flex;align-items:center;gap:0.7rem;background:#FBF3D5;padding:0.36rem 0.8rem;"><div style="width:190px;flex:none;"><div style="font-weight:700;color:var(--np-ink);font-size:0.84rem;">Adoptie</div><div style="font-size:0.7rem;color:var(--np-dark-gray);">pilots en borging bij instellingen</div></div><div style="flex:1;display:flex;flex-wrap:wrap;align-items:center;gap:0.35rem;"><span v-click="1" style="display:inline-flex;align-items:center;gap:0.3rem;background:#fff;color:var(--np-ink);border:2px dashed #6B7280;border-radius:999px;padding:0.12rem 0.7rem;font-weight:700;font-size:0.8rem;"><span style="display:flex;font-size:1rem;"><carbon-user-multiple /></span>BOPSI</span><span v-click="1" style="display:inline-flex;align-items:center;gap:0.3rem;background:#fff;color:var(--np-ink);border:2px dashed #6B7280;border-radius:999px;padding:0.12rem 0.7rem;font-weight:700;font-size:0.8rem;"><span style="display:flex;font-size:1rem;"><carbon-user-multiple /></span>Adoptieadviseurs</span><span v-click="1" style="font-size:0.76rem;font-weight:700;color:#6B7280;">andere teams</span></div></div>
</div>
<div v-click="1" style="background:#FBE5D8;border:2px solid #DD784B;padding:0.5rem;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:0.4rem;text-align:center;"><span style="display:flex;font-size:1.6rem;color:#DD784B;"><carbon-machine-learning-model /></span><div style="font-weight:700;font-size:0.84rem;color:var(--np-ink);">De werkwijze</div><span style="display:inline-flex;align-items:center;gap:0.3rem;background:#fff;color:var(--np-ink);border:2px solid #DD784B;border-radius:999px;padding:0.12rem 0.7rem;font-weight:700;font-size:0.8rem;"><span style="display:flex;font-size:1rem;"><carbon-user /></span>Tech lead</span><span style="display:inline-flex;align-items:center;gap:0.3rem;background:#fff;color:var(--np-ink);border:2px solid #DD784B;border-radius:999px;padding:0.12rem 0.7rem;font-weight:700;font-size:0.8rem;"><span style="display:flex;font-size:1rem;"><carbon-user /></span>Product owner</span></div>
</div>
<div v-click="2" style="margin-top:0.5rem;padding:0.6rem 1rem;background:var(--np-ink);color:#fff;font-weight:600;font-size:0.98rem;text-align:center;">Eén rol op papier, zes petten in de praktijk</div>

</div>

<!--
De vraag die de zaal nu heeft: maar wat doe jij dan, als solution architect?

Zonder klik: de vijf lagen van de vorige slide, met de rol op papier. Een solution architect werkt
in de laag solution: uitwerken hoe systemen gegevens uitwisselen, op basis van een domein dat er
ligt.

Klik 1: wat het in de praktijk werd, omdat de lagen eromheen nog niet waren ingevuld.
- Kader: lead architect en adviseur, voor de vertaling naar MORA, de referentiearchitectuur van
  het mbo.
- Domein: domeinarchitect en business analist, voor de streefarchitectuur flexibel onderwijs en
  het informatiemodel. Samen met Niels, getoetst in sessies met scholen.
- Solution en eindproduct: solution architect en integratie, voor de koppelvlakspecificaties.
- En dwars daarop de werkwijze: tech lead voor het platform met agents waarmee het team bouwt,
  test en publiceert, en product owner voor de werkstructuur, van opdracht tot story. Het aantal
  rollen in het team ging van dertien naar zeven.

- Adoptie, de onderste laag, gestippeld: pilots en borging bij instellingen. Dat is het werk van
  andere teams, BOPSI en de adoptieadviseurs, met de instelling. Daar ligt geen pet van de
  spreker; het staat erbij omdat de producten daar terecht moeten komen.

Klik 2: een rol op papier, zes petten in de praktijk: lead architect, domeinarchitect, business
analist, solution architect, tech lead, product owner.

Voor de beoordeling is dit de kernslide: de breedte van de rol, en dat die breedte een antwoord
was op wat het project nodig had. Zeg erbij wat samen is gedaan: het onderzoek met Niels, de
realisatie nu met Garik.

Bron: de rollen per product komen van de eerdere opdrachtslide van de spreker. Ze staan niet zo in
de repositories. "Zes petten" telt de zes genoemde rollen; adviseur en integratie zijn daarbij
onder lead architect en solution architect geschaard.
-->
---

<!-- HET AANTAL -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<div class="fill">

# 28 soorten producten, honderden onderdelen

<div style="font-size:0.78rem;font-weight:700;color:var(--np-ink);margin-top:0.1rem;">Eén keer, voor alle leerroutes</div>
<div style="display:flex;gap:0.35rem;margin-top:0.2rem;"><div style="flex:1;min-width:0;background:#fff;border:1px solid var(--np-light-gray);border-top:4px solid #3D68EC;padding:0.3rem 0.2rem;text-align:center;"><div style="font-size:1.6rem;font-weight:700;color:#3D68EC;line-height:1.1;">62</div><div style="font-size:0.68rem;font-weight:600;color:var(--np-ink);line-height:1.2;">objecttypen</div></div><div style="flex:1;min-width:0;background:#fff;border:1px solid var(--np-light-gray);border-top:4px solid #3D68EC;padding:0.3rem 0.2rem;text-align:center;"><div style="font-size:1.6rem;font-weight:700;color:#3D68EC;line-height:1.1;">34</div><div style="font-size:0.68rem;font-weight:600;color:var(--np-ink);line-height:1.2;">applicatiediensten</div></div><div style="flex:1;min-width:0;background:#fff;border:1px solid var(--np-light-gray);border-top:4px solid #3D68EC;padding:0.3rem 0.2rem;text-align:center;"><div style="font-size:1.6rem;font-weight:700;color:#3D68EC;line-height:1.1;">30</div><div style="font-size:0.68rem;font-weight:600;color:var(--np-ink);line-height:1.2;">interacties</div></div><div style="flex:1;min-width:0;background:#fff;border:1px solid var(--np-light-gray);border-top:4px solid #3D68EC;padding:0.3rem 0.2rem;text-align:center;"><div style="font-size:1.6rem;font-weight:700;color:#3D68EC;line-height:1.1;">26</div><div style="font-size:0.68rem;font-weight:600;color:var(--np-ink);line-height:1.2;">besluiten</div></div><div style="flex:1;min-width:0;background:#fff;border:1px solid var(--np-light-gray);border-top:4px solid #3D68EC;padding:0.3rem 0.2rem;text-align:center;"><div style="font-size:1.6rem;font-weight:700;color:#3D68EC;line-height:1.1;">24</div><div style="font-size:0.68rem;font-weight:600;color:var(--np-ink);line-height:1.2;">JSON-schema's</div></div><div style="flex:1;min-width:0;background:#fff;border:1px solid var(--np-light-gray);border-top:4px solid #3D68EC;padding:0.3rem 0.2rem;text-align:center;"><div style="font-size:1.6rem;font-weight:700;color:#3D68EC;line-height:1.1;">14</div><div style="font-size:0.68rem;font-weight:600;color:var(--np-ink);line-height:1.2;">koppelvlakdiensten</div></div></div>
<div v-click="1" style="font-size:0.78rem;font-weight:700;color:var(--np-ink);margin-top:0.5rem;">Per leerroute, hier leerroute 1</div>
<div v-click="1" style="position:relative;margin-top:0.2rem;margin-right:16px;margin-bottom:16px;"><div style="position:absolute;inset:0;transform:translate(15px,15px);background:#FBE5D8;border:1px solid #DD784B;"></div><div style="position:absolute;inset:0;transform:translate(10px,10px);background:#FBE5D8;border:1px solid #DD784B;"></div><div style="position:absolute;inset:0;transform:translate(5px,5px);background:#FBE5D8;border:1px solid #DD784B;"></div><div style="position:relative;display:flex;gap:0.35rem;background:#fff;border:1px solid #DD784B;padding:0.3rem;"><div style="flex:1;min-width:0;background:#fff;border:1px solid var(--np-light-gray);border-top:4px solid #DD784B;padding:0.3rem 0.2rem;text-align:center;"><div style="font-size:1.6rem;font-weight:700;color:#DD784B;line-height:1.1;">1</div><div style="font-size:0.68rem;font-weight:600;color:var(--np-ink);line-height:1.2;">persona</div></div><div style="flex:1;min-width:0;background:#fff;border:1px solid var(--np-light-gray);border-top:4px solid #DD784B;padding:0.3rem 0.2rem;text-align:center;"><div style="font-size:1.6rem;font-weight:700;color:#DD784B;line-height:1.1;">1</div><div style="font-size:0.68rem;font-weight:600;color:var(--np-ink);line-height:1.2;">kaderscenario</div></div><div style="flex:1;min-width:0;background:#fff;border:1px solid var(--np-light-gray);border-top:4px solid #DD784B;padding:0.3rem 0.2rem;text-align:center;"><div style="font-size:1.6rem;font-weight:700;color:#DD784B;line-height:1.1;">8</div><div style="font-size:0.68rem;font-weight:600;color:var(--np-ink);line-height:1.2;">fasen</div></div><div style="flex:1;min-width:0;background:#fff;border:1px solid var(--np-light-gray);border-top:4px solid #DD784B;padding:0.3rem 0.2rem;text-align:center;"><div style="font-size:1.6rem;font-weight:700;color:#DD784B;line-height:1.1;">4</div><div style="font-size:0.68rem;font-weight:600;color:var(--np-ink);line-height:1.2;">scenario's</div></div><div style="flex:1;min-width:0;background:#fff;border:1px solid var(--np-light-gray);border-top:4px solid #DD784B;padding:0.3rem 0.2rem;text-align:center;"><div style="font-size:1.6rem;font-weight:700;color:#DD784B;line-height:1.1;">67</div><div style="font-size:0.68rem;font-weight:600;color:var(--np-ink);line-height:1.2;">platen</div></div><div style="flex:1;min-width:0;background:#fff;border:1px solid var(--np-light-gray);border-top:4px solid #DD784B;padding:0.3rem 0.2rem;text-align:center;"><div style="font-size:1.6rem;font-weight:700;color:#DD784B;line-height:1.1;">3</div><div style="font-size:0.68rem;font-weight:600;color:var(--np-ink);line-height:1.2;">interactieketens</div></div></div></div>
<div style="display:grid;grid-template-columns:1.5fr 1fr 0.9fr;gap:0.5rem;margin-top:0.3rem;align-items:stretch;">
<div v-click="2" style="background:#fff;border:2px solid #C8321E;padding:0.45rem 0.8rem;display:flex;align-items:center;gap:0.8rem;"><div style="font-size:2.1rem;font-weight:700;color:#C8321E;line-height:1;white-space:nowrap;">&plusmn; 950</div><div style="font-size:0.8rem;font-weight:600;color:var(--np-ink);line-height:1.3;">onderdelen bij &times; 9 leerroutes<br/><span style="color:#C8321E;">en dat worden er meer</span></div></div>
<div v-click="3" style="background:#fff;border:2px solid #3D68EC;padding:0.45rem 0.8rem;display:flex;align-items:center;gap:0.8rem;"><div style="font-size:2.1rem;font-weight:700;color:#3D68EC;line-height:1;white-space:nowrap;">1,8 fte</div><div style="font-size:0.8rem;font-weight:600;color:var(--np-ink);">uitwerk&shy;capaciteit</div></div>
<div v-click="3" style="background:#3D68EC;color:#fff;padding:0.45rem 0.8rem;display:flex;align-items:center;justify-content:center;gap:0.6rem;font-size:1.05rem;font-weight:700;"><svg width="30" height="30" viewBox="0 0 44 44" style="flex:none;"><circle cx="22" cy="22" r="20" fill="#fff"/><path d="M16 17 a6 6 0 1 1 9 5 c-2 1.5 -3 2.5 -3 5" fill="none" stroke="#3D68EC" stroke-width="3.6" stroke-linecap="round"/><circle cx="22" cy="33" r="2.4" fill="#3D68EC"/></svg>Wat doe je?</div>
</div>

</div>

<!--
Het productoverzicht laat achtentwintig soorten producten zien. Het lijken er een paar, maar
achter elk vak zit een aantal.

Zonder klik, wat een keer gemaakt wordt voor alle leerroutes: 62 objecttypen in het
informatiemodel, 34 applicatiediensten in het model, een indeling van 30 interacties, 26
architectuurbesluiten, 24 JSON-schema's, 14 koppelvlakdiensten. Samen 190.

Klik 1, wat per leerroute opnieuw moet, hier voor leerroute 1 met Jochem: een persona, een
kaderscenario, acht fasen, vier scenario's, 67 platen per processtap, en tot nu toe drie
interactieketens voor vier van de acht fasen. Samen 84. Elke wijziging bovenin rimpelt zo door
naar beneden.

Klik 2, in het rood: er zijn negen leerroutes. Als de andere acht even groot zijn als de eerste,
is dat 190 plus negen keer 84: rond de 950 onderdelen, die allemaal op elkaar voortbouwen. En de
verwachting is dat het er nog veel meer worden. We zijn nog een hoop aan het uitzoeken, en we
leren meer naarmate we verder komen.

Klik 3: de uitdaging. Echt veel werk, en een klein team dat de expertise moet hebben om alles in
te vullen wat ontbreekt. De uitwerkcapaciteit in het team was 1,8 fte, bedoeld voor de onderste laag.
Stel de vraag en wacht. Verwachte antwoorden: meer mensen vragen, de scope verkleinen, de planning
oprekken, het werk teruggeven aan de partijen erboven. Allemaal gedaan of overwogen: in het
voorjaar is het risico gesignaleerd en voorgelegd, en de keuze van het project was klein houden
en invullen waar mogelijk. Brug: en er was nog een antwoord.

Bronnen: de statusregels op het productoverzicht (34, 30, 26, 24, 14, drie ketens), het
platenmanifest (62 objecttypen), de beschrijving van meta PR 314 (67 platen, acht fasen) en de
scenario-uitwerkingen 1.1 tot en met 1.4. Stand van de dag van maken; controleer voor de sessie.

Inschatting van de maker, te overrulen: de 950 is een rekensom, geen telling. Zij neemt aan dat
elke leerroute even groot is als leerroute 1, en telt ongelijke dingen bij elkaar op (een
objecttype is iets anders dan een plaat). Zeg er in de sessie bij dat het de orde van grootte
toont. De 1,8 fte is een opgave van de spreker.
-->
---

<!-- TEAM MET AGENTS -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<div class="fill">

# Nou, gewoon... beginnen

<div style="margin-top:0.1rem;position:relative;"><svg viewBox="0 0 800 226" style="width:100%;height:auto;display:block;"><rect x="6" y="140" width="688" height="12" rx="6" fill="#1F2937"/><circle cx="30" cy="158" r="6" fill="#fff" stroke="#1F2937" stroke-width="2.5"/><circle cx="70" cy="158" r="6" fill="#fff" stroke="#1F2937" stroke-width="2.5"/><circle cx="110" cy="158" r="6" fill="#fff" stroke="#1F2937" stroke-width="2.5"/><circle cx="150" cy="158" r="6" fill="#fff" stroke="#1F2937" stroke-width="2.5"/><circle cx="190" cy="158" r="6" fill="#fff" stroke="#1F2937" stroke-width="2.5"/><circle cx="230" cy="158" r="6" fill="#fff" stroke="#1F2937" stroke-width="2.5"/><circle cx="270" cy="158" r="6" fill="#fff" stroke="#1F2937" stroke-width="2.5"/><circle cx="310" cy="158" r="6" fill="#fff" stroke="#1F2937" stroke-width="2.5"/><circle cx="350" cy="158" r="6" fill="#fff" stroke="#1F2937" stroke-width="2.5"/><circle cx="390" cy="158" r="6" fill="#fff" stroke="#1F2937" stroke-width="2.5"/><circle cx="430" cy="158" r="6" fill="#fff" stroke="#1F2937" stroke-width="2.5"/><circle cx="470" cy="158" r="6" fill="#fff" stroke="#1F2937" stroke-width="2.5"/><circle cx="510" cy="158" r="6" fill="#fff" stroke="#1F2937" stroke-width="2.5"/><circle cx="550" cy="158" r="6" fill="#fff" stroke="#1F2937" stroke-width="2.5"/><circle cx="590" cy="158" r="6" fill="#fff" stroke="#1F2937" stroke-width="2.5"/><circle cx="630" cy="158" r="6" fill="#fff" stroke="#1F2937" stroke-width="2.5"/><circle cx="670" cy="158" r="6" fill="#fff" stroke="#1F2937" stroke-width="2.5"/><polygon points="94,126 106,132 94,138" fill="#DD784B"/><polygon points="194,126 206,132 194,138" fill="#DD784B"/><polygon points="294,126 306,132 294,138" fill="#DD784B"/><polygon points="394,126 406,132 394,138" fill="#DD784B"/><polygon points="494,126 506,132 494,138" fill="#DD784B"/><polygon points="594,126 606,132 594,138" fill="#DD784B"/><circle cx="50" cy="116" r="13" fill="#F4D35E" stroke="#1F2937" stroke-width="2"/><rect x="45" y="130" width="10" height="7" rx="1.5" fill="#1F2937"/><rect x="136" y="106" width="28" height="34" rx="3" fill="#fff" stroke="#1F2937" stroke-width="2" stroke-dasharray="4 3"/><rect x="236" y="106" width="28" height="34" rx="3" fill="#fff" stroke="#1F2937" stroke-width="2" /><line x1="241" y1="113" x2="259" y2="113" stroke="#9AA3AF" stroke-width="2"/><rect x="336" y="106" width="28" height="34" rx="3" fill="#fff" stroke="#1F2937" stroke-width="2" /><line x1="341" y1="113" x2="359" y2="113" stroke="#9AA3AF" stroke-width="2"/><circle cx="360" cy="132" r="8" fill="#3D68EC"/><polyline points="356,132 359,135 364,129" fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/><rect x="436" y="106" width="28" height="34" rx="3" fill="#fff" stroke="#1F2937" stroke-width="2" /><line x1="441" y1="113" x2="459" y2="113" stroke="#9AA3AF" stroke-width="2"/><line x1="441" y1="119" x2="454" y2="119" stroke="#9AA3AF" stroke-width="2"/><line x1="441" y1="125" x2="459" y2="125" stroke="#9AA3AF" stroke-width="2"/><line x1="441" y1="131" x2="454" y2="131" stroke="#9AA3AF" stroke-width="2"/><rect x="451" y="128" width="9" height="8" fill="#3D68EC"/><rect x="536" y="106" width="28" height="34" rx="3" fill="#fff" stroke="#1F2937" stroke-width="2" /><line x1="541" y1="113" x2="559" y2="113" stroke="#9AA3AF" stroke-width="2"/><line x1="541" y1="119" x2="554" y2="119" stroke="#9AA3AF" stroke-width="2"/><line x1="541" y1="125" x2="559" y2="125" stroke="#9AA3AF" stroke-width="2"/><line x1="541" y1="131" x2="554" y2="131" stroke="#9AA3AF" stroke-width="2"/><line x1="541" y1="137" x2="559" y2="137" stroke="#9AA3AF" stroke-width="2"/><rect x="551" y="128" width="9" height="8" fill="#3D68EC"/><rect x="636" y="106" width="28" height="34" rx="3" fill="#00AF81" stroke="#00AF81" stroke-width="2" /><polyline points="643,123 648,129 658,117" fill="none" stroke="#fff" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/><circle cx="50" cy="34" r="8" fill="#3D68EC"/><path d="M 36 60 a 14 14 0 0 1 28 0 z" fill="#3D68EC"/><circle cx="350" cy="34" r="8" fill="#3D68EC"/><path d="M 336 60 a 14 14 0 0 1 28 0 z" fill="#3D68EC"/><circle cx="650" cy="34" r="8" fill="#3D68EC"/><path d="M 636 60 a 14 14 0 0 1 28 0 z" fill="#3D68EC"/><g><rect x="135" y="34" width="30" height="24" rx="5" fill="#DD784B"/><line x1="150" y1="34" x2="150" y2="27" stroke="#DD784B" stroke-width="3"/><circle cx="150" cy="25" r="3.2" fill="#DD784B"/><circle cx="144" cy="45" r="3" fill="#fff"/><circle cx="156" cy="45" r="3" fill="#fff"/><line x1="150" y1="58" x2="150" y2="84" stroke="#DD784B" stroke-width="3" stroke-linecap="round"/><rect x="235" y="34" width="30" height="24" rx="5" fill="#DD784B"/><line x1="250" y1="34" x2="250" y2="27" stroke="#DD784B" stroke-width="3"/><circle cx="250" cy="25" r="3.2" fill="#DD784B"/><circle cx="244" cy="45" r="3" fill="#fff"/><circle cx="256" cy="45" r="3" fill="#fff"/><line x1="250" y1="58" x2="250" y2="84" stroke="#DD784B" stroke-width="3" stroke-linecap="round"/><rect x="435" y="34" width="30" height="24" rx="5" fill="#DD784B"/><line x1="450" y1="34" x2="450" y2="27" stroke="#DD784B" stroke-width="3"/><circle cx="450" cy="25" r="3.2" fill="#DD784B"/><circle cx="444" cy="45" r="3" fill="#fff"/><circle cx="456" cy="45" r="3" fill="#fff"/><line x1="450" y1="58" x2="450" y2="84" stroke="#DD784B" stroke-width="3" stroke-linecap="round"/><rect x="535" y="34" width="30" height="24" rx="5" fill="#DD784B"/><line x1="550" y1="34" x2="550" y2="27" stroke="#DD784B" stroke-width="3"/><circle cx="550" cy="25" r="3.2" fill="#DD784B"/><circle cx="544" cy="45" r="3" fill="#fff"/><circle cx="556" cy="45" r="3" fill="#fff"/><line x1="550" y1="58" x2="550" y2="84" stroke="#DD784B" stroke-width="3" stroke-linecap="round"/><path d="M 174 34 Q 200.0 14 221 32" fill="none" stroke="#1F2937" stroke-width="2.5"/><polygon points="226,35 215,33 221,25" fill="#1F2937"/><path d="M 226 46 Q 200.0 66 179 48" fill="none" stroke="#1F2937" stroke-width="2.5"/><polygon points="174,45 185,47 179,55" fill="#1F2937"/><path d="M 474 34 Q 500.0 14 521 32" fill="none" stroke="#1F2937" stroke-width="2.5"/><polygon points="526,35 515,33 521,25" fill="#1F2937"/><path d="M 526 46 Q 500.0 66 479 48" fill="none" stroke="#1F2937" stroke-width="2.5"/><polygon points="474,45 485,47 479,55" fill="#1F2937"/></g><g><rect x="726" y="100" width="13" height="13" rx="2.5" fill="#DD784B"/><rect x="744" y="100" width="13" height="13" rx="2.5" fill="#DD784B"/><rect x="762" y="100" width="13" height="13" rx="2.5" fill="#DD784B"/><rect x="726" y="118" width="13" height="13" rx="2.5" fill="#DD784B"/><rect x="744" y="118" width="13" height="13" rx="2.5" fill="#DD784B"/><rect x="762" y="118" width="13" height="13" rx="2.5" fill="#DD784B"/><line x1="672" y1="122" x2="710" y2="122" stroke="#3D68EC" stroke-width="2.5"/><polygon points="720,122 709,116 709,128" fill="#3D68EC"/><path d="M 750 142 V 216 H 10 V 116 H 24" fill="none" stroke="#DD784B" stroke-width="2.5" stroke-dasharray="7 5"/><polygon points="33,116 22,110 22,122" fill="#DD784B"/></g></svg><div style="position:absolute;left:93.75%;top:33%;transform:translate(-50%,-50%);font-size:0.74rem;font-weight:700;color:var(--np-ink);white-space:nowrap;">Belanghebbenden</div></div>
<div style="display:grid;grid-template-columns:repeat(8,1fr);text-align:center;font-size:0.74rem;font-weight:700;color:var(--np-ink);margin-top:-2.05rem;position:relative;"><div>Idee</div><div>Plan</div><div>Tegenlezen</div><div>Akkoord</div><div>Uitwerken</div><div>Review</div><div>Product</div><div></div></div>
<div style="text-align:center;font-size:0.78rem;font-weight:700;color:var(--np-orange);margin-top:0.75rem;">nieuwe ideeën terug, tot het probleem is opgelost</div>
<div style="display:flex;gap:0.4rem;margin-top:0.35rem;"><div style="flex:1;background:#EEF2FE;padding:0.35rem 0.6rem;font-size:0.8rem;font-weight:600;color:var(--np-ink);text-align:center;"><span style="font-size:1.15rem;font-weight:700;color:#3D68EC;">1,8 fte</span> richting en oordeel</div><div style="flex:1;background:#FBE5D8;padding:0.35rem 0.6rem;font-size:0.8rem;font-weight:600;color:var(--np-ink);text-align:center;"><span style="font-size:1.15rem;font-weight:700;color:#DD784B;">28</span> skills met de vakkennis</div><div style="flex:1;background:#FBE5D8;padding:0.35rem 0.6rem;font-size:0.8rem;font-weight:600;color:var(--np-ink);text-align:center;"><span style="font-size:1.15rem;font-weight:700;color:#DD784B;">16</span> lezers om tegen te toetsen</div></div>

</div>

<!--
Het antwoord op de vraag: het team aanvullen met agents, en gewoon gaan uitwerken. De slide staat
er in een keer; loop de band van links naar rechts langs.

Drie mensen: links iemand met een idee, in het midden iemand die akkoord geeft, rechts iemand die
het product aanneemt. Het vel op de band wordt steeds voller.

De agents staan in twee paren, met een lus ertussen.
- Plan en tegenlezen. Een agent stelt het plan op, een andere leest het tegen in een verse
  context. Dat gaat een paar keer heen en weer tussen de agents onderling.
- Dan pas de mens: akkoord op het plan, na die iteraties.
- Uitwerken en review. Agents werken uit, en tekenen de platen in dezelfde stap; reviewers
  beoordelen het resultaat los van de maker. Ook dat gaat een paar ronden heen en weer.

Het product gaat niet de kast in. Een mens levert het aan een groep belanghebbenden, en die geven
nieuwe ideeen terug. Daarmee begint de cyclus opnieuw, tot het probleem is opgelost. Dit is de
ring van eerder, nu als band.

Onderaan wat er nodig is om de band te laten lopen. 1,8 fte uitwerkcapaciteit voor richting en
oordeel, 28 skills waarin de vakkennis en de werkwijze van OKx zijn vastgelegd, en 16 beschreven
lezers, van informatiemanager tot leverancier, tegen wie een agent een document toetst.

Brug naar de demo: wat er van die band is afgekomen, en hoe het werken met een agent eruitziet.

Bron: de product-flow in AGENTS.md (plan, tegenlezing, stopmoment bij de opdrachtgever, uitwerken,
review; hoogstens drie ronden per poort). De skills staan in .agents/skills (28 mappen), de lezers
in .agents/personas (16 persona's en een leeswijzer). In de product-flow is er ook een eerder
stopmoment, akkoord op de acceptatiecriteria; dat zit hier in "idee".
-->
---

<!-- OBSERVATIES EN RESULTATEN -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<div class="fill">

# Wat van de band komt

<div style="display:grid;grid-template-columns:1.25fr 1fr;gap:0.6rem;margin-top:0.3rem;align-items:stretch;">
<div style="display:flex;flex-direction:column;gap:0.5rem;"><div style="background:#fff;border:1px solid var(--np-light-gray);border-left:5px solid #00AF81;padding:0.6rem 0.8rem;display:flex;gap:0.7rem;align-items:center;"><span style="display:flex;font-size:2rem;color:#00AF81;flex:none;"><carbon-assembly-cluster /></span><div><div style="font-size:0.66rem;letter-spacing:0.08em;text-transform:uppercase;font-weight:700;color:#00AF81;">Resultaat</div><div style="font-weight:700;font-size:0.98rem;color:var(--np-ink);line-height:1.25;">Veel uitwerkingen, met diepgang</div><div style="font-size:0.8rem;color:var(--np-dark-gray);">Leerroute 1 tot op processtap</div></div></div><div v-click="1" style="background:#fff;border:1px solid var(--np-light-gray);border-left:5px solid #3D68EC;padding:0.6rem 0.8rem;display:flex;gap:0.7rem;align-items:center;"><span style="display:flex;font-size:2rem;color:#3D68EC;flex:none;"><carbon-partnership /></span><div><div style="font-size:0.66rem;letter-spacing:0.08em;text-transform:uppercase;font-weight:700;color:#3D68EC;">Erkenning</div><div style="font-weight:700;font-size:0.98rem;color:var(--np-ink);line-height:1.25;">MORA en de Npuls-architectuurboard willen dit overnemen</div><div style="font-size:0.8rem;color:var(--np-dark-gray);">Een inspiratiebron voor sector en programma</div></div></div><div v-click="2" style="background:#fff;border:1px solid var(--np-light-gray);border-left:5px solid #DD784B;padding:0.6rem 0.8rem;display:flex;gap:0.7rem;align-items:center;"><span style="display:flex;font-size:2rem;color:#DD784B;flex:none;"><carbon-locked /></span><div><div style="font-size:0.66rem;letter-spacing:0.08em;text-transform:uppercase;font-weight:700;color:#DD784B;">Complicatie</div><div style="font-weight:700;font-size:0.98rem;color:var(--np-ink);line-height:1.25;">Borging is lastig</div><div style="font-size:0.8rem;color:var(--np-dark-gray);">De fundamenten zijn nog niet zo diep</div></div></div></div>
<div v-click="2" style="background:#fff;border:1px solid var(--np-light-gray);border-top:4px solid #DD784B;padding:0.5rem 0.7rem;display:flex;flex-direction:column;"><div style="display:flex;justify-content:space-between;font-size:0.72rem;font-weight:700;color:var(--np-dark-gray);"><span>Bestaande fundamenten</span><span>op hoofdlijnen</span></div><svg viewBox="0 0 300 200" style="width:100%;height:auto;display:block;"><rect x="10" y="8" width="62" height="34" rx="4" fill="#EEF1F6" stroke="#9AA3AF" stroke-width="2"/><rect x="84" y="8" width="62" height="34" rx="4" fill="#EEF1F6" stroke="#9AA3AF" stroke-width="2"/><rect x="158" y="8" width="62" height="34" rx="4" fill="#EEF1F6" stroke="#9AA3AF" stroke-width="2"/><rect x="232" y="8" width="62" height="34" rx="4" fill="#EEF1F6" stroke="#9AA3AF" stroke-width="2"/><rect x="14" y="112" width="17" height="17" rx="2.5" fill="#DD784B"/><rect x="14" y="135" width="17" height="17" rx="2.5" fill="#DD784B"/><rect x="14" y="158" width="17" height="17" rx="2.5" fill="#DD784B"/><line x1="22.5" y1="112" x2="41" y2="42" stroke="#9AA3AF" stroke-width="1.6"/><rect x="37" y="112" width="17" height="17" rx="2.5" fill="#DD784B"/><rect x="37" y="135" width="17" height="17" rx="2.5" fill="#DD784B"/><rect x="37" y="158" width="17" height="17" rx="2.5" fill="#DD784B"/><line x1="45.5" y1="112" x2="41" y2="42" stroke="#9AA3AF" stroke-width="1.6"/><rect x="60" y="112" width="17" height="17" rx="2.5" fill="#DD784B"/><rect x="60" y="135" width="17" height="17" rx="2.5" fill="#DD784B"/><rect x="60" y="158" width="17" height="17" rx="2.5" fill="#DD784B"/><line x1="68.5" y1="112" x2="41" y2="42" stroke="#9AA3AF" stroke-width="1.6"/><rect x="83" y="112" width="17" height="17" rx="2.5" fill="#DD784B"/><rect x="83" y="135" width="17" height="17" rx="2.5" fill="#DD784B"/><rect x="83" y="158" width="17" height="17" rx="2.5" fill="#DD784B"/><line x1="91.5" y1="112" x2="91.5" y2="70" stroke="#DD784B" stroke-width="1.8" stroke-dasharray="4 3"/><circle cx="91.5" cy="62" r="8" fill="#DD784B"/><path d="M 88.6 59.5 a2.9 2.9 0 1 1 4.3 2.4 c-0.9 0.7 -1.4 1.2 -1.4 2.3" fill="none" stroke="#fff" stroke-width="1.7" stroke-linecap="round"/><circle cx="91.5" cy="66.6" r="1.1" fill="#fff"/><rect x="106" y="112" width="17" height="17" rx="2.5" fill="#DD784B"/><rect x="106" y="135" width="17" height="17" rx="2.5" fill="#DD784B"/><rect x="106" y="158" width="17" height="17" rx="2.5" fill="#DD784B"/><line x1="114.5" y1="112" x2="115" y2="42" stroke="#9AA3AF" stroke-width="1.6"/><rect x="129" y="112" width="17" height="17" rx="2.5" fill="#DD784B"/><rect x="129" y="135" width="17" height="17" rx="2.5" fill="#DD784B"/><rect x="129" y="158" width="17" height="17" rx="2.5" fill="#DD784B"/><line x1="137.5" y1="112" x2="115" y2="42" stroke="#9AA3AF" stroke-width="1.6"/><rect x="152" y="112" width="17" height="17" rx="2.5" fill="#DD784B"/><rect x="152" y="135" width="17" height="17" rx="2.5" fill="#DD784B"/><rect x="152" y="158" width="17" height="17" rx="2.5" fill="#DD784B"/><line x1="160.5" y1="112" x2="160.5" y2="70" stroke="#DD784B" stroke-width="1.8" stroke-dasharray="4 3"/><circle cx="160.5" cy="62" r="8" fill="#DD784B"/><path d="M 157.6 59.5 a2.9 2.9 0 1 1 4.3 2.4 c-0.9 0.7 -1.4 1.2 -1.4 2.3" fill="none" stroke="#fff" stroke-width="1.7" stroke-linecap="round"/><circle cx="160.5" cy="66.6" r="1.1" fill="#fff"/><rect x="175" y="112" width="17" height="17" rx="2.5" fill="#DD784B"/><rect x="175" y="135" width="17" height="17" rx="2.5" fill="#DD784B"/><rect x="175" y="158" width="17" height="17" rx="2.5" fill="#DD784B"/><line x1="183.5" y1="112" x2="189" y2="42" stroke="#9AA3AF" stroke-width="1.6"/><rect x="198" y="112" width="17" height="17" rx="2.5" fill="#DD784B"/><rect x="198" y="135" width="17" height="17" rx="2.5" fill="#DD784B"/><rect x="198" y="158" width="17" height="17" rx="2.5" fill="#DD784B"/><line x1="206.5" y1="112" x2="189" y2="42" stroke="#9AA3AF" stroke-width="1.6"/><rect x="221" y="112" width="17" height="17" rx="2.5" fill="#DD784B"/><rect x="221" y="135" width="17" height="17" rx="2.5" fill="#DD784B"/><rect x="221" y="158" width="17" height="17" rx="2.5" fill="#DD784B"/><line x1="229.5" y1="112" x2="229.5" y2="70" stroke="#DD784B" stroke-width="1.8" stroke-dasharray="4 3"/><circle cx="229.5" cy="62" r="8" fill="#DD784B"/><path d="M 226.6 59.5 a2.9 2.9 0 1 1 4.3 2.4 c-0.9 0.7 -1.4 1.2 -1.4 2.3" fill="none" stroke="#fff" stroke-width="1.7" stroke-linecap="round"/><circle cx="229.5" cy="66.6" r="1.1" fill="#fff"/><rect x="244" y="112" width="17" height="17" rx="2.5" fill="#DD784B"/><rect x="244" y="135" width="17" height="17" rx="2.5" fill="#DD784B"/><rect x="244" y="158" width="17" height="17" rx="2.5" fill="#DD784B"/><line x1="252.5" y1="112" x2="263" y2="42" stroke="#9AA3AF" stroke-width="1.6"/><rect x="267" y="112" width="17" height="17" rx="2.5" fill="#DD784B"/><rect x="267" y="135" width="17" height="17" rx="2.5" fill="#DD784B"/><rect x="267" y="158" width="17" height="17" rx="2.5" fill="#DD784B"/><line x1="275.5" y1="112" x2="263" y2="42" stroke="#9AA3AF" stroke-width="1.6"/></svg><div style="display:flex;justify-content:space-between;font-size:0.72rem;font-weight:700;color:#DD784B;"><span>De uitwerkingen van OKx</span><span>fijnmazig</span></div></div>
</div>
<div v-click="3" style="margin-top:0.5rem;padding:0.6rem 1rem;background:var(--np-ink);color:#fff;font-weight:600;font-size:0.98rem;text-align:center;">Inspiratiebron voor de sector; borgen is de volgende opgave</div>

</div>

<!--
Observaties en resultaten, na de lopende band.

Zonder klik, het resultaat: we hebben inmiddels zoveel uitwerkingen en zoveel meters gemaakt dat
er iets ligt om naar te kijken. Leerroute 1 is uitgewerkt tot op processtap, met het
informatiemodel, de platen en de eerste specificaties.

Klik 1, de erkenning: zelfs de hoogste architectuurgremia reageren erop. Het MORA-gremium en de
architectuurboard van Npuls zeggen: dit willen we direct adopteren, dit zijn fantastische
producten. Daarmee is OKx een inspiratiebron geworden voor de sector en voor het Npuls-programma.

Klik 2, de complicatie, met het beeld rechts. Bovenin de bestaande fundamenten: een paar grote
blokken, op hoofdlijnen. Onderin wat OKx heeft uitgewerkt: veel kleine blokken, fijnmazig. Een
deel hangt netjes aan een fundament. Bij een deel staat een vraagteken: daar is het fundament nog
niet diep genoeg om deze diepgang aan op te hangen. Men wil het adopteren, maar we zijn nog niet
ver genoeg om het te borgen. Borging is lastig.

Klik 3: beide zijn waar. We zijn een inspiratiebron, en borgen is de volgende opgave. Dat sluit
aan op de statusladder na de demo: de bovenste treden zijn nog leeg.

Te controleren door de spreker: de reacties van het MORA-gremium en de architectuurboard van Npuls
zijn een waarneming van de spreker en staan niet in de repositories. Op de slide staat "willen dit
overnemen"; pas dat aan als het nog geen uitgesproken besluit is maar een eerste reactie, want
deze slide kan worden doorgestuurd.

Toon: de complicatie is geen tekort van die gremia. De fundamenten zijn gemaakt voor een ander
detailniveau.
-->
---

<!-- DIVIDER DEMO -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide14.PNG);"></div>

<div class="flex items-center justify-center h-full">
  <div style="text-align: center;">
    <p class="eyebrow" style="color: rgba(255,255,255,0.85);">Deel 4</p>
    <h1 style="color: #FFFFFF !important; font-size: 2.8rem;">Demo van producten</h1>
    <p style="color: rgba(255,255,255,0.88); font-size: 1.15rem; margin-top: 0.5rem;">En werken met een agent</p>
  </div>
</div>

<!--
Twee delen: eerst langs de producten, per stap van de ring een document. Daarna live laten zien
hoe het werken met een agent gaat.
-->
---

<!-- DEMO: LINKS PER STAP -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<div class="fill">

# Per stap een product

<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:0.5rem;margin-top:0.4rem;"><a href="https://github.com/Npuls-OKx/meta/blob/dev/project/context.md#aanleiding" target="_blank" style="text-decoration:none;border-bottom:none;display:flex;align-items:center;gap:0.6rem;background:#fff;border:1px solid var(--np-light-gray);border-left:5px solid #3D68EC;padding:0.55rem 0.7rem;"><span style="width:1.3rem;height:1.3rem;border-radius:50%;background:#3D68EC;color:#fff;font-size:0.7rem;font-weight:700;display:flex;align-items:center;justify-content:center;flex:none;">1</span><span style="font-size:1.5rem;display:flex;color:#3D68EC;flex:none;"><carbon-help /></span><span><span style="display:block;font-weight:700;font-size:0.86rem;color:var(--np-ink);">Probleem</span><span style="display:block;font-size:0.78rem;color:var(--np-blue);text-decoration:underline;">De aanleiding</span></span></a><a href="https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/requirementsboom/stories.md" target="_blank" style="text-decoration:none;border-bottom:none;display:flex;align-items:center;gap:0.6rem;background:#fff;border:1px solid var(--np-light-gray);border-left:5px solid #3D68EC;padding:0.55rem 0.7rem;"><span style="width:1.3rem;height:1.3rem;border-radius:50%;background:#3D68EC;color:#fff;font-size:0.7rem;font-weight:700;display:flex;align-items:center;justify-content:center;flex:none;">2</span><span style="font-size:1.5rem;display:flex;color:#3D68EC;flex:none;"><carbon-user-favorite /></span><span><span style="display:block;font-weight:700;font-size:0.86rem;color:var(--np-ink);">User story</span><span style="display:block;font-size:0.78rem;color:var(--np-blue);text-decoration:underline;">De stories</span></span></a><a href="https://github.com/Npuls-OKx/meta/issues/283" target="_blank" style="text-decoration:none;border-bottom:none;display:flex;align-items:center;gap:0.6rem;background:#fff;border:1px solid var(--np-light-gray);border-left:5px solid #3D68EC;padding:0.55rem 0.7rem;"><span style="width:1.3rem;height:1.3rem;border-radius:50%;background:#3D68EC;color:#fff;font-size:0.7rem;font-weight:700;display:flex;align-items:center;justify-content:center;flex:none;">3</span><span style="font-size:1.5rem;display:flex;color:#3D68EC;flex:none;"><carbon-list-checked /></span><span><span style="display:block;font-weight:700;font-size:0.86rem;color:var(--np-ink);">Acceptatiecriteria</span><span style="display:block;font-size:0.78rem;color:var(--np-blue);text-decoration:underline;">Een issue met criteria</span></span></a><a href="https://github.com/Npuls-OKx/Public/blob/dev/Referentiemateriaal/requirementsboom/README.md" target="_blank" style="text-decoration:none;border-bottom:none;display:flex;align-items:center;gap:0.6rem;background:#fff;border:1px solid var(--np-light-gray);border-left:5px solid #3D68EC;padding:0.55rem 0.7rem;"><span style="width:1.3rem;height:1.3rem;border-radius:50%;background:#3D68EC;color:#fff;font-size:0.7rem;font-weight:700;display:flex;align-items:center;justify-content:center;flex:none;">4</span><span style="font-size:1.5rem;display:flex;color:#3D68EC;flex:none;"><carbon-document /></span><span><span style="display:block;font-weight:700;font-size:0.86rem;color:var(--np-ink);">Requirements</span><span style="display:block;font-size:0.78rem;color:var(--np-blue);text-decoration:underline;">De requirementsboom</span></span></a><a href="https://github.com/Npuls-OKx/meta/blob/dev/project/leesroute.md#deel-5-producten" target="_blank" style="text-decoration:none;border-bottom:none;display:flex;align-items:center;gap:0.6rem;background:#fff;border:1px solid var(--np-light-gray);border-left:5px solid #00AF81;padding:0.55rem 0.7rem;"><span style="width:1.3rem;height:1.3rem;border-radius:50%;background:#00AF81;color:#fff;font-size:0.7rem;font-weight:700;display:flex;align-items:center;justify-content:center;flex:none;">5</span><span style="font-size:1.5rem;display:flex;color:#00AF81;flex:none;"><carbon-assembly-cluster /></span><span><span style="display:block;font-weight:700;font-size:0.86rem;color:var(--np-ink);">Producten</span><span style="display:block;font-size:0.78rem;color:var(--np-blue);text-decoration:underline;">De producten in de leesroute</span></span></a><a href="https://github.com/Npuls-OKx/meta/milestone/24" target="_blank" style="text-decoration:none;border-bottom:none;display:flex;align-items:center;gap:0.6rem;background:#fff;border:1px solid var(--np-light-gray);border-left:5px solid #00AF81;padding:0.55rem 0.7rem;"><span style="width:1.3rem;height:1.3rem;border-radius:50%;background:#00AF81;color:#fff;font-size:0.7rem;font-weight:700;display:flex;align-items:center;justify-content:center;flex:none;">6</span><span style="font-size:1.5rem;display:flex;color:#00AF81;flex:none;"><carbon-map /></span><span><span style="display:block;font-weight:700;font-size:0.86rem;color:var(--np-ink);">Implementatieplan</span><span style="display:block;font-size:0.78rem;color:var(--np-blue);text-decoration:underline;">De mijlpaal per leerroute</span></span></a><a href="https://github.com/Npuls-OKx/meta/blob/dev/architecture/model/informatiemodel/leerroute-uitwerking-model-lr1-jochem.md" target="_blank" style="text-decoration:none;border-bottom:none;display:flex;align-items:center;gap:0.6rem;background:#fff;border:1px solid var(--np-light-gray);border-left:5px solid #DD784B;padding:0.55rem 0.7rem;"><span style="width:1.3rem;height:1.3rem;border-radius:50%;background:#DD784B;color:#fff;font-size:0.7rem;font-weight:700;display:flex;align-items:center;justify-content:center;flex:none;">7</span><span style="font-size:1.5rem;display:flex;color:#DD784B;flex:none;"><carbon-build-tool /></span><span><span style="display:block;font-weight:700;font-size:0.86rem;color:var(--np-ink);">Uitvoeren</span><span style="display:block;font-size:0.78rem;color:var(--np-blue);text-decoration:underline;">Jochem in het informatiemodel</span></span></a><a href="https://github.com/Npuls-OKx/meta/blob/dev/architecture/docs/mappingsessies-instellingen/README.md" target="_blank" style="text-decoration:none;border-bottom:none;display:flex;align-items:center;gap:0.6rem;background:#fff;border:1px solid var(--np-light-gray);border-left:5px solid #DD784B;padding:0.55rem 0.7rem;"><span style="width:1.3rem;height:1.3rem;border-radius:50%;background:#DD784B;color:#fff;font-size:0.7rem;font-weight:700;display:flex;align-items:center;justify-content:center;flex:none;">8</span><span style="font-size:1.5rem;display:flex;color:#DD784B;flex:none;"><carbon-checkmark-outline /></span><span><span style="display:block;font-weight:700;font-size:0.86rem;color:var(--np-ink);">Testen</span><span style="display:block;font-size:0.78rem;color:var(--np-blue);text-decoration:underline;">De sessies met scholen</span></span></a><a href="https://github.com/Npuls-OKx/meta/blob/dev/project/release-management-en-versionering.md" target="_blank" style="text-decoration:none;border-bottom:none;display:flex;align-items:center;gap:0.6rem;background:#fff;border:1px solid var(--np-light-gray);border-left:5px solid #DD784B;padding:0.55rem 0.7rem;"><span style="width:1.3rem;height:1.3rem;border-radius:50%;background:#DD784B;color:#fff;font-size:0.7rem;font-weight:700;display:flex;align-items:center;justify-content:center;flex:none;">9</span><span style="font-size:1.5rem;display:flex;color:#DD784B;flex:none;"><carbon-locked /></span><span><span style="display:block;font-weight:700;font-size:0.86rem;color:var(--np-ink);">Borgen</span><span style="display:block;font-size:0.78rem;color:var(--np-blue);text-decoration:underline;">Releasebeheer</span></span></a></div>

</div>

<!--
Elke kaart is een link en opent in een nieuw tabblad. Loop ze niet alle negen langs; kies er drie
of vier die bij de vragen uit de zaal passen.

1. Probleem: de aanleiding in project/context.md, met de zes use-cases en de vier keuzeniveaus.
2. User story: de stories in de requirementsboom, in de publieke repository.
3. Acceptatiecriteria: meta issue 283, de eerste fase van de uitwerking voor Jochem. Bovenaan de
   story, daaronder de criteria.
4. Requirements: de requirementsboom, van opdracht via doelen en epics naar features en stories.
5. Producten: deel 5 van de leesroute, met de productopdeling.
6. Implementatieplan: de mijlpaal "Instellingsreizen per leerroute" op GitHub.
7. Uitvoeren: de opleiding van Jochem in het informatiemodel, 67 platen over acht fasen. Dit is
   het document om het langst bij stil te staan: wijs aan wat de zaal bij Jochem noemde.
8. Testen: de mappingsessies met instellingen.
9. Borgen: release-management en versionering.

Daarna de live demo: laten zien hoe het werken met een agent gaat. Kies een kleine taak die in
een paar minuten klaar is, bijvoorbeeld een schrijfstijlreview op een alinea of een plaat uit het
model. Neem het vooraf op als reserve.

Controleer de links voor de sessie: ze wijzen naar de branch dev van beide repositories. Als meta
privaat wordt, werken de links alleen voor wie toegang heeft.
-->
---

<!-- STATUSLADDER -->
<div style="position:absolute;inset:0;background:#fff;display:flex;flex-direction:column;padding:0.7rem 0.9rem 0.8rem;">
<div style="flex:1;min-height:0;display:flex;align-items:center;justify-content:center;"><img src="/platen/status-nu-ladder.svg" style="width:100%;height:100%;object-fit:contain;" /></div>
<div style="display:grid;grid-template-columns:1fr auto 1fr;gap:0.6rem;align-items:stretch;margin-top:0.4rem;">
<div style="background:var(--np-orange);color:#fff;font-weight:700;font-size:0.98rem;text-align:center;padding:0.5rem 0.8rem;">We staan aan het begin, en de fabriek loopt</div>
<div class="np-arrow" style="display:flex;align-items:center;">&#8594;</div>
<div style="background:var(--np-green);color:#fff;font-weight:700;font-size:0.98rem;text-align:center;padding:0.5rem 0.8rem;">Naar stabiele, geborgde, bekrachtigde producten</div>
</div>
</div>

<!--
De eerlijke stand, uit de leesroute en project/status.md: alle producten van OKx op de
statusladder, stand 30 oktober 2026.

Leeswijzer: zeven treden, van vraag en wens onderaan tot bekrachtigd bovenaan. Elk product staat
op de trede die zegt hoe ver de besluitvorming erover is. De oranje band laat zien waar het werk
nu beweegt: tussen status 1 en 4, heen en weer.

Wat opvalt:
- Het meeste staat op concept en voorstel: leerroute 1, de begrippenlijst, de hoofdplaat, het
  informatiemodel, de besluiten, de schema's.
- Besloten in OKx: de dertien principes en de uitgangspunten.
- Gereleased: koppelvlakspecificatie 0.0.1, augustus 2026. Die kreeg geen review en is uit
  gebruik.
- Bekrachtigd: leeg. Er is nog geen set waarvan de sector heeft gezegd dat zij zich eraan houdt.

De boodschap: we staan aan het begin, maar de fabriek loopt. Er komt elke week werk van de band,
en het wordt stabieler. Waar we naartoe werken zijn stabiele, geborgde, bekrachtigde producten:
de bovenste twee treden.

Een status zegt hoe hard de inhoud is, niet hoe goed het werk is. Een concept is een uitnodiging
om mee te denken.

De plaat is bijgesneden: de toelichtende tekst eronder is weggelaten om de ladder groot te tonen.
Controleer voor de sessie of de stand van 30 oktober nog klopt.
-->
---

<!-- AFSLUITING -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide3.PNG);"></div>

<div class="fill">

# Eén afspraak, één werkwijze

<div style="display:flex;align-items:center;gap:0.9rem;background:#fff;border:1px solid var(--np-light-gray);border-left:5px solid var(--np-orange);padding:0.7rem 1.1rem;margin-top:0.3rem;"><svg width="40" height="40" viewBox="0 0 44 44" style="flex:none;"><circle cx="22" cy="22" r="21" fill="#E9A27F"/><path d="M16 17 a6 6 0 1 1 9 5 c-2 1.5 -3 2.5 -3 5" fill="none" stroke="#fff" stroke-width="3.2" stroke-linecap="round"/><circle cx="22" cy="33" r="2.1" fill="#fff"/></svg><div><div class="eyebrow" style="margin:0;">Vraag aan de zaal</div><div style="font-size:1.1rem;font-weight:600;color:var(--np-ink);">Waar zou deze werkwijze jou kunnen helpen?</div></div></div>

<div class="np-grid-3" style="margin-top: 0.7rem; align-items: stretch;"><div style="background:#fff;border:1px solid var(--np-light-gray);border-top:4px solid var(--np-blue);padding:0.6rem 0.8rem;display:flex;flex-direction:column;align-items:center;text-align:center;gap:0.25rem;"><img src="/platen/qr-werkomgeving.svg" style="width:7.2rem;height:7.2rem;display:block;" /><div style="font-weight:700;font-size:0.98rem;color:var(--np-ink);">De werkomgeving</div><a href="https://github.com/Npuls-OKx/meta" style="font-size:0.8rem;">github.com/Npuls-OKx/meta</a></div><div style="background:#fff;border:1px solid var(--np-light-gray);border-top:4px solid var(--np-green);padding:0.6rem 0.8rem;display:flex;flex-direction:column;align-items:center;text-align:center;gap:0.25rem;"><img src="/platen/qr-leesroute.svg" style="width:7.2rem;height:7.2rem;display:block;" /><div style="font-weight:700;font-size:0.98rem;color:var(--np-ink);">De leesroute</div><a href="https://github.com/Npuls-OKx/meta/blob/dev/project/leesroute.md" style="font-size:0.8rem;">45 minuten, door beide repositories</a></div><div style="background:#fff;border:1px solid var(--np-light-gray);border-top:4px solid var(--np-orange);padding:0.6rem 0.8rem;display:flex;flex-direction:column;align-items:center;text-align:center;gap:0.25rem;"><span style="display:flex;font-size:3.2rem;color:var(--np-orange);height:7.2rem;align-items:center;"><carbon-email /></span><div style="font-weight:700;font-size:0.98rem;color:var(--np-ink);">Contact</div><span style="font-size:0.8rem;color:var(--np-dark-gray);">niek.derksen@surf.nl</span></div></div>

</div>

<!--
Sluit interactief af zoals het begon. Begin met de vragen die tijdens de demo in de chat zijn
gezet.

De vraag aan de zaal laat collega's zelf benoemen waar de aanpak in hun eigen opdracht zou
helpen. Dat is voor de zaal de winst, en voor de beoordeling het bewijs dat de werkwijze
overdraagbaar is.

De twee QR-codes leiden naar de werkomgeving (github.com/Npuls-OKx/meta) en de leesroute
(project/leesroute.md op de branch dev). Laat de slide staan tijdens het gesprek, zodat de zaal
kan scannen. Scan ze zelf een keer voor de sessie.

Het contactadres is dat uit de README van Npuls-OKx/meta; vervang het als voor deze sessie een
ander adres past.
-->
---

<!-- 15. AFSLUITSLIDE -->
<div class="np-bg" style="background-image: url(/npuls/powerpoint_slides/Slide17.PNG);"></div>
