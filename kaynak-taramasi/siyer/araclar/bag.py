"""Olayın atlasta bağlandığı ayet metni, siyer eserlerinde olayın anlatıldığı yerde geçiyor mu? -> baglar.json
Yalnız metin taraması: ayetten en az dört ardışık söz aranır. 'indi' alanı, ayetten hemen önce bir iniş sözü bulunduğunu gösterir."""
import json,re
from ara import *
T=yukle();K=json.load(open('kumeler.json'))
v=json.load(open('/mnt/project-files/tasarim/zaman-tuneli/v2/veri.json'))['olay']
Q={}
def soz(t): return re.sub(r'[^\u0621-\u064a ]','',nor(t)).split()
for su in json.load(open(D+'/../meal/package/dist/quran.json')):
    for x in su['verses']: Q[su['id'],x['id']]=[soz(x['text']),soz(x['text'].replace('\u0670','ا'))]
# başka ayetlerde de geçen dörtlüler ayırt edici değildir
from collections import defaultdict
yerler=defaultdict(set)
for a,L in Q.items():
    for w in L:
        for i in range(len(w)-3): yerler[tuple(w[i:i+4])].add(a)
IN=re.compile(r'(?:نزل|انزل|نزول)\w*')
def kisa(t,p,W):
    """ayet yalnız ilk sözleriyle anılıp kesilmişse: iniş sözü + ayetin ilk üç sözü, yakındaki metinde"""
    z=re.sub(r'[^\u0621-\u064a]+',' ',t[max(0,p-700):p+300])
    return any(len(w)>2 and re.search(r'(?<!\w)[وف]?(?:نزل|نزلت|انزل|انزلت|انزلهن) (?:\w+ ){0,7}?'+' '.join(w[:3])+r'(?!\w)',z) for w in W)
S={}
for o in v:
    if o['tur']=='K': continue
    for a in o.get('ay') or []:
        su,b,e=a[0],a[1],a[2];hed={(su,n) for n in range(b,e+1)}
        G={g for h in hed if h in Q for w in Q[h] for g in [tuple(w[i:i+4]) for i in range(len(w)-3)] if yerler[g]<=hed}
        if not G: # dört sözden kısa ayetler
            continue
        for c in K.get(o['id'],[]):
            for r in c:
                if r['k']=='harkusi' or '?' in r['yer']: continue
                t=T[r['k']][0];x0=max(0,r['x']-900);m=[(q.start(),q.group()) for q in re.finditer(r'[\u0621-\u064a]+',t[x0:r['y']+900])]
                for i in range(len(m)-3):
                    g=tuple(q[1] for q in m[i:i+4])
                    if g in G:
                        p=x0+m[i][0];S.setdefault(o['id'],{}).setdefault(f'{su}:{b}-{e}' if b!=e else f'{su}:{b}',[]).append(dict(eser=r['k'],yer=yer(T,r['k'],p),indi=kisa(t,p,Q.get((su,b),[])) or bool(IN.search(t[max(0,p-160):p])),x=p));break
json.dump(S,open('baglar.json','w'),ensure_ascii=False)
n=sum(len(o.get('ay') or []) for o in v if o['tur']!='K')
print('olay-ayet bağı',n,'metni siyerde bulunan',sum(map(len,S.values())),'iniş sözüyle',sum(any(z['indi'] for z in L) for d in S.values() for L in d.values()))
import random;random.seed(3)
al=[(i,a,z) for i,d in S.items() for a,L in d.items() for z in L if z['indi']]
for i,a,z in random.sample(al,14): print('##',i,a,z['eser'],z['yer'],T[z['eser']][0][z['x']-170:z['x']+90])
