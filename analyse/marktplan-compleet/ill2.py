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
    i+=tx(20,230,"Pam &amp; Sam",INK)
    return svg(620,310,i)

def layers():
    i=f'''<rect x="10" y="10" width="600" height="300" fill="none" stroke="{INK}" stroke-width="1.6"/>
<rect x="110" y="60" width="400" height="200" fill="none" stroke="{INK}" stroke-width="1.6"/>
<rect x="210" y="110" width="200" height="100" fill="none" stroke="{INK}" stroke-width="1.6"/>
{tx(24,36,"wat mensen nu doen")}{tx(124,86,"ander aanbod voor dezelfde vraag")}{tx(224,136,"AI om te reflecteren")}
<circle cx="242" cy="178" r="14" fill="url(#gPS)" stroke="{INK}" stroke-width="1.6"/>{tx(264,182,"Pam &amp; Sam")}'''
    return svg(620,320,i)

def routes(interactive=False):
    def S(x,y,lab,note,lx,ly,r=6,anchor="start"):
        g=st(x,y,r)+(tx(lx,ly,lab,INK,anchor) if lab else "")
        return f'<g class="stop" tabindex="0" data-note="{note}">{g}</g>' if interactive else g
    E=588
    r1=f"M20 90 H270 C310 90 310 190 350 190 H{E}"
    r3=f"M110 300 H270 C310 300 310 212 350 212 H{E}"
    r2=f"M350 168 C390 168 400 110 440 110 H{E}"
    r4=f"M440 212 C480 212 490 266 530 266 H{E}"
    grid="".join(f'<line x1="{x}" y1="318" x2="{x}" y2="326" stroke="{INK}" stroke-width="1.2"/>' for x in (20,209,398,E))+f'<line x1="20" y1="322" x2="{E}" y2="322" stroke="{INK}" stroke-width="1.2"/>'
    i=f'''{grid}
{tx(20,344,"week 1",SOFT)}{tx(209,344,"maand 4",SOFT,"middle")}{tx(398,344,"maand 7",SOFT,"middle")}{tx(E,344,"maand 12",SOFT,"end")}
{under("M20 90 H270",YEL,12)}{ink(r1)}{ink(r3)}{ink(r2,1.6,"2 6")}{ink(r4,1.6,"2 6")}
{tx(E+16,194,"1",INK)}{tx(E+16,216,"3",INK)}{tx(E+16,114,"2",INK)}{tx(E+16,270,"4",INK)}
{tx(9,94,"1",INK,"end")}{tx(97,304,"3",INK,"end")}
{S(130,90,"launch partners","Drie tot vijf werkgevers uit het netwerk tekenen voor een betaalde pilot.",130,72,anchor="middle")}
{S(225,90,"pilots starten","De pilots lopen drie maanden.",225,124,anchor="middle")}
<g class="stop" tabindex="0" data-note="Gebruik, de eigen woorden van medewerkers, en een werkgever die doorgaat."><rect x="339" y="158" width="22" height="64" rx="11" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/>{tx(372,244,"bewijs",INK)}</g>
{S(440,110,"eerste referentie","Een tevreden launch partner introduceert een andere ondernemer.",440,94,anchor="middle")}
{S(530,266,"eerste partner","Een adviseur of netwerk biedt Pam &amp; Sam aan zijn klanten aan.",530,294,anchor="middle")}
{S(E,190,"terugkijken","Welke route werkt, en heeft adverteren nu zin?",E-12,172,8,"end")}
{S(110,300,"","Het verhaal van de plek vóór de hulp wordt verteld, vanaf week 6.",0,0)}'''
    return svg(620,352,i)

def timeline90():
    rows=[("A anonimiteit",1,10),("B pilotaanbod",1,6),("C sectie website",3,8),("D launch partners",1,12),("E praktijk",4,12),("F het verhaal",6,12)]
    x0,x1=176,604; u=(x1-x0)/12; i=""
    for k in (0,3,6,9,12):
        x=x0+k*u; i+=f'<line x1="{x:.0f}" y1="10" x2="{x:.0f}" y2="226" stroke="{LINE}"/>'+tx(x,244,f"week {k if k else 1}",SOFT,"middle" if k else "start")
    y=30
    for lab,a,b in rows:
        xa=x0+(a-1)*u; xb=x0+b*u
        i+=tx(0,y+4,lab,INK)+ink(f"M{xa:.0f} {y} H{xb:.0f}")+st(round(xa),y,4.5)+st(round(xb),y,4.5)
        y+=36
    return svg(620,256,i)

def reach():
    pts=[("werkgevers, pilot",330,220,True),("praktijk, kennismaking",330,175,True),("vaste groep",460,118,False),("stichting",120,235,False),("particulieren",120,60,False)]
    i=f'''<line x1="40" y1="290" x2="600" y2="290" stroke="{INK}" stroke-width="1.6"/><line x1="40" y1="290" x2="40" y2="20" stroke="{INK}" stroke-width="1.6"/>
{tx(600,316,"logisch: levert het bewijs dat je nodig hebt",SOFT,"end")}<text x="18" y="290" transform="rotate(-90 18 290)" fill="{SOFT}" font-size="12">dichtbij: binnen handbereik</text>
<rect x="300" y="20" width="300" height="140" fill="none" stroke="{INK}" stroke-width="1.6" stroke-dasharray="2 6"/>{tx(592,42,"logisch en dichtbij",INK,"end")}'''
    for lab,x,y,mark in pts:
        y2=300-y
        i+=st(x,y2,7,YEL if mark else PAPER)+tx(x+14,y2+4,lab)
    return svg(620,330,i)
