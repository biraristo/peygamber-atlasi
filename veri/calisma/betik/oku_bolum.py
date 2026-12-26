import json,sys,csv; sys.path.insert(0,'betik')
import kayit as K
azami=int(sys.argv[1]); parca=int(sys.argv[2]); sinir=27500; BIT={int(x) for x in sys.argv[3:]}
G=json.load(open('cikti/okunacak.json')); T={t['tanik_id']:t for t in csv.DictReader(open('/mnt/project-files/sistem/veri/taniklar.veri.csv'))}
o=[];top=0;pp=[[]]
for n,(k,v) in enumerate(G):
    if v[0][2]>azami or n in BIT: continue
    a,b,m,d,h=K.sadeblok(k[0],k[1])[k[2]]
    t=T[v[0][0]]
    s=f"#{n} {k[0]} {k[1]}:{a}-{b} [{' '.join(sorted({x[1][8:] for x in v}))}] {t['turkce'][:110]}\n{d}\n"
    if top+len(s)>sinir: pp.append([]); top=0
    pp[-1].append(s); top+=len(s)
print('parça',parca,'/',len(pp)); print(''.join(pp[parca-1]))
