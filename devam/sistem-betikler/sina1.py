import json,os,re,sys
from collections import Counter,defaultdict
q=json.load(open(os.path.expanduser("~/ham/npm/x/package/dist/quran.json")))
def sade(t):
    t=t.replace("ٱ","ا").replace("ٰ","ا")
    t=re.sub(r"[\u0610-\u061a\u064b-\u065f\u06d6-\u06ed\u0640]","",t)
    return re.sub("[أإآ]","ا",t)
print(q[1]["verses"][50]["text"])
T={(s["id"],v["id"]):sade(v["text"]) for s in q for v in s["verses"]}
print(T[(2,51)],"|",T[(87,19)],"|",T[(19,51)])
MED=[2,3,4,5,8,9,22,24,33,47,48,49,57,58,59,60,61,62,63,64,65,66,98,110]  # yaygın liste (13, 55, 76, 99 tartışmalı; dışarıda)
kel=lambda t:t.split()
def say(d):
    r=re.compile(d); c=Counter(); 
    for (s,a),t in T.items():
        for w in kel(t):
            if r.fullmatch(w): c[(s,a)]+=1
    return c
top=Counter(); 
for (s,a),t in T.items(): top[s in MED]+=len(kel(t))
print("kelime mekki/medeni",top)
for ad,d in {"Musa":r"[وفبلك]*ي?ا?موس[يىا]+","Firavun":r"[وفبلك]*ي?ا?فرعون","İsrail":r"اسرا[ءئ]*[يا]*ل","Harun":r"[وفبلك]*ي?ا?ه?ا?هارون","Yahud/ehl":r"(ال|وال)?يهودي?ا?|اليهود|هادوا"}.items():
    c=say(d); sur=sorted({s for s,a in c})
    m=sum(n for (s,a),n in c.items() if s in MED); k=sum(c.values())-m
    print(ad,"toplam",sum(c.values()),"sure",len(sur),"mekki",k,"medeni",m,"| 1000 kelimede mekki %.2f medeni %.2f"%(1000*k/top[False],1000*m/top[True]))
    if ad in("Musa","Firavun"): print("  sureler",sur, "medeni:",{s:sum(n for (x,a),n in c.items() if x==s) for s in sur if s in MED})
