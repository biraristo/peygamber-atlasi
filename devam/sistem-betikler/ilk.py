import sys; sys.path.insert(0,"/root/kopya/araclar"); sys.dont_write_bytecode=True
import sina,sistem
from collections import defaultdict
v=sistem.Veri(); s=sina.Sirala(v)
P=[p for p in v["pasajlar"] if p["anilis"]!="ad-degil"]
for ad,sec in(("adi gecen",lambda p:p["anilis"]=="ad"),("her anlatim",lambda p:True)):
    ys=defaultdict(list)
    for p in P:
        if not sec(p): continue
        for soy,k in s.soy_konumlari(int(p["sure_no"]),int(p["ayet_bas"]),int(p["ayet_son"])).items(): ys[soy].append((round(k,3),p["pasaj_id"]))
    for soy,l in sorted(ys.items()): print(ad,soy,sorted(l)[:9])
print({p["anilis"] for p in v["pasajlar"]})
