from plan import rows, table, ul, H
import ill, ill2
from img import IMG
from figs import fig

R=[]
R.append(dict(cover=True,date="december 2026",kick="Het onderzoek",title="Wat de markt<br>ons vertelt",
  intro="Wat mensen en werkgevers nu doen,<br>wie er al zit,<br>en wat niemand biedt.",
  vis=fig(IMG["muur"],"Schaduw van bladeren op een muur","",cls="photo")))

R.append(dict(id="hoe",label="aanpak",kick="Hoe we zochten",title="Bronnen",
  body=rows([("1","q1","Op internet","Onderzoeksrapporten, toezichthouders, persberichten en app-stores. Op 24 november en 2 december 2026.",""),
             ("2","p4","Echte reacties","Van Caren en van Pardo, via Edu.",""),
             ("3","w3","Wat ontbrak","Bezoekers- en zoekcijfers van concurrenten. Een paar sites waren niet te openen; hun beloftes komen uit tweede hand.","")])+
   '<p>Niets is geschat. Elk cijfer heeft een bron, met nummer. De lijst staat achterin.</p>'))

R.append(dict(id="kort",label="in het kort",kick="In het kort",title="Wat we nu weten",
  body=rows([("1","","De grootste concurrent is wat mensen al doen","Een collega, een app, ChatGPT, of niets.",""),
             ("2","","Iedereen verdient aan doorgaan","Altijd aan, elke dag, steeds meer. Een gesprek dat afrondt, biedt niemand.",""),
             ("3","","Chatbots zijn zwak waar Pam &amp; Sam sterk is","Te meegaand, ze maken afhankelijk, en ze verwijzen slecht door.",""),
             ("4","","Bij werkgevers begint alle hulp pas na de vraag om hulp","Daarvóór is er niets.",""),
             ("5","","Kleine werkgevers hebben het minst","Een kwart heeft een vertrouwenspersoon of iets vergelijkbaars.","")])))

R.append(dict(id="nu",label="wat mensen doen",kick="Zonder Pam &amp; Sam",title="Wat ze nu doen",
  body=table(["Groep","Wat ze nu doen","Wat het voor ons betekent"],[
   ["Werkgevers","Bedrijfsarts en arbodienst, vertrouwenspersoon, bedrijfsmaatschappelijk werk (niet verplicht) [25], een hulplijn [26], een platform als OpenUp, coachbudgetten. Werkstress kost jaarlijks €3,3 miljard en 11 miljoen verzuimdagen [27].","De plek vóór de hulp is leeg. Een openbare prijs onderscheidt: anderen werken met offertes [9, 18]."],
   ["Praktijken en coaches","Een gratis kennismaking en een intake. In de ggz wacht meer dan de helft van ruim 100.000 mensen langer dan 14 weken; de norm is 4 [28].","Een kennismaking van vijf vragen verlaagt de drempel."],
   ["Mediators","Een gratis kennismaking [30], de eigen begeleiding, het verplichte ouderschapsplan [31]. Een voorbereiding online vonden we niet.","Er zit niemand. Of er vraag is, weten we niet."],
   ["Mantelzorgers","Een mantelzorgconsulent van de gemeente, de Mantelzorglijn, respijtzorg. 9% voelt zich overbelast [32, 33].","Gratis hulp bestaat al. De gemeente is als betaler logischer."],
   ["Particulieren","Een vriend of collega, zelfhulpboeken, apps, ChatGPT, de huisarts, Mentaal Vitaal [34], een app van de zorgverzekeraar [35].","€5,99 per maand tegen gratis. We winnen op hoe het gesprek werkt."]],["17%","50%","33%"]),
  deck_body=table(["Groep","Wat ze nu doen"],[["Werkgevers","Bedrijfsarts, vertrouwenspersoon, hulplijn, platform. Alles begint na de vraag om hulp"],["Praktijken","Een gratis kennismaking"],["Mediators","Een gratis kennismaking; geen voorbereiding online"],["Mantelzorgers","Gratis hulp van de gemeente"],["Particulieren","Een vriend, een boek, een app, ChatGPT, of niets"]],["25%","75%"])))

R.append(dict(id="ai",label="wat mensen doen",kick="Praten met AI",title="Het is al gewoon",
  body=f'''<div class="two"><div><h1 class="num">20%</h1><p>van de werkende Nederlanders praat met AI over gedachten en gevoelens [1].</p></div>
<div><h1 class="num">29%</h1><p>bij 25- tot 35-jarigen. Bij vrouwen 27% [1].</p></div>
<div><h1 class="num">23%</h1><p>van de jonge AI-gebruikers deelt meer met de chatbot dan met vrienden en familie [2].</p></div>
<div><h1 class="num">12%</h1><p>van wie met AI praat, gebruikt het als vervanging van een professional [1].</p></div></div>
<p>De vraag is er al. Het gaat om hoe het gesprek werkt.</p>
<p class="note">[1] is eigen onderzoek van OpenUp, een aanbieder in deze markt, onder 1.575 werkenden, juni 2026. [2] is EenVandaag.</p>'''))

R.append(dict(id="zwakte",label="wat mensen doen",kick="De zwakte van chatbots",title="Te meegaand, en ze stoppen nooit",
  body=rows([("1","","Te meegaand","Chatbots bevestigen bestaande gedachten en kunnen afhankelijk maken. Universiteit Leiden, onder 4.600 Europeanen [3].","2026"),
             ("2","","Slecht in doorverwijzen","Chatbots over mentale gezondheid reageren soms schadelijk en verwijzen in een crisis nauwelijks door. Autoriteit Persoonsgegevens [4].","2025"),
             ("3","","Lang gebruik, minder welzijn","Lang dagelijks gebruik van de spraakfunctie gaat samen met minder welzijn. OpenAI en MIT [5].","2025")])+
   '<p>Zelf op het antwoord komen, in een gesprek dat afrondt, is precies het omgekeerde.</p>'))

R.append(dict(id="lagen",label="de markt",kick="Wie concurreert",title="Drie lagen",vis=ill2.layers(),
  body=table(["",""],[["Wat mensen nu doen","Een collega, de bedrijfsarts, een boek, ChatGPT, of niets"],["Ander aanbod voor dezelfde vraag","OpenUp en hulplijnen; Headspace met Ebb, Unmind met Nova, Wysa [15–18]; zelfhulpboeken en apps"],["AI om te reflecteren","Mindsera en Rosebud, Engelstalig [10–14]. Fenna van Aon/Fello voor mantelzorgers [24], niet bij de aanbieder gecontroleerd"]],["34%","66%"])+
  '<p>Een Nederlandse AI die je laat reflecteren, vonden we niet. Dat bewijst niet dat hij niet bestaat.</p>'))

R.append(dict(id="spelers",label="de markt",kick="De vijf die ertoe doen",title="Wie er al zit",
  body=table(["","Belofte","Zwak","Voor ons"],[
   ["ChatGPT","Gratis, en al een gewoonte","Te meegaand, stopt nooit [3–5]","Het alternatief om ons tegen af te zetten, naast de rest"],
   ["OpenUp","Anonieme hulp van psychologen, zonder wachtlijst [6]. €20 miljoen opgehaald, maart 2026","Prijs alleen op aanvraag [9]; kritisch over AI [1]","Wij komen ervóór"],
   ["Mindsera","Een AI die de juiste vragen stelt [14]","Een AI-mentor die toch advies geeft; Engelstalig","De dichtste buur, met trainen als taal"],
   ["Rosebud","Een dagboek dat terugvraagt; $12,99 per maand [10–12]","Draait om dagelijkse gewoonte","Mensen betalen voor reflectie"],
   ["Headspace, Unmind","AI binnen een platform voor werkgevers [15–17]","Trekt je het platform in; niet in het Nederlands","Waar een platform is, zit AI er al bij"]],["17%","31%","27%","25%"])))

R.append(dict(id="assen",label="de markt",kick="Waar de markt verschilt",title="Een gesprek dat afrondt",vis=ill2.open_closed(),
  body=rows([("1","","Advies of zelf nadenken","Wysa, Nova en de mentor van Mindsera geven advies. ChatGPT geeft antwoorden. Pam &amp; Sam laat je zelf nadenken.",""),
             ("2","","Doorgaan of afronden","Iedereen gaat door. Afronden belooft niemand.",""),
             ("3","","Wie betaalt","Werkgevers met mensen, of particulieren met AI. Privacy noemt iedereen; alleen wat aantoonbaar is, onderscheidt.","")]),
  deck_body=rows([("1","","Advies of zelf nadenken","",""),("2","","Doorgaan of afronden","",""),("3","","Wie betaalt","","")])))

R.append(dict(id="vrij",label="de markt",kick="Waar nog niemand zit",title="Vrij, of bewust leeg",
  body=table(["","Oordeel"],[
   ["Een gesprek dat afrondt, in het Nederlands","Vrij. Leeg omdat anderen aan doorgaan verdienen"],
   ["De plek vóór de hulp, bij werkgevers","Vrij, met de voorwaarde dat de werkgever niets ziet"],
   ["Voorbereiding voor cliënten van mediators","Vrij, maar misschien zonder vraag"],
   ["Overbruggen van de ggz-wachttijd","Bewust leeg: raakt aan de regels voor medische hulpmiddelen [19]"],
   ["Een betaald abonnement voor mantelzorgers","Bewust leeg: gratis hulp bestaat al"]],["50%","50%"])))

R.append(dict(id="beweging",label="de markt",kick="Hoe de markt beweegt",title="Taal, drukte en regels",deck_body='<div class="two"><div><h3>Woorden die al bezet zijn</h3>'+ul(["24/7, always-on","luisterend oor","companion","mental fitness","zonder wachtlijst"])+'</div><div><h3>Waar het druk is</h3>'+ul(["veel platforms, bijna allemaal met offertes;","de grootste haalt geld op voor overnames;","Woebot stopte, Pi probeert het opnieuw."])+'</div></div>'+'<h3>Regels</h3>'+ul(["AI Act, artikel 50: sinds 2 augustus 2026 melden dat je met AI praat.","Wie spreekt over behandelen, kan als medisch hulpmiddel gelden."]),
  body='<div class="two"><div><h3>Woorden die al bezet zijn</h3>'+ul(["24/7 en always-on [16, 24]","luisterend oor [33]","companion [15]","mental fitness [13]","zonder wachtlijst [6]"])+'</div><div><h3>Waar het druk is</h3>'+ul(["veel platforms voor werkgevers, bijna allemaal met offertes [26, 36];","de grootste speler haalt geld op voor overnames [6];","Woebot stopte, Pi probeert het opnieuw [19, 20]."])+'</div></div>'+
   '<h3>Regels</h3>'+rows([("","","AI Act, artikel 50","Sinds 2 augustus 2026 moet een chatbot melden dat je met AI praat. Boetes tot €15 miljoen of 3% van de omzet [37].","geldt nu"),("","","Medische hulpmiddelen","Wie spreekt over behandelen, klachten verminderen of wachttijd overbruggen, kan als medisch hulpmiddel gelden. Een jurist moet de grens toetsen.","jurist")])))

R.append(dict(id="werkgevers",label="werkgevers",kick="Welke werkgevers",title="Klein, en met zwaar werk",
  body=rows([("1","","Kleine zorgpraktijken","Apothekersassistenten hebben het vaakst stressvol werk (51%), doktersassistenten 39% [38].",""),
             ("2","","Zakelijke dienstverlening","Werk van juristen en managers vraagt het vaakst veel aandacht [39]. Budget, en een directeur die zelf beslist.",""),
             ("3","","Kleine onderwijsorganisaties","Basisschoolleerkrachten: 39% stressvol werk [38]. Grote schoolbesturen hebben vaak al een arbodienst.","")])+
  '<p>Van de kleine bedrijven heeft 24% een aanspreekpunt zoals een vertrouwenspersoon, van de grote 87% [40]. De horeca valt af: veel stress, maar weinig budget en veel verloop.</p>'))

R.append(dict(id="lessen",label="echte reacties",kick="Wat echte reacties ons leerden",title="Logisch, of binnen handbereik",vis=ill2.reach(),
  body=rows([("1","p4","Geen AI als huiswerk tussen sessies","Caren gelooft in AI, maar niet als huiswerk binnen een traject: dat kost de coach geloofwaardigheid.",""),
             ("2","r2","Dichtbij is niet hetzelfde als logisch","Een proef bij een stichting is dichtbij, maar bewijst niet dat het verkoopt. De pilot bij werkgevers is allebei.","")]),
  deck_body=rows([("1","p4","Geen AI als huiswerk tussen sessies","",""),("2","r2","Dichtbij is niet hetzelfde als logisch","","")])))

OV=[["O15","Hoe werkt Fenna van Aon/Fello?","opzoeken"],["O16","Willen mediators en hun cliënten een voorbereiding?","gesprekken"],["O17","Waar ligt de grens met medische hulpmiddelen?","een jurist"],["O19","De letterlijke teksten van Mindsera, OpenUp en Rosebud","opzoeken"],["O3","Hoe ervaren vreemden Pam &amp; Sam?","de pilots"],["O6","Hoe zeggen werkgevers zelf wat ze nu doen?","eerste gesprekken"],["","Bezoekers- en zoekcijfers van concurrenten","Similarweb, Ahrefs"]]
R.append(dict(id="open",label="open vragen",kick="Wat we nog niet weten",title="Open vragen",body=table(["","Vraag","Hoe"],OV,["9%","63%","28%"])))

SRC=["openup.com, persbericht: one in five Dutch people talk to AI about their thoughts and emotions","nltimes.nl, 2 juli 2026: young Dutch AI users share more with chatbot","universiteitleiden.nl, juli 2026: AI als luisterend oor, behulpzaam of riskant","nltimes.nl, 13 februari 2025: Dutch watchdog warns AI chatbots for mental health","openai.com: affective use study","openup.com, persbericht €20 miljoen; thenextweb.com","consultancy.nl, nieuws 60773: verzuim voorkomen","ey.com: Gijs Coppens over OpenUp en AI","openup.com/business/faq; europeanpurpose.com","techcrunch.com, 4 juni 2025: Rosebud","bustle.com: Rosebud review","blog.mylifenote.ai: Rosebud review (concurrent)","nesslabs.com: Mindsera","apps.apple.com: Mindsera","businesswire.com, 10 oktober 2024: Headspace Ebb","site.unmind.com: Nova","headspace.com/ebb","wysa.com: Wysa for work","statnews.com, 2 juli 2025: Woebot stopt","venturebeat.com en inflection.ai: Pi","dutchitchannel.nl: Qogni","dutchitchannel.nl: TrueTribe","mtsprout.nl: Woosh5","aon.com/netherlands: Aon Bedrijfszorg","brightmine.com: bedrijfsmaatschappelijk werk","peoplemanagingpeople.com: werknemersbijstand","rabobank.nl; TNO 2025: werkstress","hartvannederland.nl: wachttijden ggz 2025","nivel.nl: rapport 1004750","trustoo.nl: mediator","nji.nl: ouderschapsplan","rijksoverheid.nl en vng.nl: mantelzorg","MantelzorgNL, Wegwijzer","mentaalvitaal.nl","apps.apple.com: Coach op zak","peoplemanagingpeople.com: platforms voor mentale gezondheid","vlaanderen.be en stibbe.com: AI Act, 2 augustus 2026","cbs.nl, november 2025: bijna 1 op de 6 werknemers heeft stressvol werk (beroepen via dutchnews.nl)","cbs.nl, 2026: werk van docenten, juristen en managers vergt het vaakst veel aandacht","TNO, memo M23004 (2023), Werkgevers Enquête Arbeid 2021"]
def srclist(a,b,gap):
    return f'<ol class="src" style="list-style:none;columns:2;column-gap:{gap};padding:0;margin:0;color:var(--soft)">'+"".join(f'<li style="break-inside:avoid;margin-bottom:2px;display:grid;grid-template-columns:2.2em 1fr"><span style="font-variant-numeric:tabular-nums;color:var(--ink)">{k+1}</span><span>{s}</span></li>' for k,s in list(enumerate(SRC))[a:b])+'</ol>'
src=srclist(0,len(SRC),"8mm")
R.append(dict(id="bronnen",label="bronnen",kick="Bronnen",title="Waar het vandaan komt",doc_only=True,body=src+'<p class="note">Volledige adressen in analyse 62 en 71.</p>'))
def srcpart(a,b): return srclist(a,b,"48px")
R.append(dict(id="bronnen-1",label="bronnen",kick="Bronnen",title="Waar het vandaan komt",deck_only=True,body=srcpart(0,20)))
R.append(dict(id="bronnen-2",label="bronnen",kick="Bronnen",title="Waar het vandaan komt, vervolg",deck_only=True,body=srcpart(20,40)+'<p class="note">Volledige adressen in analyse 62 en 71.</p>'))
