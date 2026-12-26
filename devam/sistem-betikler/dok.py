"""Bir peygamberin pasajlarını, tanıklarını, tarihlerini döker. kullanım: dok.py ibrahim [baş son]"""
from yol import *
import csv,sys,glob,re,collections as C
V=VERI
R=lambda f:list(csv.DictReader(open(f,encoding="utf-8",newline="")))
pe=sys.argv[1]; a=int(sys.argv[2]) if len(sys.argv)>2 else 0; b=int(sys.argv[3]) if len(sys.argv)>3 else 999
P=[p for p in R(V+"pasajlar.veri.csv") if p["peygamber"]==pe]
T=C.defaultdict(list)
for f in sorted(glob.glob(V+"taniklar.*.csv")):
    for t in R(f): T[t["pasaj_id"]].append(t)
TR=C.defaultdict(list)
for f in glob.glob(V+"tarihler.*.csv"):
    for t in R(f): TR[t["birim_id"]].append(t)
RV={}
for f in glob.glob(V+"rivayetler.*.csv"):
    for t in R(f): RV[t["rivayet_id"]]=t
A=C.defaultdict(lambda:C.Counter())
for r in R(V+"aramalar.veri.csv"): A[r["pasaj_id"]][(r["katman"],r["sonuc"])]+=1
seen=set()
for n,p in enumerate(P):
    if not a<=n<b: continue
    print(f"\n#### {n} {p['pasaj_id']} [{p['anilis']}/{p['hacim']}] {p['sahne']}\n  ÇERÇEVE: {p['cerceve']}\n  NOT: {p['not']}")
    print("  TARİH:"," | ".join(f"{t['tarih_id']} {t['durum']} {t['en_erken']}-{t['en_gec']} {t['guven']}" for t in TR[p["birim_id"]]), " BİRİM",p["birim_id"])
    print("  ARAMA:",dict(("%s:%s"%k,v) for k,v in A[p["pasaj_id"]].items()))
    for t in T[p["pasaj_id"]]:
        print(f"  - {t['tanik_id']} [{t['katman']}] {t['kaynak_id']} {t['yer']} | {t['turkce']} | {t['soz_kimin']} kök={t['kok']} {t['yon']} {t['okuma']} | {t['not']}")
        k=t["kok"]
        if k in RV and k not in seen:
            seen.add(k); r=RV[k]; print(f"      >> {k}: {r['ozet']} | {r['ilk_soyleyen']} {r['tabaka']} isnad={r['isnad']} sıhhat={r['sihhat']} {r['hukmu_veren']} {r['kalip']} siyak={r['siyak_uyumu']} çel={r['tarih_celiskisi']} | {r['not']}")
