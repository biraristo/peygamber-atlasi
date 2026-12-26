"""İkinci kodlama turu.
  ikinci_tur.py sec            : örneklemi seçer (sabit tohum), devam/ikinci-tur-orneklem.csv yazar
  ikinci_tur.py goster 1 15    : 1-15. bölümlerin kâğıdı. İlk turun sonucu, güveni ve gerekçesi gösterilmez.
  ikinci_tur.py olc            : devam/ikinci-tur-kod.csv ile ilk turu karşılaştırır"""
from yol import *
import csv,sys,json,glob,random,os,collections
K=os.path.join(os.path.dirname(os.path.abspath(__file__)),".."); OR=K+"/ikinci-tur-orneklem.csv"; KOD=K+"/ikinci-tur-kod.csv"
rd=lambda f:list(csv.DictReader(open(f,encoding="utf-8",newline="")))
P={p["pasaj_id"]:p for p in rd(VERI+"pasajlar.veri.csv")}; B=rd(VERI+"baglar.sistem.csv")
GR=collections.defaultdict(list)
for b in B: GR[b["pasaj_id"]].append(b)
M=["peygamber","karsi-cikanlar","muminler","ehl-i-kitap","munafiklar"]
if sys.argv[1]=="sec":
    from ek_liste import GORULEN   # kodlayanın sonucunu yakın zamanda gördüğü bölümler
    r=random.Random(20261226); hav=sorted(p for p in GR if p not in GORULEN)
    a=r.sample(hav,45); ol=[p for p in hav if p not in a and any(b["duzey"]!="muhatap" for b in GR[p])]
    s=[(p,"rastgele") for p in a]+[(p,"dönem-olay eki") for p in r.sample(ol,20)]
    with open(OR,"w",encoding="utf-8",newline="") as f: w=csv.writer(f,lineterminator="\n"); w.writerow(["no","pasaj_id","nasil_secildi"]); w.writerows([(i,*x) for i,x in enumerate(s,1)])
    print(len(hav),"bölümden",len(s))
if sys.argv[1]=="goster":
    q=json.load(open(HAM+"/meal/package/dist/quran_tr.json")); V={(s['id'],v['id']):v['translation'] for s in q for v in s['verses']}
    T={t["tanik_id"]:t for f in glob.glob(VERI+"taniklar.*.csv") for t in rd(f)}
    for o in rd(OR):
        if not int(sys.argv[2])<=int(o["no"])<=int(sys.argv[3]): continue
        p=P[o["pasaj_id"]]; s,a,z=(int(p[x]) for x in("sure_no","ayet_bas","ayet_son"))
        print(f"\n### {o['no']} {o['pasaj_id']}"); n=list(range(a-2,z+3)); n=n if len(n)<13 else n[:5]+n[-5:]
        on=""
        for i in n:
            if V.get((s,i),on)!=on: on=V[(s,i)]; print(("  " if a<=i<=z else " ~"),i,V[(s,i)][:170])
        t=sorted({x for b in GR[o["pasaj_id"]] for x in (b["taniklar"]+";"+b["karsi_taniklar"]).split(";") if x})
        gor=set()
        for x in t:
            x=T[x]; m=x["kaynak_id"]+" / "+x["katman"]+" / "+x["turkce"][:190]
            if m not in gor: gor.add(m); print("  *",m,{"yazarin-kendi-sozu":"","rivayet":"(rivayet)"}.get(x["soz_kimin"],"(aktarım)"))
        for b in GR[o["pasaj_id"]]:
            if b["duzey"]!="muhatap": print("  ?",b["bag_id"],b["kosul_id"] or b["olay_id"],"|",b["iddia"],"|",b["dayanak"])
if sys.argv[1]=="olc":   # ilk turun hükmü kod dosyasındaki "ilk" sütununda donduruldu; bağlar sonradan düzeltildi
    from karsilastir import Y
    kod=rd(KOD); S={o["pasaj_id"]:o["nasil_secildi"] for o in rd(OR)}
    def kappa(x):
        n=len(x); po=sum(a==b for a,b in x)/n; pe=sum(sum(a==c for a,_ in x)*sum(b==c for _,b in x) for c in {c for y in x for c in y})/n/n
        return f"{po:.2f}",f"{(po-pe)/(1-pe):.2f}" if pe<1 else "-"
    for ad,tek in(("bölüm",0),("ayrı yer",1)):   # aynı ayetler birkaç peygamberde durur, ikinci ölçü yalnız ilkini sayar
        gor=set(); muh=[]
        for k in kod:
            if k["tur"]!="muhatap" or S[k["pasaj_id"]]!="rastgele" or (tek and Y[k["pasaj_id"]] in gor): continue
            gor.add(Y[k["pasaj_id"]]); muh.append(k)
        for m in M:
            x=[(m in k["ilk"].split("+") or "birden-cok" in k["ilk"],m in k["kod"].split("+")) for k in muh]
            print(ad,len(x),m,"ilk",sum(a for a,_ in x),"ikinci",sum(b for _,b in x),"uyuşma, kappa",*kappa(x))
    o=[(k["ilk"],k["kod"]) for k in kod if k["tur"]!="muhatap"]; print("dönem-olay",len(o),*kappa(o),dict(collections.Counter(o)))
    B2={b["bag_id"]:b for b in B}; gor=set(); o=[]
    for k in kod:
        if k["tur"]=="muhatap": continue
        a=(Y[k["pasaj_id"]],B2[k["kod_id"]]["kosul_id"] or B2[k["kod_id"]]["olay_id"] or k["kod_id"])
        if a not in gor: gor.add(a); o.append((k["ilk"],k["kod"]))
    print("dönem-olay, ayrı iddia",len(o),*kappa(o))
    for k in kod:
        if k["karar"]: print(k["kod_id"] or k["pasaj_id"],"|",k["ilk"],"|",k["kod"],"|",k["karar"])
