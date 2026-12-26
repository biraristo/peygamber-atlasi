import re,sys,pickle,os,json
D=os.path.dirname(os.path.abspath(__file__))
from eserler import E as ES
SIRA=list(ES)
# dizi içinde siyerle ilgili ciltler (cilt numarası üst sınırı)
CILT={k:v[4] for k,v in ES.items() if v[4]}
def nor(s): return re.sub('[\u064b-\u065f\u0670\u0640]','',s).translate(str.maketrans('أإآٱىةؤئ','ااااىهوي'.replace('ى','ي')))
def yukle():
    p=D+'/dizin.pkl'
    if os.path.exists(p): return pickle.load(open(p,'rb'))
    T={}
    for k in SIRA:
        t=open(f'{D}/{k}.txt',encoding='utf8').read();t=t[t.find('#META#Header#End#')+17:]
        pg=[];buf=[];n=0
        for x in re.split(r'(PageV\w+P\w+)',t):
            m=re.match(r'PageV(\d+)P(\d+)',x)
            if m:
                if int(m[2]): pg.append((n,int(m[1]),int(m[2])))
            else:
                x=re.sub(r'<[^>]*>|PageEndV\d+P\d+|(?:\. ){4,}|ms\d+|~~|@\w+@?|[#|%$]+',' ',x);x=re.sub(r'\s+',' ',nor(x));buf.append(x);n+=len(x)
        T[k]=(''.join(buf),pg)
    pickle.dump(T,open(p,'wb'));return T
import bisect
def yer(T,k,i):
    t,pg=T[k];j=bisect.bisect_left(pg,(i,-1,-1))
    if k=='ebunuaym':
        m=re.search(r'\[ص: (\d+)\]',t[i:i+15000]);return 's. '+(str(int(m[1])-1) if m else '?')
    if k=='ahmed':
        m=re.findall(r' (\d{1,5}) - حدثنا',t[max(0,i-6000):i+20]);return 'no '+m[-1] if m else '?'
    if k in('abdurrezzak','ibnebuseybe','muslim'):
        m=re.findall(r'(?<!\d)(\d{1,5}) ?- ',t[max(0,i-2500):i+30]);
        if m: return 'no '+m[-1]
    return f'{pg[j][1]}/{pg[j][2]}' if j<len(pg) else '?'
KOK=[('İbn İshak','ابن اسحاق|محمد بن اسحاق'),('Vâkıdî','الواقدي|محمد بن عمر'),('Mûsâ b. Ukbe','موسي بن عقبه'),('Urve','عروه'),('Zührî','الزهري|ابن شهاب'),('İbn Abbas','ابن عباس'),('Âişe','عايشه'),('Katâde','قتاده'),('Mücâhid','مجاهد'),('Enes','انس'),('Câbir','جابر'),('Kelbî','الكلبي'),('İkrime','عكرمه'),('Süddî','السدي')]
def ara(T,k,G,W=600):
    t,pg=T[k];lo,hi=0,len(t)
    if k in CILT:
        a,b=CILT[k];L=[p[0] for p in pg if p[1]<a];lo=L[-1] if L else 0;L=[p[0] for p in pg if p[1]<=b];hi=L[-1] if L else hi
    P=[]
    for gi,g in enumerate(G):
        for m in re.finditer(g,t[lo:hi]): P.append((m.start()+lo,gi))
    P.sort();best=(0,0,0);j=0;cnt=[0]*len(G)
    for i,(p,g) in enumerate(P):
        cnt[g]+=1
        while P[j][0]<p-W: cnt[P[j][1]]-=1;j+=1
        s=sum(c>0 for c in cnt)*100+min(sum(cnt),12)
        if s>best[0]: best=(s,P[j][0],p)
    return best
def goster(T,G,en,n=7,boy=240):
    R=[]
    for k in SIRA:
        s,a,b=ara(T,k,G)
        if s//100>=en: R.append((k,s,a,b))
    return R
def parca(T,k,a,b,boy):
    t=T[k][0]
    if b-a>boy: a=max(a,(a+b)//2-boy//2)
    else: a=max(0,a-(boy-(b-a))//3)
    return t[a:a+boy]
def kok(T,k,a):
    p=T[k][0][max(0,a-450):a+60];b=[(max(m.start() for m in re.finditer(r,p)),n) for n,r in KOK if re.search(r,p)]
    return ','.join(n for _,n in sorted(b,reverse=True)[:3])
if __name__=='__main__': T=yukle();print({k:(len(v[0]),len(v[1])) for k,v in T.items()})
