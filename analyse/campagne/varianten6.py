# H2 (gesprek vanaf 176, slogan 1048) met de linkerlijn verder naar rechts (analyse 79). Stappen van 8.
import os
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "varianten4.py")).read()
exec(src[:src.index("# V9b, op verzoek")])
X = [("x1", 192, None),   # iets naar rechts: 192
     ("x2", 240, None),   # verder: 240
     ("x3", 288, None),   # nog verder: 288
     ("x4", 240, 144),    # twee lijnen: het logo op de marge (144), het gesprek en de slogan ingesprongen (240)
     ("x5", 360, None)]   # op een derde van de breedte (1080 / 3)
body = "".join(beeld(i, False, False, y0=176, slogan=1048, X=x, logoX=l) for i, x, l in X)
open(os.path.join(HERE, "varianten6.html"), "w").write(f'<!doctype html><html lang="nl"><head><meta charset="utf-8"><title>H2 naar rechts</title>{FONTS}<style>{CSS}</style></head><body>' + body + "</body></html>")
print("ok")
