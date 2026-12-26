# veri/kayit/*.txt  ->  taniklar / rivayetler / aramalar / kaynaklar CSV
import json,re,csv,os,glob,sys,functools
sys.path.insert(0,'/home/user/w/betik')
from kaynak import KY,A
W='/home/user/w'; S='/mnt/project-files/sistem/veri'
H=re.compile('[\u064b-\u065f\u0670\u0640\u06d6-\u06ed\u08f0-\u08f2\u200c-\u200f]')
SAY=re.compile(r'\s*\[[^\[\]\n]{2,30}:\s?[٠-٩0-9][٠-٩0-9 ,،-]*\]|\s*\(p-[٠-٩]+\)|\nصفحة [0-9٠-٩]+\n?|\s*\[\[.*?\]\]',re.S)
@functools.lru_cache(400)
def blok(k,s): 
    p=f'{W}/duz/{KY[k][7]}/{s}.json'
    L=json.load(open(p)) if os.path.exists(p) else []
    if k=='AS' and s>1:   # İbn Âşûr sure girişleri önceki surenin son bloğunun sonunda duruyor
        o=json.load(open(p.replace(f'/{s}.json',f'/{s-1}.json')))[-1][2]
        m=[i for i in (o.find(x) for x in ('* * *','***')) if i>=0]
        i=o.rfind('سُورَةُ',0) if False else -1
        for r in re.finditer(r'ب[\u064b-\u0652]*س[\u064b-\u0652]*م[\u064b-\u0652]* الل',o): 
            if re.sub('[\u064b-\u065f\u0670]','',o[r.start():r.start()+120]).find('سورة')>0: i=r.start(); break
        if i>=0: L=[[0,0,o[i:]]]+L
    return L
ES_={'tabiin':'tabii','daha-gec':'daha-sonraki','kopuk':'kesik','senetsiz':'zincirsiz'}
KATMAN='metin tarih kosul sebep bag yenilik'.split(); YON='destekler karsi-cikar farkli-gorus bilgi-verir'.split()
NRM={'أ':'ا','إ':'ا','آ':'ا','ٱ':'ا','ى':'ي','ی':'ي','ۡ':'','“':'"','”':'"','„':'"'}
def sade_harita(t):
    o=[];h=[]
    for i,c in enumerate(t):
        if H.match(c) or c in '﴿﴾«»"“”„()[]': continue
        c=NRM.get(c,c)
        if c.isspace():
            if o and o[-1]==' ': continue
            c=' '
        o.append(c);h.append(i)
    return ''.join(o),h
def norm(q): return sade_harita(q)[0].strip()
@functools.lru_cache(400)
def sadeblok(k,s): 
    r=[]
    for a,b,t in blok(k,s):
        t=SAY.sub(' ',t); r.append((a,b,t)+sade_harita(t))
    return r
def dz_yer(s,ar,met):   # Derveze: Şâmile metnindeki basılı sayfa numarası (derveze_duz'daki işaretten)
    if not met: return f'{s}:{ar[0]} tefsiri'
    q=re.sub(' ','',norm(met.split('…')[0]))[:40]
    for a,b,t in blok('DZ',s):
        if (a,b)!=tuple(ar): continue
        P=re.split(r'\[\[s\.(\d*)/(\d+)\]\]',t); r=None; hep='';yer=[]
        for i in range(1,len(P),3): yer.append((len(hep),P[i],P[i+1])); hep+=re.sub(' ','',norm(SAY.sub(' ',P[i+2])))
        j=hep.find(q)
        for bas,no,sn in yer:
            if j>=0 and bas<=j: r=(no,sn)
        ek=f' (s. {r[0]}, Şâmile sayfası {r[1]})' if r else ''
        return ('Mukaddime' if s==0 else f'{s}. sure girişi' if tuple(ar)==(0,0) else (f'{s}:{a}' if a==b else f'{s}:{a}-{b}')+' tefsiri')+ek
_AR=None
def aralik(k,s):
    global _AR
    p=f'{W}/cikti/aralik.json'
    if _AR is None: _AR=json.load(open(p)) if os.path.exists(p) else {}
    if f'{k}{s}' not in _AR: _AR[f'{k}{s}']=[(x,y) for x,y,_ in blok(k,s)]
    return _AR[f'{k}{s}']
_OB=None
def bul(k,s,a,q):
    global _OB
    p=f'{W}/cikti/bul_onbellek.json'
    if _OB is None: _OB=json.load(open(p)) if os.path.exists(p) else {}
    y=f'{k}|{s}|{a}|{q}'
    if y not in _OB:
        m,ar=bul_(k,s,a,q)
        if not m: return m,ar
        _OB[y]=[m,list(ar)]
    return _OB[y][0],tuple(_OB[y][1])
def bul_(k,s,a,q):
    """alıntıyı kitapta bulur, özgün yazımıyla döndürür"""
    if '>>' in q:   # "baş sözcükler >> son sözcükler": aradaki metni kaynaktan olduğu gibi alır
        q1,q2=[norm(x) for x in q.split('>>')]
        for (x,y,t,d,h) in sadeblok(k,s):
            if not(x<=a<=y): continue
            i=d.find(q1)
            if i<0: continue
            j=d.find(q2,i+max(0,len(q1)-len(q2)))
            if j<0 or j+len(q2)-i>620: continue
            e=h[j+len(q2)-1]+1
            while e<len(t) and H.match(t[e]): e+=1
            return ' '.join(t[h[i]:e].split()),(x,y)
        return None,None
    par=[norm(x) for x in q.split('…')]
    for (x,y,t,d,h) in sadeblok(k,s):
        if not(x<=a<=y): continue
        out=[];bas=0;ok=True
        for p in par:
            i=d.find(p,bas)
            if i<0: ok=False;break
            j=i+len(p)-1; bas=j+1
            e=h[j]+1
            while e<len(t) and H.match(t[e]): e+=1
            out.append(' '.join(t[h[i]:e].split()))
        if ok: return ' … '.join(out),(x,y)
    return None,None
KK=dict(b='bag',s='sebep',t='tarih',m='metin',k='kosul'); YY={'+':'destekler','-':'karsi-cikar','~':'farkli-gorus','.':'bilgi-verir'}
BOL={};CER={}
def kisa(satir):
    global BOL
    pas=[r for r in csv.DictReader(open(f'{S}/pasajlar.veri.csv'))]
    o=[];B=None
    for kol,f,n,p in satir:
        if p[0].startswith('='):
            s,r=p[0][1:].split(':'); a,b=map(int,r.split('-')); s=int(s)
            B=(s,a,b); Z={z['n']:z for z in json.load(open(f'{W}/cikti/ozet/{s:03d}-{a:03d}-{b:03d}.json'))}
            pp=[q for q in pas if int(q['sure_no'])==s and int(q['ayet_bas'])>=a and int(q['ayet_son'])<=b]
            assert pp,(f,n); BOL[B]=(pp,Z); continue
        if p[0]=='Ç': CER[f'{B[0]:03d}-{B[1]:03d}-{B[2]:03d}']='|'.join(p[1:]); continue
        if p[0]=='D':   # tarih tanığı: D|sure|KIT[@ayet]|k/a/n/R-…/T etiketi + yön|alıntı|türkçe|not
            _,sn,kt,kd,ali,tr,nt=(p+['',''])[:7]; kt,_,ay=kt.partition('@'); yn=kd[-1]; kd=kd[:-1]
            if kd=='c': kd='R-tarih-0001'
            kim,kok={'k':('kendi','kendi'),'a':('adiyla','kendi'),'n':('adsiz','kendi')}.get(kd,('rivayet' if kd.startswith('R-') else 'adsiz',kd))
            o.append((kol,f,n,['T',f'B-{int(sn):03d}','tarih',kt,f"{sn}:{ay or (0 if kt=='AS' else 1)}",kim,kok,YY[yn],ali,tr,nt])); continue
        if re.match(r'\d+',p[0]):
            m=re.match(r'(\d+)(?:#(\w+))?(?:<([\w-]+))?(?:@(\w+))?(?::(.*))?$',p[0]); no,et,kok,kim,par=m.groups()
            z=Z[int(no)]; kod,tr=p[1],p[2]; nt=p[3] if len(p)>3 else ''; pe=p[4] if len(p)>4 else ''
            ali=par or z['c']
            if pe=='*': h=pp
            elif pe: h=[q for q in pp if q['peygamber'] in pe.split(',')]; assert h,(f,n,pe)
            else: h=sorted(pp,key=lambda q:-(int(q['ayet_son'])-int(q['ayet_bas'])))[:1]
            for i,q in enumerate(h):
                hd=q['pasaj_id'] if kod[0]!='t' else f'B-{s:03d}'
                o.append((kol,f,n,['T'+('#'+et if et and i==0 else '|')[0:]+('' if et and i==0 else ''),hd,KK[kod[0]],z['k'],f"{s}:{z['x']}",kim or ('kendi' if not kok else ('rivayet' if kok.startswith('R-') else 'adsiz')),kok or 'kendi',YY[kod[1]],ali,tr,nt,'cumle-okundu']))
                if kod[0]=='t': break
            continue
        o.append((kol,f,n,p))
    return o
OKU={tuple(l.split()) for l in open(f'{W}/veri/okundu.txt') if l.strip() and l[0]!='#'}
def ana():
    T=[];R=[];AR=[];kul=set();hata=0;lab={}
    satir=[]
    for f in sorted(glob.glob(f'{W}/veri/kayit/*.txt')):
        kol=os.path.basename(f).split('.')[0].split('-',1)[1]
        for n,l in enumerate(open(f),1):
            l=l.rstrip('\n')
            if l.strip() and l[0]!='#': satir.append((kol,f,n,l.split('|')))
    satir=kisa(satir)
    say={}
    for kol,f,n,p in satir:   # önce kimlikler
        if p[0].startswith('T'):
            say[kol]=say.get(kol,0)+1; tid=f'T-{kol}-{say[kol]:04d}'
            m=p[0][2:] if p[0].startswith('T#') else ''
            if m: 
                assert m not in lab,(m,f,n); lab[m]=tid
            p.append(tid)
        elif p[0]=='R': pass
    pas={r['pasaj_id'] for r in csv.DictReader(open(f'{S}/pasajlar.veri.csv'))}
    for kol,f,n,p in satir:
        try:
            if p[0].startswith('T'):
                oku_='cumle-okundu'   # 'bolum-okundu' yalnız okundu.txt'de kaydı olan metinler için
                if 'cumle-okundu' in p: p.remove('cumle-okundu')
                _,hedef,kat,kit,yer,kim,kok,yon,ali,tr,nt,tid=p
                s,a=map(int,yer.split(':')); met,ar=bul(kit,s,a,ali)
                if ar and (kit,str(s),str(ar[0])) in OKU: oku_='bolum-okundu'
                if not met: print('ALINTI YOK',f,n,kit,yer,ali[:70]); hata+=1; met=ali; ar=(a,a)
                kul.add(kit); kok=lab.get(kok,kok)
                if kat not in KATMAN or yon not in YON: print('SEÇENEK',f,n,kat,yon); hata+=1
                if kim=='rivayet' and not kok.startswith('R-'): print('RİVAYET KÖKÜ',f,n,kok); hata+=1
                if kim=='kendi' and kok!='kendi': kim='adsiz'
                if kok!='kendi' and not re.match('[TR]-',kok): print('KÖK YOK',f,n,kok); hata+=1
                pid=hedef if hedef in pas else ''; bid='' if pid else hedef
                if not pid and not hedef.startswith('B-'): print('PASAJ YOK',f,n,hedef); hata+=1
                yy=(f'{s}:{ar[0]}' if ar[0]==ar[1] else f'{s}:{ar[0]}-{ar[1]}')
                T.append([tid,pid,bid,kat,KY[kit][0],((f'{s}. sure girişi' if ar==(0,0) else yy+' tefsiri') if kit!='DZ' else dz_yer(s,ar,met)),met,tr,{'kendi':'yazarin-kendi-sozu','adiyla':'adiyla-aktarim','adsiz':'adsiz-aktarim','rivayet':'rivayet'}[kim],kok,yon,oku_,nt])
            elif p[0]=='R':
                sy,ce=(p[12:14] if len(p)>=14 else ('bakilmadi','bakilmadi'))
                _,rid,oz,asil,ilk,tab,isn,sih,huk,kal,ol,nt=p[:12]
                tab=ES_.get(tab,tab); isn=ES_.get(isn,isn)
                for v,g in((tab,'olayin-tanigi-sahabi tanik-olmayan-sahabi tabii daha-sonraki belirsiz'),(isn,'kesintisiz kesik zincirsiz bilinmiyor'),(sih,'sahih hasen zayif uydurma ihtilafli hukum-bulunamadi'),(kal,'olay-uzerine-indi hakkinda-indi olayda-okundu dogrudan-soz-yok tarih-bildirir'),(sy,'uyumlu uyumsuz tartismali bakilmadi'),(ce,'yok var tartismali bakilmadi')):
                    if v not in g.split(): print('SEÇENEK',f,n,rid,v); hata+=1
                met=''
                if asil:
                    kit,yer,ali=asil.split('@',2); s,a=map(int,yer.split(':')); met,_=bul(kit,s,a,ali); kul.add(kit)
                    if not met: print('RİVAYET METNİ YOK',f,n,rid); hata+=1; met=ali
                R.append([rid,oz,met,ilk,tab,isn,sih,huk,kal,'',sy,ce,(nt+('; ' if nt and ol else '')+(f'Olay: {ol}' if ol else ''))])
            elif p[0]=='A':
                _,pid,kits,kat,son,nt=p
                if pid not in pas: print('PASAJ YOK',f,n,pid); hata+=1
                for k in kits.split(','): kul.add(k); AR.append([pid,KY[k][0],kat,son,nt])
        except ValueError as e: print('BİÇİM',f,n,len(p),e); hata+=1
    def yaz(ad,kol,r):
        y=f'{S}/{ad}.veri.csv'
        with open(y+'.tmp','w',newline='') as f: w=csv.writer(f); w.writerow(kol); w.writerows(r)
        os.replace(y+'.tmp',y)
    yaz('taniklar','tanik_id,pasaj_id,birim_id,katman,kaynak_id,yer,asil_metin,turkce,soz_kimin,kok,yon,okuma,not'.split(','),T)
    yaz('rivayetler','rivayet_id,ozet,asil_metin,ilk_soyleyen,tabaka,isnad,sihhat,hukmu_veren,kalip,olay_id,siyak_uyumu,tarih_celiskisi,not'.split(','),R)
    # bulundu kayitlari taniklardan türetilir
    g={(a[0],a[1],a[2]) for a in AR}
    for t in T:
        if t[1] and (t[1],t[4],t[3]) not in g: g.add((t[1],t[4],t[3])); AR.append([t[1],t[4],t[3],'bulundu',''])
    var={(a[0],a[1]) for a in AR}
    import ozet as OZ
    for (s,a,b),(pp,Z) in BOL.items():
        cik={z['k'] for z in Z.values()}|{e[0] for z in Z.values() for e in z['es']}
        q=max(pp,key=lambda q:int(q['ayet_son'])-int(q['ayet_bas']))['pasaj_id']
        for k in KY:
            if k in('MK','DZ') or (q,KY[k][0]) in var: continue   # Derveze için yalnız elle yazılan arama satırları geçerli
            bl=[1 for x,y in aralik(k,s) if (x,y)!=(0,0) and not(y<a or x>b)]
            if not bl: AR.append([q,KY[k][0],'bag','metin-yok','']); kul.add(k)
            elif k not in cik: AR.append([q,KY[k][0],'bag','bulunamadi','Muhatap, dönem, amaç ve sebep bildiren cümleler tarandı; öne çıkan yok. Bölümün tamamı okunmadı']); kul.add(k)
    # tanığı olan 'bulunamadi' satırı 'bulundu' olur (sistem kolunun tanıkları da sayılır)
    tv={(t[1],t[4],t[3]):t[5] for t in reversed(T)}; sis=set()
    with open(f'{S}/taniklar.sistem.csv',newline='') as f:
        for t in csv.DictReader(f):
            if t['pasaj_id']: tv.setdefault((t['pasaj_id'],t['kaynak_id'],t['katman']),t['yer']); sis.add((t['pasaj_id'],t['kaynak_id'],t['katman']))
    ax={}
    for a in AR:
        q=(a[0],a[1],a[2])
        if a[3] in('bulunamadi','metin-yok') and q in tv: a=[*q,'bulundu',f'Bulunduğu yer: {tv[q]}']
        ax.setdefault(q,a)
    for q in sorted(sis-set(ax)): ax[q]=[*q,'bulundu',f'Bulunduğu yer: {tv[q]}']
    yaz('aramalar','pasaj_id,kaynak_id,katman,sonuc,not'.split(','),list(ax.values()))
    kr=[]
    for k in KY:
        if k not in kul or k=='DZ': continue   # Derveze'nin künyesi kaynaklar.siralama.csv'de
        i,ad,yz,vh,yl,dl,tr,dz=KY[k]; nt=''
        if k=='VE': nt='Tefsir verisinde 31 sure yok (kaynakta dosya bulunmuyor)'
        if k=='AS': nt='Kullanılan metinde her surenin girişi bir önceki surenin son ayet dosyasının sonunda duruyor'
        if k=='MM': nt="Rivayetleri kaynak ve sıhhat notuyla derler; kendi başına yeni tanık değildir. Mukātil b. Süleyman'ın (ö. 150) tefsirini de içerir"
        if k=='DM': nt='Kamer 41-42 metni neredeyse boş'
        if k=='MK': nt="Mevsûatü't-tefsîri'l-me'sûr içindeki aynen alıntılardan okundu"
        kr.append([i,ad,yz,vh or '',yl,dl,tr,A+dz+'/','ikinci-elden' if k=='MK' else 'tam-metin','ilgili-bolumler','telifli' if k in('AS','MF','MM','VE','SN') else 'kamu-mali',nt])
    yaz('kaynaklar','kaynak_id,ad,yazar,vefat_hicri,yil,dil,tur,adres,erisim,okuma,telif,not'.split(','),kr)
    json.dump(CER,open(f'{W}/cikti/cerceve2.json','w'),ensure_ascii=False)
    json.dump(_OB,open(f'{W}/cikti/bul_onbellek.json','w'),ensure_ascii=False); json.dump(_AR or {},open(f'{W}/cikti/aralik.json','w'))
    print('tanık',len(T),'rivayet',len(R),'arama',len(ax),'kaynak',len(kr),'hata',hata)
if __name__=='__main__': ana()
