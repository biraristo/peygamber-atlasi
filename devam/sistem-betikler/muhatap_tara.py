"""Bir muhatabı açıkça anan tanığı olup o muhatap için bağı bulunmayan bölümleri listeler. İkinci turda bulunan eksik türü için yazıldı."""
from yol import *
import csv,re,glob,collections
rd=lambda f:list(csv.DictReader(open(f,encoding="utf-8",newline="")))
G=collections.defaultdict(set)
for b in rd(VERI+"baglar.sistem.csv"):
    if b["duzey"]=="muhatap": G[b["pasaj_id"]]|={"peygamber","karsi-cikanlar","muminler","ehl-i-kitap","munafiklar"} if b["muhatap"]=="birden-cok" else {b["muhatap"]}
R={"peygamber":r"teselli|avut|yüre[ğk]|Peygamber.[ei]|[Ee]lçi(si|y)|sabır|sabre","karsi-cikanlar":r"Kureyş|[Mm]üşrik|Mekke|[İi]nkârcı|Arap","muminler":r"[Mm]ümin|Müslüman|[İi]nanan|ona uyan|ümmet","ehl-i-kitap":r"Yahudi|H[ıi]ristiyan|[Kk]itap ehli|Ehl-i kita|İsrâiloğulları","munafiklar":r"[Mm]ünafık|ikiyüzlü"}
n=collections.Counter()
T=[t for f in sorted(glob.glob(VERI+"taniklar.*.csv")) for t in rd(f) if t["pasaj_id"] and t["katman"]=="bag" and t["yon"]!="karsi" and t["soz_kimin"]!="rivayet"]
for m,r in R.items():
    for t in T:
        if m not in G[t["pasaj_id"]] and re.search(r,t["turkce"]): n[m]+=1; print(m[:4],t["pasaj_id"],t["tanik_id"],t["kaynak_id"].split("-")[0],"|",t["turkce"][:230])
print(n)
