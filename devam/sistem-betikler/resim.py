"""resim.py <peygamber> ... : donem_resmi.sistem.csv içinde o peygamberlerin satırlarını yeniden yazar.
Sınanmış satırlar bağlar tablosundan, arka plan satırları sure_resmi.py dosyasından gelir. Bağlar değişince yeniden çalıştır."""
from yol import *
import csv,sys,importlib,glob
sys.dont_write_bytecode=True
from sure_resmi import NE,SURE,BOLUM
AD=VERI+"donem_resmi.sistem.csv"
rd=lambda f:list(csv.DictReader(open(f,encoding="utf-8",newline="")))
P={p["pasaj_id"]:p for p in rd(VERI+"pasajlar.veri.csv")}
B=rd(VERI+"baglar.sistem.csv"); eski=rd(AD); alan=list(eski[0]); Q=sys.argv[1:]
assert "yusuf" not in Q,"Yûsuf'un satırları yusuf_bag.py içindedir"
IL={"ayakta":"bagli","gosterilemedi":"gosterilemedi","curudu":"curudu"}
yeni={}
def satir(p,h,il,le,al,t=""):
    return dict(pasaj_id=p,kosul_id=h if h[:2]=="KS" else "",olay_id=h if h[:2]=="O-" else "",iliski=il,ne_oluyordu=NE[h],lehte=le,aleyhte=al,taniklar=t)
for b in sorted(B,key=lambda b:list(IL).index(b["sonuc"]) if b["sonuc"] in IL else 9):
    h=b["kosul_id"] or b["olay_id"]; p=b["pasaj_id"]
    if b["duzey"]=="muhatap" or not h or P[p]["peygamber"] not in Q or b["sonuc"] not in IL: continue
    ay=b["sonuc"]=="ayakta"; le=("" if ay else "Öne sürülen: ")+b["iddia"]; al=b["rakip_aciklama"] if ay else b["gerekce"]
    k=(p,h)
    if k in yeni:   # aynı durum için ikinci iddia
        yeni[k]["lehte"]+=" "+le; yeni[k]["aleyhte"]+=" "+al; yeni[k]["taniklar"]=";".join(dict.fromkeys(";".join(x for x in(yeni[k]["taniklar"],b["taniklar"]) if x).split(";")))
    else: yeni[k]=satir(p,h,IL[b["sonuc"]],le,al,b["taniklar"])
bos=[]
for p,r in P.items():
    if r["peygamber"] not in Q: continue
    for h,le,al,*il in SURE.get(int(r["sure_no"]),[])+BOLUM.get(p,[]):
        yeni.setdefault((p,h),satir(p,h,(il+["arka-plan"])[0],le,al,*il[1:]))
    if not any(k[0]==p for k in yeni): bos.append(p)
hepsi=[x for x in eski if P[x["pasaj_id"]]["peygamber"] not in Q]+list(yeni.values())
hepsi.sort(key=lambda x:x["pasaj_id"])
with open(AD,"w",encoding="utf-8",newline="") as f:
    w=csv.DictWriter(f,alan,lineterminator="\n"); w.writeheader(); w.writerows(hepsi)
import collections
print(len(yeni),"satır",dict(collections.Counter((P[k[0]]["peygamber"],v["iliski"]) for k,v in yeni.items())),"boş:",bos)
