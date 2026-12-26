import csv,collections
C=collections.Counter
import sys; b=[r for r in csv.DictReader(open("/root/kopya/veri/baglar.sistem.csv",encoding="utf-8",newline="")) if len(sys.argv)<2 or r["pasaj_id"].endswith("-"+sys.argv[1])]
sn={r["sure_no"] if "sure_no" in r else r["sure"]:r for r in csv.DictReader(open("/root/kopya/veri/sureler.sistem.csv",encoding="utf-8",newline=""))}
print(list(next(iter(sn.values())).items())[:8])
yer={int(k):(v.get("donem") or v.get("yer") or v.get("nuzul_yeri")) for k,v in sn.items()}
f=lambda r:yer[int(r["pasaj_id"][:3])]
print("toplam",len(b),"pasaj",len({r["pasaj_id"] for r in b}))
m=[r for r in b if r["duzey"]=="muhatap"]; d=[r for r in b if r["duzey"]!="muhatap"]
print("muhatap",len(m),C(r["sonuc"] for r in m),C(r["guven"] for r in m if r["sonuc"]=="ayakta"))
ay=[r for r in m if r["sonuc"]=="ayakta"]; ps={r["pasaj_id"] for r in ay}; print("ayakta muhatap pasaj",len(ps),C(f(r) for r in {r["pasaj_id"]:r for r in ay}.values()))
sira={"yuksek":3,"orta":2,"dusuk":1}; en={}
for r in ay: en[r["pasaj_id"]]=max(en.get(r["pasaj_id"],0),sira[r["guven"]])
print("pasajın en güçlü bağı",C(en.values())); acik={r["pasaj_id"] for r in ay if r["guven"]=="yuksek"}
print("yüksek yer",C(yer[int(p[:3])] for p in acik), "tümü",C(yer[int(p[:3])] for p in {r['pasaj_id'] for r in b}))
print("en güçlüsü düşük",[p for p in en if en[p]==1])
for y in set(yer.values()): print(y,C(q for _,q in {(r["pasaj_id"],r["muhatap"]) for r in ay if f(r)==y}).most_common())
print("dönem/olay",len(d),C(r["sonuc"] for r in d),C((f(r),r["sonuc"]) for r in d),C((r["duzey"],r["sonuc"]) for r in d))
for r in d:
    if r["sonuc"]=="ayakta": print(r["bag_id"],r["pasaj_id"],r["duzey"],r["kosul_id"] or r["olay_id"],r["guven"],f(r))
print([ (r["pasaj_id"],r["kosul_id"] or r["olay_id"]) for r in d if r["sonuc"]=="curudu"])
tes=[r for r in m if r["muhatap"]=="peygamber" and r["sonuc"]=="ayakta"]; print("peygambere",len(tes),C((r["dayanak"],r["guven"]) for r in tes),len({r["pasaj_id"] for r in tes}))
