# 93 · Pam and Sam product: de klikbare site en het product

## Opdracht van Edu (8 december 2026)

Edu's oordeel over route 1 (92): "simpel" was te letterlijk. Terug naar wat het register sterk maakt.

Wat blijft:
- **De foto's.**
- **De getypte regel** in de kop.
- **De gekleurde strook**, voor de herkenbaarheid.
- **Geel**, zoals in het register.
- **De typemachineletter**, maar alleen waar iets geregistreerd wordt.

Wat er moet komen:
- **Twee dingen naast elkaar:**
  - de site, waar je nog kunt testen maar die niet het product is;
  - het product zelf, als één scherm.
- **De site in pagina's**, zodat hij niet als één lange scroll voelt.
- **Eén klikbare artifact** met de naam "Pam and Sam product".
- **De UX optimaliseren met een skill.** Wat ontbreekt, voeg je toe. Wat weg kan, noem je pas nadat Edu de artifact heeft gezien.

**Artifact:** https://claude.ai/artifact/WUweVWJFU9gRaKYyJvjMg4. De bron staat in `site/product/` (`sjabloon.html` en de foto's in `img/`; `bouw.py` maakt er `index.html` van).

**Skills:** `design:design-critique` voor de UX en `artifact-capabilities` voor het echte gesprek.

## Opbouw

**De site.** Pagina's met een eigen adres (#home, #aanpak, …):
- **Home:**
  - de kop: zin, getypte regel, "Probeer gratis", rechts Pam en Sam;
  - de drie stappen op de groene muur;
  - "Herken je jezelf hierin?" met de drie foto's;
  - "Klaar om te beginnen?" met de bloem.
- **Aanpak:**
  - Pam of Sam;
  - de principes;
  - Caren, met foto;
  - "Waarom niet gewoon een gratis chatbot?".
- **Onderwerpen:** een overzicht, en per onderwerp een pagina als spread: foto links, tekst rechts, paginanummer.
- **Tarieven:** de prijzen en "Pam & Sam is geen therapie".
- **Vragen:** de veelgestelde vragen, contact, "Deel jouw ervaring" en doorsturen.

**Het testgesprek op de site:**
- Het opent als een vel over de site, vanuit:
  - de knop "Probeer gratis";
  - de vlakken van Pam en Sam;
  - de onderwerppagina's.
- Bovenaan staat de teller "(02/06) gratis".
- Na de zesde vraag:
  - sluit Pam of Sam af met één zin;
  - verschijnt een rustige kaart met "Bekijk de tarieven" of "Sluiten".
- Bij het sluiten vraagt de site om bevestiging, want een testgesprek wordt niet bewaard.

**Het product.** Bereikbaar via "Inloggen" (#product). Eén scherm dat niet scrolt:
- "Wat speelt er?";
- Pam of Sam kiezen;
- schrijven;
- één regel over AI, bewaren en 113.

Daarna wordt hetzelfde scherm het gesprek. Erbij:
- Onderwerpen: eerdere gesprekken, alleen in deze browser, met een knop om alles te wissen;
- Terugblik: wat je markeerde en wat je zelf zei;
- Wissel;
- Hulp nodig?

**Het gesprek zelf** (gelijk aan het register, het product verandert niet):
- dezelfde regels voor Pam en Sam, dezelfde begroeting en dezelfde reservevragen;
- het loopt via Claude als dat in de artifact is toegestaan; anders gebruikt het de vaste vragen.

## Register-regels toegepast

| Element | Waar het staat |
|---|---|
| Strook (boven Pam, onder Sam) | Altijd zichtbaar langs de rand. In het gesprek alleen in de kleur van de gekozen stem |
| Geel | "Probeer gratis", de knoppen in formulieren, de streep onder "Lees meer", gemarkeerde koppen, de actieve pagina in het menu, wat je markeert |
| Typemachineletter | Alleen waar iets geregistreerd wordt: (01) Pam en (02) Jij in het gesprek, de teller (02/06), de stappen 01–03, V01–V10 bij de vragen, P. 08 bij de onderwerpen, de prijslabels, KVK |
| Lettermaten | De site gebruikt drie maten (14, 18 en de kopmaat). Het gesprek heeft een vierde maat: wat Pam en Sam zeggen staat iets groter |

## Toegevoegd na de UX-check (design-critique en vergelijking met goede sites)

- **Een teller in het testgesprek ("(04/06) gratis").** Je weet waar je staat. Het is informatie, geen score.
- **Een slotkaart na zes vragen**, in plaats van een betaalmuur midden in een zin (83). Pam en Sam sluiten eerst zelf af.
- **Bevestiging bij het sluiten van een testgesprek**, omdat het niet bewaard wordt.
- **Overal zichtbaar dat je met AI praat**, en wat er met je woorden gebeurt: in de regel onder het tekstveld en bij Hulp nodig?
- **Markeren en doorstrepen door op woorden te tikken.** Dat werkt ook op een telefoon; selecteren is daar lastig.
- **Terugblik in het product:** je eigen markeringen en woorden op een rij, met de vraag wat je meeneemt.
- **"Alles wissen" in Onderwerpen**, met een tweede tik ter bevestiging (AVG: zelf kunnen wissen).
- **"Verder lezen"** onder aan Aanpak en Tarieven, zodat geen pagina doodloopt.
- **Een link "Naar de inhoud"** voor wie het toetsenbord gebruikt.
- **Pagina-adressen**, zodat de terugknop werkt en je een pagina kunt doorsturen.
- **Escape sluit het testgesprek** (met de bevestiging).

## Kan mogelijk weg (Edu test zelf)

1. **Het citaat van Covey.** Een Engelse quote op een Nederlandse site, en niet van Caren.
2. **"Deel jouw ervaring".** Het vraagt eigenlijk om reviews. Dat schuurt met de regel tegen testimonials, en de gebruiker heeft er niets aan.
3. **"Ken je iemand die…".** Het voegt weinig toe naast een gewone link.
4. **De vinkjes bij "Klaar om te beginnen?".** Ze herhalen de regel onder "Probeer gratis".
5. **De methodes van Caren** (NLP, TA, …). Jargon voor de lezer; de kern is dat haar gesprekken de basis zijn.
6. **"Wie past bij jou? Lees meer"** onder de vlakken in de kop. Misschien overbodig, nu een klik op een vlak direct het gesprek opent.
7. **Tien vragen.** Vier of vijf is genoeg op de site. De rest hoort in het product.

## Getest

- Op 1440 en 390 px: alle pagina's zonder horizontaal scrollen.
- Een testgesprek van 6 vragen: de teller, de slotkaart, markeren, en de bevestiging bij Escape.
- Het product: één scherm (de pagina scrolt niet), een gesprek met Sam, en de lade met Onderwerpen.
- Geen fouten in de console.

**Niet getest:**
- echte antwoorden via Claude (lokaal draaien de reservevragen);
- een echte iPhone.

## Kritische lezing

- **Het testgesprek en het product lijken bewust op elkaar.** Het verschil zit in bewaren, Onderwerpen en Terugblik. Een gebruiker kan zich afvragen waarom hij moet betalen voor hetzelfde scherm. De tariefpagina moet dat verschil benoemen.
- **"Inloggen" opent in deze testversie direct het product**, zonder code. Hoe inloggen echt werkt, ligt bij Pardo.
- **De afsplitsing van 87** (de gast opent direct de omgeving) is hier losgelaten op verzoek van Edu: testen gebeurt op de site, het product is voor wie verder gaat. Dat moet in de afspraken worden bijgewerkt.
