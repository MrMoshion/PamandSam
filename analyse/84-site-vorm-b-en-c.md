# 84 · pamandsam.com: de vorm van B (rug aan rug) en C (de stapel)

*4 december 2026. Edu: "Kies dan zelf een vorm of twee en werk die uit." Gaat verder op 82 (routes) en 83 (UX-bevindingen). Hulpskill: `design:ux-copy`. Het is een klikbaar prototype in `site/tweespraak/`; de beelden staan in `analyse/screenshots/84/`.*

## Mijn keuze
- **B als hoofdvorm.** Dit lost het meeste op met de minste ingreep:
  - het gesprek en het aanbod staan elk op een eigen plek;
  - je begint met schrijven, niet met een formulier;
  - het product van Pardo blijft hetzelfde, alleen het begin en het einde veranderen.
- **C als tweede vorm.** Dit is de ongemakkelijke route: geen chat, maar drie vragen op vellen, en jouw slot. C deelt de uitlegpagina met B, dus je kunt de twee producten zuiver naast elkaar leggen.
- **A heb ik laten liggen.** De kantlijn werkt niet op een telefoon, en daar zit de gebruiker om 23:00.

## Het systeem (Tweespraak, zo eenvoudig mogelijk)
- **Papier en inkt.** Papier #ECE9E2, het vel #F6F4EF, inkt #15171C, grafiet #4A4C52. Er is geen andere kleur.
- **Geel (#F4E04D) is alleen voor jouw markering.** Tik op een zin van jezelf, dan wordt hij geel. Geel is nooit een knop en nooit een melding.
- **De letters:**
  - Pam spreekt in Newsreader cursief, Sam in Newsreader romein;
  - jij schrijft in Hanken Grotesk, en de interface staat ook in die letter;
  - de naam staat er altijd bij, met "· AI".
- **Drie lettergroottes:** 15, 19 en 30 px.
  - 30 voor de eerste vraag en de koppen;
  - 19 voor het gesprek;
  - 15 voor namen, feiten en de voet.

  Dat is automatisch nagemeten op alle schermen.
- **Geen kort woord alleen op de laatste regel, geen afbreekstreepjes,** en geen tekst die buiten het scherm loopt. Ook dat is nagemeten, op 390 en 1280 px breed.
- **Het logo** is "Pam & Sam" in Newsreader. Het beeldmerk (de cursor of de dubbele punt) is nog open; het hoort niet op deze pagina's.

## B. Rug aan rug
**Beginnen** (`index.html`):
- Bovenaan staat één regel: "Iedereen worstelt weleens met zichzelf."
- Daaronder staan Pam en Sam, die elk een eigen vraag stellen. Daaronder schrijf jij.
- Je kiest door je zin te sturen: "Naar Pam" of "Naar Sam". Kiezen en beginnen zijn zo één handeling.
- Onder de knoppen staan twee regels:
  - je praat met AI, en gratis gesprekken bewaren we niet;
  - zes vragen gratis, zonder e-mailadres, en 113.
- Er is geen e-mailadres, geen kaartjes, geen video en geen tweede chatvenster.

**Het gesprek:**
- Een rustige balk toont "Vraag 2 van 6, gratis" en "Wissel naar Sam".
- Pam antwoordt bedachtzamer dan Sam: zij doet er 1,8 seconde over, hij 0,9.
- Na je eerste bericht staat er één keer: "Tik op een zin van jezelf om hem geel te markeren."
- Wissel je van stem, dan zegt de ander: "Sam hier. Ik heb meegelezen." De taal blijft altijd die van de pagina; dat is getest op de Engelse pagina, met de wissel vóór het eerste antwoord.

**Het einde:**
- Bij vraag 5 zegt Pam of Sam dat het gesprek naar een einde gaat.
- Na vraag 6 volgt "Wat neem je mee?", en dan jouw slot: "Jouw laatste woord. Hierop antwoordt niemand."
- Pas daarna komt het aanbod: "Dit gesprek is van jou."
  - je kunt het bewaren als tekst;
  - verder gaan kan voor €9,99 per maand of €99,90 per jaar, in hetzelfde gesprek;
  - je e-mailadres vragen we pas bij het betalen;
  - je kunt ook kiezen voor "Klaar voor nu".
- Er is geen klok en geen "dit is precies het punt waarop het gaat werken".

**Druk (429):**
- **In het gesprek** blijft je tekst in het veld staan, met de melding "Het is even druk. Je tekst staat nog in het veld. Probeer het over een minuut opnieuw." Te zien met `index.html?druk=1`.
- **Op de server** komt er een eigen pagina (`druk.html`): "Het is even druk. Je hebt niets fout gedaan." Met een knop terug, en met 112 en 113. Voor nginx: `limit_req_status 429; error_page 429 /druk.html;`.

**Lezen** (`lees.html`):
- Alles uit Edu's lijst staat op één vel, elk onderdeel één keer, met de naam in de kantlijn:
  - wat het is, hoe het gaat, Pam en Sam;
  - wat het kost, wie meeleest;
  - waarom geen gratis chatbot;
  - Caren;
  - wat het niet is (geen therapie, 112, 113 en findahelpline.com);
  - de drie onderwerpen, de vragen, inloggen en contact.
- **Weg:** de mail na drie dagen, "Deel jouw ervaring", de citaten, de emoji's, "begeleiding" en het tweede chatvenster.

**Het menu:** Pam & Sam · Wat is dit? · EN · Inloggen. Elke bestemming heeft één knop.

## C. De stapel
- **Beginnen** (`stapel.html`): "Drie vragen, één per vel. Jij schrijft de antwoorden. Wie stelt ze?" Je kiest de hand door op de eerste vraag te tikken: Pam cursief, Sam romein.
- **Eén vel per vraag.** Onder het vel zie je de randen van de vellen die nog komen, zodat je eerlijk ziet hoe ver je bent.
- **Het slot:** na drie vragen volgt "Wat neem je mee?", als jouw slot, met de knop "Leg neer".
- **Het blad:** daarna zie je al je antwoorden op één blad, dat van jou is. Je kunt het bewaren als tekst.
- **Gratis:** twee stapels, en dat zijn zes vragen. Daarna €9,99 per maand of €99,90 per jaar.
- **Bij een praktijk** is C vrijwel direct het voortraject dat Caren wilde (80): maximaal drie vragen, en het eindigt met wat je meeneemt naar het gesprek.

## Kritische lezing
- **B is nog steeds een chat.** Het eigene zit in de letter, het slot en de markering. Zonder die drie is het een nette chatbox. Het idee is sterker dan de vorm, en dat is een risico.
- **B, het begin:** twee grote vragen boven één invoerveld zijn helder. Maar iemand kan denken dat hij beide vragen moet beantwoorden. Dat moeten echte gebruikers uitwijzen.
- **C is rustiger en eigener,** maar drie vragen kunnen te weinig zijn voor wie veel kwijt wil. En het product moet anders: elke volgende vraag moet op je vorige antwoord gebouwd zijn. Dat bouwt Pardo, niet de site.
- **Het geel** werkt alleen als mensen ontdekken dat ze kunnen tikken. De hint staat er één keer. Of dat genoeg is, is niet getest.
- **De zin over AI en bewaren is nog niet definitief.** Welke AI-dienst de antwoorden maakt, en of die de tekst tijdelijk bewaart, moet Pardo bevestigen (AVG artikel 9).
- **Niet gedaan:**
  - de toets van de betaalmuur met `dark-pattern-check`;
  - de volledige toets op toegankelijkheid met `design:accessibility-review`.

  Wel gedaan: aanraakvlakken van minstens 44 px, een zichtbare focus, markeren met het toetsenbord, en beweging die uitgaat bij "reduced motion".
- **De Engelse versie** is er alleen voor het gesprek van B. De uitlegpagina en C zijn nog alleen Nederlands.

## Open voor Edu
1. B, C, of B nu en C als voortraject voor praktijken?
2. De herozin. Live staat er "Iedereen worstelt weleens met zichzelf. Bespreek het met Pam of Sam. Jij komt op het antwoord." Edu noemde "Praat het door met Pam of Sam. Je vindt het antwoord in jezelf." Ik heb de eerste regel van de live zin gebruikt, en het tweede deel staat nu als kop op de uitlegpagina.
3. Vervangt Tweespraak de richtingen register en Couture? Dat is ingrijpend, en daar wacht ik op akkoord.
