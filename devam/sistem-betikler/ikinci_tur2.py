"""İkinci kontrolün ikinci partisi: güveni en düşük ve en tartışmalı 40 ayrı yer.
  ikinci_tur2.py sec          : 40 bölümü seçer, örneklem dosyasına 66-105 numarayla ekler (ilk 65 satır değişmez)
  ikinci_tur2.py goster 66 75 : bölümlerin kâğıdı. İlk hüküm, güven ve gerekçe gösterilmez; rivayetin zincir bilgisi gösterilir
  ikinci_tur2.py olc          : bu partinin iki turunu karşılaştırır
Seçim rastgele değildir. Uyuşma oranı ilk partininkiyle yan yana konmaz, bütün atlasa genellenmez."""
from yol import *
import csv,sys,glob,zlib,collections
from karsilastir import Y
D=f"{KOK}/devam/"; OR=D+"ikinci-tur-orneklem.csv"; KOD=D+"ikinci-tur-kod.csv"; AD="zayıf-tartışmalı"
rd=lambda f:list(csv.DictReader(open(f,encoding="utf-8",newline="")))
P={p["pasaj_id"]:p for p in rd(VERI+"pasajlar.veri.csv")}; GR=collections.defaultdict(list)
for b in rd(VERI+"baglar.sistem.csv"): GR[b["pasaj_id"]].append(b)
cok=lambda ad,anahtar:{r[anahtar]:r for f in glob.glob(VERI+ad+".*.csv") for r in rd(f)}
# Kodlayanın hükmünü yakın zamanda gördüğü yerler
GORULEN=("028-003-046-musa","028-076-082-musa","012-003-111-yusuf")
def puan(p):
    t=0
    for b in GR[p]:
        zayif,karsi=b["guven"]=="dusuk",bool(b["karsi_taniklar"])
        if b["duzey"] in("donem","olay"): t+=(3*zayif+2*karsi) if b["sonuc"]=="ayakta" else karsi
        else: t+=zayif*karsi+karsi
    return t
def sec():
    o=rd(OR); assert len(o)==65,"örneklem zaten genişletilmiş"
    dolu={Y[x["pasaj_id"]] for x in o}|{Y[p] for p in GORULEN}; s=[]
    for p in sorted(GR,key=lambda p:(-puan(p),zlib.crc32(p.encode()))):
        if Y[p] not in dolu and len(s)<40: dolu.add(Y[p]); s.append(p)
    s.sort()
    with open(OR,"a",encoding="utf-8",newline="") as f: csv.writer(f,lineterminator="\n").writerows([(i,p,AD) for i,p in enumerate(s,66)])
    print(len(s),"bölüm")
def goster(a,z):
    sys.path.insert(0,f"{KOK}/site"); import ortam
    V={(v["chapter"],v["verse"]):v["text"] for v in ortam.meal()}
    T,R,O,K=cok("taniklar","tanik_id"),cok("rivayetler","rivayet_id"),cok("siyer_olaylari","olay_id"),cok("kosullar","kosul_id")
    SY={r["sure_no"]:r["yer"] for r in rd(VERI+"sureler.sistem.csv")}; TR=cok("tarihler","tarih_id")
    for o in rd(OR):
        if not a<=int(o["no"])<=z: continue
        i=o["pasaj_id"]; p=P[i]; s,b,e=(int(p[x]) for x in("sure_no","ayet_bas","ayet_son"))
        print(f"\n### {o['no']} {i} | sure {SY[str(s)]} | {p['sahne']} | {p['cerceve']}")
        n=list(range(b,e+1)); n=n if len(n)<9 else n[:4]+n[-4:]
        for v in n: print("  ",v,V[(s,v)][:200])
        gor=set()
        for x in sorted({x for g in GR[i] for x in (g["taniklar"]+";"+g["karsi_taniklar"]).split(";") if x}):
            x=T[x]; r=R.get(x["kok"]); m=x["kaynak_id"]+"/"+x["katman"]+": "+x["turkce"][:260]
            if m in gor: continue
            gor.add(m); print("  *",x["tanik_id"],m,f"[RİVAYET {x['kok']}: {r['ilk_soyleyen']}; {r['tabaka']}; {r['isnad']}; {r['sihhat']}; {r['tarih_celiskisi']}; {r['not'][:200]}]" if r else {"yazarin-kendi-sozu":""}.get(x["soz_kimin"],"("+x["soz_kimin"]+")"),("| "+x["not"][:160]) if x["not"] else "")
        for g in GR[i]:
            if g["duzey"]=="muhatap": continue
            h=O.get(g["olay_id"]) or K.get(g["kosul_id"]) or {}; t=TR.get(g["tarih_id"],{})
            print("  ?",g["bag_id"],g["duzey"],h.get("ad",""),h.get("en_erken",""),h.get("en_gec",""),"| bölümün tarihi",t.get("en_erken"),t.get("en_gec"),"|",g["iddia"],"|",g["dayanak"])
def olc():
    s={o["pasaj_id"] for o in rd(OR) if o["nasil_secildi"]==AD}; kod=[k for k in rd(KOD) if k["pasaj_id"] in s]
    def kappa(x):
        n=len(x); po=sum(a==b for a,b in x)/n; pe=sum(sum(a==c for a,_ in x)*sum(b==c for _,b in x) for c in {c for y in x for c in y})/n/n
        return f"{po:.2f}",f"{(po-pe)/(1-pe):.2f}" if pe<1 else "-"
    muh=[k for k in kod if k["tur"]=="muhatap"]; print("bölüm",len(s),"kodlanan",len(muh))
    for m in("peygamber","karsi-cikanlar","muminler","ehl-i-kitap"): print(m,*kappa([(m in k["ilk"].split("+") or "birden-cok" in k["ilk"],m in k["kod"].split("+")) for k in muh]))
    o=[(k["ilk"],k["kod"]) for k in kod if k["tur"]!="muhatap"]; print("dönem-olay",len(o),*kappa(o),dict(collections.Counter(o)))
    print("farklı bölüm",len({k["pasaj_id"] for k in kod if k["ilk"]!=k["kod"]}))
if __name__=="__main__":
    k=sys.argv[1]
    if k=="sec": sec()
    elif k=="goster": goster(int(sys.argv[2]),int(sys.argv[3]))
    elif k=="olc": olc()
