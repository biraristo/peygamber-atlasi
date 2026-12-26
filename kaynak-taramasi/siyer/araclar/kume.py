"""Her olay için arama; aynı metni taşıyan eserler kümelenir, her kümeden en erken eser gösterilir.
Kullanım: python3 kume.py s1.txt k1.out [temsilci] [harf] [id ...]"""
import sys,json,os,re
from multiprocessing import Pool
from ara import *
from eserler import E as ES
T=yukle()
O={o['id']:o for o in json.load(open('/mnt/project-files/tasarim/zaman-tuneli/v2/veri.json'))['olay']}
def kuran():
    S=set();p=D+'/../meal/package/dist/quran.json'
    for su in json.load(open(p)):
        for v in su['verses']:
            for t in(v['text'],v['text'].replace('\u0670','ا')):
                w=re.sub(r'[^\u0621-\u064a ]','',nor(t)).split();S|={tuple(w[i:i+4]) for i in range(len(w)-3)}
    return S
KUR=kuran()
AT={'صلي','الله','عليه','وسلم','واله','رسول','ص','عليهما','السلام','رضي','عنه','عنها','تعالي'}
AD=set('بن ابن بنت ابي ابو ابا ام حدثنا اخبرنا حدثني اخبرني ثنا انبا نا انا عن قال قالت عبد بني عمر عمرو محمد احمد علي زيد الحارث وهو وهي وامه وامها ابنه'.split())
def gram(k,x,y):
    """olay penceresindeki beşli sözler; ayet, ravi zinciri ve soy listesi sayılmaz"""
    w=[a for a in re.sub(r'[^\u0621-\u064a ]',' ',re.sub(r'\{[^}]*\}',' ',T[k][0][max(0,x-150):y+150])).split() if a not in AT]
    S=set()
    for i in range(len(w)-4):
        g=tuple(w[i:i+5])
        if g[:4] in KUR or g[1:] in KUR or sum(a in AD for a in g)>=2: continue
        S.add(g)
    return S
def ortak(a,b,G):
    o=a&b
    if len(o)<8: return 0
    t=' '.join(' '.join(g) for g in o)
    return len(o) if sum(bool(re.search(x,t)) for x in G)>=2 else 0
def is_(l):
    p=l.rstrip('\n').split('|');G=[nor(x).replace('/','|') for x in p[1:]];en=len(G) if len(G)<=3 else len(G)-1
    R=[]
    for k in SIRA:
        s,x,y=ara(T,k,G,450)
        if s//100>=en: R.append(dict(k=k,s=s//100-len(G),x=x,y=y,yer=yer(T,k,(x+y)//2),kok=kok(T,k,x),g=gram(k,x,y)))
    for r in R: r['o']={q['k']:n for q in R if q is not r for n in [ortak(r['g'],q['g'],G)] if n}
    K=[]
    for r in R:
        for c in K:
            if r['k'] in c[0]['o']: c.append(r);break
        else: K.append([r])
    for r in R: r.pop('g')
    return p[0],K
def main():
    f,cik=sys.argv[1:3];n=int(sys.argv[3]) if len(sys.argv)>3 else 6;boy=int(sys.argv[4]) if len(sys.argv)>4 else 230;ids=sys.argv[5:]
    L=[l for l in open(f) if '|' in l and (not ids or l.split('|')[0] in ids)];Y=json.load(open('kumeler.json')) if os.path.exists('kumeler.json') else {};out=[]
    with Pool(os.cpu_count()) as po:
        for i,K in po.imap(is_,L):
            Y[i]=[[{a:r[a] for a in('k','s','yer','kok','x','y','o')} for r in c] for c in K];o=O.get(i,{})
            out.append(f"== {i} | {o.get('ad')} | {o.get('yil')} | {str(o.get('anl') or '')[:170]}")
            for c in sorted(sorted(K,key=lambda c:(-c[0]['s'],-len(c),SIRA.index(c[0]['k'])))[:n],key=lambda c:SIRA.index(c[0]['k'])):
                r=c[0];out.append(f"{r['k']}{'' if r['s']==0 else '-'} [{r['kok']}] +{','.join(q['k'] for q in c[1:])}: {parca(T,r['k'],r['x'],r['y'],boy)}")
            g=[c[0]['k'] for c in sorted(K,key=lambda c:(-c[0]['s'],-len(c),SIRA.index(c[0]['k'])))[n:]]
            if g: out.append('… '+' '.join(g))
    json.dump(Y,open('kumeler.json','w'),ensure_ascii=False);open(cik,'w').write('\n'.join(out));print(len(L),sum(map(len,out)))
if __name__=='__main__': main()
