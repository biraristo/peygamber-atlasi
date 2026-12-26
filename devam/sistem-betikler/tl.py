"""tl.py <peygamber> [baş son] : tanıkların kısa listesi (pasaj sırasıyla)"""
from yol import *
import csv,sys,glob
V=VERI; q=sys.argv[1]
T=[]
for f in sorted(glob.glob(V+"taniklar.*.csv")): T+=list(csv.DictReader(open(f,encoding="utf-8",newline="")))
P=[p for p in csv.DictReader(open(V+"pasajlar.veri.csv",encoding="utf-8",newline="")) if p["peygamber"]==q]
a,b=(int(x) for x in sys.argv[2:4]) if len(sys.argv)>3 else (0,999)
kis=lambda i:i.replace("T-kissa-","").replace("T-okuma-","o").replace("T-sistem-","s").replace("T-musa-","m")
for p in P[a:b]:
    print("##",p["pasaj_id"])
    for t in T:
        if t["pasaj_id"]==p["pasaj_id"]: print("  ",kis(t["tanik_id"]),t["katman"],t["kaynak_id"],t["yer"],"|",t["soz_kimin"],t["yon"],t["kok"],"|",t["turkce"][:170])
