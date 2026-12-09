# Signaleringen en openstaande punten

Zes signaleringen. S1 is besloten en S4 deels; de andere vragen een besluit voordat een eenheid vastligt. De rij zegt wat er is aangetroffen en welk besluit dat vraagt; de eenheid waar zij valt staat in de [interactieketenspecificatie](README.md).

| Nr | Signalering | Besluit |
|---|---|---|
| S1 | Beeld F4-09 laat Jochems verbintenissen op de geroosterde gelegenheden in de kernregistratie landen, en hoofdplaat v1.7 draagt daarvoor de stroom `Ontsluiten planninggroepen met studenten` van het roostersysteem naar de kernregistratie. De sectorarchitect zegt dat de kernregistratie niets van het rooster hoeft te weten | Besloten op 9 december 2026: elk component houdt zijn eigen verbintenissen, en de kernregistratie alleen de bekostigde. De geroosterde verbintenis landt in het studentkeuzesysteem (IS-SI-05), waarvoor v1.7 een eigen stroom draagt. Of de stroom naar de kernregistratie van de plaat af gaat, is een vraag voor de hoofdplaat |
| S2 | Beeld F4-05 laat de summatieve resultaatstructuur ook naar de kernregistratie gaan, voor de verantwoording van de studievoortgang aan RIO. De bron zegt daarbij: idealiter staan alle resultaten in het volgsysteem in dynamische structuren die meegroeien met de keuzes van de student, en gaan alleen de eindresultaten naar de kernregistratie ter verantwoording van diplomering. Huidige studentinformatiesystemen vragen eerst een vaste summatieve structuur om een opleiding inschrijfbaar te maken. Hoofdplaat v1.7 draagt geen stroom van de catalogus naar de kernregistratie met deze lading | of die stroom erbij komt, of de kernregistratie haar via het studentvolgsysteem krijgt. Deze keten legt de resultaatstructuur bij het volgsysteem (IS-SI-07) en neemt over de kernregistratie geen besluit |
| S3 | Beeld F3-07 laat de voorziening voor centraal aanmelden na de intake de inschrijving, de student en de verbintenissen aan de kernregistratie leveren. Deze keten laat de aanmelding binnenkomen (IS-SI-01) en de inschrijving in de kernregistratie ontstaan, omdat het intakesysteem buiten scope valt | welk component de inschrijving maakt: de voorziening, of de kernregistratie op de aanmelding |
| S4 | Beeld F4-10 laat de student, zijn verbintenissen en zijn groep vanuit het roostersysteem naar het leermanagementsysteem gaan, met de zin: de bron is het roostersysteem en niet de kernregistratie. Deze keten legt de bron bij de kernregistratie (IS-SI-06), op het andere been van de junctie met IS-SI-02 | Deels besloten op 9 december 2026: de kernregistratie levert alleen de bekostigde verbintenissen (IS-SI-06). Welke koppeling de verbintenissen op de onderwijseenheid en de gelegenheden naar de leeromgeving brengt, volgt na de herziening van fase 4 |
| S5 | Beeld F3-08 laat ook de verbintenis op de onderwijseenheid van de kernregistratie naar het studentkeuzesysteem gaan. Na het besluit van 9 december 2026 houdt de kernregistratie alleen de bekostigde verbintenissen, en IS-SI-02 draagt die verbintenis niet meer | welk component de verbintenis op een onderwijseenheid buiten een keuzedeel maakt, en de regel bij F3-08 in de regeltabel |
| S6 | De toestand `geroosterd` op de verbintenis (`scheduled-enrolment.json`, IS-SI-05) kan een afgeleide stand zijn: zij volgt uit het bestaan van een `Lesgelegenheid verbintenis`. De keuzedeelketen draagt dezelfde vraag | of `geroosterd` afgeleid wordt in plaats van als eigen toestand bijgehouden |

## Wat buiten deze keten valt

| Wat | Waarom |
|---|---|
| Hoe een student zich bij de voorziening voor centraal aanmelden meldt (F3-03) | AII beschrijft dat deel |
| Het intakesysteem, en daarmee de beelden F3-05 en F3-06 | Buiten scope. Dat een aanmelding een inschrijving wordt is een toestandswijziging binnen de kernregistratie en geen koppeling. Het component draagt op v1.7 dan ook geen enkele stroom |
| De inrichting van het studentkeuzesysteem: `Onderwijsprogramma aanbod` vanuit de catalogus, `Onsluiten geplande leergelegenheden (capaciteit)` vanuit het planningssysteem en `Ontsluiten van geroosterde leergelegenheden (detail en capaciteit)` vanuit het roostersysteem | Drie stromen die het studentkeuzesysteem inrichten voordat een student kiest. Zij zijn voorwaarde voor deze keten en landen als eenheid in de keuzedeelketen |
| De stroom van het studentkeuzesysteem terug naar de kernregistratie, met `Student Opleidingprogramma verbintenis (type: keuzedeel/credential)` | Komt aan de orde bij de keuzedeelketen; hier kiest de student nog niets |

## Verder open

| Punt | Stand |
|---|---|
| Beeld F4-11 laat de verbintenissen op alle niveaus in het studentvolgsysteem landen; v1.7 draagt daarvoor een stroom van het studentkeuzesysteem naar het studentvolgsysteem | Het studentvolgsysteem krijgt alle verbintenissen, om de voortgang van de student binnen de instelling te volgen (besluit 9 december 2026). De stroom hoort bij de keuzedeelketen. Het volgsysteem krijgt met IS-SI-07 wel de resultaatstructuur; langs welke weg de verbintenissen daar komen, staat open |
| Het studentkeuzesysteem ontvangt in deze keten verbintenissen en een rooster, terwijl zijn naam naar keuzes verwijst | De keuzedeelketen werkt met hetzelfde component; daar hoort de vraag of die naam de lading dekt |
| De vier bevindingen van de tegenlezing die de bronvraag betwisten (F3-05, F3-07, F3-08, F4-05) | F3-05 en F3-07 raken de intake en vallen daarmee buiten scope; F3-08 en F4-05 komen terug bij IS-SI-02 |
| Zes van de zes stromen die deze keten draagt, staan op v1.7 zonder koppelingspecificatie | Deze keten is daarmee geheel voorstel, anders dan de keten onderwijsaanbod waar OC-P&R, OC-SIS en OC-LMS al vastlagen |
| Fase 4 van de leerroute scenario uitwerking is in herziening: plannen, conceptrooster en roosteren gaan uit elkaar | IS-SI-03 tot en met IS-SI-06 en de signaleringen S4 en S6 gaan na die herziening opnieuw langs de regeltabel |
