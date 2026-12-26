# bağ tanığı yalnız cümle okumasına dayanan bölümler: bağın geçtiği en kısa blokları seç
import csv,json,collections,sys
sys.path.insert(0,'/home/user/w/betik'); sys.argv=['x']
import importlib.util
sp=importlib.util.spec_from_file_location('k','/home/user/w/betik/kayit.py'); 
src=open('/home/user/w/betik/kayit.py').read()
import re
D='/mnt/project-files/sistem/veri/'
T=list(csv.DictReader(open(D+'taniklar.veri.csv')))
print(list(T[0].keys()))
t=collections.defaultdict(list)
for r in T: t[r['pasaj_id']].append(r)
P=[r['pasaj_id'] for r in csv.DictReader(open(D+'pasajlar.veri.csv'))]
a=[p for p in P if any(r['katman']=='bag' and r['yon']=='destekler' for r in t[p]) and not any(r['katman']=='bag' and r['yon']=='destekler' and r['okuma']=='bolum-okundu' for r in t[p])]
b=[p for p in P if t[p] and not any(r['okuma']=='bolum-okundu' for r in t[p])]
c=[p for p in P if t[p] and not any(r['katman']=='bag' for r in t[p])]
print('bağ+ ama yalnız cümle',len(a)); print(a)
print('yalnız cümle',b)
print('bağ tanığı hiç yok',len(c),c)
