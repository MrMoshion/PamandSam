# 70 · Het marktplan, compleet

*Go-to-Market Planner (Go2Rev) · stap 1 tot en met 5 samengevoegd · 1 december 2026 · concept, nog te bevestigen door de ontwerper*

Het marktplan en het onderzoek staan als opgemaakte stukken in de huisstijl van de website (het register). De opmaak combineert de rust van het register met beeldideeën die op een paar plekken iets uitleggen (schetsronde, 1 december 2026).

## De stukken
| Stuk | PDF | Presentatie |
|---|---|---|
| Het marktplan, stap 1 tot en met 5 (17 pagina's, herzien 2 december 2026, zie 71) | `Marktplan Pam & Sam, stap 1 tot en met 5.pdf` | `marktplan-compleet/marktplan-presentatie.html`, online: https://claude.ai/artifact/8bUBHnuPtg6Sj9XcnFsfsH |
| Het onderzoek: wat de markt ons vertelt (13 pagina's) | `Onderzoek Pam & Sam, wat de markt ons vertelt.pdf` | `marktplan-compleet/onderzoek-presentatie.html`, online: https://claude.ai/artifact/Sa2TvKm3x5w4Q3QMEEyv2S |

De bron van de inhoud en de opmaak staat in `marktplan-compleet/` (`plan.py`, `onderzoek.py`, `ill.py`, `render.py`). Opnieuw bouwen: `python3 build.py`, daarna `node pdf.js`.

## De beeldideeën
Elk beeld legt iets uit wat tekst niet kan.

| Waar | Beeld | Wat het uitlegt |
|---|---|---|
| Omslag | De vijf stappen als lijnen die samenkomen in "eerste klant" | De keten van keuzes |
| Stap 1 | Een plattegrond met "je bent hier" | Een sterk product, met de weg naar de markt nog voor je |
| Stap 2 | Lijnen die doorgaan, en één die zich sluit tot een cirkel | Iedereen gaat door; Pam & Sam rondt af |
| Stap 2 | Drie kamers in elkaar | De drie lagen van concurrentie; de grootste zit buiten |
| Stap 3 | Een druk veld met een lege ruimte, onder de belofte | Ruimte in je hoofd |
| Stap 4 | De lijnenkaart van de routes | Hoe de routes elkaar voeden |
| Onderzoek | Logisch tegenover binnen handbereik | Waarom de pilot bij werkgevers, en niet de stichting |

**In de presentaties:** bladeren met de pijltjes of de spatie, "Inhoud" met de knop of de letter i. Op de routekaart geeft elke halte uitleg als je hem aanwijst.

**Bewust weggelaten:**
- Philips: niet in de stukken (besluit ontwerper).
- Het voorbehoud van Brian bij de stichting: de stichting staat er alleen als onzeker in.

## Nieuw in dit plan, niet eerder vastgelegd

### Bronnen en besluiten
| Bron | Wat het leverde |
|---|---|
| De ontwerper | Doelen, keuzes, de afspraken over toon en woorden |
| Pardo, via de ontwerper | Het product, de prijs, de missie, zijn netwerk als ingang |
| Caren, via de ontwerper | Geen AI als huiswerk tussen sessies; wel geloof in AI |
| Openbare bronnen, 24 november 2026 | De marktkaart (62), met bron |
| Oordeel van Claude | Categorie, routes, volgorde; steeds gemarkeerd als oordeel |
| Gekoppelde systemen | Geen |

**Beslist of vervallen:**
- **O4:** welke groep eerst? Werkgevers in het midden- en kleinbedrijf.
- **O13:** werk eerst of iedereen worstelt? Organisaties, met "iedereen worstelt" als missie.
- **O18:** OpenUp? Aanvullen, niet vervangen.
- **O20, O25 en O26:** vervallen. Tussen de sessies is van tafel (Caren gelooft er niet in), en de proef met de kerngroep is vervangen door de pilot bij werkgevers.

### Wat nog geregeld moet worden (uit het marktplan gehaald op verzoek van Edu, 2 december 2026)
Dit plan kiest de positie en de routes. Het bouwt niet de manier van werken die ze laat draaien. Drie dingen blijven over:

1. **Van gesprek naar handtekening.**
   - Wanneer is een werkgever een goede kandidaat?
   - Wie doet wat na een ja?
   - Hoe wordt een pilot begeleid?
   - Zonder dit lekt de vraag weg tussen gesprek en contract.
2. **Het ritme van uitvoeren.**
   - Wanneer vinden de gesprekken plaats?
   - Wanneer wordt het verhaal verteld?
   - Wie houdt de pagina bij?
   - Zonder ritme blijft het plan een document, en stopt het in de eerste drukke maand.
3. **Meten.**
   - Wat tellen we, en waar komt het vandaan?
   - Wie kijkt ernaar, en welk besluit opent het?
   - Zonder meting weet na drie maanden niemand welke route werkt.

**Wat het plan aan vaardigheden veronderstelt:**
- persoonlijk verkopen;
- schrijven voor het verhaal;
- het bouwen van de anonimiteit en de pagina;
- juridisch werk voor de overeenkomsten;
- een eenvoudige plek om contacten en gesprekken bij te houden.

### De toets op samenhang
De toets op samenhang heeft Claude zelf gedaan (zie 69), niet de hulpagent van de skill. Dat komt door de afspraak over zoeken en agenten.
