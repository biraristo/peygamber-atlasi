import csv,sys,json,collections; sys.path.insert(0,'betik')
import kayit as K
d='/mnt/project-files/sistem/veri/'
P=list(csv.DictReader(open(d+'pasajlar.veri.csv'))); T=list(csv.DictReader(open(d+'taniklar.veri.csv')))
tan={t['pasaj_id'] for t in T}
g=collections.OrderedDict()
for p in P:
    if p['pasaj_id'] in tan: continue
    g.setdefault((int(p['sure_no']),int(p['ayet_bas']),int(p['ayet_son'])),[]).append(p['peygamber'])
kits=list(K.KY)
for (s,a,b),v in g.items():
    o=[]
    for k in kits:
        n=sum(len(x[3]) for x in K.sadeblok(k,s) if x[0]<=b and x[1]>=a)
        o.append(f'{k}{n}')
    print(f'{s}:{a}-{b}',','.join(v),'|',' '.join(o))
print(len(g))
