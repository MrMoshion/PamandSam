# 108 · Schetsen: automatisch aanmelden (15 december 2026)

Vraag van Edu: nu moet elk e-mailadres met de hand worden ingevoerd. Dat moet automatisch, voor **testers** en **betalende particulieren** (niet voor werkgevers). Edu koos eerst een schetsronde.

Aanname: ik ken de code van Pardo niet. Uit de live site: betalen via een Stripe-betaallink, inloggen met een code of link per mail via Resend.

Het cliché: een apart beheerscherm waarin Pardo adressen plakt, of een import van een lijst. Dat is het huidige handwerk, alleen sneller. Uitgesloten.

## Schetsen

Per schets: het idee in één zin, de vraag die het onder druk zet, en wat overblijft.

1. **Betalen is aanmelden.** Stripe meldt een betaling aan de server, en die maakt meteen het account met het e-mailadres van de betaling en stuurt de inlogmail.
   - Vraag: wat als iemand met een ander adres betaalt dan waarmee hij wil inloggen?
   - Blijft: het adres van de betaling ís het account; de bevestigingsmail zegt dat. Opzeggen in Stripe zet de toegang ook automatisch uit. **Groeit.**

2. **Testers betalen nul.** Testers krijgen een kortingscode van 100% en gaan door precies dezelfde deur als betalers.
   - Vraag: moet een tester dan toch een betaalkaart invullen? Dat schrikt af.
   - Blijft: alleen als Stripe bij nul euro geen betaalgegevens vraagt. Dat weet ik niet zeker voor betaallinks; na te gaan. **Verandert.**

3. **Een testlink met grenzen.** Eén link voor een testgroep: wie hem opent, vult zelf een e-mailadres in en krijgt bijvoorbeeld een maand toegang. De link stopt na een datum of een aantal aanmeldingen.
   - Vraag: wat als de link rondgaat?
   - Blijft: de grens vangt dat op, en een tester die hem doorstuurt is ook winst. **Groeit.**

4. **Een wachtlijst.** Wie wil proberen, meldt zich aan en wordt in groepen toegelaten.
   - Vraag: waarom zou iemand moeten wachten? Er is geen echte grens aan het aantal plekken.
   - Een wachtlijst zonder reden is kunstmatige schaarste. Dat botst met "het merk jaagt je nooit na". **Sterft.**

5. **De proef is de test.** Geen aparte testers: de 6 gratis vragen zijn al de test.
   - Vraag: kan een tester na 6 vragen oordelen?
   - Nee, testers moeten het product zelf zien, met geheugen en een paar gesprekken. **Sterft**, maar het idee blijft: een tester heeft vooral meer tijd nodig, geen ander systeem.

6. **Geen accounts, ook niet voor betalers.** Je betaalt, krijgt een sleutel in je browser, en verder weet Pam & Sam niets van je.
   - Vraag: hoe zeg je op, en wat als je een nieuwe telefoon hebt?
   - Stripe heeft het e-mailadres toch al nodig. **Sterft grotendeels.** Wat blijft: bewaar zo weinig mogelijk in de eigen database; Stripe is de bron.

7. **Pardo kijkt mee in plaats van in te voeren.** Alles gaat vanzelf; Pardo krijgt alleen een korte dagmail: zoveel nieuwe betalers, zoveel testers, zoveel opzeggingen. Geen namen.
   - Vraag: heeft hij dat nodig?
   - Ja, zolang het klein is wil hij zien dat het werkt. **Groeit als aanvulling** op 1 en 3.

## Wat overblijft

- **Eén deur:** Stripe maakt het account (1), en de toegang stopt vanzelf bij opzeggen.
- **Testers:** via een testlink met grenzen (3), of via dezelfde deur met een code van 100% (2), als Stripe dan geen kaart vraagt.
- **Overzicht:** een dagmail zonder namen (7).
- Gestorven: de wachtlijst (4), de proef als test (5) en geen accounts (6).

## Kritische lezing

- Schets 1 is de standaard en dus niet origineel. Maar hier is saai goed: het gaat om betrouwbaarheid, niet om merk.
- Schets 2 is het elegantst (één systeem), maar hangt af van een Stripe-detail dat ik niet heb gecontroleerd.
- Schets 3 is een tweede systeem naast Stripe. Meer om te bouwen en te onderhouden.

## Te kiezen door Edu

- Testers via een testlink (3) of via een code in Stripe (2)?
- Hoe lang krijgt een tester toegang?
- Wil Pardo de dagmail (7)?
