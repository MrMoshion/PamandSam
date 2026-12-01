# Illustraties: elk beeld legt iets uit. Lijnstijl van de lijnenkaart, kleuren van Pam & Sam.
import random
INK="#222321"; SOFT="#55574F"; LINE="rgba(34,35,33,.16)"; YEL="#F4E86E"; PAPER="#F7F7F4"
DEFS='''<defs><linearGradient id="gP" x1="0" x2="1"><stop offset="0" stop-color="#B5B9EA"/><stop offset="1" stop-color="#DCEAE7"/></linearGradient>
<linearGradient id="gS" x1="0" x2="1"><stop offset="0" stop-color="#DCEAE7"/><stop offset="1" stop-color="#7FCBB0"/></linearGradient>
<linearGradient id="gPS" x1="0" x2="1"><stop offset="0" stop-color="#B5B9EA"/><stop offset=".5" stop-color="#DCEAE7"/><stop offset="1" stop-color="#7FCBB0"/></linearGradient>
<linearGradient id="uP" gradientUnits="userSpaceOnUse" x1="20" x2="320" y1="0" y2="0"><stop offset="0" stop-color="#B5B9EA"/><stop offset="1" stop-color="#DCEAE7"/></linearGradient>
<linearGradient id="uPS" gradientUnits="userSpaceOnUse" x1="170" x2="520" y1="0" y2="0"><stop offset="0" stop-color="#B5B9EA"/><stop offset=".5" stop-color="#DCEAE7"/><stop offset="1" stop-color="#7FCBB0"/></linearGradient></defs>'''
def svg(w,h,inner,cls="ill"): return f'<svg class="{cls}" viewBox="0 0 {w} {h}" role="img" font-family="Courier Prime, monospace" font-size="12" fill="{INK}">{DEFS}{inner}</svg>'
def st(x,y,r=7): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{PAPER}" stroke="{INK}" stroke-width="1.4"/>'
def tx(x,y,t,c=INK,a="start",s=12): return f'<text x="{x}" y="{y}" fill="{c}" text-anchor="{a}" font-size="{s}">{t}</text>'

def cover():
    i=f'''<path d="M0 60 H240 C300 60 300 150 360 150 H600" stroke="url(#gP)" stroke-width="10" fill="none" stroke-linecap="round"/>
<path d="M0 240 H240 C300 240 300 166 360 166 H600" stroke="url(#gS)" stroke-width="10" fill="none" stroke-linecap="round"/>
<path d="M360 158 H600" stroke="{YEL}" stroke-width="10" stroke-linecap="round"/>
{st(40,60)}{st(190,60)}{st(40,240)}{st(190,240)}{st(480,158)}{st(600,158,9)}
{tx(12,40,"1 momentopname",SOFT)}{tx(160,40,"2 marktkaart",SOFT)}{tx(8,272,"3 positionering",SOFT)}{tx(150,272,"4 vraag creëren",SOFT)}{tx(480,186,"5 het plan",SOFT,"middle")}{tx(600,136,"eerste klant",INK,"end")}'''
    return svg(620,290,i)

def hier():
    # plattegrond: een kamer met een product, een gang naar de markt
    i=f'''<g fill="none" stroke="{INK}" stroke-width="1.2">
<rect x="20" y="30" width="250" height="190"/><rect x="270" y="30" width="330" height="190"/>
<line x1="270" y1="100" x2="270" y2="150" stroke="{PAPER}" stroke-width="4"/></g>
<rect x="40" y="70" width="100" height="56" fill="url(#gP)"/><rect x="40" y="132" width="100" height="56" fill="url(#gS)"/>
{tx(50,92,"Pam")}{tx(50,154,"Sam")}
<path d="M170 125 H520" stroke="url(#uPS)" stroke-width="6" stroke-dasharray="2 9" stroke-linecap="round" fill="none"/>
<circle cx="170" cy="125" r="9" fill="{YEL}" stroke="{INK}" stroke-width="1.4"/>{st(520,125,9)}
{tx(170,248,"je bent hier: een sterk product",INK,"middle")}{tx(520,248,"de markt: de eerste klant",INK,"middle")}
{tx(20,20,"het product",SOFT)}{tx(270,20,"de weg die nog voor je ligt",SOFT)}'''
    return svg(620,262,i)

def open_closed():
    rows=[("ChatGPT",60),("AI-coaches",100),("platforms met een AI erbij",140),("AI-dagboeken",180)]
    i=""
    for lab,y in rows:
        i+=f'<path d="M20 {y} H600" stroke="{INK}" stroke-width="1.2" opacity=".55"/><path d="M560 {y} H620" stroke="#F1F1EE" stroke-width="3"/>'
        i+=f'<path d="M582 {y-5} l8 5 -8 5" fill="none" stroke="{INK}" stroke-width="1.2" opacity=".55"/>'+tx(20,y-8,lab,SOFT)
    i+=f'''<path d="M20 250 H316" stroke="url(#uP)" stroke-width="8" stroke-linecap="round"/>
<circle cx="360" cy="250" r="44" fill="none" stroke="url(#gS)" stroke-width="8"/>
<circle cx="316" cy="250" r="5" fill="{YEL}" stroke="{INK}" stroke-width="1.4"/>
{tx(20,240,"Pam &amp; Sam",INK)}{tx(424,246,"het gesprek rondt af",INK)}{tx(424,262,"je neemt iets mee",SOFT)}
{tx(608,30,"gaat door",SOFT,"end")}'''
    return svg(620,310,i)

def noise_room(text_lines):
    random.seed(7); i=""
    W,H=620,330; rx,ry,rw,rh=120,86,380,158
    for _ in range(520):
        x=random.uniform(6,W-6); y=random.uniform(6,H-6)
        if rx-10<x<rx+rw+10 and ry-10<y<ry+rh+10: continue
        a=random.choice([0,0,0,90,45,-45]); L=random.uniform(6,18)
        import math
        dx=L*math.cos(math.radians(a)); dy=L*math.sin(math.radians(a))
        i+=f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x+dx:.1f}" y2="{y+dy:.1f}" stroke="{INK}" stroke-width="1" opacity="{random.uniform(.25,.6):.2f}"/>'
    i+=f'<rect x="{rx}" y="{ry}" width="{rw}" height="{rh}" fill="{PAPER}"/>'
    yy=ry+50
    for t in text_lines:
        i+=f'<text x="{rx+rw/2}" y="{yy}" text-anchor="middle" font-family="Newsreader, Georgia, serif" font-size="25" font-weight="300" fill="{INK}">{t}</text>'; yy+=30
    i+=tx(rx+rw/2,ry+rh-14,"de stap vóór de hulp",SOFT,"middle")
    return svg(W,H,i)

def routes(interactive=False):
    def S(x,y,lab,note,lx,ly,r=7,anchor="start"):
        g=st(x,y,r)+tx(lx,ly,lab,INK,anchor)
        return f'<g class="stop" tabindex="0" data-note="{note}">{g}</g>' if interactive else g
    i=f'''<g stroke="{LINE}"><line x1="20" y1="10" x2="20" y2="350"/><line x1="216" y1="10" x2="216" y2="350"/><line x1="412" y1="10" x2="412" y2="350"/><line x1="608" y1="10" x2="608" y2="350"/></g>
{tx(20,376,"week 1",SOFT)}{tx(216,376,"maand 4",SOFT)}{tx(412,376,"maand 7",SOFT)}{tx(608,376,"maand 12",SOFT,"end")}
<path d="M20 90 H280 C320 90 320 190 360 190 H608" stroke="{YEL}" stroke-width="11" fill="none" stroke-linecap="round"/>
<path d="M110 300 H280 C320 300 320 212 360 212 H608" stroke="#BFE1D3" stroke-width="11" fill="none" stroke-linecap="round"/>
<path d="M360 168 C400 168 410 110 450 110 H608" stroke="url(#gP)" stroke-width="11" fill="none" stroke-linecap="round"/>
<path d="M450 212 C490 212 500 266 540 266 H608" stroke="url(#gS)" stroke-width="11" fill="none" stroke-linecap="round"/>
{S(130,90,"launch partners","Drie tot vijf werkgevers uit het netwerk tekenen voor een betaalde pilot.",96,70)}
{S(240,90,"pilots starten","Pas als aantoonbaar is dat de werkgever niets ziet.",200,118)}
<g class="stop" tabindex="0" data-note="Gebruik, de eigen woorden van medewerkers, en een werkgever die doorgaat."><rect x="349" y="158" width="22" height="64" rx="11" fill="{PAPER}" stroke="{INK}" stroke-width="1.4"/>{tx(334,246,"bewijs")}</g>
{S(450,110,"eerste referentie","Een tevreden launch partner introduceert een andere ondernemer.",420,92)}
{S(540,266,"eerste partner","Een adviseur of netwerk biedt Pam &amp; Sam aan zijn klanten aan.",500,294)}
{S(608,190,"terugkijken","Welke route werkt, en heeft adverteren nu zin?",600,172,9,"end")}
{S(110,300,"het verhaal begint","De stap vóór de hulp wordt verteld, rustig, vanaf week 6.",80,328)}'''
    return svg(630,390,i)

def door():
    i=f'''<path d="M20 120 H330" stroke="{YEL}" stroke-width="10" stroke-linecap="round"/>
<path d="M392 120 H600" stroke="{YEL}" stroke-width="10" stroke-linecap="round" stroke-dasharray="1 16" opacity=".9"/>
{st(90,120)}{st(160,120)}{st(230,120)}
<rect x="340" y="40" width="44" height="160" fill="{PAPER}" stroke="{INK}" stroke-width="1.4"/>
<line x1="350" y1="120" x2="374" y2="120" stroke="{INK}" stroke-width="1.4"/><circle cx="374" cy="126" r="2" fill="{INK}"/>
{st(600,120,9)}
{tx(160,96,"getekende pilots wachten",SOFT,"middle")}
{tx(362,226,"aantoonbaar kijkt",INK,"middle")}{tx(362,242,"niemand mee",INK,"middle")}
{tx(600,96,"pilots starten",INK,"end")}{tx(362,26,"de deur: stap A",SOFT,"middle")}'''
    return svg(620,256,i)

def layers():
    i=f'''<rect x="10" y="10" width="600" height="300" fill="none" stroke="{INK}" stroke-width="1.2"/>
<rect x="110" y="60" width="400" height="200" fill="none" stroke="{INK}" stroke-width="1.2"/>
<rect x="210" y="110" width="200" height="100" fill="url(#gPS)"/>
{tx(24,34,"1 wat ze nu doen: ChatGPT, de bedrijfsarts, een boek, of niets")}
{tx(124,84,"2 ander aanbod, dezelfde klus: platforms, apps")}
{tx(310,152,"3 hetzelfde aanbod:",INK,"middle")}{tx(310,170,"AI die je laat reflecteren",INK,"middle")}
{tx(24,296,"de grootste concurrent zit buiten: wat mensen al doen",SOFT)}'''
    return svg(620,320,i)

def reach():
    pts=[("werkgevers, pilot",470,220,True),("praktijk, kennismaking",400,175,True),("kerngroep",470,120,False),("stichting",170,235,False),("particulieren",120,60,False)]
    i=f'''<line x1="40" y1="290" x2="600" y2="290" stroke="{INK}" stroke-width="1.2"/><line x1="40" y1="290" x2="40" y2="20" stroke="{INK}" stroke-width="1.2"/>
{tx(600,312,"logisch: levert het bewijs dat je nodig hebt",SOFT,"end")}<text x="20" y="290" transform="rotate(-90 20 290)" fill="{SOFT}" font-size="12">dichtbij: binnen handbereik</text>
<rect x="320" y="20" width="280" height="130" fill="url(#gS)" opacity=".55"/>{tx(590,40,"logisch en dichtbij",INK,"end")}'''
    for lab,x,y,mark in pts:
        y2=300-y
        i+=f'<circle cx="{x}" cy="{y2}" r="8" fill="{YEL if mark else PAPER}" stroke="{INK}" stroke-width="1.4"/>'+tx(x+14,y2+4,lab)
    return svg(620,320,i)

def timeline90():
    rows=[("A anonimiteit",1,10,True),("B pilotaanbod",1,6,False),("C pagina",3,8,False),("D launch partners",1,12,False),("E praktijk",4,12,False),("F het verhaal",6,12,False)]
    x0,x1=150,600; u=(x1-x0)/12; i=""
    for k in range(13):
        if k%3==0: i+=f'<line x1="{x0+k*u:.0f}" y1="10" x2="{x0+k*u:.0f}" y2="226" stroke="{LINE}"/>'+tx(x0+k*u,244,f"week {k if k else 1}",SOFT,"middle" if k else "start")
    y=30
    for lab,a,b,crit in rows:
        i+=tx(0,y+5,lab,INK)
        i+=f'<rect x="{x0+(a-1)*u:.0f}" y="{y-6}" width="{(b-a+1)*u:.0f}" height="12" fill="{YEL if crit else "#DCEAE7"}"/>'
        y+=36
    i+=tx(x0+10*u,22,"kritiek pad",INK,"end")
    return svg(620,256,i)
