# bağ tanığı olmayan pasajlar: pasajın ayetlerini içeren, henüz okunmamış blokların boyları
import csv,sys; sys.path.insert(0,'betik')
import kayit as K
P='''002-108-108-musa 002-122-123-musa 002-135-141-isa 003-003-004-isa 003-039-039-yahya 005-101-102-adsiz 007-175-177-adsiz 009-111-111-musa 009-113-114-ibrahim 017-056-057-isa 018-083-098-zulkarneyn 032-007-007-adem 041-029-029-adem 042-051-051-musa 043-057-065-isa 046-012-012-musa 049-013-013-adem 053-032-032-adem 055-014-014-adem 057-016-016-musa 076-001-002-adem 090-003-003-ibrahim 092-003-003-adem'''.split()
P=[p for p in P]
for p in P:
    s,a,b=map(int,p.split('-')[:3]); o=[]
    for k in K.KY:
        if k=='MK': continue
        for x,y,m,d,h in K.sadeblok(k,s):
            if (x,y)!=(0,0) and not(y<a or x>b): o.append((len(d),k,x,y,'✓' if (k,str(s),str(x)) in K.OKU else ''))
    print(p,' '.join(f'{k}{x}-{y}:{l}{c}' for l,k,x,y,c in sorted(o)[:26]))
