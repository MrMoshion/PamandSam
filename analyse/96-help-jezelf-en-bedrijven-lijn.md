# 96 · Help jezelf met Pam & Sam, de lijn voor bedrijven en doorsturen

9 december 2026 · klikbare site: https://claude.ai/artifact/WUweVWJFU9gRaKYyJvjMg4 (versie 5)

## Besluiten (de ontwerper, na de drie richtingen uit 95)

1. **De kernzin voor de hele site is "Help jezelf met Pam & Sam"**, ook bij werkgevers. Dat is wat we met simpel willen bereiken (80). Het is zo breed dat de zin ook werkt voor wie betaalt.
2. **De bedrijvenpagina combineert alle drie de richtingen:**
   - **De proef staat bovenaan**, maar is geen poort: alles is ook zonder gesprek bereikbaar. De werkgever praat over zichzelf en neemt geen rol aan.
   - **"Wat je te zien krijgt"** is een volwaardig deel, geen voetnoot. Het komt direct na de proef, onder de vraag "Wil je dit ook voor je mensen?".
   - Daarna volgt **de aanvraag voor een pilot**.
3. **Doorsturen na de proef.** Aan het einde van het testgesprek voor particulieren staat een uitnodiging voor iedereen: "Ken je iemand die hier iets aan heeft?" Daaronder staat één kleine link naar de brief voor de werkgever.
4. **"Wat doen je mensen nu?"** blijft de peiler uit 60, maar staat niet op de pagina. Het is de vraag voor het eigen gesprek met bedrijven en voor de pitch.

CLAUDE.md is bijgewerkt: punt 80 heeft nu de kernzin, en punt 87 beschrijft hoe site en product nu samenwerken.

## Wat er gebouwd is

- **Homepage.** De kop is nu: "Iedereen worstelt weleens met zichzelf. / Help jezelf met Pam & Sam. / Jij komt op het antwoord." Op andere pagina's staat de zin alleen waar hij iets toevoegt.
- **Bedrijven (#bedrijven):**
  1. **Kop:** "Help jezelf met Pam & Sam." met de vraag "Waar worstel jij mee? Probeer het uit." Ernaast staan Pam en Sam. Het gesprek krijgt de instructie dat de gebruiker een werkgever is die over zichzelf praat. Pam en Sam nemen geen rol aan en beginnen niet over het product.
     - Er is ook een link "Eerst lezen wat je als werkgever ziet", zodat de proef geen poort is.
     - Na 6 vragen verwijst de eindkaart naar "Wat je te zien krijgt".
  2. **"Wil je dit ook voor je mensen?"** Een overzicht van wat de werkgever wel ziet (opgetelde cijfers) en niet ziet (doorgestreept). Met één tik wissel je naar wat de medewerker ziet. Daaronder drie punten:
     - geen namen;
     - per organisatie, niet per persoon;
     - naast de hulp die er al is. Pam & Sam vervangt de bedrijfsarts niet. Zo voorkomen we dat "help jezelf" klinkt als "los het zelf maar op".
  3. **De pilot:** drie maanden, een vaste prijs die we samen vaststellen, en vooraf afgesproken wanneer de pilot geslaagd is. Met een formulier van drie velden.
  4. **Onderaan:** "Werk je hier zelf? Naar de brief".
- **Voorstellen (#voorstellen, nieuw).** De brief aan de werkgever kun je aanpassen en kopiëren. Je naam mag eruit, en wij sturen niets namens jou. Je komt er via:
  - de bedrijvenpagina;
  - de eindkaart van het testgesprek;
  - "Ken je iemand" bij Vragen;
  - de voettekst.
- **Doorsturen.** Het bericht gaat over Pam & Sam, niet over jou ("Ik kwam dit tegen"). Er is geen beloning voor doorsturen; dat volgt uit de regel: geen scores, reeksen of beloningen.

## Getest

- Getest op 1440 en 390 pixels:
  - geen enkele pagina scrollt zijwaarts;
  - er zijn drie lettermaten;
  - er zijn geen fouten in de console.
- **Werkgever:** het proefgesprek, de eindkaart naar "Wat je te zien krijgt", de wisselknop en de pilotaanvraag werken.
- **Particulier:** de eindkaart met het bericht en de link naar de brief werken.
- **Kopiëren:** in de test kon kopiëren niet, en dan wordt de tekst geselecteerd. In de artifact zelf werkt kopiëren na een tik waarschijnlijk wel, maar dat heb ik niet kunnen controleren.

## Kritische lezing

- **Twee keer dezelfde kop.** "Help jezelf met Pam & Sam" staat als kop op de homepage en op Bedrijven. Dat is de bedoeling (één zin voor iedereen), maar de werkgever moet direct zien dat de pagina voor hem is. Nu doet alleen de regel "Voor werkgevers" dat.
- **Het overzicht van wat je ziet is een belofte.** Het moet echt zo gebouwd worden (open vraag O29).
- **De werkgeversversie is niet getest met echte antwoorden van Claude.** We weten dus niet of Pam en Sam echt bij de persoon blijven en niet over het product beginnen.
- **De velden blijven staan.** Na de 6 vragen staan het invoerveld en de pijl nog onderaan, uitgeschakeld. Die kunnen weg.

## Aanvulling (9 december 2026)

- **Het invoerveld na de 6 vragen** is weg. De regel over AI en 113 blijft staan.
- **Tarieven, voortaan volgens de echte site** (pamandsam.com, sectie Tarieven, gelezen op 9 december 2026):
  - **Gratis:** 6 vragen.
  - **Maandabonnement:** €9,99 per maand ("Flexibel"), opzegbaar per maand.
  - **Jaarabonnement:** €99,90 per jaar ("2 maanden gratis"), voor de prijs van tien maanden, vooruit betaald.
  - Het oude €5,99 en €60 zijn vervangen.
- **Uit de site gehaald:** "Spreken of typen" stond bij het maandabonnement, maar staat niet op de echte site.
- **Niet overgenomen:** "Doorlopende begeleiding" en "een heel jaar begeleiding" staan wel op de echte site. Het woord begeleiding past niet bij zelfhulp ("je komt zelf op het antwoord"). Dat is een punt voor Pardo.
