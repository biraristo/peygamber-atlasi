# okunan bölümde hâlihazırda kayıtlı tanıklar + pasajdaki rivayet kökleri
import json,sys,csv,collections; sys.path.insert(0,'betik')
import kayit as K
G=json.load(open('cikti/okunacak2.json')); i,j=map(int,sys.argv[1:3])
T=list(csv.DictReader(open('/mnt/project-files/sistem/veri/taniklar.veri.csv'))); rev={v[0]:k for k,v in K.KY.items()}
for n,(k,v) in enumerate(G[i:j],i):
    d=next(d for x,y,m,d,h in K.sadeblok(k[0],k[1]) if x==k[2])
    print(f'#{n} {k[0]} {k[1]}:{k[2]}')
    for p in v:
        L=[t for t in T if t['pasaj_id']==p]
        ic=[t for t in L if rev[t['kaynak_id']]==k[0] and K.norm(t['asil_metin'])[:30] in d]
        print('  ',p[4:],'|içinde:',' ; '.join(t['katman'][0]+':'+t['turkce'][:70] for t in ic),'|dışında:',' '.join(rev[t['kaynak_id']]+t['katman'][0]+(t['kok'][-4:] if t['kok']!='kendi' else '') for t in L if t not in ic))
