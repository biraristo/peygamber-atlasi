# bolum-okundu işaretli tanıklardan metin bölümü okundu.txt'de olmayanlar
import sys,csv,re,os
sys.path.insert(0,'/home/user/w/betik')
import kayit as K
from collections import defaultdict,Counter
ID={}
for l in open('/home/user/w/veri/okundu.txt'): pass
V=list(csv.DictReader(open('/mnt/project-files/sistem/veri/taniklar.veri.csv')))
AD=[n for n in dir(K) if isinstance(getattr(K,n),dict) and 'bikai-nazm' in str(getattr(K,n))]
kod={}
for n in AD:
    for k,v in getattr(K,n).items():
        if isinstance(v,(tuple,list)): v=v[0]
        kod[v]=k
out=defaultdict(list);kol=Counter()
for t in V:
    if t['okuma']!='bolum-okundu': continue
    k=kod.get(t['kaynak_id']); y=t['yer']
    m=re.match(r'(\d+)\. sure giri',y) 
    if m: s,a=int(m[1]),0
    else:
        m=re.match(r'(\d+):(\d+)',y); s,a=int(m[1]),int(m[2])
    if (k,str(s),str(a)) in K.OKU: kol[(t['tanik_id'].rsplit('-',1)[0],'okundu listesinde')]+=1; continue
    kol[(t['tanik_id'].rsplit('-',1)[0],'listede yok')]+=1; out[(k,s,a)].append(t['tanik_id'])
print(AD); print(kol); print('ayrı metin',len(out))
top=0;L=[]
for (k,s,a),v in out.items():
    try: n=len(K.blok(k,s).get(str(a)) or K.blok(k,s).get(a) or '') if isinstance(K.blok(k,s),dict) else -1
    except Exception as e: n=-2
    L.append((n,k,s,a,len(v)))
print(Counter(x[0]<0 for x in L)); print(sorted(L)[:3],sorted(L)[-5:],sum(x[0] for x in L if x[0]>0))
