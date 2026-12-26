# Derveze sayfalarını (derveze_ham/N.html) bölümlere ayırır.
#  derveze_duz/<sure>.json : [[bas,son,ilk_sayfa,metin], ...]  (okuma için, ⟦s.basılı/şamile⟧ işaretli)
#  duz/derveze/<sure>.json : [[bas,son,metin], ...]            (kayit.py için, [[s.x/y]] işaretli); sure 0 = mukaddime
# Bölüm sınırı: "[سورة … الآيات X الى Y]" başlığı; başlığı olmayan yerlerde sıradaki ayetin metniyle başlayan satır.
# çalıştır: python3 -I betik/dz_ayikla.py
import re,html,os,json,csv
W='/home/user/w'; H=f'{W}/derveze_ham'
sp=[tuple(map(int,l.split())) for l in open(f'{W}/veri/derveze/sure_sayfa.txt')]
R={'٠':'0','١':'1','٢':'2','٣':'3','٤':'4','٥':'5','٦':'6','٧':'7','٨':'8','٩':'9'}
def sayi(x): return int(''.join(R.get(c,c) for c in x))
def sayfa(n):
    p=f'{H}/{n}.html'
    if not os.path.exists(p): return None
    t=open(p,encoding='utf8').read()
    m=re.search(r'<div class="nass" data-page-id="(\d+)" data-page-num="(\d*)">',t)
    if not m or int(m[1])!=n: return None
    b=t[m.end():]; b=b[:b.find('</div>')]
    b=re.sub(r'<a [^>]*btn_tag.*?</a>','',b,flags=re.S)
    b=re.sub(r'<br ?/?>|</p>','\n',b)
    b=html.unescape(re.sub(r'<[^>]*>','',b))
    return m[2],re.sub(r'[ \t]+',' ',b).strip()
BAS=re.compile(r'\[سورة ([^\]\(]+)\(([٠-٩0-9]+)\) ?: ?(?:الآيات|آية|الآية|الآيتان|آيات)[ :]*([٠-٩0-9]+)(?: ?(?:الى|إلى|و) ?([٠-٩0-9]+))?\]')
def iskelet(t):   # yazım farklarından arınmış ünsüz iskeleti: elif ve hemze atılır
    t=re.sub('[^\u0621-\u064a\u0671]','',re.sub('[\u064b-\u065f\u0670\u0640]','',t))
    return re.sub('[اأإآٱءى]','',t).replace('ؤ','').replace('ئ','').replace('ي','').replace('و','').replace('ة','ه')
def kuran():
    Q={}
    for r in json.load(open(f'{W}/metin/simple.json',encoding='utf8'))['quran']:
        x=r['text']
        if r['verse']==1 and r['chapter'] not in (1,9): x=re.sub(r'^.{0,3}ب\S+ \S+ \S+ \S+ ','',x) if iskelet(x).startswith(iskelet('بسم الله الرحمن الرحيم')) else x
        Q[r['chapter'],r['verse']]=iskelet(x)
    return Q
def bolumle():
    Q=kuran(); os.makedirs(f'{W}/derveze_duz',exist_ok=True); os.makedirs(f'{W}/duz/derveze',exist_ok=True)
    eks=top=0; rapor=[]
    for i,(s,b) in enumerate(sp):
        son=sp[i+1][1]-1 if i+1<len(sp) else 4960
        ns=max(a for q,a in Q if q==s); B=[[0,0,b,'']]
        for n in range(b,son+1):
            r=sayfa(n)
            if r is None: eks+=1; continue
            no,t=r; im=f'⟦s.{no}/{n}⟧ '; B[-1][3]+='\n'+im
            for si,sat in enumerate(t.split('\n')):
                m=BAS.search(sat)
                if m and sayi(m[2])==s:
                    B[-1][3]+=sat[:m.start()]; B.append([sayi(m[3]),sayi(m[4] or m[3]),n,im+sat[m.end():]]); continue
                say=lambda z: '('+''.join(chr(0x660+int(c)) for c in str(z))+')'
                def uzat():   # bölümün başındaki ayet metni birkaç satıra / sayfaya yayılabilir
                    j=B[-1][1]+1; y=iskelet(sat)
                    while j<=ns and say(j) in sat and Q[s,j][-10:] in y: B[-1][1]=j; j+=1
                bas=False
                if re.search('[\u064b-\u0652]',sat[:60]):
                    x=iskelet(sat[:400])
                    for k in range(B[-1][1]+1,min(B[-1][1]+(4 if len(B)>1 else 2),ns+1)):
                        q=Q[s,k]+Q.get((s,k+1),'')
                        if len(q)>=6 and x[:14]==q[:14] and (say(k) in sat or say(k+1) in sat or len(x)>=len(Q[s,k])*.6):
                            B.append([k,k,n,im,'basliksiz']); bas=True; uzat(); B[-1][1]=max(k,B[-1][1]); break
                k=B[-1][1]+1
                if not bas and si==0 and len(B)>1 and k<ns and say(k) in sat and len(B[-1][3])>=3500:   # ayetin ilk sözcükleri önceki sayfada kalmış
                    x=iskelet(sat[:600]); u=Q[s,k]
                    if any(x.startswith(u[m:]+Q[s,k+1][:6]) for m in range(1,max(2,len(u)-5))):
                        B.append([k,k,n,im,'basliksiz']); bas=True; uzat()
                if not bas and len(B[-1])>4 and len(B[-1][3])<3500: uzat()
                B[-1][3]+=sat+'\n'
        for z in B:
            if len(z)>4: rapor.append((s,z[0],z[1],z[2],len(z[3])))
        B=[z[:4] for z in B]
        json.dump(B,open(f'{W}/derveze_duz/{s}.json','w'),ensure_ascii=False); top+=len(B)
        D=[[a,b2,re.sub(r'\n+','\n',re.sub(r'⟦s\.(\d*)/(\d+)⟧',r'[[s.\1/\2]]',x)).strip()] for a,b2,_,x in B]
        json.dump(D,open(f'{W}/duz/derveze/{s}.json','w'),ensure_ascii=False)
    M=[[0,0,'\n'.join(f'[[s.{r[0]}/{n}]] {r[1]}' for n in range(2,274) if (r:=sayfa(n)))]]
    json.dump(M,open(f'{W}/duz/derveze/0.json','w'),ensure_ascii=False)
    print('eksik sayfa',eks,'bölüm',top,'başlıksız',len(rapor)); return rapor
if __name__=='__main__':
    for r in bolumle(): print('  ',*r)
