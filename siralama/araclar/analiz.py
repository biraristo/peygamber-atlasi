"""Soyların uyuşma ve ayrışma hesabı"""
import os,sys
BURASI=os.path.dirname(os.path.abspath(__file__)); KOK=os.path.dirname(os.path.dirname(BURASI)); sys.path.insert(0,BURASI)
import csv,collections,statistics as st
P=KOK+'/sistem/veri/'
rd=lambda f:list(csv.DictReader(open(P+f)))
S={r['siralama_id']:r for r in rd('siralamalar.siralama.csv')+rd('siralamalar.sistem.csv')}
AD={int(r['sure_no']):r['ad'] for r in rd('sureler.sistem.csv')}
N={int(r['sure_no']):int(r['ayet_sayisi']) for r in rd('sureler.sistem.csv')}
V=collections.defaultdict(list)
for r in rd('sira_degerleri.siralama.csv')+rd('sira_degerleri.sistem.csv'):
    if r['sira']: V[r['siralama_id']].append((int(r['sure_no']),int(r['ayet_bas'] or 1),int(r['ayet_son'] or N[int(r['sure_no'])]),float(r['sira'])))
def poz(l):
    # sure konumu 1..114 ölçeğinde (parçalı: ayet ağırlıklı ortalama), sonra sıra
    d=collections.defaultdict(list)
    for s,a,b,x in V[l]: d[s].append((b-a+1,x))
    # sırası bilinen parçalar surenin yarısından azını kaplıyorsa sure düzeyinde yer verilmez
    ort={s:sum(w*x for w,x in v)/sum(w for w,_ in v) for s,v in d.items() if sum(w for w,_ in v)*2>=N[s]}
    xs=sorted(ort.values())
    return {s:(sum(1 for y in xs if y<x)+ (sum(1 for y in xs if y==x)+1)/2)*114/len(xs) for s,x in ort.items()}
KABA=set(__import__('os').environ.get('KABA','muhammed-ali').split(','))
if __name__=='__main__':
    tam=[l for l in S if S[l]['tur']!='mushaf-tertibi' and len({v[0] for v in V[l]})>=103]
    PZ={l:poz(l) for l in tam}
    soy=collections.defaultdict(list)
    for l in tam:
        # yalnız dönem veren soylar (muhammed-ali) sıra farkı hesabına girmez; ayrıca karşılaştırılır
        if S[l]['kissa_icerigi_kullaniyor']!='evet' and S[l]['soy'] not in KABA: soy[S[l]['soy']].append(l)
    for k,v in soy.items(): print(k,len(v),v)
    SP={k:{s:st.median([PZ[l][s] for l in v if s in PZ[l]]) for s in AD if any(s in PZ[l] for l in v)} for k,v in soy.items()}
    R=[]
    for s in AD:
        o={k:round(SP[k][s]) for k in SP if s in SP[k]}
        R.append((max(o.values())-min(o.values()),s,o))
    R.sort()
    print('EN UYUMLU');  [print(d,s,AD[s],o) for d,s,o in R[:30]]
    print('EN AYRIŞIK'); [print(d,s,AD[s],o) for d,s,o in R[-35:]]
    # rivayet içi oynama
    rv=[l for l in soy['rivayet-iskeleti'] if S[l]['tur']=='nuzul-rivayet']
    W=[]
    for s in AD:
        x=[(PZ[l][s],l) for l in rv if s in PZ[l]]
        W.append((max(x)[0]-min(x)[0],s,min(x),max(x)))
    W.sort(reverse=True); print('RİVAYET İÇİ',rv); [print(round(a),s,AD[s],b,c) for a,s,b,c in W[:25]]; print('oynamayan (<=5):',[s for a,s,_,_ in W if a<=5], len([1 for a,*_ in W if a<=10]))
    print('MUSA')
    pas=[r for r in rd('pasajlar.veri.csv') if 'musa' in r['peygamber'].split(';')]
    h=collections.Counter(); an={}
    for r in pas:
        s=int(r['sure_no']); h[s]+=int(r['ayet_son'])-int(r['ayet_bas'])+1; an.setdefault(s,set()).add(r['anilis'])
    T=[]
    for s in h:
        o={k:round(SP[k][s]) for k in SP if s in SP[k]}
        T.append((o['rivayet-iskeleti'],s,o))
    for _,s,o in sorted(T): print(s,AD[s],h[s],sorted(an[s]),list(o.values()))
    kat=[s for s in h if h[s]>=10]
    # rivayet ile öteki üç soyun da aynı sırayı verdiği çiftler
    ok=ay=0; cel=[]
    from itertools import combinations
    for a,b in combinations(sorted(kat),2):
        y=[(SP[k][a]<SP[k][b]) for k in SP if a in SP[k] and b in SP[k]]
        if len(set(y))==1: ok+=1
        else: ay+=1; cel.append((AD[a],AD[b],y))
    print(len(kat),'sure; tüm soylar aynı yön',ok,'ayrı',ay)
    # Mekkî/Medenî ayrılığı
    D=collections.defaultdict(dict)
    for r in rd('sira_degerleri.siralama.csv'):
        d=r['donem']
        if S[r['siralama_id']]['soy'] in('hirschfeld','bell') or not r['sira']: continue
        if S[r['siralama_id']]['tur']=='mushaf-tertibi': continue
        c='Medine' if d=='Medine' or d in('622-624','625-626','627-630','631-632') else 'Mekke' if 'Mekke' in d or d.startswith('6') or d[:1] in '12345' and 'dönem' in d else None
        if c: D[int(r['sure_no'])][r['siralama_id']]=c
    print('MEKKE-MEDİNE TARTIŞMALI')
    for s in AD:
        c=collections.Counter(D[s].values())
        if len(c)>1: print(s,AD[s],dict(c),'azınlık:',[l for l,x in D[s].items() if x==c.most_common()[-1][0]])
    print('OZET')
    f=lambda n:[s for d,s,o in R if d<=n]
    for n in (10,15,20,25,30): print(n,len(f(n)))
    print('>40',len([1 for d,*_ in R if d>40]))
    A=lambda fn:[(s,AD[s]) for s in AD if all(fn(SP[k][s]) for k in SP if s in SP[k])]
    x=A(lambda v:v<=38); print('dört soyda ilk üçte bir',len(x),x)
    x=A(lambda v:v>76); print('dört soyda son üçte bir',len(x),x)
    x=A(lambda v:38<v<=76); print('dört soyda orta',len(x),x)
    b=[7,20,26,28,10,40,18,2,79,44,17,43,6,53,5]
    for i in b:
        print(AD[i],'önce olduğu:',[AD[j] for j in b if j!=i and all(SP[k][i]<SP[k][j] for k in SP)])
    # soylar arası tau (medyan konum)
    ks=list(SP)
    def tau(p,q):
        c=[s for s in p if s in q]; n=0;t=0
        for a,b_ in combinations(c,2):
            u=(p[a]-p[b_])*(q[a]-q[b_])
            if u: t+=1; n+= 1 if u>0 else -1
        return n/t
    for a,b_ in combinations(ks,2): print(a,b_,round(tau(SP[a],SP[b_]),2))
