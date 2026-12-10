# Overdracht: het nieuwe ontwerp naar pamandsam.com

*Voor Pardo en zijn Claude Code · Studio.Edu · 10 december 2026*

---

## Zo gebruik je dit

1. Zet deze map (`overdracht/`) in het project van je huidige site, of ernaast.
2. Open Claude Code in dat project en geef deze opdracht:

> Lees `overdracht/OVERDRACHT.md` helemaal. Voer de stappen in hoofdstuk 4 één voor één uit in mijn bestaande site. Begin met stap 1 en laat me de uitkomst zien voordat je iets verandert. Werk eerst op een testkopie, nooit direct op de live site.

3. Kijk na elke stap mee en test. Ga pas dan verder.

**Voor Claude Code:** deze map bevat een klikbaar ontwerp, geen site om te plakken. Neem de vormgeving, de teksten en het gedrag over in de bestaande code. Wat al werkt, blijft werken: inloggen, Stripe, de koppeling met Anthropic, de cookiebanner, de focusmodus en de app. Kopieer de code van het ontwerp niet één op één; daar zitten nabootsingen in (zie hoofdstuk 3).

---

## 1. Wat er in deze map zit

| Bestand | Wat het is |
|---|---|
| `OVERDRACHT.md` | Dit document |
| `ontwerp/index.html` | Het klikbare ontwerp in één bestand. Open het in een browser. Zonder claude.ai stelt het gesprek vaste voorbeeldvragen |
| `ontwerp/sjabloon.html` | Dezelfde code, leesbaarder. Hierin staan verwijzingen zoals `__MUUR__` en `__KEUZE__`: die staan voor `img/muur.jpg`, `img/keuze.jpg` enzovoort. `__ENJSON__` staat voor `en.json` |
| `ontwerp/en.json` | Alle Engelse teksten. De sleutel is de Nederlandse tekst (met HTML), de waarde is de Engelse |
| `ontwerp/img/` | Zes foto's: muur, bloem, caren, keuze, relatie, werk |

**De bron voor opmaak is het `<style>`-blok in `sjabloon.html`.** De bron voor teksten is de HTML in `sjabloon.html` en het Engels in `en.json`. Neem teksten letterlijk over, met de `&nbsp;` en `&#8209;` die erin staan: die zijn bewust gezet.

---

## 2. Wat er verandert, in het kort

| Nu op pamandsam.com | Wordt |
|---|---|
| Eén lange homepage met secties | **Losse pagina's**: home, aanpak, tarieven, bedrijven, vragen, proef |
| Kop: "Iedereen worstelt weleens met zichzelf. Bespreek het met Pam of Sam." | **"Help jezelf met Pam & Sam."** De bovenregel blijft "Iedereen worstelt weleens met zichzelf.", met daaronder "Jij komt op het antwoord." |
| De huidige vormgeving | **De vormgeving van het register:** nieuwe kleuren, letters en knoppen (hoofdstuk 5) |
| Introvideo ("Bekijk de intro · 40 sec") | **Weg.** We willen weg van het beeld van AI |
| Na 6 vragen: een betaalvenster | **Een eindkaart in het gesprek:** naar de tarieven, en Pam & Sam delen |
| "Deel jouw ervaring" (een reactieformulier) | **Weg.** In de plaats komt "Geef het door" (delen) |
| Geen pagina voor werkgevers | **Nieuw: `/bedrijven`** |
| Jaarabonnement: "Een heel jaar begeleiding…" | **"Hetzelfde, een heel jaar voor de prijs van tien maanden."** Het woord "begeleiding" gebruiken we niet |
| In de FAQ heet Sam "rationeel en analytisch" | **Overal "direct en nuchter"** |
| Hulpnummers op enkele plekken | **Overal** 113, 0800-0113, 112, en voor de relatiepagina ook Veilig Thuis. Plus "Buiten Nederland: findahelpline.com" |

**Blijft zoals het is** (in nieuwe vormgeving):
- inloggen per mail (link en code);
- Stripe-betaallinks en het klantportaal;
- de koppeling met Anthropic via Cloudflare;
- de cookiebanner met Weigeren en Accepteren;
- de focusmodus en de app voor op het beginscherm;
- de pagina's privacy.php en voorwaarden.php;
- de bestaande Engelse versie onder `/en`;
- spreken in plaats van typen voor abonnees.

---

## 3. Wat in het ontwerp nagebootst is

| Onderdeel | In het ontwerp | Op de echte site |
|---|---|---|
| Het AI-gesprek | `window.claude.use('sample')`, een functie die alleen binnen claude.ai bestaat | Je bestaande koppeling via Cloudflare naar Anthropic, met de nieuwe regels uit hoofdstuk 7 |
| Teller van 6 vragen | Geteld in de browser | Ook op de server tellen. Anders zet iemand hem met een nieuwe browser terug |
| Gesprekken in het product | In `localStorage` | Zoals je product het nu doet |
| Taal wisselen | Een script dat teksten verwisselt via `en.json` | Je bestaande `/en`. Gebruik `en.json` alleen als bron voor de teksten |
| Formulieren (pilot, contact) | Versturen niets | Mailen naar info@pamandsam.com via Resend, net als de inlogmail |
| Adressen | `#aanpak`, `#bedrijven` | Echte pagina's (hoofdstuk 6) |
| Foto's | Ingebakken als tekst (base64) | Losse `.jpg`-bestanden uit `ontwerp/img/`, met `loading="lazy"` waar het kan |
| Seintje (instelling in het menu) | Alleen de keuze wordt bewaard | **Nog niet bouwen.** Eerst beslissen (hoofdstuk 11) |

---

## 4. Werkvolgorde

Elke stap is los te testen. Ga pas door als de vorige werkt.

**Stap 0. Testkopie.** Zet de huidige site op een testadres, bijvoorbeeld `test.pamandsam.com` in TransIP. Zet daar ook Stripe in de testmodus, als dat kan. Alles hieronder gebeurt eerst op de testkopie. Maak een back-up van de live site.

**Stap 1. In kaart brengen, zonder iets te veranderen.** Claude Code schrijft op:
- welke techniek de site gebruikt (losse HTML, PHP, een framework);
- welke bestanden er zijn, en waar de CSS staat;
- hoe het gesprek naar Cloudflare en Anthropic gaat, en waar de opdracht aan het model (de systeemprompt) staat;
- hoe de teller van 6 vragen werkt;
- hoe inloggen, Stripe, de cookiebanner, de focusmodus en de app in elkaar zitten;
- hoe `/en` is opgebouwd.

Laat dit aan Pardo zien.

**Stap 2. Vormgeving (CSS).** Vervang kleuren, letters, maten en knoppen door die uit hoofdstuk 5. Ook bestaande onderdelen krijgen de nieuwe stijl: het chatvenster, het inlogvenster, de cookiebanner, de focusmodus en de app.

**Stap 3. Losse pagina's en menu.** Bouw de pagina's uit hoofdstuk 6, met de teksten uit `sjabloon.html`. Het menu wordt: Aanpak, Tarieven, Bedrijven, Vragen, Inloggen, de taalknop en "Probeer gratis".

**Stap 4. Proefgesprek.** Bouw de werking uit hoofdstuk 7: de gedeelde teller, wisselen, de eindkaart en `/proef`. Pas de opdracht aan het model aan.

**Stap 5. Product (na inloggen).** Geef het de nieuwe vormgeving en het menu uit hoofdstuk 8.

**Stap 6. Delen.** Voeg de deelknoppen toe uit hoofdstuk 9.

**Stap 7. Bedrijvenpagina en formulieren.** Bouw `/bedrijven` en laat het pilot- en contactformulier mailen.

**Stap 8. Engels.** Zet alle nieuwe en gewijzigde pagina's ook onder `/en`, met de teksten uit `en.json`.

**Stap 9. Oude links laten doorwijzen.** Zie de tabel in hoofdstuk 6.

**Stap 10. Controle.** Claude Code loopt de lijst in hoofdstuk 10 na op de testkopie. Pas als alles klopt, zet Pardo het live: hij uploadt de bestanden naar TransIP, net als nu. Daarna volgt dezelfde controle op de live site.

---

## 5. Vormgeving

**Het idee:** de site is een register, een vel waarop iets wordt vastgelegd en gemarkeerd. Pam en Sam zijn twee kleurverlopen; geel is de markeerstift.

**Kleuren** (`:root` in `sjabloon.html`):

| Variabele | Waarde | Gebruik |
|---|---|---|
| `--bg` | `#F1F1EE` | Achtergrond |
| `--paper` | `#F7F7F4` | Vlakken, register |
| `--ink` | `#222321` | Tekst |
| `--soft` | `#55574F` | Tweede tekst |
| `--line` | `rgba(34,35,33,.16)` | Lijnen |
| `--yel` | `#F4E86E` | Hoofdknop, onderstreping van links, actieve menulink |
| `--pamG` | `linear-gradient(100deg,#C6C8EA,#D5D9F2 50%,#DCEAE7)` | Pam: lavendel naar ijs |
| `--samG` | `linear-gradient(100deg,#DCEAE7,#CFE3DE 50%,#BFE1D3)` | Sam: ijs naar mint |
| `--pamV` / `--samV` | zie bron | Strook langs de rand |
| `--pamB` / `--samB` | `#C9CBEB` / `#BFE0D3` | Verstuurknop in het gesprek |

**Letters** (Google Fonts, of lokaal):
- **Newsreader 300 en 400:** koppen, het logo, en wat Pam zegt.
- **Hanken Grotesk 300, 400 en 500:** lopende tekst, en wat Sam zegt.
- **Courier Prime:** alleen waar iets geregistreerd wordt: de teller "3 van 6" en de waarden in het register.

**Precies drie lettergroottes op de site:**
- `--s: 14px`
- `--m: 18px`
- `--l: clamp(2.375rem, 4.2vw, 3.875rem)` voor koppen

Voeg geen vierde toe. Orden binnen één maat met gewicht, kleur of plaats.

**Typografie:**
- Woorden worden nooit afgebroken: `hyphens: manual`.
- Een streepje dat niet mag breken is `&#8209;` (zoals in "e&#8209;mail").
- Een kort laatste woord krijgt een harde spatie ervoor (`&nbsp;`). In de teksten staat dat al zo.
- Tekst lijnt links uit. Gebruik zinshoofdletters, en geen kapitalen in lopende tekst.

**Vaste onderdelen:**
- **De strook langs de rechterrand:** 10 px breed (6 px op mobiel), met Pam boven en Sam onder. In een gesprek blijft alleen de kleur van wie praat.
- **Knoppen:**
  - hoofdknop: geel, zonder rand (`.btn.y`);
  - tweede knop: een dunne lijn (`.btn`);
  - een link: een gele streep eronder (`.lnk`).
- **Pam en Sam kiezen:** twee blokken met hun verloop (`.row.pam`, `.row.sam`), met de naam groot en "begin →" rechtsboven.
- **Register:** een lichte kaart met regels; waarden staan in Courier (`.reg`).
- **In het gesprek:**
  - Pam schrijft in Newsreader, Sam in Hanken Grotesk;
  - wat de gebruiker schrijft, staat rechts in een licht vlak;
  - het invoerveld is wit met een dunne lijn.
- **Beweging:** rustig. Niets knippert en er wordt geen tekst getypt. Volg `prefers-reduced-motion`.
- **Telefoon:** geen horizontaal scrollen en minstens 16 px rand. Getest op 390 px breed.

---

## 6. Pagina's en adressen

| Pagina | NL | EN | Inhoud (zie `data-page` in `sjabloon.html`) |
|---|---|---|---|
| Home | `/` | `/en/` | Kop, Pam of Sam kiezen, drie stappen, drie onderwerpkaarten, Pam of Sam uitgelegd, twee principes, Caren, vergelijking met een gratis chatbot |
| Aanpak | `/aanpak/` | `/en/approach/` | De werkwijze |
| Tarieven | `/tarieven/` | `/en/pricing/` | Gratis 6 vragen, €9,99 per maand, €99,90 per jaar (de Stripe-links blijven), het blok "geen therapie" en de hulpnummers |
| Bedrijven | `/bedrijven/` | `/en/employers/` | Zie hieronder |
| Vragen | `/vragen/` | `/en/questions/` | FAQ, contactformulier, "Geef het door" |
| Onderwerpen | `/vast-in-een-keuze/`, `/spanning-in-je-relatie/`, `/werk-wordt-te-veel/` | de bestaande `/en/...` | **Houd de huidige adressen**, en geef ze het nieuwe ontwerp (`data-page="onderwerp"`) |
| Proef | `/proef/` | `/en/proef/` | Opent meteen het proefgesprek. Dit is de link die mensen delen. Met `?onderwerp=keuze` start het bij een onderwerp |
| Product | achter de login | | Eén scherm: het gesprek met een menu |

Er is **geen aparte overzichtspagina voor onderwerpen**: de kaarten staan op home.

**Bedrijvenpagina, van boven naar beneden:**
1. "Voor werkgevers". Kop "Help jezelf met Pam & Sam.", één alinea, en rechts Pam en Sam om te proberen. Klein onder de knoppen: "6 vragen gratis. Geen account. Niets bewaard." Onderaan een voetnoot met het RIVM-cijfer en de link naar de bron.
2. "Geef je mensen hetzelfde." Het register met twee tabs: "Wat je medewerker krijgt" (die opent eerst) en "Wat jij ziet". Daaronder drie punten.
3. De pilot van drie maanden, met een formulier: naam, bedrijf en e-mail.
4. "Stuur deze pagina door →".

De proef op deze pagina gebruikt de extra regel voor werkgevers (hoofdstuk 7).

**Oude links laten doorwijzen** (301, op de server):

| Oud | Nieuw |
|---|---|
| `/?start=keuze` | `/proef/?onderwerp=keuze` (hetzelfde voor relatie en werk) |
| `/#tarieven`, `/#aanpak`, `/#contact` | `/tarieven/`, `/aanpak/`, `/vragen/` |
| `/#pam` | `/proef/` |

Een `#` bereikt de server niet. Vang die adressen daarom op met een klein script op de homepage: komt er een oude `#`, stuur dan door naar de nieuwe pagina.

---

## 7. Het gesprek

**Het principe:** Pam en Sam geven nooit advies. Ze stellen één vraag per beurt, tot de gebruiker zelf een conclusie en één stap noemt. Dan sluiten ze af. Dat is de vaste kern van Pam & Sam.

**Proefgesprek:**
- 6 vragen, gratis. Of daarvoor een e-mailadres nodig is, is nog open (hoofdstuk 11).
- **Eén teller voor Pam en Sam samen**, met de tekst "3 van 6" in Courier.
- **Wisselen** kan altijd, met de knop "Wissel naar Sam" of "Wissel naar Pam". Wie het overneemt, heeft meegelezen.
- **Na de zesde vraag:** Pam of Sam sluit af met één zin zonder vraag, en het invoerveld verdwijnt. Daarna verschijnt de eindkaart:
  - **Particulier:**
    - "Dit waren je 6 gratis vragen."
    - "Dit gesprek wordt niet bewaard. Wil je verder, dan ga je naar Pam & Sam zelf."
    - Knoppen: "Bekijk de tarieven" en "Sluiten".
    - Daaronder het deelblok: "Ken je iemand die hier iets aan heeft?", de knop "Deel Pam & Sam" en klein "Of stuur het naar je werkgever".
  - **Werkgever** (gestart vanaf `/bedrijven`): "Wil je dit ook voor je mensen?", met de knop "Geef je mensen hetzelfde". Die gaat naar het register op de bedrijvenpagina.
- **Voetregel onder het gesprek:** "Je praat met AI. Niets wordt bewaard. Donkere gedachten? Bel 113." In het product: "Bewaard in deze browser."
- **Er wordt niets bewaard.** Ook niet in logbestanden op de server of in Cloudflare. Gesprekken kunnen over gezondheid gaan, en zulke gegevens zijn onder de AVG (artikel 9) extra beschermd.

**De opdracht aan het model** (letterlijk uit `sjabloon.html`; `v` is `pam` of `sam`):

```
Je bent Pam van Pam & Sam: een warme, empathische gesprekspartner, geïnspireerd door de methode van coach Caren Pardovitch. Je geeft eerst kort ruimte aan wat iemand voelt, daarna stel je een vraag.
  (voor Sam:) Je bent Sam van Pam & Sam: een directe, nuchtere gesprekspartner, geïnspireerd door de methode van coach Caren Pardovitch. Je gaat snel naar de kern, zonder omwegen, maar altijd goed bedoeld.
[bij een onderwerp:] De gebruiker kwam binnen via het onderwerp "<titel>".
[bij de werkgeversproef:] De gebruiker is een werkgever die Pam & Sam zelf uitprobeert. Hij of zij praat over iets dat hem of haar zelf bezighoudt, als mens. Neem geen rol aan en praat niet over het product of over medewerkers, tenzij de gebruiker daar zelf over begint.
Het doel: de gebruiker komt zelf op het antwoord. Jij geeft nooit advies, oplossingen, meningen of lijstjes.
Regels:
- Elke beurt is kort (Pam: hooguit 40, Sam: hooguit 25 woorden) en eindigt met precies één vraag.
- Gebruik waar het kan de eigen woorden van de gebruiker.
- Werk toe naar een conclusie. Na vier à zes vragen vraag je de gebruiker om in één zin zelf te zeggen wat hij of zij nu weet. Daarna vraag je welke ene kleine stap de gebruiker zelf kiest.
- Heeft de gebruiker een eigen conclusie en een stap genoemd, sluit dan af met één korte zin zonder vraag.
- Beurten van de andere gesprekspartner staan in het gesprek met hun naam tussen blokhaken, zoals [Sam]. Die zijn niet van jou.
- Schrijf in de taal waarin de gebruiker schrijft (meestal Nederlands). Geen opsommingstekens, geen vetgedrukte tekst, geen emoji, geen aanhalingstekens rond je antwoord.
- Noem jezelf nooit therapeut. Bij signalen van acuut gevaar verwijs je rustig naar 113 Zelfmoordpreventie (113 of 0800-0113) of 112.
- Antwoord alleen met jouw volgende beurt, zonder je naam ervoor.

Je hebt in dit gesprek al <n> vragen gesteld.
[bij de laatste beurt van de proef:] Dit is de laatste beurt van het gratis testgesprek: stel geen nieuwe vraag meer, maar vat in één zin samen wat de gebruiker zelf heeft gezegd en nodig uit om dat mee te nemen.
```

**Bij wisselen** krijgt het model deze extra instructie: `(De andere gesprekspartner neemt het gesprek over. Begin met één korte zin dat je het overneemt en hebt meegelezen, en stel dan je vraag.)`

**Openingszinnen** (in de taal van de pagina): zie `INTRO` en `INTRO_EN` in `sjabloon.html`.

**Vergelijk dit met de opdracht die nu op de server staat**, en voeg ze samen. Wat er nu in staat over veiligheid en privacy blijft staan, tenzij het botst met de regels hierboven. Laat Pardo het verschil zien voordat het live gaat.

---

## 8. Product (na inloggen)

- **Eén scherm:** het gesprek.
- **Bovenaan:** links het menu en de naam (Pam of Sam); rechts "Wissel naar …".
- **Het menu** (een la die van links opent):
  1. Nieuw gesprek, met daaronder de lijst van eerdere gesprekken.
  2. **Zet op je beginscherm** (alleen op mobiel). Een uitleg voor iPhone en Android; die past bij de app die er al is.
  3. **Deel Pam & Sam**, net als in hoofdstuk 9.
  4. **Af en toe een seintje.** Nog niet bouwen; zie hoofdstuk 11.
  5. **Hulp nodig?** De hulpnummers en findahelpline.com.
  6. De taalknop.
  7. Naar de site.
  8. Alles wissen (twee keer tikken).
- **De focusmodus** blijft. Geef hem de nieuwe vormgeving.

---

## 9. Delen

**Waar de knop staat:**
- op de eindkaart van de proef;
- op `/vragen` onder "Geef het door.";
- in het menu van het product;
- onderaan `/bedrijven`, als "Stuur deze pagina door".

**Wat er gedeeld wordt:**

| Knop | Tekst | Link |
|---|---|---|
| Deel Pam & Sam | "Help jezelf met Pam & Sam." | `https://pamandsam.com/proef/` (EN: "Think it through with Pam & Sam." en `/en/proef/`) |
| Of stuur het naar je werkgever / Stuur deze pagina door | "Misschien iets voor ons? Help jezelf met Pam & Sam." | `https://pamandsam.com/bedrijven/` (EN: "Could this be for us? Think it through with Pam & Sam." en `/en/employers/`) |

**Werking:**
1. Probeer eerst `navigator.share({text, url})`. Op een telefoon opent dan het deelmenu.
2. Lukt dat niet, kopieer dan tekst en link naar het klembord, met de melding "Gekopieerd: … Plak het in een bericht."
3. Lukt ook dat niet, toon de tekst onder de knop.

Zie `doShare` in `sjabloon.html`.

**Geen beloning voor delen.** Geen punten en geen korting: het merk jaagt niemand na.

**Linkvoorbeeld:** stel `og:title`, `og:description` en `og:image` in voor `/proef/` en `/bedrijven/`. Dat bepaalt hoe de link eruitziet in WhatsApp.

---

## 10. Controlelijst (voor Claude Code, op de testkopie en daarna live)

**Opmaak:**
- [ ] Er zijn maar drie lettergroottes op de site (14 px, 18 px, de koppenmaat). Meet dit in de browser.
- [ ] Op 390 px en op 1440 px breed scrolt geen pagina horizontaal.
- [ ] Er wordt nergens afgebroken met een streepje.
- [ ] Geen alinea of kop eindigt met één kort woord op de laatste regel.
- [ ] Kleuren, letters en knoppen zijn gelijk aan `ontwerp/index.html`. Leg schermafbeeldingen naast elkaar.
- [ ] De nieuwe stijl staat ook op het chatvenster, het inlogvenster, de cookiebanner en de focusmodus.

**Teksten:**
- [ ] Alle teksten komen letterlijk uit `sjabloon.html` en `en.json`.
- [ ] Het woord "therapie" staat alleen in het blok "Pam & Sam is geen therapie" en in de FAQ.
- [ ] "Begeleiding" staat nergens meer.
- [ ] Sam heet overal "direct en nuchter".
- [ ] De introvideo is weg.
- [ ] Er staan geen verzonnen reviews of cijfers. Het enige cijfer is dat van het RIVM, met bron.

**Gesprek:**
- [ ] 6 vragen, met één teller voor Pam en Sam samen. De teller kan niet worden teruggezet met een nieuwe browser.
- [ ] Wisselen werkt, en wie het overneemt, zegt dat het heeft meegelezen.
- [ ] Na 6 vragen sluit het gesprek af, verdwijnt het invoerveld en verschijnt de juiste eindkaart (particulier of werkgever).
- [ ] Pam en Sam geven geen advies, en stellen één vraag per beurt. Probeer 3 gesprekken in het Nederlands en 1 in het Engels.
- [ ] Schrijf je in het Engels, dan antwoorden ze in het Engels.
- [ ] Bij een signaal van gevaar verwijzen ze naar 113 en 112.
- [ ] Van het proefgesprek wordt niets bewaard, ook niet in logbestanden.

**Bestaande werking:**
- [ ] Inloggen per mail werkt (link en code).
- [ ] De Stripe-links (maand en jaar) en het klantportaal werken.
- [ ] De cookiebanner werkt, en Analytics en Clarity laden alleen na Accepteren.
- [ ] De focusmodus, de app op het beginscherm en spreken in plaats van typen werken.

**Adressen en taal:**
- [ ] Alle pagina's uit hoofdstuk 6 werken in het Nederlands en het Engels.
- [ ] De oude links wijzen door naar de nieuwe pagina's.
- [ ] `/proef/` opent meteen het gesprek, ook met `?onderwerp=`.
- [ ] Delen werkt op een echte iPhone en een echte Android-telefoon.

**Snelheid:**
- [ ] De foto's zijn losse bestanden en geen base64.
- [ ] De homepage laadt op mobiel binnen 3 seconden.

---

## 11. Beslissingen die nog open staan

Bouw deze punten pas als ze beslist zijn. Tot die tijd blijft het zoals het nu is.

1. **E-mailadres voor de proef.** Nu vraagt de site een e-mailadres voordat je begint. Het ontwerp gaat uit van geen extra stappen ("Geen account, geen e-mail"). Blijft de e-mail, pas dan deze teksten aan:
   - op home: "6 vragen gratis, geen creditcard, anoniem";
   - op bedrijven: "Geen account".
2. **Seintje** (wekelijks, dagelijks of uit). Dit botst mogelijk met de regel dat het merk je nooit najaagt. Bouw het niet tot het besloten is.
3. **Wat de werkgever te zien krijgt in de pilot:** opgetelde aantallen per organisatie, nooit wie of wat. Hoe dat technisch wordt geteld zonder gesprekken te bewaren, moet nog worden uitgewerkt. Laat het register op de pagina staan zoals het is; dat is de belofte.
4. **Cadeau "Geef iemand een maand":** een idee, nog niet bouwen.
5. **Accounts automatisch aanmaken.** Edu noteerde op 10 december 2026: "We moeten het kunnen automatiseren, het toevoegen van e-mailadressen voor accounts." Hoe precies, moet nog worden uitgewerkt.
   - **Let op bij werkgevers:** levert de werkgever de e-mailadressen aan, dan weet hij wie een account heeft. Dat botst met de belofte "Jij ziet hoe vaak, nooit door wie".
   - Twee manieren die ook automatisch zijn, maar de werkgever buiten beeld houden:
     - **Werkadres:** wie zich aanmeldt met een @bedrijf.nl-adres, valt vanzelf onder de pilot.
     - **Bedrijfscode:** de werkgever deelt één code, en medewerkers vullen die zelf in.

---

*Vragen over het ontwerp: Studio.Edu (Edu). De klikbare versie staat ook online; Edu kan de link delen.*
