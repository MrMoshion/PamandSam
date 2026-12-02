# X2 (linkerlijn 240) met het logo en het gesprek 32 lager (analyse 79). De slogan blijft op 1048.
import os
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "varianten4.py")).read()
exec(src[:src.index("# V9b, op verzoek")])
body = beeld("x2b", False, False, y0=208, slogan=1048, X=240, logoY=128)
open(os.path.join(HERE, "varianten7.html"), "w").write(f'<!doctype html><html lang="nl"><head><meta charset="utf-8"><title>X2 lager</title>{FONTS}<style>{CSS}</style></head><body>' + body + "</body></html>")
print("ok")
