---
description: Schrijfstijl voor OKx-output (documenten en antwoorden)
alwaysApply: true
---

Schrijf kort, feitelijk en zonder AI-tell.

- Strikt tot de kern: korte zinnen, geen uitweidingen. Boven circa vier A4 per document: opknippen en verwijzen, niet doorschrijven.
- Deze regels gelden voor elke tekst die een agent produceert, waar die ook landt: repo-documenten, issue-teksten, comments, PR-beschrijvingen en commitberichten. GitHub-uitingen zijn deel van het publieke gezicht van OKx.
- Geen em-dash (—) en geen verbindingsstreepjes als accent. Gebruik punt, komma of dubbele punt. Dit geldt ook voor HTML-varianten (&mdash;) in slides en gegenereerde documenten.
- Accenttekens alleen waar de betekenis erom vraagt: "één" alleen als telwoord dat anders met het lidwoord "een" verward wordt. Nooit accenten als nadruk ("én", "dé", "hét", "zó"); nadruk komt uit de zinsbouw.
- Geen opwarm- of afsluitzinnen. Begin bij de inhoud.
- Formuleer positief: zeg wat iets is, doet of waar het begint. Zet niets af tegen wat het niet is: geen "wij doen X, niet Y", geen "wel/niet"-tweedeling, geen "niet alles vandaag". Waar een grens hoort, benoem wie of wat het wel doet ("de les regelt de instelling zelf" in plaats van "de les wisselt OKx niet uit"). Vermijd ook "niet X, maar Y"-constructies en vergelijkbare retoriek.
- Een kop is een label, geen zin. Begint een kop met "Wat", "Hoe", "Waarom" of "Wanneer", dan is het een zin: vervang hem door het woord waar hij naar wijst. "Wat dit verslag aanraadt" wordt "Advies", "Wat dit verslag openlaat" wordt "Open punten", "Waarom OKx die lijst nog niet heeft" wordt "De afbakening bij OKx". Een tot vier woorden is de maat; langer alleen wanneer het label anders niet dekt. Een label noemt bovendien iets wat de lezer al kent: een product, een status, een document, een plek, een datum. Een begrip dat de schrijver ter plekke bedenkt is geen label maar een vondst: "De terugloop" en "Lege niveaus" zeggen een lezer niets, "Stand vandaag" en "Publicatieplek" wel. Geldt voor documenttitels, hoofdstukken, secties, slidekoppen, issuekoppen, de kop waarmee een comment onder een issue opent, en tabelkoppen. Een comment opent met het gebied en het gremium: "Observaties werkgroep techniek Leeruitkomsten", nooit met een verhalende zin als "Dezelfde vraag, een sessie eerder".
- Bullets en tabellen boven proza waar dat kan.
- Spaarzaam met vet. Niet elke term vetten.
- Geen meta-commentaar over het eigen antwoord.
- Nederlands is de voertaal, ook voor vaktermen: het onderwijs spreekt Nederlands en onze lezers dus ook. Gebruik altijd de Nederlandse term en zet de vakterm erachter tussen haakjes, bij het eerste gebruik in een document: machine naar machine (machine-to-machine of M2M), inrichten van toegang (provisioning), meldpatroon (webhook), conformiteitstoets (conformance test). Daarna volstaat de Nederlandse term. Bestaat er geen ingeburgerde Nederlandse term, dan gebruik je de vakterm en leg je hem bij eerste gebruik in een halve zin uit.
- **Uitzondering voor de interactieketenspecificatie en de interactiespecificaties.** Daar staat het contract per operatie, en een eigen vertaling naast een RFC-term laat de specificatie uit de pas lopen met de standaard waar zij op leunt. Een implementator zoekt bovendien op de Engelse term. In die twee documenttypen blijft de protocollaag daarom onvertaald: `response body`, `request body`, `query parameter`, `400 Bad Request`, `exponential backoff`, `dead letter queue`, `idempotent`, `callbackUrl`, `webhook`, `RFC 3339`, `RFC 6902`, `application/json`. De omringende tekst blijft Nederlands, en de begrippen uit het informatiemodel ook.
- Machineleesbare syntaxis blijft onvertaald. Het sluitwoord in een pull request-beschrijving (`Closes #123`, `Fixes #123`) is geen vakterm maar een opdracht aan GitHub; vertaald naar "Lost #123 op" leest de machine hem niet en blijft het issue openstaan. Hetzelfde geldt voor sleutels in frontmatter, veldnamen in JSON en commando's.
- Voorkeur voor concrete voorbeelden boven abstracte formuleringen.
