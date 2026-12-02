from plan import rows, table, ul, H, OV, AANPAK
import ill2
from img import IMG
from figs import fig

K=[]
K.append(dict(cover=True,date="december 2026",kick="Pam &amp; Sam bij werkgevers",title="Pam &amp; Sam is er altijd, en eerder",
  intro="Werkgevers helpen wie om hulp vraagt. Pam &amp; Sam is er voor iedereen daarvóór.",
  vis=fig(IMG["bloem"],"Een knop aan een gebogen stengel","",cls="photo")))

K.append(dict(id="waarom",label="de keuze",kick="Waarom werkgevers",title="Bij werkgevers staat Pam &amp; Sam het sterkst",
  body=rows([("1","","Ze hebben een probleem dat ze kunnen tellen","Werkstress kost jaarlijks €3,3 miljard en 11 miljoen verzuimdagen.",""),
             ("2","","Ze hebben geld, en ze willen goed zorgen voor hun mensen","",""),
             ("3","","De plek vóór de hulp is leeg","Alle hulp begint pas als iemand om hulp vraagt.",""),
             ("4","","We bereiken ze persoonlijk","Via het netwerk van Pardo.",""),
             ("5","","Particulieren zijn duur om te bereiken","En de concurrent is gratis.","")])))

K.append(dict(id="betaler",label="de keuze",kick="Wie betaalt, wie gebruikt",title="De werkgever betaalt, de werknemer gebruikt",
  body='<div class="cards"><div class="card plain"><div class="who">de betaler</div><h3>De werkgever</h3><p>Heeft het geld, en een probleem dat hem raakt.</p></div><div class="card plain"><div class="who">de gebruiker</div><h3>De werknemer</h3><p>Worstelt met iets, op het werk of thuis, en wil er zelf uitkomen.</p></div></div>'+
   '<p>Veel mensen die we als particulier zouden willen bereiken, bereiken we via hun werkgever.</p>'))

K.append(dict(id="werkgever",label="de werkgever",kick="Wat het de werkgever oplevert",title="Probleem, geloof, betalen",
  intro="Iets verkoopt pas als drie dingen tegelijk kloppen.",
  body=rows([("1","","Het probleem","Mensen lopen rond met wat ze niet hardop zeggen. Ze nemen het mee naar huis, tot het vastloopt. Uitval is duur, en de hulp komt pas daarna.",""),
             ("2","","Het geloof","Pam &amp; Sam is er eerder, altijd, en zonder drempel. Je mensen komen zelf op het antwoord. Het gesprek rondt af, dus het wordt geen nieuwe afhankelijkheid.",""),
             ("3","","Het betalen","Een vaste prijs, zonder offertetraject. Eerst een pilot van drie maanden. Het past bij preventie, en bij goed werkgeverschap.","")])))

K.append(dict(id="werknemer",label="de werknemer",kick="Wat de werknemer nodig heeft",title="Anoniem, en van jezelf",
  body=rows([("1","p3","Niemand kijkt mee","De grootste voorwaarde. De werkgever ziet geen gesprekken en geen namen, alleen opgetelde cijfers. En dat kunnen we aantonen.",H("voorwaarde")),
             ("2","p2","Een verlengstuk van jezelf","Pam &amp; Sam helpt je nadenken als je even worstelt met iets. Geen advies: je komt zelf op het antwoord.","")]),
  vis=fig(IMG["gesprek"],"Een voorbeeldgesprek met Pam","Een voorbeeldgesprek met Pam.",cls="shot")))

K.append(dict(id="grote",label="wat het betekent",kick="Wat het voor ons betekent",title="Grote bedrijven: nog niet",
  body=rows([("1","","Philips heeft geen budget","",""),
             ("2","","Andere grote bedrijven hebben al een platform","Namen nog op te zoeken, met toestemming van Edu.",""),
             ("3","","Daar kunnen we nog niet mee concurreren","We hebben nog geen bewijs.","")])))

K.append(dict(id="mkb",label="wat het betekent",kick="Kleine en middelgrote bedrijven",title="Zij hebben zo'n plek nog niet",
  body=table(["Wat ze nu gebruiken",""],[["ChatGPT of een andere app","Een gesprek zonder einde, dat meegaat met wat je denkt"],["Vrienden en collega's","Waardevol, maar niet altijd beschikbaar, en niet alles zeg je hardop"],["De bedrijfsarts","Duur, en pas als iemand al uitvalt"],["Niets","Het blijft zitten tot het vastloopt"]],["34%","66%"])+
   '<h3>De vraag aan de werkgever</h3><p>Je wilt goed zorgen voor je mensen. Laat ze Pam &amp; Sam uitproberen.</p>'))

K.append(dict(id="voordelen",label="wat het betekent",kick="Waarom Pam &amp; Sam",title="Wat de werkgever krijgt",
  body=rows([("1","w2","Altijd, en eerder","Geen afspraak, geen wachtlijst, geen drempel.",""),
             ("2","p2","Zelf op het antwoord","Pam en Sam stellen vragen. Geen advies waar de werkgever voor moet instaan.",""),
             ("3","p1","Het gesprek rondt af","Je neemt iets mee, en je raakt niet afhankelijk.",""),
             ("4","p3","Niemand kijkt mee","Aantoonbaar.",""),
             ("5","","Een vaste prijs","Zonder offertetraject. Eerst een pilot.","")])))

K.append(dict(id="welke",label="wat het betekent",kick="Met wie we beginnen",title="Drie soorten werkgevers",
  body=rows([("1","","Kleine zorgpraktijken","Apothekersassistenten hebben het vaakst stressvol werk (51%), doktersassistenten 39%.","eerst"),
             ("2","","Zakelijke dienstverlening","Werk dat veel aandacht vraagt, met budget en een directeur die zelf beslist.","eerst"),
             ("3","","Kleine onderwijsorganisaties","Basisschoolleerkrachten: 39% stressvol werk.","daarna")])+
   '<p>Van de kleine bedrijven heeft 24% een vertrouwenspersoon of iets vergelijkbaars, van de grote 87%. Bronnen: CBS 2025 en 2026, TNO 2023.</p>'))

K.append(dict(id="pilot",label="de pilot",kick="Hoe we beginnen",title="Een betaalde pilot",
  body=rows([("1","","Drie tot vijf werkgevers","Uit het netwerk van Pardo.",""),
             ("2","","Drie maanden, 20 tot 50 medewerkers","Op vrijwillige basis.",""),
             ("3","","Een vaste prijs per organisatie","Niet per gebruiker, zodat niemand wordt geteld. Lager voor launch partners, vooraf betaald.",""),
             ("4","","Vooraf afgesproken","Wanneer het geslaagd is, en wat het daarna kost.","")])+
   '<p>Ernaast een kleine pilot bij een praktijk: een kennismaking van vijf vragen, dan een afspraak.</p>'))

K.append(dict(id="bewijs",label="de pilot",kick="Wat het Pam &amp; Sam oplevert",title="Bewijs",
  body=rows([("1","","Wordt het gebruikt?","",""),("2","","Vinden mensen het fijn, in hun eigen woorden?","",""),("3","","Komen ze terug als er weer iets is?","",""),("4","","Gaat de werkgever door, en betaalt hij?","","")])+
   '<p>Een betaalde pilot bewijst dat het werkt én dat het verkoopt.</p>'))

K.append(dict(id="daarna",label="daarna",kick="Na de pilot",title="Van bewijs naar klanten",
  body=rows([("1","r2","Jaarabonnementen","Werkgevers die doorgaan, tegen een prijs die vooraf vaststaat.","maand 6 tot 7"),
             ("2","r2","Doorverwijzingen","Tevreden werkgevers brengen andere ondernemers mee.","maand 7 tot 9"),
             ("3","r4","Partners","Adviseurs en ondernemersnetwerken bieden Pam &amp; Sam aan hun klanten aan.","maand 9 tot 12")])))

K.append(dict(id="routekaart",label="de routekaart",kick="Vier routes naar klanten",title="De routekaart",vis=ill2.routes(), deck_vis=ill2.routes(True),
  body=rows([("1","r1","Netwerk","",H("eerste 90 dagen")),("2","r2","Doorverwijzing","","na de pilot"),("3","r3","Het verhaal","",H("vanaf week 6")),("4","r4","Partners","","maand 9 tot 12")]),
  deck_body=rows([("1","r1","Netwerk","",H("eerste 90 dagen")),("2","r2","Doorverwijzing","","na de pilot"),("3","r3","Het verhaal","",H("vanaf week 6")),("4","r4","Partners","","maand 9 tot 12")])+'<p class="hint">Wijs een halte aan voor uitleg.</p>'))

K.append(dict(id="eerst",label="de eerste 90 dagen",kick="Wat we eerst doen",title="Zes stappen in 90 dagen",
  body=table(["","Resultaat","Wie","Wanneer","Edu","Pardo"],AANPAK,["4%","46%","17%","11%","9%","13%"])+'<p class="note">Uren. Een begroting, geen meting. Bouwwerk begroot Pardo zelf; externe kosten staan er niet in.</p>'))

K.append(dict(id="open-1",label="open vragen",kick="Wat we nog niet weten",title="Open vragen",deck_only=True,body=table(["","Vraag","Wie"],OV[:10],["8%","70%","22%"])))
K.append(dict(id="open-2",label="open vragen",kick="Wat we nog niet weten",title="Open vragen, vervolg",deck_only=True,body=table(["","Vraag","Wie"],OV[10:],["8%","70%","22%"])))
K.append(dict(id="open",label="open vragen",kick="Wat we nog niet weten",title="Open vragen",doc_only=True,body=table(["","Vraag","Wie"],OV,["10%","68%","22%"])))
