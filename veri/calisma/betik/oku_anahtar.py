import json,sys,csv,collections; sys.path.insert(0,'betik')
import kayit as K
d='/mnt/project-files/sistem/veri/'; rev={v[0]:k for k,v in K.KY.items()}
T=[t for t in csv.DictReader(open(d+'taniklar.veri.csv')) if t['pasaj_id']]
istek=sys.argv[1:]; gor=set()
for pid in istek:
    L=[t for t in T if t['pasaj_id'].startswith(pid) and t['okuma']!='bolum-okundu' and t['katman'] in('bag','sebep')]
    ad=[]
    for t in L:
        k=rev[t['kaynak_id']]; n=K.norm(t['asil_metin'])
        for a,b,m,de,h in K.sadeblok(k,int(pid[:3])):
            i=de.find(n[:40])
            if i>=0: ad.append((len(de),k,a,b,i,i+len(n),de,t)); break
    ad.sort(key=lambda x:x[0]); 
    for z,k,a,b,i,j,de,t in ad[:1]:
        if (k,a) in gor: continue
        gor.add((k,a)); tam=z<=2000
        p=de if tam else de[max(0,i-600):j+500]
        print(f"# {t['tanik_id']} {k} {pid[:3]}:{a}-{b} uz={z} {'TAM' if tam else 'KISMİ'} | {t['turkce'][:120]}\n{p}\n")
