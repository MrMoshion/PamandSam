from base import *
import re as _r
def plain(t): return _r.sub(r'<br[^>]*>',' ',t).replace('  ',' ')
DOC_CSS=CSS+'''
@page{size:210mm 297mm;margin:0}
html,body{margin:0;background:#d9d9d4}
body{font-family:var(--sans);font-weight:300;color:var(--ink);font-size:13.5px;line-height:1.55}
.page{width:210mm;height:297mm;background:var(--wall);position:relative;overflow:hidden;padding:20mm 22mm 20mm 21mm;margin:0 auto 24px;break-after:page;display:flex;flex-direction:column}
@media print{.page{margin:0}}
.band{position:absolute;right:0;top:0;bottom:0;width:3mm;background:var(--band)}
.top,.foot{display:flex;justify-content:space-between;font-family:var(--mono);font-size:10.5px;color:var(--ink)}
.foot{margin-top:auto;padding-top:10px;color:var(--soft)}
.body{display:flex;flex-direction:column;gap:18px;margin-top:16mm;min-height:0}
.kick{font-size:11px}
h1{font-size:40px;line-height:1.04;letter-spacing:-.015em;margin-top:-8px}
.cover h1{font-size:58px}
.intro{font-size:14.5px;max-width:520px;color:var(--soft)}
h3{font-size:18.5px;margin-bottom:3px}
.rows .row{padding:11px 0}
.rows .row .n,.rows .row .w{font-size:10.5px;padding-top:4px}
table.t{font-size:11.5px;line-height:1.45} table.t th{font-size:10px;padding:5px 10px 5px 0} table.t td{padding:6px 10px 6px 0}
.card{font-size:12.5px} .card .who{font-size:10.5px}
.big{font-size:30px}
.note{font-size:10.5px}
.small{font-size:12px}
.deck-only{display:none}

/* Typografisch systeem, analyse 72: drie groottes per document. Kop 40, tekst 13,5, klein 11. */
:root{--k:40px;--t:13.5px;--s:11px}
body,p,li,.intro,.big,.card,h3,.small,.card p,.pam-t{font-size:var(--t)}
h1,h1.xl,.cover h1,h1.num{font-size:var(--k)}
h1.num{margin:0 0 2mm;line-height:1}
.kick,.top,.foot,.mono,.note,table.t,table.t th,table.t td,.rows .row .n,.rows .row .w,.card .who,.hint,.src{font-size:var(--s)!important}
.big{font-family:var(--sans);font-weight:300;color:var(--ink);letter-spacing:0;line-height:1.55}
h3{font-family:var(--serif);font-weight:400;color:var(--ink)}
.ill text{font-size:10.6px}
.src li,.src span{font-size:var(--s)!important}
/* Het label staat boven de box, niet erin. */
.card{position:relative;margin-top:1.9em}
.card .who{position:absolute;left:0;bottom:100%;margin-bottom:.5em;white-space:nowrap}

.page h1.xl{margin-top:10mm}

/* Raster, analyse 73: A4, marges boven 18, zijkant 20, onder 27 mm. 12 kolommen van 9,58 mm, goot 5 mm. Tekstmaat 8 kolommen. */
:root{--g:5mm;--col:calc((170mm - 11 * var(--g)) / 12);--m8:calc(8 * var(--col) + 7 * var(--g));--m6:calc(6 * var(--col) + 5 * var(--g))}
.page{padding:18mm 20mm 27mm 20mm}
.band{width:3mm}
.body{margin-top:14mm;gap:6mm}
.body > p,.body > ul,.intro,.m8{max-width:var(--m8)}
.two,.cards{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));column-gap:var(--g);row-gap:5mm}
.rows .row{grid-template-columns:var(--col) var(--col) minmax(0,1fr) auto;column-gap:var(--g)}
.rows .row .w{text-align:right}
p,li,td{hyphens:manual;-webkit-hyphens:manual;text-wrap:pretty}
.fig{margin:0}
.fig img{display:block;width:100%;height:auto}
.fig.shot img{outline:1px solid rgba(34,35,33,.16);outline-offset:0}
.cap{font-family:var(--mono);font-size:var(--s);color:var(--ink);margin-top:2mm}
.fig.small{max-width:var(--m6)}
.fig.poster{max-width:calc(5 * var(--col) + 4 * var(--g))}
.fig.small img{max-height:32mm;object-fit:cover;object-position:center 30%}
/* Uitzondering met functie: de omslag is de ingang van het hele document. 64 = 40 x 1,6. */
.cover h1{font-size:64px;line-height:1.02}
.page.cover{padding:0}
.coverphoto{height:168mm;overflow:hidden}
.coverphoto .fig,.coverphoto img{height:100%;width:100%}
.coverphoto img{object-fit:cover;object-position:center}
.coverinner{flex:1;display:flex;flex-direction:column;padding:10mm 20mm 27mm 20mm}
.cover .band{z-index:2}
h1.xl{line-height:1.06;max-width:640px}
'''
def doc(title, pages, doclabel):
    pages=[p for p in pages if not p.get('deck_only')]
    out=[f'<!doctype html><html lang="nl"><head><meta charset="utf-8"><title>{title}</title>{FONTS}<style>{DOC_CSS}</style></head><body>{ICONS}']
    for n,p in enumerate(pages,1):
        if p.get("cover"):
            out.append(f'<section class="page cover"><div class="band"></div><div class="coverphoto">{p["vis"]}</div>'
                       f'<div class="coverinner"><div class="top"><span class="logo" style="font-size:17px">Pam &amp; Sam</span><span>{p["date"]}</span></div>'
                       f'<div class="body" style="margin-top:auto"><div class="kick">{p["kick"]}</div><h1>{p["title"]}</h1><p class="intro">{p["intro"]}</p></div></div></section>'); continue
        vis=f'<div class="vis">{p["vis"]}</div>' if p.get("vis") else ""
        intro=f'<p class="intro">{p["intro"]}</p>' if p.get("intro") else ""
        order=[intro,vis,p.get("body","")] if p.get("vis_first",True) else [intro,p.get("body",""),vis]
        out.append(f'<section class="page" id="p{n}"><div class="band"></div><div class="top"><span>Pam &amp; Sam · {doclabel}</span><span>{p.get("label","")}</span></div>'
                   f'<div class="body"><div><div class="kick">{p.get("kick","")}</div></div>{p.get("hero","")}<h1 class="{p.get("h1cls","")}">{p["title"]}</h1>{"".join(order)}</div>'
                   f'<div class="foot"><span>{p.get("label","")}</span><span>{n}</span></div></section>')
    out.append('</body></html>')
    return "\n".join(out)

DECK_CSS=CSS+'''
:root{--bg:#F1F1EE}
html,body{height:100%;margin:0}
body{background:var(--wall);font-family:var(--sans);font-weight:300;color:var(--ink);overflow:hidden}
.deck{position:fixed;inset:0;display:flex;overflow-x:auto;overflow-y:hidden;scroll-snap-type:x mandatory;scroll-behavior:smooth;scrollbar-width:none}
.deck::-webkit-scrollbar{display:none}
@media (prefers-reduced-motion:reduce){.deck{scroll-behavior:auto}}
.slide{flex:0 0 100%;height:100%;scroll-snap-align:start;position:relative;display:flex;align-items:center;justify-content:center;min-width:0;background:var(--wall)}
.stage{width:1280px;height:720px;position:relative;flex:none;transform-origin:center center;padding:56px 72px 52px 64px;display:flex;flex-direction:column;font-size:17px;line-height:1.55}
.band{position:absolute;right:0;top:0;bottom:0;width:8px;background:var(--band)}
.top{display:flex;justify-content:space-between;font-family:var(--mono);font-size:13px}
.grid{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.08fr);gap:56px;margin-top:34px;flex:1;min-height:0;align-items:start}
.grid.one{grid-template-columns:minmax(0,1fr)}
.txt{display:flex;flex-direction:column;gap:18px;min-width:0}
.kick{font-size:13px}
h1{font-size:46px;line-height:1.04;letter-spacing:-.015em}
.cover h1{font-size:74px}
.intro{font-size:18px;max-width:560px}
h3{font-size:21px;margin-bottom:2px}
.rows .row{padding:10px 0}
.rows .row .n,.rows .row .w{font-size:12.5px;padding-top:5px}
table.t{font-size:14px;line-height:1.4} table.t th{font-size:12px;padding:6px 12px 6px 0} table.t td{padding:7px 12px 7px 0}
.card{font-size:15px} .card .who{font-size:12.5px}
.big{font-size:36px}
.note{font-size:12.5px}
.small{font-size:15px}
.doc-only{display:none}
h1.xl{line-height:1.05;max-width:none}
.vis{min-width:0}
.ui{position:fixed;left:0;right:0;bottom:0;display:flex;justify-content:space-between;align-items:center;padding:10px max(16px,env(safe-area-inset-right,0px)) calc(10px + env(safe-area-inset-bottom,0px)) max(16px,env(safe-area-inset-left,0px));font-family:var(--mono);font-size:12.5px;pointer-events:none}
.ui > *{pointer-events:auto}
.ui button{font:inherit;color:var(--ink);background:transparent;border:0;padding:6px 8px;cursor:pointer}
.ui button:hover,.ui button:focus-visible{background:linear-gradient(var(--yel),var(--yel)) 0 88%/100% 46% no-repeat;outline:none}
.ui .nav{display:flex;gap:4px;align-items:center}
.toc{position:fixed;inset:0;background:rgba(241,241,238,.96);display:flex;justify-content:center;align-items:flex-start;overflow:auto;padding:64px max(16px,env(safe-area-inset-left,0px)) 64px max(16px,env(safe-area-inset-right,0px));opacity:0;pointer-events:none;transition:opacity .35s ease}
.toc.open{opacity:1;pointer-events:auto}
.toc ol{list-style:none;margin:0;padding:0;max-width:720px;width:100%}
.toc li{border-top:1px solid var(--line)}
.toc a{display:grid;grid-template-columns:3em 1fr auto;gap:12px;padding:10px 0;color:var(--ink);text-decoration:none;font-family:var(--serif);font-size:20px}
.toc a span{font-family:var(--mono);font-size:12.5px;padding-top:6px}
.toc a:hover h3,.toc a:focus-visible{outline:none}
.toc a:hover .tt,.toc a:focus-visible .tt{background:linear-gradient(var(--yel),var(--yel)) 0 88%/100% 46% no-repeat}
.stop{cursor:pointer;outline:none}
.stop:hover circle,.stop:focus circle,.stop:hover rect,.stop:focus rect{fill:#F4E86E}
.tip{position:absolute;max-width:300px;background:var(--paper);padding:10px 12px;font-size:14px;color:var(--ink);box-shadow:0 1px 0 var(--line);opacity:0;transition:opacity .3s ease;pointer-events:none}
.tip.on{opacity:1}
.hint{font-family:var(--mono);font-size:12.5px;color:var(--soft)}

/* Typografisch systeem, analyse 72: kop 46, tekst 18, klein 13. */
:root{--k:46px;--t:18px;--s:13px}
.stage,.stage p,.stage li,.intro,.big,.card,h3,.small,.card p,.pam-t{font-size:var(--t)}
h1,h1.xl,.cover h1,h1.num{font-size:var(--k)}
h1.num{margin:0 0 2mm;line-height:1}
.kick,.top,.mono,.note,table.t,table.t th,table.t td,.rows .row .n,.rows .row .w,.card .who,.hint,.src,.ui,.toc a span{font-size:var(--s)!important}
.toc a,.toc a .tt{font-size:var(--t)!important}
.big{font-family:var(--sans);font-weight:300;color:var(--ink);letter-spacing:0;line-height:1.55}
h3{font-family:var(--serif);font-weight:400;color:var(--ink)}
.vis .ill text{font-size:14.6px}
.src li,.src span{font-size:var(--s)!important}
/* Het label staat boven de box, niet erin. */
.card{position:relative;margin-top:1.9em}
.card .who{position:absolute;left:0;bottom:100%;margin-bottom:.5em;white-space:nowrap}


/* Raster: 1280 x 720, marges 64, 12 kolommen, goot 24. Tekst 6 kolommen, beeld 6 kolommen. */
.stage{padding:56px 64px 52px 64px}
.grid{grid-template-columns:repeat(2,minmax(0,1fr));gap:48px}
.two,.cards{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:24px}
p,li,td{hyphens:manual;-webkit-hyphens:manual;text-wrap:pretty}
.fig{margin:0}
.fig img{display:block;width:100%;height:auto;max-height:470px;object-fit:contain;object-position:left top}
.fig.shot img{outline:1px solid rgba(34,35,33,.16)}
.cap{font-family:var(--mono);font-size:var(--s);color:var(--ink);margin-top:8px}
.cover h1{font-size:74px;line-height:1.02}
.coverbg{position:absolute;top:0;right:0;bottom:0;width:42%}
br.d{display:none}
.coverbg .fig,.coverbg img{height:100%;width:100%;max-height:none}
.coverbg img{object-fit:cover;object-position:center}
.slide.cover .grid{grid-template-columns:minmax(0,7fr) minmax(0,5fr)}
/* Eén kolom: de tekstmaat blijft 8 van de 12 kolommen (ongeveer 70 tekens). */
.grid.one .txt > p,.grid.one .txt > ul,.grid.one .txt > .rows,.grid.one .txt > .two,.grid.one .txt > .cards{max-width:768px}
'''
DECK_JS='''
const deck=document.querySelector('.deck'),slides=[...document.querySelectorAll('.slide')],cnt=document.getElementById('cnt'),toc=document.getElementById('toc');
function fit(){const s=Math.min(innerWidth/1280,(innerHeight-44)/720);document.querySelectorAll('.stage').forEach(e=>e.style.transform='scale('+s+')')}
addEventListener('resize',fit);fit();
function cur(){return Math.round(deck.scrollLeft/deck.clientWidth)}
function go(i){i=Math.max(0,Math.min(slides.length-1,i));slides[i].scrollIntoView({behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth',inline:'start'});}
let t;deck.addEventListener('scroll',()=>{clearTimeout(t);t=setTimeout(()=>{const i=cur();cnt.textContent=(i+1)+' / '+slides.length;try{history.replaceState(null,'','#'+slides[i].id)}catch(e){}},120)});
document.getElementById('prev').onclick=()=>go(cur()-1);document.getElementById('next').onclick=()=>go(cur()+1);
document.getElementById('tocb').onclick=()=>toc.classList.toggle('open');
toc.querySelectorAll('a').forEach(a=>a.onclick=e=>{e.preventDefault();toc.classList.remove('open');go(+a.dataset.i)});
addEventListener('keydown',e=>{if(e.key==='ArrowRight'||e.key==='PageDown'||e.key===' '){e.preventDefault();go(cur()+1)}else if(e.key==='ArrowLeft'||e.key==='PageUp'){e.preventDefault();go(cur()-1)}else if(e.key==='Escape'){toc.classList.remove('open')}else if(e.key==='i'){toc.classList.toggle('open')}else if(e.key==='Home'){go(0)}else if(e.key==='End'){go(slides.length-1)}});
function start(){const h=location.hash.slice(1);const k=slides.findIndex(s=>s.id===h);if(k>0){deck.style.scrollBehavior='auto';slides[k].scrollIntoView({inline:'start'});deck.style.scrollBehavior=''}cnt.textContent=((k>0?k:0)+1)+' / '+slides.length}
start();addEventListener('hashchange',()=>{const k=slides.findIndex(s=>s.id===location.hash.slice(1));if(k>=0&&k!==cur())go(k)});
document.querySelectorAll('.slide').forEach(sl=>{const tip=sl.querySelector('.tip');if(!tip)return;const stage=sl.querySelector('.stage');
 sl.querySelectorAll('.stop').forEach(g=>{const show=()=>{tip.textContent=g.dataset.note;const r=g.getBoundingClientRect(),sr=stage.getBoundingClientRect(),s=sr.width/1280;tip.style.left=Math.min(1280-320,(r.left-sr.left)/s)+'px';tip.style.top=((r.bottom-sr.top)/s+10)+'px';tip.classList.add('on')};
 g.addEventListener('mouseenter',show);g.addEventListener('focus',show);g.addEventListener('click',show);g.addEventListener('mouseleave',()=>tip.classList.remove('on'));g.addEventListener('blur',()=>tip.classList.remove('on'))})});
'''
def deck(title, pages, doclabel):
    pages=[p for p in pages if not p.get('doc_only')]
    out=[f'<title>{title}</title>{FONTS}<style>{DECK_CSS}</style>{ICONS}<main class="deck" lang="nl" aria-label="{title}">']
    toc=[]
    for n,p in enumerate(pages,1):
        sid=p.get("id",f"s{n}")
        if p.get("cover"):
            out.append(f'<section class="slide cover" id="{sid}"><div class="coverbg">{p["vis"]}</div><div class="stage"><div class="top"><span class="logo" style="font-size:20px">Pam &amp; Sam</span><span></span></div>'
                       f'<div class="grid"><div class="txt" style="margin-top:auto;align-self:end"><div class="kick">{p["kick"]} · {p["date"]}</div><h1>{p["title"]}</h1><p class="intro">{p["intro"]}</p><p class="hint">pijltjes of spatie om te bladeren · i voor de inhoud</p></div><div></div></div></div></section>')
            toc.append((n,"Omslag","")); continue
        body=p.get("deck_body",p.get("body",""))
        vis=p.get("deck_vis",p.get("vis"))
        intro=f'<p class="intro">{p["intro"]}</p>' if p.get("intro") else ""
        if vis:
            g=f'<div class="grid"><div class="txt"><div class="kick">{p.get("kick","")}</div><h1 class="{p.get("h1cls","")}">{p["title"]}</h1>{intro}{body if p.get("body_left",True) else ""}</div><div class="vis">{vis}{"" if p.get("body_left",True) else body}</div></div>'
        else:
            g=f'<div class="grid one"><div class="txt"><div class="kick">{p.get("kick","")}</div><h1 class="{p.get("h1cls","")}">{p["title"]}</h1>{intro}{body}</div></div>'
        tip='<div class="tip" role="status"></div>' if 'class="stop"' in (vis or "") else ""
        out.append(f'<section class="slide" id="{sid}" aria-label="{plain(p["title"])}"><div class="stage"><div class="band"></div><div class="top"><span>Pam &amp; Sam · {doclabel}</span><span>{p.get("label","")}</span></div>{g}{tip}</div></section>')
        toc.append((n,p["title"],p.get("label","")))
    out.append('</main>')
    lis="".join(f'<li><a href="#" data-i="{n-1}"><span>{n}</span><span class="tt" style="font-family:var(--serif);font-size:20px;padding:0">{plain(t)}</span><span>{l}</span></a></li>' for n,t,l in toc)
    out.append(f'<nav class="toc" id="toc" aria-label="Inhoud"><ol>{lis}</ol></nav>')
    out.append('<div class="ui"><button id="tocb" type="button">Inhoud</button><div class="nav"><button id="prev" type="button" aria-label="Vorige">←</button><span id="cnt">1</span><button id="next" type="button" aria-label="Volgende">→</button></div></div>')
    out.append(f'<script>{DECK_JS}</script>')
    return "\n".join(out)

import re as _re
_LAST=_re.compile(r' ([^ <>]+?)((?:\s*</(?:i|b|em|strong|span|a)>)*\s*</(?:p|li|td|h1|h3|figcaption)>)')
def _letters(w):
    w=_re.sub(r'&[a-z]+;','x',w); return len(_re.sub(r'[^\wÀ-ÿ%€]','',w))
def bind_last(html):
    """Laatste regel nooit één kort woord: bind de laatste twee woorden als het laatste minder dan 6 letters heeft."""
    return _LAST.sub(lambda m: ('&nbsp;' if _letters(m.group(1))<6 else ' ')+m.group(1)+m.group(2), html)
_doc, _deck = doc, deck
def doc(*a, **k): return bind_last(_doc(*a, **k))
def deck(*a, **k): return bind_last(_deck(*a, **k))
