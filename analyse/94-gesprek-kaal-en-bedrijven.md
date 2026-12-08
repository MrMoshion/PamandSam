# 94 · Het gesprek kaal, foto's alleen bij lees meer, en een pagina voor bedrijven

8 december 2026 · klikbare site: https://claude.ai/artifact/WUweVWJFU9gRaKYyJvjMg4 (versie 2, zelfde link als 93)

## Feedback van de ontwerper (op 93)

- Het gesprek is veel te druk. Haal al het onnodige weg en kijk desnoods af van andere interfaces.
- Zet de drie foto's alleen op de pagina's achter "lees meer". Op de computer werd de foto daar raar geschaald.
- De regel in de kop hoeft niet getypt te worden: laat hem gewoon staan.
- Voeg een pagina toe voor bedrijven, met wat we leerden uit de presentatie voor Pardo ("Pam & Sam bij werkgevers").

## Het cliché, en wat we uitsloten

- **Het cliché bij een chat:**
  - knoppenbalken boven het veld;
  - labels en nummers bij elke beurt;
  - ballonnen in twee kleuren met avatars.
- **Wat we hielden:** het patroon dat iedereen kent van berichtenapps en ChatGPT:
  - de stem staat links als gewone tekst;
  - jouw woorden staan rechts in een rustig vlak;
  - onderaan één veld met een pijl.
- **Het register blijft zichtbaar** in de letter (Pam in Newsreader), het geel van de markering en de kleur van de verstuurknop (Pam lavendel, Sam mint).

## Wat er veranderde

### Het gesprek (testgesprek en product)

- **Weg zijn:**
  - de labels "(01) Pam" en "(02) Jij";
  - de werkbalk Markeer / Streep door;
  - de knoppen Onderwerpen, Terugblik en Hulp nodig? in de kop;
  - de oplichtende label bij de open vraag.
- **Markeren en doorstrepen** verschijnen pas als je op een woord tikt, in een klein donker menu boven dat woord. De regel onder het veld legt dit één keer uit.
- **De kop van het testgesprek** toont alleen de naam, een rustige teller ("3 van 6") en Sluiten.
- **De kop van het product** toont alleen Menu, de naam en Wissel naar Sam/Pam.
- **Onder Menu** staan, in deze volgorde:
  - Nieuw gesprek;
  - de lijst met gesprekken;
  - Terugblik;
  - Hulp nodig? (met 113, 0800-0113 en 112);
  - Naar de site;
  - Alles wissen (met een tweede tik).
- **Onder het veld staat één regel:** dat je met AI praat, wat er wordt bewaard, hoe je markeert, en "Donkere gedachten? Bel 113". Zo is 113 altijd zichtbaar.

### Foto's

- **Kaarten zonder foto.** De kaarten op de homepage en bij Onderwerpen zijn nu tekstkaarten met een paginanummer in typemachineletter (P. 08).
- **Op de onderwerppagina** vult de foto de linkerkolom helemaal, net als een spread in een tijdschrift. De fout zat in de hoogte: die werd niet meegeschaald. Op de telefoon staat de foto erboven in 4:3.

### Kop

- "Jij komt op het antwoord." staat er nu gewoon, zonder typen en zonder cursor.

### Bedrijven (#bedrijven, in het menu, het mobiele menu en de voet)

Opgebouwd uit de werkgeverspresentatie en de afspraken uit 60:

1. **Kop:** "Een plek vóór de hulp." met als onderregel "Werkgevers helpen wie om hulp vraagt. Pam & Sam is er voor iedereen daarvóór." Rechts staan twee vlakken: *de werkgever betaalt* en *de medewerker gebruikt*.
2. **"Niemand kijkt mee"** als grootste voorwaarde. De werkgever ziet alleen opgetelde cijfers, en we tonen dat aan voor de pilot begint. Daarna volgen vijf punten:
   - op het moment dat het speelt;
   - zelf op het antwoord;
   - het gesprek rondt af;
   - doorverwijzen als het nodig is;
   - een vaste prijs per organisatie.
3. **"Wat doen je mensen nu?"** (de peiler uit 60). Zonder Pam & Sam: ChatGPT, vrienden en collega's, de bedrijfsarts, of niets. Daarnaast staat wat er met Pam & Sam anders is.
4. **De pilot:**
   - drie maanden;
   - drie tot vijf werkgevers;
   - vooraf afgesproken wanneer de pilot geslaagd is;
   - alleen opgeteld gemeten.
5. **Afsluiting:** "Probeer het eerst zelf", met het testgesprek en een e-mail voor een pilot.

**Bewust niet overgenomen uit de presentatie**, omdat het intern is:
- Philips;
- de concurrenten bij naam;
- de uren;
- de drempels voor een geslaagde pilot (die waren voorstellen);
- het bedrag van €3,3 miljard. Dat getal staat wel in de presentatie met een bron, maar we beloven geen minder verzuim, dus het hoort niet op de site.

Er staat **geen prijs**: die is nog niet vastgesteld (open vraag O12/O11). De woorden ventileren, luisterend oor, buddy en 24/7 komen niet voor.

## Getest

Getest met Playwright op 1440 en 390 pixels:
- Geen enkele pagina scrollt zijwaarts.
- Er zijn precies drie lettermaten.
- Er zijn geen fouten in de console.
- **Testgesprek:** zes vragen, daarna de eindkaart. Een woord markeren via het menu werkt. Escape vraagt eerst om bevestiging.
- **Product:** het blijft één scherm. Menu en Terugblik werken.
- **Niet getest:** echte antwoorden van Claude en een echte iPhone.

## Kritische lezing

- **Vindbaarheid.** Markeren is nu onzichtbaar tot je het probeert. Eén regel uitleg is misschien te weinig. Test bij echte gebruikers of ze het ontdekken. Lukt dat niet, toon dan eenmalig een hint bij de eerste vraag.
- **Hulp verstopt.** "Hulp nodig?" staat in het product achter Menu. De regel met 113 staat wel altijd onder het veld. Voor een toezichthouder is dat te verdedigen, maar het is een keuze om bewust te maken.
- **Geen wisselen in het testgesprek.** Dat houdt het gesprek rustig, maar Vraag 5 op de site belooft dat je altijd kunt wisselen. Dat geldt nu alleen in het product.
- **Bedrijven gaat over een pilot zonder prijs.** Een HR-lezer wil een bedrag. Tot Pardo dat heeft, is "Vraag een pilot aan" de eerlijkste knop.
- **Kan een concurrent dezelfde zin zeggen?** "Een plek vóór de hulp" is sterker dan "mentaal welzijn voor je team", maar een preventieplatform kan het ook zeggen. Wat onderscheidt, zijn "het gesprek rondt af" en "niemand kijkt mee". Die moeten misschien hoger op de pagina.

## Wat weg zou kunnen (de ontwerper test zelf)

- De Covey-quote op de homepage: die is Engels en hoort niet bij het register.
- Bij Aanpak: "ergens mee zit en het gewoon kwijt wilt" ligt dicht bij "ventileren" (zie de woordenlijst in 60). Een beter woord is bijvoorbeeld "ergens mee zit en het eerst voor jezelf helder wilt krijgen".
- Het blok "Zo beginnen we: een pilot" op de muur en de vijf punten erboven overlappen deels (de vaste prijs, het meten).
