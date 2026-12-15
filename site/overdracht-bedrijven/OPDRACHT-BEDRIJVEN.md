# Opdracht: de bedrijvenpagina en de foto's

Voor Claude Code van Pardo. 15 december 2026.

Dit is een aanvulling op de eerdere overdracht (`overdracht/OVERDRACHT.md`). Daar staat alles al in; deze opdracht pakt er twee dingen uit die nog niet live staan:

1. de pagina voor werkgevers, `/bedrijven/`;
2. de foto's van het ontwerp.

## Zo gebruik je dit

Pak deze map uit in de map van je site-project. Alles wat nodig is, zit erin. Geef Claude Code dan deze opdracht:

> Lees overdracht-bedrijven/OPDRACHT-BEDRIJVEN.md. Bouw eerst op de testkopie. Laat me na elke stap zien wat je hebt gedaan voordat je verder gaat. Verander niets aan inloggen, betalen of het gesprek, behalve wat hier staat.

## Het voorbeeld

- **Zo moet het eruitzien:** open `overdracht-bedrijven/ontwerp/index.html#bedrijven` in de browser.
- **De bron:** in `overdracht-bedrijven/ontwerp/sjabloon.html` staat de pagina in het blok `<div class="page" data-page="bedrijven">`. De opmaak staat in de `<style>` bovenin (onder meer `.hero`, `.rows`, `.rowsNote`, `.heroNote`, `.head`, `.seen`, `.seg`, `.reg`, `.list`, `.wall`, `.pilot`, `.checks`, `.f`, `.next`). Het register wordt gevuld door `SEE` en `drawSee()` in het script.
- **De Engelse teksten** staan in `overdracht-bedrijven/ontwerp/en.json`.

Neem de teksten letterlijk over, ook de vaste spaties (`&nbsp;`) en het niet-afbrekende streepje in "burn&#8209;outklachten".

## Stap 1. De pagina `/bedrijven/`

Van boven naar beneden:

1. **Kop.** Klein "Voor werkgevers", de kop "Help jezelf met Pam & Sam.", één alinea, en rechts de rijen Pam en Sam om het zelf te proberen. Onder de rijen klein: "6 vragen gratis. Geen account. Niets bewaard." Onderaan de voetnoot met het RIVM-cijfer en de link naar de bron.
2. **"Geef je mensen hetzelfde."** Het register met twee tabs: "Wat je medewerker krijgt" (opent eerst) en "Wat jij ziet". Daaronder drie punten: "Vooraf te controleren", "Eén vaste prijs voor de hele organisatie", "Naast de hulp die er al is".
3. **"Een pilot van drie maanden."** Met de foto `muur.jpg` als achtergrond, drie punten en een formulier (naam, bedrijf en aantal mensen, e-mailadres).
4. **Onderaan:** "Werk je ergens en is dit iets voor je werkgever?" met "Stuur deze pagina door →".

**Engels:** `/en/employers/`, met dezelfde opbouw en de teksten uit `en.json`.

## Stap 2. Het proefgesprek vanaf deze pagina

- De rijen Pam en Sam op deze pagina openen het proefgesprek met het onderwerp `werkgever`.
- Voeg aan de opdracht voor het model deze regel toe als het onderwerp `werkgever` is:
  > De gebruiker is een werkgever die Pam & Sam zelf uitprobeert. Hij of zij praat over iets dat hem of haar zelf bezighoudt, als mens. Neem geen rol aan en praat niet over het product of over medewerkers, tenzij de gebruiker daar zelf over begint.
- **Na de zesde vraag** een eigen eindkaart: "Dit waren je 6 gratis vragen." / "Dit gesprek wordt niet bewaard. Wil je dit ook voor je mensen?" Knoppen: "Geef je mensen hetzelfde" (sluit het gesprek en scrolt naar het register) en "Sluiten".
- Ook hier geldt: er wordt niets bewaard.

## Stap 3. Het pilotformulier

- Laat het formulier mailen naar info@pamandsam.com, via dezelfde dienst die nu de inlogmail verstuurt (Resend). De API-sleutel blijft op de server.
- Na versturen: "Dank je. We nemen binnen twee werkdagen contact op." (Of een andere termijn die Pardo kan waarmaken.)
- Bewaar de aanvragen niet in een database als dat niet nodig is.

## Stap 4. Doorsturen

- "Stuur deze pagina door →" deelt met `navigator.share`. Lukt dat niet, dan kopieert het de tekst naar het klembord, en anders toont het de tekst.
- Tekst: "Misschien iets voor ons? Help jezelf met Pam & Sam." met `https://pamandsam.com/bedrijven/`.
- Engels: "Could this be for us? Think it through with Pam & Sam." met `https://pamandsam.com/en/employers/`.
- Geef de pagina eigen `og:title`, `og:description` en `og:image`, zodat de link er in WhatsApp goed uitziet.

## Stap 5. Menu en footer

Zet "Bedrijven" in het menu (tussen Tarieven en Vragen), in het mobiele menu en in de footer. Engels: "Employers".

## Stap 6. De foto's

De foto's staan in `overdracht-bedrijven/fotos/`. Zet ze bij de andere afbeeldingen, bijvoorbeeld in `/assets/images/` (daar staat nu ook `caren.jpg`).

| Foto | Waar | Hoe |
|---|---|---|
| `muur.jpg` | Achtergrond van "Drie stappen. Niet meer." op home en van de pilot op `/bedrijven/` | CSS-achtergrond, `center/cover`, met een licht laagje erover: `linear-gradient(rgba(241,241,238,.25),rgba(241,241,238,.25))`. De tussenkop krijgt een licht vlak (`.wall .head h2`) |
| `bloem.jpg` | Naast "Klaar om te beginnen?" op home | Verhouding 4:5, op mobiel 4:3, `object-fit: cover`, `object-position: 50% 40%` |
| `keuze.jpg` | Links op `/vast-in-een-keuze/` | Vult de linkerhelft, `object-fit: cover`, `object-position: 50% 45%` |
| `relatie.jpg` | Links op `/spanning-in-je-relatie/` | Idem |
| `werk.jpg` | Links op `/werk-wordt-te-veel/` | Idem |

Zelfde foto's voor de Engelse pagina's. Gebruik `alt=""` (de foto's zijn sfeer, geen inhoud), `width` en `height` in de tag, en `loading="lazy"` behalve als de foto bovenaan staat.

## Controle

- [ ] `/bedrijven/` en `/en/employers/` openen, op telefoon en computer, zonder horizontaal scrollen.
- [ ] Het register wisselt tussen de twee tabs; "Wat je medewerker krijgt" staat eerst open.
- [ ] Een proefgesprek vanaf deze pagina krijgt de werkgeversregel en eindigt met de werkgeverskaart.
- [ ] Het pilotformulier komt aan op info@pamandsam.com.
- [ ] "Stuur deze pagina door" opent op een telefoon het deelmenu.
- [ ] "Bedrijven" staat in het menu, het mobiele menu en de footer.
- [ ] Alle vijf foto's zijn zichtbaar en scherp, ook op mobiel.
- [ ] Inloggen en betalen werken nog.
