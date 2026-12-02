# 78 · Campagne "Altijd, en eerder": drie momenten

*2 december 2026. Spoor A en C uit de schetsronde (77) samen, gekozen door Edu. Een campagneschets, zodat het idee tastbaar wordt voor Pardo.*

## Het idee
Eén dag, drie momenten. Op elk moment staat de zin die niet hardop gezegd wordt. Daaronder de vraag van Pam of Sam. Het tijdstip maakt "altijd" zichtbaar zonder klok. De zin die nog niet gezegd is, maakt "eerder" zichtbaar.

| Moment | De zin | De vraag |
|---|---|---|
| 08:10, in de trein, op weg naar het werk | Ik zie op tegen vandaag. | Pam: Waar zie je het meest tegen op? |
| 14:30, na een overleg, op de gang | Ik had iets moeten zeggen. | Sam: Wat had je willen zeggen? |
| 21:40, thuis, aan de keukentafel | Ik weet het even niet. | Pam: Wat weet je wél? |

**De vragen** zijn open, en geven geen advies. Je komt zelf op het antwoord.

## Vorm
- **Formaat:** 1080 × 1350 (4:5) voor LinkedIn, de route "De propositie vertellen".
- **Opbouw:** de foto loopt af aan de bovenkant (4:3, 1080 × 810). Daaronder de tekst, op een marge van 72.
- **Drie groottes:**
  - groot 76: de zin;
  - midden 34: de vraag;
  - klein 22: het tijdstip, de naam en de campagneregel.

  Het logo hoort bij het ontwerp en valt erbuiten.
- **Kleur met één betekenis:** de markering onder de vraag is het verloop van Pam of van Sam. Verder inkt op de muurkleur.
- **Letters:**
  - de zin in Hanken: de stem van de gebruiker, zoals in het gesprek op de site;
  - de vraag van Pam in Newsreader, die van Sam in Hanken;
  - het tijdstip en de naam in Courier.

**Gecontroleerd:**
- niets valt over de marge;
- geen overlap;
- per beeld precies drie groottes;
- geen los kort woord op de laatste regel.

## De foto's: prompts voor ChatGPT
Gebruik voor alle drie dezelfde stijlregels, zodat het één reeks wordt. Zet de foto's daarna als `foto-1.jpg`, `foto-2.jpg` en `foto-3.jpg` in `analyse/campagne/`, en draai `python3 campagne.py` en `node shoot.js`. Dan komen ze vanzelf in de beelden.

**Stijl, voor elke prompt:**
> Documentary photograph, eye level, natural daylight or soft practical light, calm and quiet, muted colours (soft sand, sage green, warm grey), no saturated colours, no cinematic glow, no lens flare, no filters. The same person in all three images: around forty, short dark hair, navy knitted sweater, grey wool coat. Seen from the side or slightly from behind, face not in close-up. No phone screen glowing, no tears, no head in hands. Plenty of empty space in the upper half. Landscape 4:3. No text in the image.

**Foto 1, 08:10:**
> Early morning in a Dutch commuter train. The person sits by the window, coat on, bag on lap, looking out at flat green fields in soft morning light. Other seats mostly empty.

**Foto 2, 14:30:**
> An office corridor after a meeting. The person stands alone near a window at the end of a quiet corridor, a notebook in one hand, looking outside. A meeting room door behind them is just closing.

**Foto 3, 21:40:**
> Evening at home, a simple kitchen table with one lamp on. The person sits alone at the table, sweater on, a mug of tea, the dishes done. Dark window behind, warm but low light, the rest of the room quiet.

## Kritische lezing
- **Het gaat vooral over werk.** Dat past bij werkgevers als koper, maar het derde moment (thuis) laat zien dat het verder gaat dan het werk.
- **21:40 mag geen crisis worden.** Daarom staan er een kop thee en een afgewassen keuken in: rust, geen nood.
- **Gegenereerde foto's zijn voor de schets.** Voor de echte campagne zijn echte foto's beter: de huisstijl wil niets kunstmatigs.
- **De zinnen zijn nu van ons.** Of mensen ze zo zeggen, kunnen we toetsen in de pilot, met de eigen woorden van medewerkers.
