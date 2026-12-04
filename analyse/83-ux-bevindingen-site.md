# 83 · UX-bevindingen pamandsam.com

*4 december 2026. Gaat verder op 82. Gelezen op de live site (HTML en code, 4 december). Het uitgangspunt: iemand met stress om 23:00, op een telefoon, die het in één blik moet begrijpen en direct moet kunnen beginnen (80). Hulpskill: `design:ux-copy`.*

Per bevinding staat erbij wat de gebruiker ervan merkt en wat de eis is voor het ontwerp. "Niet nagegaan" betekent: gezien in de code, maar niet in een browser getest.

## 1. Beginnen kost vijf stappen
**Nu:**
1. je leest;
2. je kiest Pam of Sam;
3. je vult je e-mailadres in;
4. je klikt op Starten;
5. je klikt de cookiemelding weg.

**Wat de gebruiker merkt:** iemand die al moeite heeft om te beginnen, krijgt eerst een formulier. Het e-mailadres botst met "anoniem", dat er vlak boven staat.

**Eis:** schrijven is de eerste handeling. Je kiest Pam of Sam door je eerste zin naar een van de twee te sturen; zo zijn het kiezen en het beginnen één stap. Een e-mailadres vraag je pas bij het betalen.

## 2. De betaalmuur valt midden in het gesprek
**Nu:** na zes vragen staat er "Dit is precies het punt waarop het gaat werken". Na het betalen begin je een nieuw gesprek (FAQ).

**Wat de gebruiker merkt:** je wordt onderbroken op het kwetsbaarste moment, en wat je net hebt opgeschreven, raak je kwijt. Dat voelt als druk, en is het ook. Volgens de skill dark-pattern-check hoort dit getoetst te worden. Ik heb dat nog niet gedaan; het gebeurt bij de uitwerking van de vorm.

**Eis:** het gratis gesprek heeft een eigen einde.
- Bij de laatste vraag zegt Pam of Sam dat het gesprek naar een einde gaat.
- Het eindigt met "Wat neem je mee?" en jouw eigen slot, waar niemand op reageert (11, 80).
- Pas daarna komt het aanbod, rustig en zonder klok.
- Het gesprek blijft in je browser staan, en na het betalen ga je in hetzelfde gesprek verder.

## 3. De taal valt terug naar het Nederlands
**Nu:** wissel je op de Engelse pagina van stem voordat je iets hebt geschreven, dan begint Sam in het Nederlands. In de code staat `currentLang` eerst op `'nl'`, en die waarde volgt de pagina niet. Dit is niet nagegaan in een browser.

**Wat de gebruiker merkt:** het product lijkt kapot, en dat op een moment dat vertrouwen alles is.

**Eis:** de taal staat op één plek: die van de pagina. Een andere stem kiezen verandert de taal nooit. Taal wissel je alleen met de taalknop.

## 4. Een kale foutpagina als het druk is
**Nu:** de server toont een witte pagina met "429 Too Many Requests" en "nginx".

**Wat de gebruiker merkt:** het lijkt alsof je iets fout hebt gedaan, of alsof het gesprek weg is. Er is geen weg terug.

**Eis:**
- **Een eigen pagina in de stem van het merk.** Ze zegt wat er gebeurde, wat je kunt doen, dat er niets weg is, en dat 113 altijd bereikbaar is.
- **In het gesprek zelf blijft je tekst in het invoerveld staan,** zodat je opnieuw kunt versturen.
- **Technisch:** nginx krijgt een `error_page 429` die naar deze pagina wijst.

## 5. Het menu staat er dubbel
**Nu:**
- "Probeer gratis" en "Inloggen" staan twee keer in het menu;
- het mobiele menu herhaalt het hele menu;
- er zijn daarnaast nog knoppen voor de focusmodus, de taal en een tweede chatvenster.

**Wat de gebruiker merkt:** te veel keuzes, en het is niet duidelijk welke knop wat doet.

**Eis:** één menu met één knop per bestemming: Pam & Sam (begin), Wat is dit, EN, Inloggen.

## 6. Alles staat er meerdere keren
"Jij bepaalt wat er bewaard wordt" staat er vijf keer, "6 gratis vragen" zes keer, en "Pam warm, Sam direct" vier keer.

**Wat de gebruiker merkt:** herhaling klinkt als overtuigen, en overtuigen wekt wantrouwen. Iemand onder stress leest niet; die scant.

**Eis:** elk feit staat één keer, op één vaste plek. Op het beginscherm staan maar drie feiten, in één regel: gratis, wat er bewaard wordt, en 113.

## 7. Het product staat op twee plekken
**Nu:** er zijn twee chatvensters: één bovenaan met voorgekauwde knopjes, en één halverwege de pagina.

**Eis:** het gesprek is één plek. De uitleg is een andere plek, met een eigen adres (82, route B).

## 8. Dingen die tegen de afspraken ingaan
- **"Stuur me 3 dagen na een gesprek een korte mail".** Het merk jaagt je nooit na (24). → Weg.
- **"Deel jouw ervaring".** Dit is een opstapje naar reviews. → Weg.
- **"Doorlopende begeleiding".** Dit klinkt als zorg. → "Onbeperkt praten met Pam en Sam."
- **De citaten van Covey en "Zachte heelmeesters".** Die klinken schuldgevend (39). → Weg.
- **De emoji's.** → Weg.
- **"Één".** → "Eén".

## 9. Eerlijk over AI, op het moment dat het telt
**Nu:** "AI" staat klein in de kaartjes.

**Eis:** in het gesprek staat bij elke beurt "Pam · AI" of "Sam · AI" (06). Vlak bij het invoerveld staat één zin over wat er met je tekst gebeurt, vóór je iets verstuurt. Het gaat om gezondheidsgegevens, dus de AVG (artikel 9) vraagt hier uitdrukkelijke toestemming.

**Open:** welke AI-dienst de antwoorden maakt, en of die dienst de tekst tijdelijk bewaart. Dat moet Pardo bevestigen voordat de zin definitief is.

## 10. Hulp altijd binnen bereik, zonder alarm
**Nu:** 113 staat in een blok halverwege de pagina.

**Eis:** in het gesprek staat 113 altijd onderaan, in één rustige regel, en nooit als rode melding. Het blok "geen therapie" blijft volledig op de uitlegpagina.

## 11. Pam of Sam kiezen
**Nu:** je kiest met lijstjes als "Kies Pam als je…".

**Wat de gebruiker merkt:** je moet jezelf eerst diagnosticeren voordat je mag praten.

**Eis:** je ziet de eerste vraag van allebei, en je antwoordt aan wie je wilt. Het verschil zie je aan hoe ze vragen: Pam in cursief, Sam in romein. Je wisselt altijd met één knop, en het gesprek loopt door.

## 12. Toegankelijkheid (op te nemen in de vorm)
- **Het verschil tussen Pam en Sam zit niet alleen in de letter:** de naam staat er altijd bij (06, punt 5).
- **Markeren** werkt ook met het toetsenbord. Het geel is nooit tekstkleur.
- **Aanraakvlakken** zijn minstens 44 px. Er knippert niets, en beweging verdwijnt als de gebruiker dat in zijn systeem heeft ingesteld ("reduced motion").
