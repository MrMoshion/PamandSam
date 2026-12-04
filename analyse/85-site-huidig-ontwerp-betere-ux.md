# 85 · Voorstel: het huidige ontwerp, met betere UX en een eenvoudig idee

*4 december 2026. Edu vroeg: "met respect naar het huidige ontwerp ook een voorstel maken met betere UX en het idee simpel". Gaat verder op 83 (UX-bevindingen). Hulpskill: `design:ux-copy`. Het prototype staat in `site/huidig-beter/` en de beelden in `analyse/screenshots/85/`.*

## Wat blijft van het huidige ontwerp
Dit voorstel verandert niets aan de beeldtaal van Pardo. Het verandert alleen wat je moet doen, en hoeveel er op de pagina staat.
- **Het logo** met de spraakwolkjes, opgehaald van de live site.
- **De letters:** Lora voor de koppen, DM Sans voor de tekst.
- **De kleuren:** Pam paars (#7B59C5), Sam groen.
  - Voor de knop van Sam gebruik ik het donkerdere groen van de site (#1F7A5F) in plaats van #2BAB85. Witte tekst op #2BAB85 is te licht om goed te lezen.
- **De vormen van de site:** de witte kaart met schaduw, de ballonnen in het gesprek, de ronde knopjes en de knoppen met 8 px ronding.
- **Pam & Sam in de kop,** met Pam in paars cursief en Sam in groen.
- **Wat er al stond:** de drie stappen, de kaarten van Pam en Sam, de tarieven, de vergelijking met een gratis chatbot, Caren, het blok "geen therapie" en de vragen.

## Het idee, simpel
**Je begint met schrijven.** Het gesprek staat direct onder de kop. Alles daaronder is uitleg voor wie die wil.

## Wat er verandert (uit 83)
1. **Beginnen.**
   - Je schrijft eerst, en kiest dan "Stuur naar Pam" of "Stuur naar Sam". Dat zijn de twee knoppen die er al waren, nu met een nieuwe taak.
   - Je hoeft geen e-mailadres in te vullen.
   - De ronde knopjes met onderwerpen blijven, maar ze vullen nu alleen het veld. Je kunt de zin daarna afmaken.
   - Op een telefoon staat alles op het eerste scherm.
2. **Eén gesprek.** Het tweede chatvenster is weg. De knoppen "Begin met Pam" en "Begin met Sam" verderop sturen je terug naar het gesprek bovenaan.
3. **Het einde.**
   - Na vraag 6 volgt "Wat neem je mee?" en jouw slot.
   - Daarna verschijnt in de kaart: "Dit gesprek is van jou." Je kunt het bewaren als tekst, of verder gaan in hetzelfde gesprek, voor €9,99 per maand of €99,90 per jaar.
   - Je e-mailadres vragen we pas bij het betalen, en "Klaar voor nu" is ook een keuze.
4. **De taal** staat op één plek: die van de pagina. Getest: wie op de Engelse pagina naar Sam wisselt, krijgt Sam in het Engels.
5. **Als het druk is (429):**
   - in de kaart blijft je tekst staan, met "Het is even druk…";
   - er is een eigen pagina, `druk.html`, in de huisstijl, met 113.
6. **Het menu:** logo, Hoe het werkt, Tarieven, EN, Inloggen. Op een telefoon alleen het logo, EN en Inloggen, zonder hamburgermenu.
7. **Korter.** Van 14 delen naar 9. Elk feit staat één keer.
8. **Weg:**
   - het venster "Welkom terug";
   - de mail na drie dagen;
   - de video;
   - "De twee principes" en de citaten;
   - het blok "delen";
   - "Deel jouw ervaring";
   - de emoji's;
   - het woord "begeleiding".
9. **"Eén"** is nu goed gespeld.
10. **De vraag "Wat gebeurt er na de zes gratis vragen?"** heeft een nieuw antwoord: je gaat verder in hetzelfde gesprek. Dat vraagt een aanpassing in het product.

## Gecontroleerd
- **Drie lettergroottes:** 15, 18 en 30 px. Op de live site zijn het er meer.
- **Geen kort woord alleen op de laatste regel.**
- **Geen afbreekstreepjes.** "E-mailadres" heeft een streepje dat niet afbreekt.
- **Geen tekst die buiten het scherm loopt,** op 390 en 1280 px breed.
- **Aanraakvlakken** zijn minstens 44 px. Beweging gaat uit bij "reduced motion".

## Kritische lezing
- **Dit is de veilige route.** Het lost de UX op, maar het merk blijft zoals het is: een chatbot met spraakwolkjes, paars en groen. Dat is het cliché dat 06 uitsloot. Wie Pam & Sam zonder logo moet herkennen, herkent het hier niet.
- **De ronde knopjes** zijn een hulp voor het lege blad, maar ze sturen ook: ze zeggen waar het over "hoort" te gaan.
- **De pagina is korter,** maar nog steeds een landingspagina met negen delen. Bij B (84) zit de uitleg op een eigen plek, en dat is eenvoudiger.
- **Pardo moet nog bevestigen** welke AI-dienst de antwoorden maakt en of die de tekst bewaart. Pas dan is de zin onder het veld definitief.
- **Nog niet gedaan:** de toets van de betaalmuur met `dark-pattern-check`.

## Zo verhoudt het zich tot 84
| | 85 (huidig, beter) | 84 B (rug aan rug) | 84 C (de stapel) |
|---|---|---|---|
| Beeldtaal | blijft van Pardo | Tweespraak | Tweespraak |
| Ingreep | klein, direct te bouwen op de huidige site | gemiddeld | groot (ander product) |
| Eigen merk | nee | ja | ja |
| UX-fouten uit 83 opgelost | ja | ja | ja |

Een mogelijke volgorde: eerst 85 bouwen, omdat het snel de UX oplost. Het merk daarna, met B of C.
