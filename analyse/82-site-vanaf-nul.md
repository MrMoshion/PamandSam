# 82 · pamandsam.com vanaf nul: analyse en schetsronde

*4 december 2026. Opdracht van Edu: begin vanaf nul, bekijk de site, analyseer haar en maak haar veel beter, met alle vrijheid. Gewerkt volgens de skill studio-edu-ontwerpproces: eerst begrijpen, dan het cliché, dan ideeën (idee, vraag, wat overblijft), dan routes. Er is nog geen vorm; die volgt pas als Edu sporen kiest. Dit vervangt analyse 81.*

**Bron:** de live site, gelezen op 4 december 2026 als HTML: de Nederlandse en de Engelse voorpagina, de tekst, de links en de code.
- **Wat niet lukte:** schermbeelden maken met een automatische browser. Die krijgt de kale 429-pagina van de server. Een gewone browser krijgt die niet.
- **Hoe de site eruitziet,** heb ik afgeleid uit de schermbeelden in `analyse/screenshots/` (19 november). Wat ik niet in een browser heb kunnen nagaan, staat erbij als "niet nagegaan".

---

## 1. De site nu

**De omvang:** 2.345 woorden op de voorpagina, in 14 delen. Het zijn er ongeveer 16 telefoonschermen.
1. inloggen;
2. kop met chatvoorbeeld;
3. onderwerpen;
4. drie stappen;
5. Pam of Sam, met een tweede chatvenster;
6. tarieven;
7. twee principes;
8. Caren;
9. waarom geen gratis chatbot;
10. geen therapie;
11. tien vragen;
12. delen;
13. contact en "deel jouw ervaring";
14. een citaat met een laatste knop, en de voet.

**Wat goed is.** Dit blijft, en het meeste staat er al:
- **De belofte:** Pam en Sam stellen vragen, en jij komt zelf op het antwoord. Het staat er alleen vier keer, in vier andere woorden.
- **"Waarom niet gewoon een gratis chatbot?"** Dit is de sterkste positionering op de site (dat zei 01 al). Hij staat op scherm 12.
- **Het blok "geen therapie"** met 112, 113, 0800-0113 en findahelpline.com. Het is eerlijk en volledig.
- **De antwoorden in de FAQ,** die zijn precies over opslaan, anoniem zijn, opzeggen en wisselen.
- **De prijzen:** 6 vragen gratis, €9,99 per maand, €99,90 per jaar. 12% van de jaarwinst gaat naar een goed doel.
- **Caren,** met haar achtergrond. De drie onderwerppagina's. SEC Pardo BV en de KvK in de voet.
- **De privacy:** gratis gesprekken worden niet bewaard. Geheugen is een keuze van de abonnee, versleuteld en in Nederland. Caren leest niet mee.

**Wat er misgaat.** Dit is wat ik zie; het oordeel volgt in 2.
- **Herhaling.**
  - "Jij bepaalt wat er bewaard wordt" staat er vijf keer.
  - "6 gratis vragen" staat er zes keer.
  - "Pam warm, Sam direct" staat er vier keer.
  - "geïnspireerd door Caren" drie keer.
  - Hoe je inlogt, wordt vier keer uitgelegd.
  - Er zijn twee chatvensters.
- **Het product staat op twee plekken,** en geen van beide is de start. Het eerste chatvenster is een voorbeeld met knopjes. Het tweede staat op scherm 5.
- **Je moet je e-mailadres invullen om te beginnen** ("Vul je e-mailadres in om te starten"). Dat is de grootste drempel om 23:00. Het botst ook met "anoniem" en "geen creditcard", die er vlak boven staan.
- **De betaalmuur valt op het moment dat het werkt:** "Dit is precies het punt waarop het gaat werken." Volgens de FAQ begin je na het betalen een nieuw gesprek. Je betaalt dus om kwijt te raken wat je net had.
- **Er staan dingen die tegen de afspraken ingaan:**
  - **"Stuur me 3 dagen na een gesprek een korte mail"** botst met "geduldig: geen meldingen, geen herinneringen" (24).
  - **"Deel jouw ervaring"** is een formulier voor reacties die op de site verschijnen, en dus een opstapje naar reviews.
  - **"Doorlopende begeleiding"** bij de tarieven klinkt als zorg.
  - **De citaten:** "Zachte heelmeesters maken stinkende wonden" en het Engelse citaat van Covey, allebei als schuldgevend gemeld in 39.
  - **"Één"** is nog steeds fout gespeld.
  - **De emoji's** (😊 👋 💾 🌱 🗑).
- **Het beeld is het cliché:**
  - een logo van twee spraakwolkjes met een glimlach;
  - paars en groen;
  - ronde knoppen;
  - voorgekauwde knopjes in de chat.

  Dat zijn precies de dingen die Tweespraak in 06 uitsloot.
- **Het menu:** Aanpak · Tarieven · Pam & Sam · Focusmodus · EN · Inloggen · Probeer gratis. In de code staan Inloggen en Probeer gratis twee keer. Ik heb dat alleen in de HTML gezien, niet nagegaan in een browser. Op het eerste scherm staat bovendien de cookiemelding.

**De vier fouten die Edu noemde:**
1. **De taal na het wisselen.** De taal wordt op drie plekken bijgehouden:
   - de pagina (`?lang=en`);
   - een variabele in de code die altijd op Nederlands begint (`let currentLang = 'nl'`), en alleen verandert met de taalknop;
   - een telling van korte Nederlandse en Engelse woorden in het gesprek.

   Begin je op de Engelse pagina en wissel je naar Sam voordat je iets hebt geschreven, dan kiest de code de Nederlandse begroeting ("Ik ben Sam. Waar wil je mee beginnen?"). Dit is de waarschijnlijke oorzaak, gelezen in de code. Ik heb het niet in een browser nagegaan.
2. **De betaalmuur:** zie hierboven. Het is een ontwerpfout, niet alleen een technische fout.
3. **De 429-pagina.** Die kreeg ik zelf: een witte pagina met "429 Too Many Requests" en "nginx" in Times New Roman. Er staat geen merk op, geen uitleg en geen weg terug. Hoe vaak echte bezoekers haar zien, weet ik niet.
4. **Het dubbele menu:** zie hierboven.

## 2. Wat niemand noemde
Volgens Bierut: wat staat er niet in de briefing?
- **Het grootste probleem is niet de lengte.** Het is dat de site twee dingen tegelijk wil zijn, uitleg en gesprek, en daardoor allebei half is. Edu zag dit ook (81). Ik neem het mee als een vraag om ideeën mee te toetsen, niet als oplossing.
- **De drempel zit niet in het ontwerp, maar in de stappen.** Om 23:00 gaat het zo:
  1. je leest;
  2. je kiest Pam of Sam;
  3. je vult je e-mailadres in;
  4. je klikt op Starten;
  5. de cookiemelding staat er nog.

  Dat zijn vijf stappen voordat je één zin schrijft. Een mooiere pagina lost dat niet op.
- **De site verkoopt "persoonlijkheden"** (warm tegenover direct), met lijstjes "Kies Pam als je…". Maar de essentie van Pardo is de methode: je komt zelf op het antwoord. De stem is een smaak, niet het product.
- **Pardo's eigen bron, het zelfhulpboek dat terugvraagt (08, 11), zie je nergens terug.** Dat is wat Pam & Sam onderscheidt van een chatbot, en het is ook het eenvoudigste beeld dat er is.

## 3. Het cliché dat we uitsluiten
1. **De app-landingspagina:** een kop met een knop, een telefoon in beeld, drie stappen, kaartjes, prijskaarten en een FAQ die uitklapt. De huidige site is daar een lange versie van.
2. **De lege chatbox van ChatGPT met voorgekauwde knopjes:** simpel, maar elke concurrent kan precies hetzelfde maken.
3. **Wellness:** pastel, wolkjes, glimlachjes, "jouw veilige plek".

## 4. Ideeën
Elk idee is één zin, met de vraag die het onder druk zet en wat overblijft: groeit, verandert of sterft. Ik lever er veel, ook mislukte. Er is nog geen indeling en geen kader.

1. **De site is één vel papier, en je schrijft erop.**
   - *Vraag:* voelt papier om 23:00 als huiswerk?
   - **Groeit.** Een leeg vel is geen opdracht, zolang er een vraag op staat en geen opdracht.
2. **De site is het zelfhulpboek dat terugvraagt.** Dit is Pardo's eigen bron.
   - *Vraag:* koopt iemand die zich rot voelt een "boek"?
   - **Verandert.** Het boek is de vorm van denken, niet het product dat je koopt. Je zegt het niet; je laat het zien.
3. **De nachtapotheek:** één loket, licht aan, altijd open.
   - *Vraag:* klinkt "altijd open om 23:00" als nood?
   - **Sterft als beeld.** Het trekt naar crisis, en dat is Pam & Sam niet. "Altijd" blijft als feit.
4. **Help yourself: het zelfbedieningsrek van de bibliotheek.** Geen loket en geen uitleg; je pakt het zelf.
   - *Vraag:* is zelfbediening kil?
   - **Groeit.** Het is precies Pardo's richting, en het neemt alle stappen weg.
5. **Twee plekken in een kamer:** Pam is de bank, Sam de eettafel (11).
   - *Vraag:* hebben we dat niet al verkend (14–18)?
   - **Sterft als ingang.** Het blijft als taal voor de twee stemmen.
6. **De bijsluiter:** alles wat je moet weten op één vel.
   - *Vraag:* een bijsluiter hoort bij een medicijn. Zegt dat niet "therapie"?
   - **Sterft.** Het verkeerde signaal.
7. **Het toneelstuk is al begonnen.** Je komt binnen terwijl Pam en Sam al praten, en je valt in.
   - *Vraag:* voel je je dan bekeken, of besproken?
   - **Verandert.** Ze praten niet over jou, maar ze wachten allebei met een vraag.
8. **Het hele merk is één vraag** (Jenny Holzer).
   - *Vraag:* wat als die vraag niet bij jou past?
   - **Verandert.** Pam en Sam stellen elk een eigen vraag, en jij kiest door te antwoorden.
9. **Eerst schrijven, dan pas lezen wat het is.**
   - *Vraag:* mag je iemand over zijn gezondheid laten schrijven voordat hij weet wat er met zijn tekst gebeurt? De AVG (artikel 9) vraagt uitdrukkelijke toestemming vooraf.
   - **Verandert.** De toestemming is één zin, de eerste regel van het vel.
10. **Markeren en doorstrepen als merkteken (11).**
    - *Vraag:* begrijp je een gebaar om 23:00?
    - **Groeit als detail in het gesprek,** niet als ingang.
11. **De menukaart:** alles wat er te krijgen is en wat het kost, op één kaart.
    - *Vraag:* is een website een kaart?
    - **Groeit voor de uitleg.** Eén kaart, niets dubbel.
12. **Dos-à-dos, uit het boekbinden:** twee boeken met de ruggen tegen elkaar en één omslag. Aan de ene kant begin je, aan de andere kant lees je wat het is.
    - *Vraag:* weet een bezoeker welke kant hij moet hebben?
    - **Groeit.** Dit is route B.
13. **De pagina van de Talmoed:** de kerntekst in het midden, het commentaar eromheen, op dezelfde pagina. Het gesprek staat in het midden, en de uitleg staat in de kantlijn.
    - *Vraag:* wordt het druk?
    - **Groeit,** als de kantlijn stil is. Dit is route A.
14. **Oblique Strategies (Brian Eno en Peter Schmidt):** een stapel kaarten met één vraag per kaart. Pam & Sam als een stapel vragen, niet als chat.
    - *Vraag:* is het dan nog een gesprek, en zijn Pam en Sam er dan nog?
    - **Groeit als de route die ongemakkelijk ver gaat.** Dit is route C.
15. **Het dagboek met een datum (On Kawara):** elk gesprek is een blad met de datum van vandaag.
    - *Vraag:* nodigt een datum uit tot elke dag schrijven, en dus tot reeksen? Dat is tegen de regels van 24.
    - **Sterft als ingang.** De datum blijft als detail op het blad.
16. **Een hulplijnkaartje met één nummer.**
    - *Vraag:* lijkt Pam & Sam dan een hulplijn?
    - **Sterft.** Dat is het niet, en zo mag het niet lijken. 113 staat wél altijd zichtbaar, als feit.
17. **Geen site, alleen het icoon op je beginscherm.**
    - *Vraag:* hoe vind je het dan?
    - **Sterft.** Zonder vindplaats vindt niemand het. Wie terugkomt, mag wel direct in het gesprek terechtkomen.
18. **Een video van 40 seconden** (die staat er nu).
    - *Vraag:* wie kijkt een video om 23:00?
    - **Sterft.** Lezen gaat sneller.

## 5. Drie routes die echt verschillen
Elke route is een ander idee over wat Pam & Sam online is, niet een andere hoeveelheid uitleg. Alle drie gebruiken Tweespraak: een gesprek op papier, Pam cursief, Sam romein, jij in een schreefloze letter, en geel alleen voor jouw markering.

### A. Het commentaar
- **Het idee:** één pagina, zoals een pagina van de Talmoed of een geannoteerde uitgave. In het midden staat het gesprek, al begonnen: Pam en Sam wachten allebei met een vraag. In de kantlijn staat, stil en klein, wat je moet weten: gratis, wie meeleest, wat het kost, 113. Je kunt meteen schrijven, en wie wil weten wat het is, leest de kantlijn.
- **Het aanbod en het product** staan op dezelfde pagina, maar in een andere rang: tekst en commentaar.
- **Geleend van:** de Talmoed, de geannoteerde klassieker, de voetnoot.
- **Vraag:** werkt een kantlijn op een telefoon, waar geen kantlijn is?
- **Wat overblijft:** de kantlijn wordt een regel onder het gesprek. Dat moet in de vorm blijken.

### B. Rug aan rug
- **Het idee:** twee boeken met de ruggen tegen elkaar, zoals bij het boekbinden (dos-à-dos). Eén adres, twee voorkanten, die elk maar één ding doen:
  - **"Begin" is het gesprek,** zonder menu en zonder uitleg;
  - **"Lees" is het aanbod** op één vel: wat het is, wat het kost, wie meeleest, Caren, geen therapie, de vragen.
- **Wie terugkomt,** opent altijd de kant van het gesprek.
- **Geleend van:** het dos-à-dos-boek en het omkeerboek: twee boeken in één band.
- **Vraag:** welke kant ziet iemand die nieuw is als eerste?
- **Wat overblijft:** die keuze is de kern van deze route, en die is aan Edu.

### C. De stapel (ongemakkelijk ver)
- **Het idee:** geen chat. Pam & Sam is een stapel vragen, zoals de kaarten van Oblique Strategies of een zelfhulpboek dat terugvraagt. Op het scherm staat één vraag, met één vel om te antwoorden. Na jouw antwoord komt de volgende vraag. Pam en Sam zijn alleen de hand die de vraag schrijft: cursief of romein. Er is geen "gesprekspartner", geen typende bolletjes en geen persoonlijkheid om te kiezen. Het eindigt met je eigen slot, waar niemand meer op reageert (11).
- **Geleend van:** Oblique Strategies, Pardo's zelfhulpboeken en het schrift.
- **Vraag:** is het zonder het gevoel van een gesprek nog warm genoeg? En is het nog Pam & Sam als de twee stemmen geen personage meer zijn?
- **Wat overblijft:** dit is het eerlijkst tegenover "je komt zelf op het antwoord" en "houd het simpel", en het past bij Carens wens voor praktijken (maximaal drie vragen, 80). Het risico is dat het voelt als een formulier. En het vraagt een ander product dan er nu is, niet alleen een andere site.

## 6. Kritische lezing
- **A** is het meest Tweespraak, en het ontwerpen het moeilijkst: een kantlijn op een telefoon kan rommelig worden. Mislukt de rangorde, dan wordt het de drukke site van nu, maar dan op papier.
- **B** is het eenvoudigst om te begrijpen, en het meest gewoon. Het eigene zit dan alleen in de letter en de tweespraak. Zonder die twee is het een site met een app.
- **C** is het sterkste idee en de grootste ingreep. Het raakt het product, niet alleen de vormgeving, en Pardo moet het willen. Het kan mislukken als het als een vragenlijst voelt.
- **Tweespraak zelf:** in 06 stond al dat het misschien "te literair" is om 23:00. Dat geldt voor alle drie. Een test met echte gebruikers moet het uitwijzen; mijn oordeel is hier niet genoeg.

## 7. Wat in elke route mee moet
Dit zijn eisen, geen vorm. Ze komen pas aan de orde in de vorm.
- **Beginnen zonder e-mailadres.** Je vraagt dat pas bij het betalen.
- **De betaalmuur valt nooit midden in een oefening,** en het gesprek blijft na het betalen bestaan. Bij de uitwerking toets ik dit met `marketing-psychology:dark-pattern-check`.
- **De taal staat op één plek: die van de pagina.** Wisselen van stem houdt de taal vast.
- **Een eigen pagina voor 429,** in de stem van het merk. Je tekst blijft bewaard, en 113 staat erbij.
- **Eén menu, met één knop per bestemming.**
- **Weg:**
  - de mail na drie dagen;
  - het formulier "deel jouw ervaring";
  - de citaten;
  - de emoji's;
  - "begeleiding".
- **Wat blijft** (de lijst van Edu): de herozin, de privacyverklaring, het blok "geen therapie" met 112 en 113, de FAQ-antwoorden, de prijzen, de 6 gratis vragen, KvK en BV, Caren, en de drie onderwerppagina's. Elk staat één keer, op één vaste plek.

## 8. Volgende stap
Edu kiest een route, of sporen uit meerdere routes. Daarna volgt de vorm, per laag (vormgeving, merk, product), met de hulpskills van die laag: `design:design-critique` en `design:accessibility-review` voor de vormgeving, `design:ux-copy` voor de teksten in het gesprek, en `dark-pattern-check` voor de betaalmuur.
