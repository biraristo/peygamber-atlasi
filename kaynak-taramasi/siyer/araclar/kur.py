"""y*.txt + kumeler.json -> olaylar.json"""
import json,glob,re,sys,os
from eserler import E as ES
from ara import *
from kokler import A,KENDI
T=yukle()
AKT='[وف]?(?:عن|اقتص|قالت|يقول|حدثنا|حدثني|حدثه|اخبرنا|اخبرني|انبانا|ثنا|نا|قال|وقال|فقال|قاله|ذكر|وذكر|ذكره|روي|وروي|رواه|ورواه|روايه|وروايه|قول|حديث|طريق|زعم|وزعم|سمعت|سمع|عند|كتب|سالت|الي)'
def gorulur(r,n,geri=1500):
    """ad yalnız bir aktarma sözüne bağlıysa kök sayılır; adın geçmesi yetmez"""
    if n in KENDI.get(r['k'],[]): return True
    t=re.sub(r'\[ *\(?[\d ]*\)? *\]|[^\u0621-\u064a ]',' ',T[r['k']][0][max(0,r['x']-geri):r['y']+400]);t=re.sub(' +',' ',t)
    return bool(re.search(rf"(?<!\\w){AKT} (?:\\w+ ){{0,5}}?و?(?:{A[n]})(?!\\w)|(?<!\\w)(?:{A[n]}) (?:\\w+ ){{0,3}}?(?:قال|يقول|انه قال|قالت|تقول)(?!\\w)".replace('\\\\','\\'),t))
K=json.load(open('kumeler.json'));SB=json.load(open('sabit.json'));OUT='/mnt/project-files/olay-kaynaklari/olaylar.json'
O={};hata=[];silinen=[]
for f in sorted(glob.glob('y[0-9]*.txt'),key=lambda x:int(re.findall(r'\d+',x)[0])):
    i=None
    for l in open(f):
        l=l.rstrip('\n')
        if not l or l[0]=='#': continue
        if l[0]=='@': i=l[1:].strip();O.setdefault(i,[]);continue
        p=l.split('|')
        if len(p)!=4: hata.append((f,l));continue
        e,kk,ne,ay=p;tek='!' in e;atla=re.findall(r'-(\w+)',e);ref=re.search(r'@(\S+)',e);e=re.match(r'\w+',e)[0]
        kum=next(((c,r) for c in K.get(i,[]) for r in c if r['k']==e),None)
        if f'{i}|{e}|{ne}' in SB:
            y,kk=SB[f'{i}|{e}|{ne}'];O[i].append(dict(eser=e,yer=y,ne=ne,ayrilik=ay,okuma='kismi',kok=kk));continue
        if not kum and not ref: hata.append((f,i,e,'yer yok'));continue
        if kum and kk:
            ks=[n for n in kk.split(', ') if gorulur(kum[1],n,2000)]
            if ', '.join(ks)!=kk: silinen.append((i,e,kk));kk=', '.join(ks)
        O[i].append(dict(eser=e,yer=ref[1].replace('_',' ') if ref else kum[1]['yer'],ne=ne,ayrilik=ay,okuma='kismi',kok=kk))
S={};
for i,L in O.items():
    ky={(r['k'],r['yer']) for c in K.get(i,[]) for r in c};var={x['eser']:x for x in L if (x['eser'],x['yer']) in ky};oku={x['eser'] for x in L};R=list(L)
    for r in [r for c in K.get(i,[]) for r in c]:
        if (i,r['k'])==('ubeyolum','kivam') or r['k'] in oku or r['k']=='harkusi' or r['yer'] in('?','s. ?'): continue
        a=max([(n,k) for k,n in r['o'].items() if k in var],default=None)
        if not a: continue
        kk=[n for n in var[a[1]]['kok'].split(', ') if n and gorulur(r,n)]
        R.append(dict(eser=r['k'],yer=r['yer'],ne='',ayrilik='',okuma='eslesme',ayni=a[1],kok=', '.join(kk)))
    S[i]=sorted(R,key=lambda x:ES[x['eser']][2])
kul={x['eser'] for L in S.values() for x in L}
J=dict(aciklama={'okuma':{'metin':'olayın geçtiği bölüm baştan sona okundu','kismi':'eserdeki ilgili parça okundu','ikincil':'başka eserden aktarıldı','eslesme':'OKUNMADI. Metin karşılaştırması, olayın geçtiği yerde "ayni" alanındaki eserle ortak cümleler taşıdığını gösterdi; okunmuş eser ya da ayrı tanık sayılmaz. "ne" bu yüzden boştur, "kok" yalnız ad o sayfa çevresinde geçiyorsa yazılır'},'metin':'OpenITI arşivi; cilt ve sayfa oradaki baskının numarasıdır'},
 eserler={k:dict(ad=ES[k][0],yazar=ES[k][1],vefat=ES[k][2],tur=ES[k][3],dil='Arapça',adres='https://github.com/OpenITI') for k in ES if k in kul},olaylar=S)
print('metinde görülmeyip silinen kök:',silinen)
if hata: print('HATA',hata)
for k in('?',): 
    for i,L in S.items():
        for x in L:
            if x['yer']==k or x['yer']=='s. ?': print('yersiz',i,x['eser'])
os.makedirs(os.path.dirname(OUT),exist_ok=True);json.dump(J,open(OUT,'w'),ensure_ascii=False,indent=0)
n=[len(L) for L in S.values()];print(len(S),'olay',sum(n),'kayıt',len(kul),'eser; okunan',sum(x['okuma']!='eslesme' for L in S.values() for x in L))

json.dump({f"{i}|{x['eser']}|{x['ne']}":[x['yer'],x['kok']] for i,L in S.items() for x in L if x['okuma']!='eslesme'},open('sabit.json','w'),ensure_ascii=False)
