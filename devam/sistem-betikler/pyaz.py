"""pyaz.py <veri klasörü> <peygamber> : o peygamberin bağlarını, tanıklarını, rivayetlerini ve olaylarını yazar. Ötekilere dokunmaz."""
from yol import *
import csv,sys,importlib
sys.dont_write_bytecode=True; V,Q=sys.argv[1:3]; KQ=Q.split("-")[0]; G_="2026-12-26"
from pt import tanik,tan
m=importlib.import_module(Q+"_bag"); L=importlib.import_module(Q+"_tanik").L
def oku(ad):
    with open(f"{V}/{ad}",encoding="utf-8",newline="") as f: r=csv.DictReader(f); return r.fieldnames,list(r)
def yaz(ad,s,rows):
    with open(f"{V}/{ad}","w",encoding="utf-8",newline="") as f:
        w=csv.DictWriter(f,s,lineterminator="\n"); w.writeheader(); w.writerows(rows)
def ekle(ad,an,yeni):
    s,r=oku(ad); k={y[an] for y in yeni}
    for y in yeni: assert set(y)<=set(s),(ad,set(y)-set(s))
    yaz(ad,s,[x for x in r if x[an] not in k]+[{**dict.fromkeys(s,""),**y} for y in yeni])
ekle("kaynaklar.sistem.csv","kaynak_id",getattr(m,"KY",[])); ekle("kosullar.sistem.csv","kosul_id",getattr(m,"KO",[])); ekle("siyer_olaylari.sistem.csv","olay_id",m.OL); ekle("rivayetler.sistem.csv","rivayet_id",m.RV); ekle("taniklar.sistem.csv","tanik_id",tanik(L)); ekle("tarihler.sistem.csv","tarih_id",getattr(m,"TR",[]))
s,r=oku("baglar.sistem.csv"); z=[]
for p,a,mu,day,gv,so,t,k,idd,ger,yo in m.MU: z.append((p,0,a,dict(duzey="muhatap",muhatap=mu,iddia=idd,dayanak=day,taniklar=tan(t),karsi_taniklar=tan(k),sonuc=so,guven=gv,gerekce=ger,yanlis_olur=yo)))
for d in m.DO: z.append((d["p"],1,d["r"],dict(duzey=d["d"],muhatap=d["m"],iddia=d["id"],dayanak=d["day"],taniklar=tan(d["t"]),karsi_taniklar=tan(d["k"]),tarih_id=d["tr"],kosul_id=d["h"] if d["h"][:2]=="KS" else "",olay_id=d["h"] if d["h"][:2]=="O-" else "",baska_donemler=d["bd"],ayirt_edici_oge=d["ae"],yanlis_olur=d["yo"],rakip_aciklama=d["ra"],on_kayit=G_ if d["s"]=="ayakta" else "",sonuc=d["s"],guven=d["g"],gerekce=d["ger"])))
z.sort(key=lambda q:(q[0],q[1])); yeni=[]
for n,(p,_,a,d) in enumerate(z,1):
    b=dict.fromkeys(s,""); b.update(bag_id=f"BG-{KQ}-{n:04d}",pasaj_id=f"{p}-{Q}",**d)
    if a!="-": b["ayet_bas"],b["ayet_son"]=a.split("-")
    assert b["gerekce"],(p,d["iddia"]); yeni.append(b)
yaz("baglar.sistem.csv",s,[x for x in r if not x["bag_id"].startswith(f"BG-{KQ}-")]+yeni); print(Q,len(yeni),"bağ",len(L),"tanık")
_,ps=oku("pasajlar.veri.csv"); eks=[x["pasaj_id"] for x in ps if x["peygamber"]==Q and x["pasaj_id"] not in {y["pasaj_id"] for y in yeni}]; print("bağsız pasaj:",eks)
DR=getattr(m,"DR",[])  # dönem resmi: o sırada neler oluyordu
if DR:
    import json,os
    ad="donem_resmi.sistem.csv"; su=[c["ad"] for t in json.load(open(f"{KOK}/sistem/sema/sema.json",encoding="utf-8"))["tablolar"] if t["tablo"]=="donem_resmi" for c in t["sutunlar"]]
    eski=oku(ad)[1] if os.path.exists(f"{V}/{ad}") else []
    yaz(ad,su,sorted([x for x in eski if not x["pasaj_id"].endswith("-"+Q)]+[{**x,"taniklar":tan(x["taniklar"])} for x in DR],key=lambda x:x["pasaj_id"])); print("dönem resmi",len(DR),"satır")
