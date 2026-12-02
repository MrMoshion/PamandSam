# 74 · IBM Design Language: wat bruikbaar is voor grafische vormgeving

*2 december 2026. Op verzoek van Edu: https://www.ibm.com/design/language/. Rechtstreeks gelezen op ibm.com, in een aparte sessie, met toestemming van Edu voor de download. Alle citaten komen van de genoemde pagina's. Een eerdere versie van deze analyse, op basis van zoekresultaten, is hiermee gecontroleerd en gecorrigeerd.*

## Typografie
[Type scale](https://www.ibm.com/design/language/typography/type-scale/), [type basics](https://www.ibm.com/design/language/typography/type-basics/), [typeface](https://www.ibm.com/design/language/typography/typeface/)

- **Eén formule voor de schaal.** "The IBM type scale is built on a single equation": Xn = Xn-1 + {INT[(n-2)/4] + 1} × 2, met 12 px als begin. De reeks is 12, 14, 16, 18, 20, 24, 28, 32, 36, 42, 48, 54, 60, 68, 76, 84, 92 px. De stap groeit elke vier treden met 2 px.
- **De regelafstand past zich aan.** "The IBM line height adapts to the paragraph length and relative type size." Ruim bij lopende tekst, "progressively tighter" bij grotere letters. Voorbeelden: 12/16, 14/18, 16/22 of 24, 24/30, 32/40, 48/56, 60/70.
- **Grote formaten:** groottes en regelafstand keer 4 voor posters, keer 8 voor banners op mensformaat, keer 32 voor wat je van de overkant van de straat leest.
- **Andere schriften:** Chinees, Japans, Koreaans, Thai, Devanagari en Arabisch op 95%, met dezelfde regelafstand.
- **Basisregels:**
  - links uitlijnen is de standaard;
  - niet krap spatiëren;
  - zinshoofdletters, geen kapitalen;
  - krullende aanhalingstekens en de juiste streepjes (1945–1975);
  - nadruk met één middel, niet met meerdere tegelijk;
  - koppen over twee of drie regels;
  - korte regels, met ruimte rechts in een vlak;
  - titels onderscheiden met gewicht of contrast ("Semibold with Light" of "Scale with one weight").
- **Plex:** vier families en acht gewichten. Mono alleen voor code.

## Raster en ruimte
[2x Grid](https://www.ibm.com/design/language/2x-grid/), [layout](https://www.ibm.com/design/language/layout/overview/)

- **Eén basiseenheid.** "The 8px mini unit guides everything in both software product and web environments." Maten zijn veelvouden: 1x, 2x, 3x, 4x, 6x, 8x, 10x, 12x; bij 8 px is dat 8 tot 96.
- **Delen door twee.** Kolommen en rijen in 1, 2, 4, 8 of 16: "Stick to your choice throughout your design."
- **Gelijk.** "Columns and rows must always remain equal."
- **Verdeel het zetvlak, niet het vel.** "Never divide from the canvas boundary when using a margin." Lijn tekst uit op de goten.
- **Op papier hangt de eenheid af van de leesafstand:**

| Leesafstand | Eenheid | Kleinste letter |
|---|---|---|
| 0 tot 0,5 m | 2 mm | 6 pt |
| 0,5 tot 1 m | 4 mm | 12 pt |
| 1 tot 2 m | 8 mm | 24 pt |
| 2 tot 4 m | 16 mm | 48 pt |
| 4 tot 8 m | 32 mm | 96 pt |
| 8 tot 16 m | 64 mm | 192 pt |

- **Een basislijn** afgeleid van de regelafstand, voor rijk typografisch werk. Een mengvorm mag: het raster op de eenheid, de tekst op de basislijn.
- **Vaste verhoudingen voor beeld en vlakken:** 16:9, 4:3, 3:2, 2:1 en 1:1. "Always measure the width to the columns; the height is determined by it."
- **Drie eigenschappen van een goede opmaak:**
  - **Essential:** "Nothing is gratuitous or there for decoration", met ruime witruimte;
  - **Dynamic:** asymmetrie, want "Avoid perfect symmetry, it is less engaging";
  - **Engineered:** "Nothing is arbitrary".
- **Ritme als in muziek:** herhaling met één afwijking (AABA). En "consider one thing at a time".

## Kleur
[Color](https://www.ibm.com/design/language/color/)

- **Tien waarden per kleur, plus zwart en wit.**
- **Contrast tel je in stappen van 10.** Meestal zijn 4 tot 6 stappen nodig voor 4,5:1, en 3 tot 5 voor 3:1.
- **WCAG:**
  - tekst kleiner dan 24 px vraagt 4,5:1;
  - grote tekst en grafische elementen vragen 3:1;
  - bij een verloop toets je tegen de zwakste kleur.
- **Grijs overheerst, de rest spaarzaam.** "Each experience should be dominated by the grays."
- **Kleurgroepen van hooguit vier kleuren.**
- **Verlopen:**
  - alleen tussen kleuren die hooguit twee stappen uit elkaar liggen;
  - nooit meer dan twee kleuren.
- **"Don't rely on color alone to convey meaning."**
- **Bij data:**
  - categorische kleuren zonder volgorde;
  - een reeks voor wat een volgorde heeft;
  - een tweezijdige reeks voor wat rond een midden ligt;
  - patronen of markeringen naast kleur.

## Fotografie
[Photography](https://www.ibm.com/design/language/photography/overview/)

- **Context en verhaal:** "set the scene or create context ... show and tell stories."
- **"IBM imagery is allergic to artificiality."** En: "We proudly present the world as it is."
- **Geen herhaling van wat de lezer weet:** "Too often, imagery is used to double-down on what is already understood versus adding depth."
- **Hoe de foto wordt gemaakt:**
  - ooghoogte of van bovenaf;
  - natuurlijk licht, en geen warm "golden hour" of kleurfilters;
  - alles scherp;
  - het brandpunt op het raster.
- **Een eigen blik.** "If an image looks like it could have been created by any other organization, it's probably lacking a distinct point-of-view."

## Illustratie
[Illustration](https://www.ibm.com/design/language/illustration/overview/), [line style](https://www.ibm.com/design/language/illustration/line-style/design/)

- **Alleen het wezenlijke.** "Only essential, non-decorative, elements", nooit "burdened with too many ideas".
- **Kleuren:** twee tot drie tinten werken het best, en de hoofdzaken krijgen 3:1 contrast.
- **De lijnstijl:**
  - hooguit vier lijndiktes, die niet te veel op elkaar lijken;
  - ruimte tussen lijnen van minstens de lijndikte;
  - een raster van 4 px;
  - hoeken in stappen van 15°;
  - zuivere cirkelbogen;
  - geneste lijnen op gelijke afstand;
  - geen transparantie.

## Iconen
[UI icons](https://www.ibm.com/design/language/iconography/ui-icons/design/)

- **Een raster van 32 × 32 px**, met 2 px marge. Het icoon blijft binnen de marge.
- **Eén lijndikte, 2 px:** "A single icon shouldn't contain a mix of different stroke weights."
- **Hoekafronding 2 px.** Vierkante uiteinden en pijlpunten.
- **Hoeken van 45°,** verder stappen van 15°. Geen perspectief.

## Beweging
[Animation](https://www.ibm.com/design/language/animation/overview/)

- **Productief en expressief.** "Productive motion leans toward efficiency and responsiveness. Expressive motion is enthusiastic and vibrant." Productief bevestigt een taak; expressief markeert het begin.
- **"Animate only what's vital."**
- **Hoe drukker het beeld, hoe subtieler de beweging.**
- **Animeer tussen kleuren, niet met doorzichtigheid.** Een lijn groeit in plaats van te vervagen.
- **Consequent in richting, en ritme met rustpunten.**

## Data
[Data visualization](https://www.ibm.com/design/language/data-visualization/overview/)

- **Vijf criteria:** Understandable, Essential, Impactful, Consistent, Contextual.
- **Trouw aan de cijfers.** "A misrepresentation of data could lead to a misinterpretation of reality."
- **"Communicate a message at a glance."**
- **De vormgeving:**
  - de titel geeft het belangrijkste inzicht;
  - labels direct in de grafiek in plaats van een legenda;
  - grijs voor de rest, en kleur alleen met een reden.

## Gecorrigeerd ten opzichte van de eerste versie
- **Contrast** is 4 tot 6 stappen, niet "50 stappen".
- **De 95%** geldt voor zes genoemde schriften, niet voor "andere schriften" in het algemeen.
- **Productief en expressief** staat bij IBM bij beweging en pictogrammen, niet bij typografie. Dat kwam uit Carbon.
- **Niet bevestigd op ibm.com:**
  - de drie soorten versnelling;
  - de samenwerking met Accurat;
  - "één kleur per icoon";
  - een minimale maat voor vormen.

## Wat dit betekent voor Studio.Edu, en voor onze stukken
1. **Eén basiseenheid, met veelvouden.** Op papier gekozen naar leesafstand. Een A4 lees je op 0,5 tot 1 m, dus is de eenheid 4 mm. Onze goot van 5 mm en de marges moeten daarop.
2. **Eén lijndikte voor iconen en illustraties.** Onze 1,2 en 1,6 worden één dikte. In de illustraties hooguit vier diktes, die duidelijk verschillen.
3. **Verlopen:** hooguit twee kleuren die dicht bij elkaar liggen. Ons verloop van lavendel via ijs naar mint heeft drie kleuren. Dat is een bewuste keuze van het merk (Pam en Sam als twee verlopen). Hier wijken we bewust af.
4. **Fotografie:** IBM wil scherp, natuurlijk licht, geen warme gloed. De lamp en de lichtval van Pam & Sam doen bewust iets anders. Dat is een eigen keuze van het merk, en geen regel om over te nemen.
5. **Opmaak:** niets willekeurig, niets decoratief, asymmetrie boven perfecte symmetrie, en ritme met één afwijking.
