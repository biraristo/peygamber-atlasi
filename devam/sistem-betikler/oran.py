import csv
from collections import Counter,defaultdict
V="/mnt/project-files/sistem/veri/"
MED={2,3,4,5,8,9,22,24,33,47,48,49,57,58,59,60,61,62,63,64,65,66,98,110}
E={m["motif_id"]:m["eksen"] for m in csv.DictReader(open(V+"motifler.sistem.csv"))}
P={p["pasaj_id"]:p for p in csv.DictReader(open(V+"pasajlar.veri.csv"))}
A=defaultdict(set)
for a in csv.DictReader(open(V+"ayet_motifleri.sistem.csv")): A[(a["pasaj_id"],a["ayet"])].add(E[a["motif_id"]])
for ad,sec in (("bütün pasajlar",lambda p:True),("yalnız adı/kendisi anılanlar",lambda p:p["anilis"]!="yalniz-kavmi-ya-da-hasmi")):
    n=Counter();c=defaultdict(Counter)
    for k,p in P.items():
        if p["peygamber"]=="musa" and sec(p): n[int(p["sure_no"]) in MED]+=int(p["ayet_son"])-int(p["ayet_bas"])+1
    for (k,a),e in A.items():
        if sec(P[k]):
            for x in e: c[int(P[k]["sure_no"]) in MED][x]+=1
    print(ad,"ayet: Mekke",n[False],"Medine",n[True])
    for x in sorted(set(E.values())): print(f"   {x:16} Mekke {c[False][x]:4} (%{100*c[False][x]/n[False]:.0f})  Medine {c[True][x]:4} (%{100*c[True][x]/n[True]:.0f})")
