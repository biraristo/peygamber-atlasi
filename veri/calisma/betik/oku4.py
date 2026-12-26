import json,sys; sys.path.insert(0,'betik')
import kayit as K
G=json.load(open('cikti/okunacak4.json')); I=list(map(int,sys.argv[1:]))
for n,(k,v) in [(q,G[q]) for q in I]:
    d=next(d for x,y,m,d,h in K.sadeblok(k[0],k[1]) if x==k[2])
    print(f"#{n} {k[0]} {k[1]}:{k[2]}-{k[3]} [{' '.join(x[4:] for x in v)}]\n{d}")
