# 99 · Nederlandse en Engelse versie

*9 december 2026 · laag: webdev en product*

## Besluiten van de ontwerper

- **Eén site met een schakelaar NL/EN**, geen twee losse sites.
- **Het gesprek volgt de taal van de gebruiker**, zoals in het echte product. Pam en Sam herkennen de taal zelf.
- **Kernzin in het Engels:** *Help yourself with Pam & Sam.*
  - "Think it through" en "Find your own answer" komen als tweede laag in beschrijvingen, niet in de hero.
  - Onder de kop van de homepage staat: *You find your own answer.*

## Hoe het werkt in de klikbare site

**De schakelaar staat op drie plekken:**
- in het menu van de site ("English" of "Nederlands");
- in het uitklapmenu op mobiel;
- in het menu van het product.

De keuze wordt onthouden in de browser.

**Wat er in het Engels verschijnt:**
- **Alle teksten van de site:** homepage, aanpak, onderwerpen, tarieven, bedrijven, vragen en de drie onderwerppagina's.
- **Het gesprek:** de openingszin van Pam en Sam, de reservevragen, de deelteksten en de knoppen.
- **Pam en Sam** antwoorden in de taal waarin de gebruiker schrijft. De gespreksregels zijn verder gelijk gebleven.
- **Bedragen:** in het Engels staat €9.99 en €99.90.

**De technische opzet:** de vertalingen staan in `site/product/en.json`. Een klein script zet de teksten om bij het schakelen, en ook teksten die later verschijnen (eindkaart, menu, gesprek).

**Getest:**
- In het Engels: alle pagina's op desktop en mobiel, zonder overloop, met drie lettergroottes.
- Terug naar het Nederlands geeft precies dezelfde tekst als vooraf.
- Twee keer schakelen geeft geen fouten.

## Keuzes in de vertaling (graag nakijken)

- **"Zachte heelmeesters maken stinkende wonden"** bestaat niet in het Engels. Er staat nu: *Sometimes kindness means saying the hard thing.*
- **"Bedrijven"** in het menu werd *For employers*. "Companies" klinkt naar een B2B-pagina.
- **Bij 113, 112 en Veilig Thuis** staat *In the Netherlands* erbij. Daarmee kan een Engelstalige lezer de nummers plaatsen.
- **Het RIVM-cijfer** staat er als *20.7% of employees in the Netherlands*, met de Engelse naam van de enquête. De bron zelf is Nederlandstalig.
- **"Seintje"** werd *A nudge now and then*.

## Open

- **De Engelse tekst is door Claude geschreven** en niet door een moedertaalspreker nagelezen. Voor de echte site is een native check nodig, vooral van de toon van Pam en Sam.
- **Voor de echte site:** is EN een eigen adres (pamandsam.com/en)? Dat is beter voor zoekmachines en voor het delen. Dit is een vraag voor Pardo.
- **113 en Veilig Thuis zijn Nederlandse nummers.** Wie vanuit het buitenland komt, ziet findahelpline.com alleen op de tarievenpagina.
