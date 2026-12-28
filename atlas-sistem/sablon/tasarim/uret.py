#!/usr/bin/env python3
"""Olay sayfası üreticisi.  python3 uret.py <olay klasörü>
Okur: metin.md, taniklar.jsonl, sayfa.json.  Yazar: <cikti>.html.  Ayarların açıklaması: TASARIM.md, "Üretici"."""
import re,os,sys,json,html,base64,random
from collections import Counter
T=os.path.dirname(os.path.abspath(__file__));D=os.path.abspath(sys.argv[1])
oku=lambda p:open(p,encoding='utf-8').read()
uyari=[];dusen=[]          # dusen: sayfada bilerek gösterilmeyen satırlar (kapsam denetimine girmez)
md=oku(D+'/metin.md');A=json.loads(oku(D+'/sayfa.json'))
rec=[json.loads(l) for l in oku(D+'/taniklar.jsonl').split('\n') if l.strip()]
ONEK=Counter(r['id'].rsplit('-',1)[0]+'-' for r in rec).most_common(1)[0][0]
NO=lambda r:r['id'].rsplit('-',1)[1]
R={NO(r):r for r in rec};assert len(R)==len(rec),'aynı numaralı iki tanık var'
e_=lambda s:html.escape(str(s or ''))
# ---------- yazı dönüştürme
_a='\u0600-\u06ff\u0750-\u077f\ufb50-\ufdff\ufe70-\ufeff'
AR=re.compile('['+_a+'](?:['+_a+r'\s.,:«»()*]*['+_a+'])?')
UST='⁰¹²³⁴⁵⁶⁷⁸⁹'
def inl(t):
    t=html.escape(t.strip(),quote=False);t=re.sub(r'&lt;br\s*/?&gt;','<br>',t);code=[]
    def c(m): code.append(m[1]);return '\x00%d\x00'%(len(code)-1)
    t=re.sub(r'`([^`]+)`',c,t);t=re.sub(r'(?<![\w/-])('+re.escape(ONEK)+r'\d+)\b',c,t)
    t=AR.sub(lambda m:'<bdi class="ar" lang="ar" dir="rtl">'+m[0].replace('*','۞')+'</bdi>',t)
    t=re.sub(r'\[([^\]]+)\]\((?!http)[^)]+\)',r'\1',t)
    t=re.sub(r'\[([^\]]+)\]\((http[^)\s]+)\)',r'<a href="\2" target="_blank" rel="noopener">\1</a>',t)
    t=re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',t);t=re.sub(r'\*(.+?)\*',r'<em>\1</em>',t).replace('۞','*')
    def back(m):
        s=code[int(m[1])];q=re.fullmatch('(?:'+re.escape(ONEK)+r')?(\d{2,3})',s)
        if q and q[1] in R: return '<a class="tk" href="#t%s">%s</a>'%(q[1],q[1])
        if s.startswith(ONEK): uyari.append('taniklar.jsonl içinde yok: '+s)
        return '<bdi class="ar" lang="ar" dir="rtl">%s</bdi>'%s if AR.search(s) else '<code>%s</code>'%s
    return re.sub('\x00(\\d+)\x00',back,t)
def cells(l): return [x.strip().replace('\x01','|') for x in l.strip().replace('\\|','\x01').strip('|').split('|')]
def satirlar(t):
    L=[l for l in t.split('\n') if l.startswith('|')];return (cells(L[0]),[cells(x) for x in L[2:]]) if len(L)>2 else ([],[])
def tablo(L):
    h,b=cells(L[0]),[cells(x) for x in L[2:]]
    return '<div class="tw" tabindex="0"><table><thead><tr>'+''.join('<th scope="col">%s</th>'%inl(x) for x in h)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>%s</td>'%inl(x) for x in r)+'</tr>' for r in b)+'</tbody></table></div>'
yalin=lambda s:re.sub(r'^\*\*(.*)\*\*$',r'\1',s)
def kartlar(L,tur):
    """Geniş tabloyu kart yapar. Sütun sayısı beklenenden farklıysa tablo olarak bırakır."""
    h,b=cells(L[0]),[cells(x) for x in L[2:]];n={'dunya':4,'kisi':4,'tas':5}[tur]
    if any(len(r)!=n for r in b): return tablo(L)
    dusen.append(L[0])
    if tur=='dunya': return '<div class="g3">'+''.join('<div class="card"><div class="kick">%s</div><h4>%s</h4><p>%s</p><p class="muted">%s</p></div>'%tuple(inl(yalin(c)) if i==0 else inl(c) for i,c in enumerate(r)) for r in b)+'</div>'
    if tur=='tas': return '<div class="g3">'+''.join('<div class="card"><div class="kick">%s</div><h4>%s</h4><p class="muted">%s</p><p>%s</p><p class="muted">%s</p></div>'%tuple(map(inl,(r[1],r[0].replace('**',''),r[2],r[3],r[4]))) for r in b)+'</div>'
    return ''.join('<div class="card tab"><h4>%s</h4><p>%s</p><div class="g2"><div class="step"><b>%s</b><br>%s</div><div class="step"><b>%s</b><br>%s</div></div></div>'%(inl(r[0]),inl(r[1]),inl(h[2]),inl(r[2]),inl(h[3]),inl(r[3])) for r in b)
# ---------- şemalar
def etiket(s): return re.sub(r'\s*<br\s*/?>\s*',' · ',s.strip().strip('"')).strip()
DUG=r'([\w.-]+?)\s*(?:\[\[?"(.*?)"\]\]?|\(\(?\[?"(.*?)"\]?\)\)?|\{"(.*?)"\}|\[\[?([^"].*?)\]\]?|\(\(?\[?([^"].*?)\]?\)\)?|\{([^"].*?)\})'  # tırnaklı etiket ancak tırnakta biter
def sema(t):
    """Mermaid akış şemasını kart ve yol listesine çevirir."""
    ad={};grup=[];ic=None;ok=[];dis=[]
    for l in t.split('\n')[1:]:
        l=l.strip()
        if not l or re.match(r'(style|classDef|class|linkStyle|direction|%%)',l): continue
        m=re.match(r'subgraph\s+(?:[\w-]+\s*\[\s*"?(.*?)"?\s*\]|"?(.*?)"?)$',l)
        if m: ic=(etiket(m[1] or m[2]),[]);grup.append(ic);continue
        if l=='end': ic=None;continue
        yer=[]
        def al(m):
            k=m[1];ad[k]=etiket(next(x for x in m.groups()[1:] if x is not None));yer.append(k);return k
        y=re.sub(r'(?<![\w|])'+DUG+r'(?=\s*(?:$|[-=.&;]|<-))',al,l)
        (ic[1] if ic else dis).extend(k for k in yer if k not in (ic[1] if ic else dis))
        y=re.sub(r'(--|==|-\.)\s+"?([^|>]+?)"?\s+(-->|==>|\.->)',r'-->|\2|',y)
        p=re.split(r'\s*(?:<?-->|---|==>|-\.->|-\.-)\s*(?:\|"?(.*?)"?\|)?\s*',y.rstrip(';'))
        for i in range(0,len(p)-2,2):
            ok+=[(a.strip(),b.strip(),p[i+1] or '') for a in p[i].split('&') for b in p[i+2].split('&')]
    n=lambda k:inl(ad.get(k,k));o=''
    if grup: o='<div class="g3">'+''.join('<div class="card kol"><div class="kick">%s</div>%s</div>'%(inl(g),'<div class="arr">↓</div>'.join('<div class="step">%s</div>'%n(k) for k in ks)) for g,ks in grup)+'</div>'
    ki={k:g for g,ks in grup for k in ks};gor=ok if not grup else [x for x in ok if x[2] or ki.get(x[0])!=ki.get(x[1]) and x[0] in ki and x[1] in ki]
    if gor: o+='<ol class="flow">'+''.join('<li class="card"><b>%s <span class="arr" style="display:inline">→</span> %s</b>%s</li>'%(n(a),n(b),'<span>%s</span>'%inl(etiket(x)) if x else '') for a,b,x in gor)+'</ol>'
    tek=[k for k in dis if not any(k in x[:2] for x in ok)]
    return o+''.join('<p>%s</p>'%n(k) for k in tek)
def grafik(t):
    L=[l for l in t.split('\n')[1:] if l.strip()];ay=[l for l in L if re.match(r'(type|horizontal|stacked|target):',l)];V=[l for l in L if l not in ay]
    try: d=[(a,float(b)) for a,b in (x.rsplit(',',1) for x in V[1:])]
    except ValueError:
        uyari.append('grafik okunamadı, düz yazı olarak kondu');return '<pre>%s</pre>'%e_('\n'.join(V))
    if V[0].count(',')!=1: uyari.append('çok sütunlu grafik düz yazı olarak kondu');return '<pre>%s</pre>'%e_('\n'.join(V))
    en=max(v for _,v in d) or 1;yz=lambda v:(f'{int(v):,}'.replace(',','.') if v==int(v) else str(v).replace('.',','))
    return '<div class="card"><p class="muted">%s</p>'%inl(' · '.join(V[0].rsplit(',',1)))+''.join('<div class="bar"><div><span>%s</span><b>%s</b></div><i style="width:%.2f%%"></i></div>'%(inl(n),yz(v),max(.3,v/en*100)) for n,v in d)+'</div>'
def blocks(t,kart=None,sema_yerine=None):
    """Markdown -> HTML. kart: ilk tablo bu türde kart olur. sema_yerine: ilk şemanın yerine konacak hazır HTML."""
    L=t.split('\n');o=[];i=0;st=[];durum=dict(k=kart,s=sema_yerine)
    def close():
        while st: o.append('</li></%s>'%st.pop()[1])
    while i<len(L):
        l=L[i];m=re.match(r'^(\s*)([-*]|\d+\.)\s+(.*)',l)
        if l.strip().startswith('```'):
            close();j=i+1
            while j<len(L) and not L[j].strip().startswith('```'): j+=1
            g='\n'.join(L[i+1:j]);d=l.strip()[3:].strip()
            if d=='mermaid':
                if durum['s'] is not None: o.append(durum['s']);durum['s']='' 
                else: o.append(sema(g))
            elif d=='chart': o.append(grafik('\n'+g))
            else: o.append('<pre>%s</pre>'%e_(g))
            i=j
        elif l.startswith('|'):
            close();j=i
            while j<len(L) and L[j].startswith('|'): j+=1
            if durum['k']: o.append(kartlar(L[i:j],durum['k']));durum['k']=None
            else: o.append(tablo(L[i:j]))
            i=j-1
        elif m:
            ind=len(m[1]);tag='ul' if m[2] in '-*' else 'ol'
            while st and st[-1][0]>ind: o.append('</li></%s>'%st.pop()[1])
            if st and st[-1][0]==ind: o.append('</li>')
            else: st.append((ind,tag));o.append('<%s>'%tag if tag=='ul' or m[2]=='1.' else '<ol start="%s">'%m[2][:-1])
            o.append('<li>'+inl(m[3]))
        elif l.startswith('#'): close();n=min(4,max(3,len(l)-len(l.lstrip('#'))));o.append('<h%d>%s</h%d>'%(n,inl(l.lstrip('# ')),n))
        elif l.startswith('<details'): close();o.append('<details class="card">')
        elif l.startswith('<summary'): o.append(re.sub(r'<summary>(.*)</summary>',lambda m:'<summary><span>'+inl(re.sub('</?[a-z]+>','',m[1]))+'</span></summary>',l))
        elif l.startswith('</details'): close();o.append(l)
        elif l.startswith('>'):
            close();j=i;q=[]
            while j<len(L) and L[j].startswith('>'): q.append(L[j][1:].strip());j+=1
            o.append('<blockquote dir="auto">'+'<br>'.join(inl(x) for x in q if x)+'</blockquote>');i=j-1
        elif l.strip() and l.strip()!='---':
            if st and l.startswith(' '): o.append('<br>'+inl(l))
            else: close();o.append('<p>'+inl(l)+'</p>')
        i+=1
    close();return '\n'.join(o)
# ---------- modüller
onayli=bool(re.search(r'(?m)^`?DENETİM:.*\bonaylandı\b',md))
md=re.sub(r'(?ms)^`?DENETİM:.*?(?=^#|\Z)','',md)  # denetçinin notu okura gösterilmez
md=re.sub(r'`(\[T-[^`\]]+\])`',r'\1',md)  # ters tırnaklı tanık kodu da numaralı işarete döner
md=re.sub(r'`('+re.escape(ONEK)+r'\d+(?:, '+re.escape(ONEK)+r'\d+)+)`',lambda m:', '.join('`%s`'%x for x in m[1].split(', ')),md)  # tek tırnakta birden çok tanık kodu
Pr=re.split(r'(?m)^## Modül [IVX]+\b.*$',md);Bs=re.findall(r'(?m)^## Modül ([IVX]+)\b',md)
assert Bs=='I II III IV V VI VII VIII IX X XI XII'.split(),('12 modül sırayla bulunmalı',Bs)
M=dict(zip(Bs,Pr[1:]))
def bol(t):
    """'### ' başlıklarına ayır: (giriş, [(numara, başlık satırı, gövde)])"""
    p=re.split(r'(?m)^(### .*)$',t);return p[0].replace('\n---','\n'),[((re.match(r'### (\d+\.\d+)',p[i]) or ['',''])[1],p[i],p[i+1]) for i in range(1,len(p),2)]
def bolum(no):
    for k in M:
        for n,b,g in bol(M[k])[1]:
            if n==no: return g
        for n,b,g in bol(M[k])[1]:
            if b[4:].strip()==no: return g  # numarasız ### başlık
    m=re.fullmatch(r'([IVX]+)#(\d+)',no)  # "IX#1": modülün 1. tablosu
    if m: return re.findall(r'(?m)(?:^\|.*\n?)+',M[m[1]])[int(m[2])-1]
    m=re.search(r'(?ms)^\*\*%s\*\*\s*\n(.*?)(?=^#|^---|^\*\*|\Z)'%re.escape(no),md)  # numarasız kalın başlık
    if m: return m[1]
    raise SystemExit('metin.md içinde ### %s bölümü yok'%no)
def alan(k):
    m=re.search(r'\*\*%s:?\*\*:?\s*(.*)'%k,M['I'])
    if not m and k=='Başlık': m=re.search(r'(?m)^# (?:Olay )?#?[\w-]*\s*[—|·•]\s*(.+)$',md)  # başlık yalnız ilk satırda
    if not m: m=re.search(r'(?m)^%s:\s*(.+)$'%k,md)  # düz "CÜMLE: ..." satırı
    assert m,'Modül I içinde "%s" yok'%k;return re.sub(r'\s*\(`O-[^`]+`\)\s*$','',m[1])  # olay kodu kapakta gösterilmez
# ---------- anlatı
sayi=lambda s:str(int(''.join(str(UST.index(c)) for c in s)));notlar={};par=[]
for p in re.split(r'\n\s*\n',M['IV']):
    p=p.strip();p=re.sub(r'^\*\*Kenar notu (\d+)\.\*\*',r'> **Kenar Notu \1.**',p);m=re.match(r'>\s*\*\*\s*(?:Kenar Notu|Not)\s*(\d+)\s*(?:\((.*?)\))?\s*[:.]?\s*\*\*:?\s*(.*)',p,re.S)
    if m:
        for q in re.split(r'\n(?=>\s*\*\*\s*(?:Kenar Notu|Not)\s*\d)',p):
            m=re.match(r'>\s*\*\*\s*(?:Kenar Notu|Not)\s*(\d+)\s*(?:\((.*?)\))?\s*[:.]?\s*\*\*:?\s*(.*)',q,re.S);notlar[m[1]]=(m[2] or '',re.sub(r'\n>\s?',' ',m[3]))
    elif p.startswith('#'):
        g=p.split('\n',1)
        if len(g)>1 and g[1].strip(): par.append(g[1].strip())
    elif p and p!='---': par.append(p)
# "kenar" kullanılıyorsa numarasız "> **Başlık.** metin" notları açılır kenar notu olur; "sema_al" baştaki paragrafları "Kaynaklar yan yana"ya taşır
ADN=any('kenar' in x for k in('once','sahneler','sonra') for x in A.get(k,[]));adli={}
if ADN:
    for p in par[:]:
        for q in re.split(r'\n>[ \t]*\n(?=>\s*\*\*Kenar Notu \d)',p):  # tek alıntı bloğunda birden çok not olabilir
            m=re.match(r'>\s*\*\*(.+?)\.?\*\*\s*(.*)',q,re.S)
            if m:
                adli[re.sub(r'^Kenar Notu \d+ — (.*?):?$',r'\1',m[1])]=re.sub(r'\n>\s?',' ',m[2])
                if p in par: par.remove(p)
tasinan=[par.pop(0) for _ in range(A.get('sema_al',0))]
REF=re.compile('(?<=[.,;:!?)»”’"*])['+UST+']+');kull=set()
def paragraf(L):
    o='';ns=[]
    for p in L:
        def al(m):
            if sayi(m[0]) in notlar: ns.append(sayi(m[0]));return ''
            return m[0]
        p=REF.sub(al,p);o+='<p>'+inl(p.replace('\n',' '))+'</p>' if not re.match(r'([-*>|#]|\d+\.|```)',p) else blocks(p)
    kull.update(ns)
    return o+''.join('<details class="kenar"><summary>Kenar notu%s</summary><p>%s</p></details>'%(': '+inl(notlar[n][0]) if notlar[n][0] else '',inl(notlar[n][1])) for n in dict.fromkeys(ns))
once,sahne,sonra=A.get('once',[]),A.get('sahneler',[]),A.get('sonra',[])
top=sum(x.get('adet',1) for x in once+sahne+sonra)
if top!=len(par):
    for i,p in enumerate(par): print(i+1,p[:110].replace('\n',' '))
    raise SystemExit('Modül IV içinde %d paragraf var, sayfa.json %d paragraf yerleştiriyor.'%(len(par),top))
_s=iter(par);sirada=lambda x:paragraf([next(_s) for _ in range(x.get('adet',1))])+''.join('<details class="kenar"><summary>Kenar notu: %s</summary><p>%s</p></details>'%(inl(n.replace('Kenar notu · ','')),inl(adli.pop(n))) for n in x.get('kenar',[]))
kart=lambda x:'<li>%s<article>%s%s</article></li>'%('<div class="yil">%s</div>'%x['yil'] if x.get('yil') else '','<h2>%s</h2>'%x['baslik'],sirada(x))
h_once=''.join(map(kart,once))
h_sahne=''.join('<li><p class="yil">%s</p><h2>%s</h2>%s%s</li>'%(x['yil'],x['baslik'],sirada(x),'<p class="uzak">%s</p>'%x['ek'] if x.get('ek') else '') for x in sahne)
h_sonra=''.join(map(kart,sonra))
assert not adli,('yerleşmeyen kenar notları',list(adli))
bos=[n for n in notlar if n not in kull]
if bos: uyari.append('metinde işareti olmayan kenar notları: '+', '.join(bos))
# ---------- harita: enlem/boylam -> ortak düzlem
X=lambda lon:round((lon-33)/18*1100,3);Y=lambda lat:round((33.5-lat)/22.3*1549,3)
KAT=dict(  # dosya, batı, doğu, güney, kuzey
 bolge=('bolge.webp',33,51,11.2,33.5),genel=('genel.webp',24,60,10,43),dunya=('dunya.webp',-20,120,-12,62),
 **{'mekke-bolge':('mekke-bolge.webp',39.701,40.04869,21.30027,21.52953),'mekke-sehir':('mekke-sehir.webp',39.81077,39.84165,21.40803,21.43697),
    'medine-bolge':('medine-bolge.webp',39.42353,39.81643,24.30373,24.61629),'medine-sehir':('medine-sehir.webp',39.58741,39.63479,24.4455,24.4889)})
HJ=None;h_harita=''
if sahne:
    H=A['harita'];yer=H['yerler']
    for x in sahne:
        for a in x['vurgu']: assert a in yer,'haritada yeri yok: '+a
    def nokta(p):
        if isinstance(p,str): return X(yer[p]['b']),Y(yer[p]['e'])
        return X(p[0]),Y(p[1])
    def rota(y):
        """Durak: yer adı. Aradaki [boylam, enlem] kavis noktasıdır; yoksa hafif kavis verilir."""
        d='M%g %g'%nokta(y[0]);son=nokta(y[0]);k=None
        for p in y[1:]:
            if not isinstance(p,str) : k=nokta(p);continue
            n=nokta(p);c=k or ((son[0]+n[0])/2+(son[1]-n[1])*.12,(son[1]+n[1])/2+(n[0]-son[0])*.12);d+='Q%g %g %g %g'%(*c,*n);son=n;k=None
        if k: d+='L%g %g'%k  # sonda çıplak nokta: yol orada yarım kalır
        return d
    HJ=dict(P={a:nokta(a) for a in yer},R=[[','.join(map(str,r['sahne'])),rota(r['yol']),bool(r.get('kesik'))] for r in H.get('yollar',[])],V=[[X(x['bak'][0]),Y(x['bak'][1]),round(x['bak'][2]/22.3*1549,3)] for x in sahne],G=[x['vurgu'] for x in sahne],Y=[bool(x.get('yalniz')) for x in sahne],K=[a for a in yer if yer[a].get('sessiz')],O=[a for a in yer if yer[a].get('sol')])
    ks=H.get('katman',['bolge']);im=''
    for i,k in enumerate(ks):
        dos,b,d,g,ku=KAT[k];im+='<image href="data:image/webp;base64,%s" x="%g" y="%g" width="%g" height="%g" preserveAspectRatio="none"/>'%(base64.b64encode(open(T+'/../harita/'+dos,'rb').read()).decode(),X(b),Y(ku),X(d)-X(b),Y(g)-Y(ku))
        if i==0: cer=(X(b),Y(ku),X(d)-X(b),Y(g)-Y(ku))
    x0,y0,w0,h0=cer
    rect='<rect x="%g" y="%g" width="%g" height="%g" fill="#171b38" opacity=".2"/><rect x="%g" y="%g" width="%g" height="%g" fill="url(#a)"/><rect x="%g" y="%g" width="%g" height="%g" fill="url(#b)"/>'%(x0,y0,w0+1,h0,x0-1,y0,w0+2,h0,x0,y0-1,w0,h0+2)
    h_harita='<div class="harita"><svg id="h" preserveAspectRatio="xMidYMid slice" role="img" aria-label="%s"><defs><linearGradient id="a"><stop stop-color="#171b38"/><stop offset=".16" stop-color="#171b38" stop-opacity="0"/><stop offset=".84" stop-color="#171b38" stop-opacity="0"/><stop offset="1" stop-color="#171b38"/></linearGradient><linearGradient id="b" x2="0" y2="1"><stop stop-color="#171b38"/><stop offset=".05" stop-color="#171b38" stop-opacity="0"/><stop offset=".95" stop-color="#171b38" stop-opacity="0"/><stop offset="1" stop-color="#171b38"/></linearGradient></defs>'%e_(H['tarif'])+im+rect+'<g id="r"></g><g id="n"></g></svg><div class="zaman" id="z">'+''.join('<button>%s</button>'%x['kisa'] for x in sahne)+'</div></div>'
HK='<details class="harita-kaynak"><summary>Haritanın kaynağı</summary><p>%s Yer işaretleri yaklaşıktır, çizgiler yönü gösterir, gerçek yol güzergâhı değildir.</p></details>'%((('Mekke ve Medine çevresi: Copernicus uydu yüksekliği. Contains modified Copernicus data. © DLR e.V. 2010–2014, © Airbus Defence and Space GmbH 2014–2018, provided under COPERNICUS by the European Union and ESA; all rights reserved. ' if any('-' in k for k in ks) else '')+'Yükseklik: AWS Terrain Tiles (SRTM, GMTED2010, ETOPO1). Kıyılar, göller ve ırmaklar: Natural Earth. Kıyı çizgisi bugünküdür.')) if sahne else ''
# ---------- orta sayfa (ayet ya da rivayet)
OR=A.get('orta');h_orta='';kulB=set();OAD='Ayet'
if OR:
    OAD=OR.get('ad','Ayet');duz=lambda s:re.sub(r'[*`>\s]+','',s)
    if 'tablo' in OR:  # sütunlar: no, Arapça, Türkçe
        tb=satirlar(bolum(OR['tablo']))[1];kulB.add(OR['tablo']);sat=[(re.sub(r'\D+$','',yalin(r[0]).split(':')[-1].strip('* ')) or str(i+1),r[1],r[2]) for i,r in enumerate(tb)]
        assert sat,'orta tablo boş';dusen+=[l for l in bolum(OR['tablo']).split('\n') if l.startswith('|')][:1]
    else:
        sat=[(str(i+1),x.get('ar',''),x['tr']) for i,x in enumerate(OR['satirlar'])];dm=duz(md)
        for _,a,t in sat:
            for z in (a,t): assert duz(z) in dm,'orta metin metin.md içinde aynen geçmiyor: '+z[:80]
    ek=OR.get('ek','%s');ET={str(i+1):x['kim'] for i,x in enumerate(OR.get('satirlar',[])) if x.get('kim')};et=lambda n:ET.get(n) or ek%n
    ayet=''.join('<button class="ay" data-n="%s" data-k="%s">%s<span class="me">%s<small>%s</small></span></button>'%(n,e_(et(n)),'<span class="ar" lang="ar">%s</span>'%a.strip('* ') if a else '',inl(t),et(n)) for n,a,t in sat)
    def notc(L):
        o=''
        for x in L:
            g=bolum(x['bolum']);kulB.add(x['bolum'])
            if x.get('tur')=='baslikli':  # çok sütunlu tablo: hücre, sütun adıyla yazılır; "—" ve Tanık satırı atlanır
                h,b=satirlar(g);tm=lambda c:c.replace('**','').strip()
                it=['<b class="gb">%s</b><br>%s'%(inl(tm(r[0])),'<br>'.join('<i>%s:</i> %s'%(inl(tm(k)),inl(c)) for k,c in zip(h[1:],r[1:]) if tm(c)!='—')) for r in b if tm(r[0])!='Tanık']
            elif x.get('tur')=='tablo':
                h,b=satirlar(g);dusen.extend([l for l in g.split('\n') if l.startswith('|')][:1]);it=['<b class="gb">%s</b><i class="yer">%s</i><br>%s'%(inl(r[1].replace('**','')),inl(r[2].replace('**','')),' '.join(inl(c) if i<len(r)-4 else inl('('+c+')') for i,c in enumerate(r[3:]))) if x.get('bas')=='1,2' else '<b class="gb">%s</b><br>%s'%(inl(r[0].replace('**','')),'<br>'.join(inl(c) for c in r[1:])) for r in b]
            else: it=[inl(re.sub(r'\n\s+',' ',z)) for z in re.findall(r'(?m)^(?:-|\*|\d+\.) (.*(?:\n +.*)*)',g)]
            sec=x.get('sira') or list(range(1,len(it)+1));a=x['a'];yerlesen.setdefault(x['bolum'],[set(),len(it)])[0].update(sec)
            o+=''.join('<div class="not" data-a="%s">%s</div>'%(a if isinstance(a,str) else a[j],it[s-1]) for j,s in enumerate(sec))
        return o
    yerlesen={};sol,sag=(notc(OR[k]['notlar']) for k in('sol','sag'))
    for b,(s,n) in yerlesen.items():
        if len(s)<n: uyari.append('%s bölümünde orta sayfaya konmayan not: %s'%(b,sorted(set(range(1,n+1))-s)))
    lis={x['bolum'] for k in('sol','sag') for x in OR[k]['notlar'] if x.get('tur') not in('tablo','baslikli')}  # yalnız listesi nota dönen bölümün maddeleri düşer
    kalan=lambda b:'\n'.join(l for l in bolum(b).split('\n') if not l.startswith('|') and not (b in lis and re.match(r'(-|\*|\d+\.) |  +\S',l)))
    gi,bl=bol(M['V']);nuz=blocks(gi)+''.join(blocks(kalan(b)) for b in sorted(kulB,key=lambda s:[int(z) for z in re.findall(r'\d+',s)]))+''.join(blocks(b+'\n'+g) for n,b,g in bl if n not in kulB)
    if 'tablo' not in OR: nuz='';kulB=set()  # ortada rivayet varsa Modül V ve notların asılları kaynak odasında kalır
    h_orta='<section class="ayet" id="ayet"><header><h2>%s</h2><p>%s</p></header><div class="yaprak"><div class="cerceve"><div class="yan"><h3>%s</h3>%s</div><div class="m">%s</div><div class="yan"><h3>%s</h3>%s</div></div></div><p class="ipucu" id="ip" aria-live="polite">%s</p><div class="dar">%s</div></section>'%(OR['baslik'],OR['alt'],OR['sol']['baslik'],sol,ayet,OR['sag']['baslik'],sag,OR.get('ipucu','Bir ayete dokunun, onunla ilgili notlar işaretlensin.'),nuz)
# ---------- kaynak odası
def modul(k,kart=None,sema_yerine=None,atla=()):
    gi,bl=bol(M[k]);o=blocks(gi,kart if '\n|' in gi else None,sema_yerine if '```mermaid' in gi else None)
    if '\n|' in gi: kart=None
    for n,b,g in bl:
        if n in atla: continue
        sy=sema_yerine if '```mermaid' in g else None
        its=re.split(r'(?m)^(?=\d+\. )',g) if k=='VIII' else []
        if len(its)>2: o+=blocks(b+'\n'+its[0],kart)+''.join('<div class="card tab prose">%s</div>'%blocks('\n'.join(re.sub('^   ?','',q) for q in re.sub(r'^\d+\. ','',x).split('\n')).replace(':\n- ',':\n\n- ',1)) for x in its[1:])
        else: o+=blocks(b+'\n'+g,kart,sy)
        if '\n|' in g: kart=None
    return o
akis=kol=None
if A.get('akis'): akis='<ol class="flow">'+''.join('<li class="card"><b>%s</b><span>%s</span></li>'%tuple(x) for x in A['akis']['kart'])+'</ol>'+('<p class="muted">%s</p>'%A['akis']['ek'] if A['akis'].get('ek') else '')
if A.get('kollar'):
    K=A['kollar'];kol='<div class="g4">'+''.join('<div class="card kol"><div class="kick">%s</div>%s</div>'%(t,'<div class="arr">↓</div>'.join('<div class="step">%s</div>'%inl(s) for s in x)) for t,x in K['kart'])+'</div>'
    if K.get('arka'): kol+='<h3>%s</h3><div class="g3">'%K['arka_baslik']+''.join('<div class="card dash">%s</div>'%inl(x) for x in K['arka'])+'</div>'
KN=dict(kuran="Kur'an",hadis='Hadis',siyer_tarih='Siyer & tarih',tefsir='Tefsir',epigrafi='Epigrafi',eski_metin='Eski metin',akademi='Akademi')
ON=dict(birincil_okundu='Aslı okundu',ceviri_okundu='Çevirisi okundu',ozet_okundu='Özeti okundu',ikincil_aktarim='Başka kaynaktan aktarıldı')
def tanik(r):
    u=r.get('baglanti') or '';links=re.findall(r'https?://[^\s;,|]+(?:,[^\s;|]+)*',u) if isinstance(u,str) else u
    return '<article id="t%s" class="card tan" data-k="%s" data-o="%s"><div class="row"><span class="kick">%s</span><small class="tag">%s</small></div><h4>%s</h4><p class="muted">%s<br>%s · %s</p><p dir="auto">%s</p>%s<p>%s</p></article>'%(NO(r),r['katman'],r['okuma_durumu'],KN.get(r['katman'],r['katman']),ON[r['okuma_durumu']],e_(r['kaynak_adi']),e_(r['yazar_ravi']),e_(r['yer_no']),e_(r['tarih_tabakasi']),inl(r['ozet_ve_alinti']),'<details><summary>İhtilaf notu ▾</summary><p>%s</p></details>'%inl(r['ihtilaf_notu']) if r.get('ihtilaf_notu') else '',' · '.join('<a href="%s" target="_blank" rel="noopener">Kaynağı aç%s</a>'%(e_(x),' %d'%(i+1) if len(links)>1 else '') for i,x in enumerate(links)))
def arsiv():
    gi,bl=bol(M['XII']);ks=[x for x in KN if any(r['katman']==x for r in rec)]
    return blocks(gi)+(blocks(bl[0][2]) if bl else '')+'<div class="pills" id="kf"><button data-k="">Tümü (%d)</button>'%len(rec)+''.join('<button data-k="%s">%s (%d)</button>'%(x,KN[x],sum(r['katman']==x for r in rec)) for x in ks)+'</div><div class="filt"><select id="of" aria-label="Okunma durumu"><option value="">Bütün okunma durumları</option>'+''.join('<option value="%s">%s</option>'%x for x in ON.items())+'</select><input id="q" type="search" aria-label="Kaynaklarda ara" placeholder="Kaynaklarda ara"><small id="cnt" aria-live="polite"></small></div><div class="g3" id="tg">'+''.join(map(tanik,rec))+'</div>'+''.join(blocks(re.sub(r'\s*\(`?SABLON.*$','',b)+'\n'+g) for _,b,g in bl[1:])
i0,i1=bol(M['I'])
oda=[('tarih','Tarihler nasıl hesaplandı?',''.join(blocks(b+'\n'+g) for _,b,g in i1)+'<h3>Kayıt bilgileri</h3>'+blocks(i0)),
 ('yerler','Olayın geçtiği yerler',modul('II',sema_yerine=akis)+HK),('dunya','O yıllarda dünyada ne oluyordu?',modul('III','dunya')),('kisiler','Kişiler ve topluluklar',modul('X','kisi'))]
if not OR or 'tablo' not in OR: oda.append(('kuran','Kur’an ile bağı',modul('V')))
oda+=[('rivayet','Hadis, siyer ve tarih kitapları',modul('VI',atla=kulB)),('tas','Taş yazıtlar ve eski metinler',modul('VIII','tas')),('kiyas','Kaynaklar yan yana',('<h3>Anlatının dalları</h3>'+blocks('\n\n'.join(tasinan)) if tasinan else '')+modul('IX')),('kollar','Bilgi bize hangi yollardan ulaştı?',modul('VII',sema_yerine=kol)),('akademi','Bugünkü araştırmalar ve açık sorular',modul('XI')),('arsiv','Bütün kaynaklar',arsiv())]
oda=[(a,A.get('oda',{}).get(a,b),c) for a,b,c in oda]
h_oda='<div class="oda"><nav class="ic" aria-label="Bölümler"><b>Kaynak odası</b>'+''.join('<a href="#%s">%s</a>'%(a,b) for a,b,_ in oda)+'</nav><div>'+''.join('<section id="%s"><h2>%s</h2>%s</section>'%x for x in oda)+'</div></div>'
# ---------- gövde
OK={'birincil_okundu','ceviri_okundu'};o1,o2=A.get('ornek') or [next((NO(r) for r in rec if (r['okuma_durumu'] in OK)==z),None) for z in (True,False)]
anahtar=' '.join(x for x in ('<span class="tk">%s</span> metni okundu'%o1 if o1 else '','<span class="tk ak">%s</span> özetinden ya da başka kaynaktan alındı.'%o2 if o2 else '') if x)
den=A.get('durum','Bağımsız denetimden geçti. Sitede henüz yayında değil.' if onayli else 'Taslak. Bağımsız denetimden geçmedi, sitede yayında değil.')
olay='<div class="duzen" id="olay">'+h_harita+'<ol class="metin">'+h_sahne+'</ol></div>' if sahne else ''
govde='<nav class="ust" aria-label="Sayfa"><a href="#ust">Başlangıç</a><a href="#olay">Olay</a>'+('<a href="#ayet">%s</a>'%OAD if OR else '')+'<a href="#tarih">Kaynak odası</a></nav><main>\n<div class="gece"><div class="gok"></div><header class="kapak"><h1>'+inl(alan('Başlık'))+'</h1><p>'+inl(alan('CÜMLE'))+'</p><p class="anahtar">'+anahtar+' Numaraya dokunun, bilgiyi kimin verdiği açılsın.</p></header><ol class="yol"'+('' if sahne else ' id="olay"')+'>'+h_once+'</ol></div>\n'+olay+('<div class="safak"><ol class="yol">'+h_sonra+'</ol></div>' if sonra else '')+h_orta+h_oda+'\n<footer>'+('<p>%s</p>'%A['devam'] if A.get('devam') else '')+'<small>'+den+'</small></footer></main><dialog id="d" aria-label="Kaynak"><button id="dk">Kapat</button><div id="di"></div></dialog>'
govde=re.sub(r'<(h[34])>\s*(\d+)\.(\d+)\.\s+',r'<\1 id="b\2-\3">',govde)
govde=re.sub(r'(<h[34][^>]*>)\s*\d+(?:\.\d+)*\.\s+',r'\1',govde)
# metindeki "Modül VI" ve "9.1'de" gibi iç göndermeler sayfadaki yerine bağlanır
MY=dict(I='tarih',II='yerler',III='dunya',IV='olay',V='kuran',VI='rivayet',VII='kollar',VIII='tas',IX='kiyas',X='kisiler',XI='akademi',XII='arsiv')
def bag(m):
    if m[1]: return m[0]
    y=MY[m[3]] if m[3] else 'b%s-%s'%(m[4],m[5])
    return '<a href="#%s">%s</a>'%(y,m[2]) if ' id="%s"'%y in govde else m[0]
govde=re.sub(r"(<a\b.*?</a>|<[^>]+>)|(\bModül (XII|XI|IX|IV|VIII|VII|VI|V|X|III|II|I)\b|(?<![\d.:/])\b(\d{1,2})\.(\d{1,2})(?=['’]))",bag,govde,flags=re.S)
tk=r'<a class="tk"[^>]*>\d+</a>'
govde=re.sub(r'[\[(]\s*('+tk+r'(?:[,;\s]+'+tk+r')*)\s*[\])]',lambda m:'<span class="tks">'+re.sub(r'</a>[,;\s]+<a','</a> <a',m[1])+'</span>',govde)
govde=re.sub(r'<a class="tk"[^>]*>(\d+)</a>',lambda m:'<a class="tk%s" href="#t%s" title="%s">%s</a>'%('' if R[m[1]]['okuma_durumu'] in OK else ' ak',m[1],html.escape(R[m[1]]['kaynak_adi'],quote=True),m[1]),govde)
AD={'birincil_okundu':'aslı okundu','ceviri_okundu':'çevirisi okundu','ozet_okundu':'özeti okundu','ikincil_aktarim':'başka kaynaktan aktarıldı','ihtilafli':'ihtilaflı','yuksek':'yüksek'}
for k,v in AD.items(): govde=govde.replace('<code>%s</code>'%k,v)
random.seed(7)
def nk():
    while 1:
        a,b=random.randint(1,99),random.randint(1,92)
        if b>62 or a<17 or a>83:return a,b
ys=','.join('radial-gradient(circle at %d%% %d%%,#fff%s 0 %.1fpx,transparent %.1fpx)'%(*nk(),random.choice(['','b','8']),r,r+.6) for r in [random.choice([.7,1,1.4]) for _ in range(46)])
css=oku(T+'/../yazi/yazi.css')+oku(T+'/sayfa.css').replace('__YILDIZ__',ys);js=oku(T+'/sayfa.js').replace('__HARITA__',json.dumps(HJ,ensure_ascii=False))
out='<!doctype html><html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>'+e_(A['sekme'])+', Peygamber Atlası</title><style>'+css+'</style></head><body id="ust">'+govde+'<script>'+js+'</script></body></html>'
C=os.path.join(D,A['cikti']);open(C,'w',encoding='utf-8').write(out);print(C,len(out)//1024,'KB')
# ---------- kapsam: metindeki her satırın her kelimesi sayfada, yeterli sayıda var mı
W=lambda s:re.findall(r'\w+',re.sub(r'[ً-ٰٟۖ-ۭ]','',s))
duz=lambda s:html.unescape(re.sub(r'<[^>]+>','',re.sub(r'</(p|td|th|li|h\d|div|small|b|summary|button|span|a|i|blockquote)>|<br>',' ',s)))
vc=Counter(W(duz(govde)));kay=[]
def ayikla(l):
    for k,v in AD.items(): l=l.replace('`%s`'%k,v)
    l=re.sub(r'>\s*\*\*\s*(?:Kenar Notu|Not)\s*\d+','',l);l=REF.sub(lambda m:'' if sayi(m[0]) in notlar else m[0],l)
    return W(re.sub(r'<[^>]+>|\]\([^)]*\)|(?m:^\s*\d+\. )|'+re.escape(ONEK),'  ',l))
gvd=re.sub(r'```.*?```','',md[md.index('## Modül I'):],flags=re.S)
src=[l for l in gvd.split('\n') if l.strip() and not l.startswith('#') and l not in dusen];sc=Counter(w for l in src for w in ayikla(l))
ek={w:n-vc[w] for w,n in sc.items() if vc[w]<n}
if ek:
    print('EKSİK KELİME:',ek)
    for l in src:
        y=[w for w in ayikla(l) if w in ek and vc[w]==0]
        if y: print('  satır:',l[:100],'->',y[:8])
else: print('eksik kelime yok')
jw={w for r in rec for k in('kaynak_adi','yazar_ravi','yer_no','ozet_ve_alinti','ihtilaf_notu') for w in W(str(r.get(k) or '').replace(ONEK,' ')) if w not in vc}
print('tanıklarda eksik:',jw or 'yok')
for x in dict.fromkeys(uyari): print('UYARI:',x)
