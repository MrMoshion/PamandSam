s=open('sjabloon.html').read()
for k in ['muur','bloem','caren','keuze','relatie','werk']:
    s=s.replace('__%s__'%k.upper(),open('img/%s.b64'%k).read().strip())
import json; s=s.replace('__ENJSON__',json.dumps(json.load(open('en.json',encoding='utf-8')),ensure_ascii=False))
import re; assert not re.search(r'__[A-Z]+__',s), [l for l in s.split('\n') if '__' in l][:3]
open('index.html','w').write(s); print(len(s))
