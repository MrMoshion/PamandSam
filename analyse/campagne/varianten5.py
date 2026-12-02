# Hoogtes voor V9b (analyse 79). Gebruikt beeld() uit varianten4.py. Alle stappen zijn veelvouden van 8.
import os
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "varianten4.py")).read()
exec(src[:src.index("# V9b, op verzoek")])
H = [("h1", 272, 1048),   # zoals nu
     ("h2", 176, 1048),   # hoog: het gesprek sluit aan op het logo
     ("h3", 368, 1048),   # op de horizon: Pams vraag ligt op de overgang van mist naar groen
     ("h4", 272, 1192),   # de slogan laag, op de ondermarge: meer lucht tussen gesprek en slogan
     ("h5", 368, 1000)]   # alles naar elkaar toe: het gesprek laag, de slogan direct onder het kozijn
body = "".join(beeld(i, False, False, y0=y, slogan=s) for i, y, s in H)
open(os.path.join(HERE, "varianten5.html"), "w").write(f'<!doctype html><html lang="nl"><head><meta charset="utf-8"><title>Hoogtes V9b</title>{FONTS}<style>{CSS}</style></head><body>' + body + "</body></html>")
print("ok")
