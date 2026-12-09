# 100 · Voorbereiding overdracht aan Pardo

*9 december 2026 · laag: webdev*

De overdracht wordt pas geschreven **na het gesprek met Pardo** (10 december 2026). Dit document legt vast wat er nu bekend en besloten is.

## Besluiten van Edu

- **Alles uit het ontwerp gaat mee** in de overdracht. Er komt geen tweede ronde.
- **Losse pagina's**, zoals in het ontwerp: /aanpak, /tarieven, /bedrijven, /vragen, /proef en de onderwerppagina's. De lange homepage wordt dus niet aangehouden.
- **Vorm van de overdracht:** één document voor de Claude Code van Pardo. Daarin staan:
  - wat ontwerp is en wat nabootsing is;
  - de vormgeving;
  - de gespreksregels;
  - de teksten in beide talen;
  - per onderdeel: wat blijft, wat verandert, wat erbij komt en wat vervalt.

  Zijn Claude Code begint met het in kaart brengen van de huidige code.

## Bespreken met Pardo

- **E-mailadres voor de proef.** Op de live site vul je eerst je e-mailadres in. In het ontwerp is dat niet nodig ("geen account, geen e-mail"). Edu wil geen extra stappen, maar bespreekt het met Pardo.

## Hoe pamandsam.com nu staat (gelezen op 9 december 2026)

**Gelezen:** de homepage, de drie onderwerppagina's, privacy.php en voorwaarden.php.
**Niet gelezen:** /en gaf een 403 (geen toegang). Ook de code achter de pagina's kon ik niet zien.

- **Opbouw:**
  - Eén lange homepage met secties (aanpak, Pam of Sam, gesprek, tarieven, Caren, vragen, delen, contact, "Deel jouw ervaring").
  - Losse onderwerppagina's: /vast-in-een-keuze/, /spanning-in-je-relatie/, /werk-wordt-te-veel/. In het Engels onder /en/... (bijvoorbeeld /en/stuck-on-a-decision/).
  - Proef starten vanaf een onderwerp gaat met /?start=keuze.
- **Techniek** (volgens de eigen privacyverklaring):
  - TransIP: site, database en domein;
  - Cloudflare: tussen de site en Anthropic;
  - Stripe: betaallinks en klantportaal;
  - Resend: inlogmail;
  - Google Analytics en Clarity, alleen na toestemming (cookiebanner).
- **Inloggen:** zonder wachtwoord, met een link of code per mail (15 minuten geldig) en een sessie van 30 dagen. Er is een app voor op het beginscherm.
- **Proef:**
  1. Je kiest Pam of Sam.
  2. Je vult je e-mailadres in.
  3. Je krijgt 6 vragen.
  4. Daarna volgt een betaalvenster met de Stripe-links.

  Wisselen kan. Het gratis gesprek staat alleen in de browser.
- **Verder op de live site:** Focusmodus, een introvideo (40 sec), "Deel jouw ervaring" (reactieformulier), en een cookiebanner.

## Verschillen tussen de live site en het ontwerp

| Live | Ontwerp |
|---|---|
| "Iedereen worstelt weleens met zichzelf. Bespreek het met Pam of Sam." | "Help jezelf met Pam & Sam." |
| E-mailadres voor de proef | Geen e-mail (open, zie boven) |
| Betaalvenster na 6 vragen | Eindkaart met de tarieven en "Deel Pam & Sam" |
| Geen bedrijvenpagina | /bedrijven met proef, "Geef je mensen hetzelfde" en pilot |
| "Deel jouw ervaring" | "Geef het door" |
| Jaarabonnement: "begeleiding" | Dat woord gebruiken we niet |
| Sam in de FAQ: "rationeel en analytisch" | "Direct en nuchter" |
| Eén lange homepage | Losse pagina's |

**Blijft gewoon staan** (niet in het ontwerp, wel nodig):
- de cookiebanner;
- privacy en voorwaarden;
- de Stripe-links en het klantportaal;
- inloggen per mail;
- de Focusmodus;
- de app voor op het beginscherm.

**De introvideo gaat weg** (besluit Edu, 9 december 2026): we willen weg van het beeld van AI.

## Vaste stappen in de overdracht (besluit Edu, 9 december 2026)

1. **Testen op een kopie:** eerst op een testadres (bijvoorbeeld test.pamandsam.com), zodat betalen en inloggen blijven werken voor abonnees.
2. **Oude links laten doorwijzen:** bijvoorbeeld /?start=keuze en de huidige onderwerpadressen, zodat links die al rondgaan blijven werken.
3. **Controle door de eigen Claude Code van Pardo:** die loopt de live site na tegen het ontwerp (teksten, opmaak, beide talen, mobiel) aan de hand van een controlelijst in de overdracht.

## Na het gesprek

De uitkomsten van het gesprek verwerken, en daarna de overdracht schrijven als `site/product/OVERDRACHT.md`, met de ontwerpbestanden erbij.
