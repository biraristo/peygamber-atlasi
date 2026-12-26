import csv,collections
def o(p): return {r["tanik_id"]:r for r in csv.DictReader(open(p,encoding="utf-8",newline=""))}
a=o("/root/yeni/taniklar.veri.csv"); b=o("/root/kopya/veri/taniklar.veri.csv")
bag=list(csv.DictReader(open("/root/kopya/veri/baglar.sistem.csv",encoding="utf-8",newline="")))
kul=collections.defaultdict(set)
for g in bag:
    for f in("taniklar","karsi_taniklar"):
        for t in g[f].split(";"):
            if t: kul[t].add(g["bag_id"])
print("silinen",[k for k in a if k not in b]); print("kullanilan ama yok",[k for k in kul if k not in b and "sistem" not in k])
al=collections.Counter()
for k in a:
    if k in b and a[k]!=b[k]:
        d=[f for f in a[k] if a[k][f]!=b[k][f]]; al[tuple(d)]+=1
        if k in kul: print("DEĞİŞTİ",k,a[k]["pasaj_id"],sorted(kul[k]),{f:(a[k][f][:160],b[k][f][:160]) for f in d if f!="asil_metin"})
print(al)
print("\nYENİ MUSA")
for k in b:
    if k not in a and "musa" in b[k]["pasaj_id"]+b[k]["birim_id"]: r=b[k]; print(k,r["pasaj_id"],r["katman"],r["kaynak_id"],r["yer"],"|",r["turkce"][:300],"|",r["soz_kimin"],r["kok"],r["yon"],r["not"][:120])
print("yeni toplam",len([k for k in b if k not in a]))
