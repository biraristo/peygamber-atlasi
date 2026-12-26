# yalnız cümlesi okunmuş pasajlar için, baştan sona okunacak en verimli tefsir bölümünü seçer
import csv,sys,json,collections,re; sys.path.insert(0,'betik')
import kayit as K
from genis_tara import KIT
D='/mnt/project-files/sistem/veri/'
T=list(csv.DictReader(open(D+'taniklar.veri.csv'))); P={r['pasaj_id']:r for r in csv.DictReader(open(D+'pasajlar.veri.csv'))}
rev={v[0]:k for k,v in K.KY.items()}
by=collections.defaultdict(list)
for t in T:
    if t['pasaj_id']: by[t['pasaj_id']].append(t)
SOZ='قريش|كفار مكة|اهل مكة|مشركي|المشركين|المشركون|اليهود|النصاري|نجران|تسلية|تعريض|لمحمد|محمد ﷺ|النبي ﷺ|النبيء ﷺ|رسول الله ﷺ|نزلت|العرب|اهل الكتاب|هذه الامة|الهجرة|تهديد|لاصحاب|المؤمنين من'.split('|')
OK={tuple(l.split()) for l in open('veri/okundu.txt') if l.strip() and l[0]!='#'}
g=collections.OrderedDict()
for pid,L in sorted(by.items()):
    if any(t['okuma']=='bolum-okundu' for t in L): continue
    p=P[pid]; s,a,b=int(pid[:3]),int(p['ayet_bas']),int(p['ayet_son']); ad=[]
    al=collections.defaultdict(list)
    for t in L: al[rev[t['kaynak_id']]].append(K.norm(t['asil_metin'])[:35])
    for k in KIT:
        if k in('MK','EB','TB'): continue
        for x,y,m,d,h in K.sadeblok(k,s):
            if (x,y)==(0,0) or y<a or x>b or not 500<=len(d)<=4600: continue
            if (k,str(s),str(x)) in OK: continue
            n=sum(w in d for w in SOZ); var=any(q in d for q in al[k])
            ad.append((n+3*var-len(d)/2500,k,x,y,len(d),var))
    if not ad: print('aday yok',pid); continue
    z=max(ad); g.setdefault((z[1],s,z[2],z[3]),[]).append(pid)
json.dump([[list(k),v] for k,v in g.items()],open('cikti/okunacak2.json','w'))
import itertools
n=[len(next(d for x,y,m,d,h in K.sadeblok(k[0],k[1]) if x==k[2])) for k in g]
print(sum(map(len,g.values())),'pasaj',len(g),'bölüm',sum(n))
