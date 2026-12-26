"""meal.py <harf sınırı> 2:142 17:73-76 ... : Diyanet meali. Metin: ham-metin/meal içinde `npm pack quran-json`, sonra tar xzf."""
from yol import *
import json,sys
q=json.load(open(HAM+"/meal/package/dist/quran_tr.json"))
T={(s['id'],v['id']):v['translation'] for s in q for v in s['verses']}
n=int(sys.argv[1])
for a in sys.argv[2:]:
    s,r=a.split(":"); b,e=(r.split("-")+[r])[:2]
    for i in range(int(b),int(e)+1): print(s,i,T[(int(s),i)][:n])
