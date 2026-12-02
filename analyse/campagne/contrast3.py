import json,sys
from PIL import Image
def L(c):
    c=[x/255 for x in c]; c=[x/12.92 if x<=0.03928 else ((x+0.055)/1.055)**2.4 for x in c]; return 0.2126*c[0]+0.7152*c[1]+0.0722*c[2]
for v in sys.argv[1:]:
    im=Image.open(f'bg-{v}.png').convert('RGB'); px=im.load(); res=[]
    for b in json.load(open(f'boxes-{v}.json')):
        if b.get('vlak'): res.append('vlak'); continue
        t=L((0xF7,0xF7,0xF4)) if b.get('licht') else L((0x22,0x23,0x21)); worst=99
        for x in range(max(0,int(b['l'])),min(1079,int(b['l']+b['w'])),3):
            for y in range(max(0,int(b['t'])),min(1349,int(b['t']+b['h'])),3):
                l=L(px[x,y]); worst=min(worst,(max(l,t)+.05)/(min(l,t)+.05))
        res.append(f"{worst:.1f}")
    print(v,'contrast:',', '.join(res))
