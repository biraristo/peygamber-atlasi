"""ara.py 3:96 mevsuat,vahidi 'regex' [çevre] : bir ayetin tefsirinde regex çevresini gösterir"""
from yol import *
import json,re,sys
src=open(f"{IS}/tam.py",encoding="utf-8").read().split("s,r=sys.argv")[0]; exec(src)
W=int(sys.argv[4]) if len(sys.argv)>4 else 350
for sr in sys.argv[1].split(";"):
    s,r=sr.split(":"); a,b=(r.split("-")+[r])[:2]
    for k in (sys.argv[2].split(",") if sys.argv[2]!="hepsi" else KS):
        g=set()
        for v in range(int(a),int(b)+1):
            try: t=hz(json.load(open(f"{H}{KS[k]}-{s}-{v}.json")).get("text") or "")
            except FileNotFoundError: print("yok",s,v); continue
            son=-1
            for m in re.finditer(sys.argv[3],t):
                if m.start()<son: continue
                q=t[max(0,m.start()-W//2):m.start()+W]; son=m.start()+W
                if q[60:120] in g: continue
                g.add(q[60:120]); print(f"[{s}:{v} {k}] …{q}…")
