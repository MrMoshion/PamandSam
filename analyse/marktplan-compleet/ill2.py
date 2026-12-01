# Eén beeldtaal: lijnen in inkt. Kleur alleen als vulling eronder, met een vaste betekenis:
# het verloop lavendel-mint = Pam & Sam, geel = nu. Gestippeld = later.
from ill import svg, tx, INK, SOFT, LINE, YEL, PAPER
def ink(d, w=1.6, dash=None):
    da=f' stroke-dasharray="{dash}"' if dash else ''
    return f'<path d="{d}" stroke="{INK}" stroke-width="{w}" fill="none" stroke-linecap="round"{da}/>'
def under(d, color, w=10): return f'<path d="{d}" stroke="{color}" stroke-width="{w}" fill="none" stroke-linecap="round"/>'
def st(x,y,r=6, fill=PAPER): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="1.6"/>'

def open_closed():
    rows=[("ChatGPT",60),("AI-coaches",100),("platforms met een AI erbij",140),("AI-dagboeken",180)]
    i=""
    for lab,y in rows:
        i+=ink(f"M20 {y} H592")+f'<path d="M584 {y-5} l8 5 -8 5" fill="none" stroke="{INK}" stroke-width="1.6"/>'+tx(20,y-10,lab,INK)
    i+=under("M20 250 H316","url(#uP)")+f'<circle cx="360" cy="250" r="44" fill="none" stroke="url(#gS)" stroke-width="10"/>'
    i+=ink("M20 250 H316")+f'<circle cx="360" cy="250" r="44" fill="none" stroke="{INK}" stroke-width="1.6"/>'
    i+=tx(20,240,"Pam &amp; Sam",INK)
    return svg(620,310,i)

def layers():
    i=f'''<rect x="10" y="10" width="600" height="300" fill="none" stroke="{INK}" stroke-width="1.6"/>
<rect x="110" y="60" width="400" height="200" fill="none" stroke="{INK}" stroke-width="1.6"/>
<rect x="210" y="110" width="200" height="100" fill="none" stroke="{INK}" stroke-width="1.6"/>
{tx(24,36,"wat mensen nu doen")}{tx(124,86,"ander aanbod voor dezelfde vraag")}{tx(224,136,"AI om te reflecteren")}
<circle cx="310" cy="178" r="16" fill="url(#gPS)" stroke="{INK}" stroke-width="1.6"/>{tx(334,182,"Pam &amp; Sam")}'''
    return svg(620,320,i)

def routes(interactive=False):
    def S(x,y,lab,note,lx,ly,r=6,anchor="start",fill=PAPER):
        g=st(x,y,r,fill)+tx(lx,ly,lab,INK,anchor)
        return f'<g class="stop" tabindex="0" data-note="{note}">{g}</g>' if interactive else g
    r1="M20 90 H280 C320 90 320 190 360 190 H608"
    r3="M110 300 H280 C320 300 320 212 360 212 H608"
    r2="M360 168 C400 168 410 110 450 110 H608"
    r4="M450 212 C490 212 500 266 540 266 H608"
    i=f'''<g stroke="{LINE}"><line x1="20" y1="10" x2="20" y2="316"/><line x1="216" y1="10" x2="216" y2="316"/><line x1="412" y1="10" x2="412" y2="316"/><line x1="608" y1="10" x2="608" y2="316"/></g>
{tx(20,342,"week 1",SOFT)}{tx(216,342,"maand 4",SOFT)}{tx(412,342,"maand 7",SOFT)}{tx(608,342,"maand 12",SOFT,"end")}
{under("M20 90 H280",YEL,12)}{ink(r1)}{ink(r3)}{ink(r2,1.6,"2 6")}{ink(r4,1.6,"2 6")}
{tx(20,78,"1 netwerk")}{tx(110,288,"3 het verhaal")}{tx(608,130,"2 doorverwijzing",INK,"end")}{tx(608,256,"4 partners",INK,"end")}
{S(130,90,"launch partners","Drie tot vijf werkgevers uit het netwerk tekenen voor een betaalde pilot.",130,118,anchor="middle")}
{S(240,90,"pilots starten","De pilots lopen drie maanden.",240,118,anchor="middle")}
<g class="stop" tabindex="0" data-note="Gebruik, de eigen woorden van medewerkers, en een werkgever die doorgaat."><rect x="349" y="158" width="22" height="64" rx="11" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/>{tx(360,246,"bewijs",INK,"middle")}</g>
{S(450,110,"eerste referentie","Een tevreden launch partner introduceert een andere ondernemer.",450,96,anchor="middle")}
{S(540,266,"eerste partner","Een adviseur of netwerk biedt Pam &amp; Sam aan zijn klanten aan.",540,290,anchor="middle")}
{S(608,190,"terugkijken","Welke route werkt, en heeft adverteren nu zin?",600,172,8,"end")}
{S(110,300,"","Het verhaal van de plek vóór de hulp wordt verteld, vanaf week 6.",0,0)}'''
    return svg(620,352,i)

def timeline90():
    rows=[("A anonimiteit",1,10),("B pilotaanbod",1,6),("C sectie website",3,8),("D launch partners",1,12),("E praktijk",4,12),("F het verhaal",6,12)]
    x0,x1=150,600; u=(x1-x0)/12; i=""
    for k in (0,3,6,9,12):
        x=x0+k*u; i+=f'<line x1="{x:.0f}" y1="10" x2="{x:.0f}" y2="226" stroke="{LINE}"/>'+tx(x,244,f"week {k if k else 1}",SOFT,"middle" if k else "start")
    y=30
    for lab,a,b in rows:
        xa=x0+(a-1)*u; xb=x0+b*u
        i+=tx(0,y+4,lab,INK)+ink(f"M{xa:.0f} {y} H{xb:.0f}")+st(round(xa),y,4.5)+st(round(xb),y,4.5)
        y+=36
    return svg(620,256,i)
