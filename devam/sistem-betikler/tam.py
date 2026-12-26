"""Bir ayet aralığının tefsirini baştan sona yazar. tam.py 2:258-258 asur,bikai [enfazla]  — boyut için: tam.py 2:258-258 boyut"""
import json,re,sys,os
sys.path.insert(0,"/root/is"); from indir_ed import ED
H="/root/ham/tum/"
hz=lambda t:re.sub(r"\s+"," ",re.sub("[\u064b-\u065f\u06d6-\u06ed\u0640\u0670]","",re.sub("<[^>]+>"," ",t))).strip()
KS=dict(asur=ED[0],bikai=ED[1],razi=ED[2],hayyan=ED[3],atiyye=ED[4],taberi=ED[5],semer=ED[6],vahidi=ED[7],sevkani=ED[8],kasimi=ED[9],zemah=ED[10],alusi=ED[11],ebus=ED[12],kurtubi=ED[13],mevsuat=ED[14],durr=ED[15],kesir=ED[16],maverdi=ED[17],cevzi=ED[18],begavi=ED[19],sinkiti=ED[20])
s,r=sys.argv[1].split(":"); a,b=(r.split("-")+[r])[:2]; mx=int(sys.argv[3]) if len(sys.argv)>3 else 10**9
if sys.argv[2]=="boyut":
    print(sys.argv[1],{k:sum(len(x) for x in {hz(json.load(open(f"{H}{e}-{s}-{v}.json")).get("text") or "") for v in range(int(a),int(b)+1)}) for k,e in KS.items()}); sys.exit()
for k in sys.argv[2].split(","):
    g=set()
    for v in range(int(a),int(b)+1):
        t=hz(json.load(open(f"{H}{KS[k]}-{s}-{v}.json")).get("text") or "")
        t=re.sub(r"﴿[^﴾]{60,}﴾",lambda m:m.group(0)[:40]+"…﴾",t); t=re.sub(r"\(p-[٠-٩]+\)|صفحة [٠-٩0-9]+","",t)
        if not t or t[:200] in g: continue
        g.add(t[:200]); print(f"\n=== {k} {s}:{v} [{len(t)}] {t[:mx]}")
