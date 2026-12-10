# 99 · Nederlandse en Engelse versie

*9 december 2026 · laag: webdev en product*

## Besluiten van de ontwerper

- **Eén site met een schakelaar NL/EN**, geen twee losse sites.
- **Het gesprek volgt de taal van de gebruiker**, zoals in het echte product. Pam en Sam herkennen de taal zelf.
- **Kernzin in het Engels:** *Think it through with Pam & Sam.* (besluit Edu, 10 december 2026; eerder "Help yourself", maar dat leest in het Engels ook als "pak maar")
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

## Eigen adres voor Engels

- **Op de echte site:** Engels heeft al een eigen adres, pamandsam.com/en (bevestigd door de ontwerper, 9 december 2026). Gedeelde links in het Engels wijzen daarnaartoe: pamandsam.com/en/#proef voor het gesprek en pamandsam.com/en/#bedrijven voor werkgevers.
- **In de klikbare site** zet `#en` (of `#nl`) achter de link de taal meteen goed.

## Nagelezen

Alle Engelse teksten zijn opnieuw kritisch gelezen op natuurlijk Engels. De belangrijkste correcties:

| Was | Wordt | Waarom |
|---|---|---|
| totalled | combined | "Totalled" betekent in het Engels ook "total loss" |
| before they drop out | before they end up off sick | "Drop out" gaat over school |
| That’s why they dare to use it | That’s why they feel safe using it | "Dare" klinkt vertaald |
| Open to check beforehand | See it first | Korter en natuurlijker |
| Getting to know us | Introduction | Voor het gratis tarief |
| think along | think with you | "Think along" is Dutch English |
| What touches you most | What affects you most | Natuurlijker |
| Something for us? | Could this be for us? | Minder kortaf |

Het gesprek volgt de taal van de gebruiker. Pam en Sam antwoorden dus in het Engels als de gebruiker Engels schrijft.

## Open

- ~~113 en Veilig Thuis zijn Nederlandse nummers.~~ Opgelost: "Buiten Nederland: findahelpline.com" staat nu ook bij de drie onderwerpen en bij "Hulp nodig?" in het product, in beide talen. Voor de echte site: ook in de hulpteksten die Pam en Sam zelf geven.

## Aanvulling: tab "Onderwerpen" weg

De pagina Onderwerpen herhaalde de onderwerpkaarten van de homepage. De tab is weg uit het menu, het mobiele menu en de footer, en de pagina zelf is ook verwijderd. "← Alle onderwerpen" op een onderwerppagina brengt je nu naar de onderwerpkaarten op de homepage. De onderwerppagina's zelf (keuze, relatie, werk) blijven.
