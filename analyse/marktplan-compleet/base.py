import ill
FONTS='<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Newsreader:opsz,wght@6..72,300..500&family=Courier+Prime&family=Hanken+Grotesk:wght@300;400&display=swap">'
ICONS='''<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
<symbol id="r1" viewBox="0 0 34 34"><circle cx="10" cy="17" r="5.5"/><circle cx="24" cy="17" r="5.5"/><path d="M15.5 17h3"/></symbol>
<symbol id="r2" viewBox="0 0 34 34"><circle cx="8" cy="17" r="4.5"/><circle cx="26" cy="17" r="4.5"/><path d="M13 17h8M18 13.5l3.5 3.5-3.5 3.5"/></symbol>
<symbol id="r3" viewBox="0 0 34 34"><circle cx="9" cy="17" r="2.2"/><path d="M15 11.5a8 8 0 0 1 0 11M20 8a13 13 0 0 1 0 18"/></symbol>
<symbol id="r4" viewBox="0 0 34 34"><circle cx="13" cy="17" r="7"/><circle cx="21" cy="17" r="7"/></symbol>
<symbol id="p1" viewBox="0 0 34 34"><path d="M17 6a11 11 0 1 1-10.4 7.4"/><circle cx="6.6" cy="13.4" r="1.4"/></symbol>
<symbol id="p2" viewBox="0 0 34 34"><path d="M11 12a6.5 6.5 0 1 1 8.5 6.2c-1.4.5-2.5 1.6-2.5 3.2V23"/><circle cx="17" cy="27" r=".9"/></symbol>
<symbol id="p3" viewBox="0 0 34 34"><path d="M5 17s4.5-7 12-7 12 7 12 7-4.5 7-12 7S5 17 5 17z"/><circle cx="17" cy="17" r="3"/><path d="M7 27 27 7"/></symbol>
<symbol id="p4" viewBox="0 0 34 34"><circle cx="17" cy="11" r="4.5"/><path d="M8 27c1.5-5 5-7.5 9-7.5s7.5 2.5 9 7.5"/></symbol>
<symbol id="w1" viewBox="0 0 34 34"><path d="M6 10h22M10 17h14M14 24h6"/></symbol>
<symbol id="w2" viewBox="0 0 34 34"><circle cx="17" cy="17" r="10"/><path d="M17 11v6l4 3"/></symbol>
<symbol id="w3" viewBox="0 0 34 34"><path d="M7 27V19M14 27V12M21 27V16M28 27V8"/></symbol>
<symbol id="q1" viewBox="0 0 34 34"><circle cx="15" cy="15" r="8"/><path d="M21 21l7 7"/></symbol>
</defs></svg>'''
def ic(i): return f'<svg class="i" aria-hidden="true"><use href="#{i}"/></svg>'
CSS='''
:root{--wall:#F1F1EE;--paper:#F7F7F4;--ink:#222321;--soft:#55574F;--line:rgba(34,35,33,.16);--yel:#F4E86E;
--pam:linear-gradient(100deg,#C6C8EA 0%,#D5D9F2 50%,#DCEAE7 100%);--sam:linear-gradient(100deg,#DCEAE7 0%,#CFE3DE 50%,#BFE1D3 100%);
--band:linear-gradient(180deg,#B5B9EA,#D5D9F2 35%,#DCEAE7 55%,#BFE1D3 75%,#7FCBB0);
--serif:"Newsreader",Georgia,serif;--sans:"Hanken Grotesk","Helvetica Neue",Arial,sans-serif;--mono:"Courier Prime","Courier New",monospace;color-scheme:light}
*{box-sizing:border-box}
.mono{font-family:var(--mono)}
.hl{background:linear-gradient(var(--yel),var(--yel)) 0 88%/100% 46% no-repeat;padding:0 .06em;color:var(--ink);-webkit-box-decoration-break:clone;box-decoration-break:clone}
.logo{font-family:var(--serif);font-weight:400;background:linear-gradient(90deg,#C6C8EA,#D5D9F2 40%,#CFE3DE 65%,#BFE1D3) 0 92%/100% 40% no-repeat;padding:0 2px;color:var(--ink)}
.u{color:var(--ink)}
svg.i{width:30px;height:30px;stroke:var(--ink);stroke-width:1.2;fill:none;flex:none}
svg.ill{display:block;width:100%;height:auto;overflow:visible}
.kick{font-family:var(--mono);color:var(--ink)}
h1,h2,h3{font-family:var(--serif);font-weight:300;color:var(--ink);text-wrap:balance;margin:0}
h3{font-weight:400}
p{margin:0;color:var(--soft)}
ul{margin:0;padding-left:1.1em;color:var(--soft)} li{margin:.15em 0}
li::marker{color:var(--ink)}
b{font-weight:400;color:var(--ink)}
.rows .row{display:grid;grid-template-columns:2.2em 2.6em 1fr auto;gap:0 .9em;border-top:1px solid var(--line);align-items:start}
.rows .row:last-child{border-bottom:1px solid var(--line)}
.rows .row .n{font-family:var(--mono)} .rows .row .w{font-family:var(--mono);text-align:right;white-space:nowrap}
table.t{border-collapse:collapse;width:100%}
table.t th{font-family:var(--mono);font-weight:400;text-align:left;color:var(--ink);border-bottom:1px solid var(--line);vertical-align:bottom}
table.t td{border-bottom:1px solid var(--line);vertical-align:top;color:var(--soft)}
table.t td:first-child{color:var(--ink)}
.cards{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.card{padding:1em 1.1em}
.card.pam{background:var(--pam)} .card.sam{background:var(--sam)} .card.plain{background:var(--paper)}
.card .who{font-family:var(--mono);color:var(--ink)}
.pam-t{font-family:var(--serif)}
.big{font-family:var(--serif);font-weight:300;color:var(--ink);line-height:1.12;letter-spacing:-.01em}
.num{font-family:var(--serif);font-weight:300;color:var(--ink);line-height:1}
.two{display:grid;grid-template-columns:1fr 1fr;gap:28px}
.note{font-family:var(--mono);color:var(--soft)}
'''
def esc(s): return s
