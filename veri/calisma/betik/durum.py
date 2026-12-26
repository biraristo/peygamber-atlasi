import csv,collections
D='/mnt/project-files/sistem/veri/'
T=list(csv.DictReader(open(D+'taniklar.veri.csv'))); P=[r['pasaj_id'] for r in csv.DictReader(open(D+'pasajlar.veri.csv'))]
t=collections.defaultdict(list)
for r in T: t[r['pasaj_id']].append(r)
R=list(csv.DictReader(open(D+'rivayetler.veri.csv')))
print('pasaj',len(P),'tanıksız',sum(1 for p in P if not t[p]),
 'bağ+',sum(any(r['katman']=='bag' and r['yon']=='destekler' for r in t[p]) for p in P),
 'bağ(her yön)',sum(any(r['katman']=='bag' for r in t[p]) for p in P),
 'sebep',sum(any(r['katman']=='sebep' for r in t[p]) for p in P),
 'bolum-okundu olan',sum(any(r['okuma']=='bolum-okundu' for r in t[p]) for p in P),
 'yalnız cümle',sum(bool(t[p]) and not any(r['okuma']=='bolum-okundu' for r in t[p]) for p in P))
print(collections.Counter(r['okuma'] for r in T),collections.Counter(r['tarih_celiskisi'] for r in R),collections.Counter(r['siyak_uyumu'] for r in R),collections.Counter(r['sihhat'] for r in R))
