import csv,sys,json,collections; sys.path.insert(0,'betik')
import kayit as K
D='/mnt/project-files/sistem/veri/'
T=list(csv.DictReader(open(D+'taniklar.veri.csv'))); P={r['pasaj_id']:r for r in csv.DictReader(open(D+'pasajlar.veri.csv'))}
rev={v[0]:k for k,v in K.KY.items()}
t=collections.defaultdict(list)
for r in T: t[r['pasaj_id']].append(r)
g=collections.OrderedDict(); yok=[]
for p in P:
    L=t[p]
    if not L: continue
    bp=[r for r in L if r['katman']=='bag' and r['yon']=='destekler']
    if (bp and not any(r['okuma']=='bolum-okundu' for r in bp)): hed=bp
    elif not any(r['okuma']=='bolum-okundu' for r in L): hed=L
    else: continue
    c=[]
    for r in hed:
        k=rev[r['kaynak_id']]; s=int(p[:3]); q=K.norm(r['asil_metin'])
        for x,y,m,d,h in K.sadeblok(k,s):
            if q[:40] in d and q[-30:] in d: c.append((len(d),k,s,x,y))
    if not c: yok.append(p); continue
    z=min(c); g.setdefault(z[1:],[z[0],[]])[1].append(p)
json.dump([[list(k),v[1]] for k,v in g.items()],open('cikti/okunacak4.json','w'))
for i,(k,v) in enumerate(g.items()): print(i,k,v[0],v[1])
print('yok',yok)
