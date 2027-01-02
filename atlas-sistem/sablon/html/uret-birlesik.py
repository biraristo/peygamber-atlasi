import re,json,html,base64
D='~/OpenBot/Shared/Atlas-Sistem/deneme-001/'
md=open(D+'birlesim/metin.md',encoding='utf-8').read()
rec=[json.loads(l) for l in open(D+'birlesim/taniklar.jsonl',encoding='utf-8') if l.strip()]
AR=re.compile(r'[\u0600-\u06ff\u0750-\u077f\ufb50-\ufdff\ufe70-\ufeff](?:[\u0600-\u06ff\u0750-\u077f\ufb50-\ufdff\ufe70-\ufeff\s.,:«»()*]*[\u0600-\u06ff\u0750-\u077f\ufb50-\ufdff\ufe70-\ufeff])?')
def inl(t):
    t=html.escape(t.strip(),quote=False)
    code=[]
    def c(m): code.append(m[1]); return '\x00%d\x00'%(len(code)-1)
    t=re.sub(r'`([^`]+)`',c,t)
    t=AR.sub(lambda m:'<bdi class="ar" lang="ar" dir="rtl">'+m[0].replace('*','۞')+'</bdi>',t)
    t=re.sub(r'\[([^\]]+)\]\((?!http)[^)]+\)',r'\1',t)
    t=re.sub(r'\[([^\]]+)\]\((http[^)]+)\)',r'<a href="\2">\1</a>',t)
    t=re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',t)
    t=re.sub(r'\*(.+?)\*',r'<em>\1</em>',t)
    t=re.sub(r'\^\((\d)\)',r'<sup><a href="#not\1">\1</a></sup>',t).replace('۞','*')
    def back(m):
        s=code[int(m[1])]
        q=re.fullmatch(r'(?:T-523-necran-)?(\d\d)',s)
        if q: return '<a class="tk" href="#t%s" title="Kaynağı gör">%s</a>'%(q[1],q[1])
        return '<bdi class="ar" lang="ar" dir="rtl">%s</bdi>'%s if AR.search(s) else '<code>%s</code>'%s
    return re.sub('\x00(\\d+)\x00',back,t)
def cells(l): return [x.strip() for x in l.strip().strip('|').split('|')]
def rows(txt): 
    r=[cells(l) for l in txt.split('\n') if l.startswith('|')]; return r[0],r[2:]
def table(L):
    h,b=cells(L[0]),[cells(x) for x in L[2:]]
    return '<div class="tw" tabindex="0"><table><thead><tr>'+''.join('<th scope="col">%s</th>'%inl(x) for x in h)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>%s</td>'%inl(x) for x in r)+'</tr>' for r in b)+'</tbody></table></div>'
def blocks(t):
    L=t.split('\n');o=[];i=0;st=[]
    def close(n=0):
        while len(st)>n: o.append('</li></%s>'%st.pop()[1])
    while i<len(L):
        l=L[i];m=re.match(r'^(\s*)([-]|\d+\.)\s+(.*)',l)
        if l.startswith('```'):
            close();i+=1
            while not L[i].startswith('```'): i+=1
        elif l.startswith('|'):
            close();j=i
            while j<len(L) and L[j].startswith('|'): j+=1
            o.append(table(L[i:j]));i=j-1
        elif m:
            ind=len(m[1]);tag='ul' if m[2]=='-' else 'ol'
            while st and st[-1][0]>ind: o.append('</li></%s>'%st.pop()[1])
            if st and st[-1][0]==ind: o.append('</li>')
            else: st.append((ind,tag));o.append('<%s>'%tag)
            o.append('<li>'+inl(m[3]))
        elif l.startswith('#'):
            close();n=len(l)-len(l.lstrip('#'));o.append('<h%d>%s</h%d>'%(n,inl(l.lstrip('# ')),n))
        elif l.startswith('<details'): close();o.append('<details class="card">')
        elif l.startswith('<summary'): o.append(re.sub(r'<summary>(.*)</summary>',lambda m:'<summary><span>'+inl(m[1])+'</span><small>Aç / Kapat ▾</small></summary>',l))
        elif l.startswith('</details'): o.append(l)
        elif l.startswith('>'): close();o.append('<blockquote dir="auto">'+inl(l[1:])+'</blockquote>')
        elif l.strip() and l.strip()!='---': close();o.append('<p>'+inl(l)+'</p>')
        i+=1
    close();return '\n'.join(o)
P=re.split(r'(?m)^## Modül [IVX]+ — .*$',md);T=re.findall(r'(?m)^## Modül ([IVX]+) — (.*)$',md)
M={T[i][0]:P[i+1] for i in range(12)};N=dict(T)
assert len(P)==13
def sub(t,h):  # section under a ### heading
    a=t.index(h);b=t.find('\n### ',a+4);return t[a+len(h):b if b>0 else len(t)]
def head(k,extra=''): return '<div class="kick">Modül %s%s</div><h2>%s</h2>'%(k,extra,inl(N[k]))
f=lambda k:re.search(r'\*\*%s:?\*\*:?\s*(.*)'%k,M['I'])[1]
S=[]
def sec(id,body,alt=False): S.append('<section id="%s"%s><div class="wrap">%s</div></section>'%(id,' class="alt"' if alt else '',body))
# I
cards=[('buruc','Kur’an bağlantısı','Burûc 85:4–10','Bağlantı derecesi: ihtilaflı'),('vitrin','Çağdaş taş yazıtları','Ja 1028 · Ry 507 · Ry 508','633 Himyer = 523 MS'),('vitrin','Çağdaş mektup','Beyt Arşamlı Simeon','20 Ocak 835 AG = Ocak 524 MS'),('isnad','Bağımsız aktarım','5 ayrı kol','Yazıt · Mektup · Bizans · İbn İshâk · İbnü’l-Kelbî')]
sec('kapak','<div class="kick">Olay #001 · MS 523 · Himyer 633 · Selevkos 835 · 17.48°K, 44.18°D</div><h1>%s</h1><p class="lead">%s</p><div class="g4">%s</div><details class="card"><summary><span>Kimlik bilgileri</span><small>Aç / Kapat ▾</small></summary>%s</details>%s'%(inl(f('Başlık')),inl(f('CÜMLE')),''.join('<a class="card" href="#%s"><small>%s</small><b class="ser">%s</b><span>%s</span></a>'%c for c in cards),blocks(M['I'].split('### ')[0]),'<h3>'+blocks('### '+M['I'].split('### ')[1])[4:]),True)
# II
_,g=rows(sub(M['II'],'### Kilit Coğrafi Noktalar'))
pins=[(0,'necran','Necran',44.18,17.48),(1,'hima',"Bi'r Ḥimā",44.45,18.25),(2,'zafar','Ẓafār',44.40,14.21),(3,'muha','el-Muhâ',43.25,13.32),(4,'mendeb','Bâbü’l-Mendeb',43.33,12.65),(5,'adulis','Adulis',39.66,15.26),(5,'aksum','Aksum',38.72,14.13),(6,'hire','Ramla / el-Hîre',44.37,31.88)]
pl={k:dict(ad=a,lon=x,lat=y,baslik=inl(g[i][0]),k=inl(g[i][1]+' · '+g[i][2]),rol=inl(g[i][3]),kay=inl(g[i][4])) for i,k,a,x,y in pins}
pl['akdeniz']=dict(ad='İskenderiye & Konstantinopolis',baslik=inl(g[7][0]),k=inl(g[7][1]+' · '+g[7][2]),rol=inl(g[7][3])+' <em>(Bu haritanın sınırları dışında.)</em>',kay=inl(g[7][4]))
img=base64.b64encode(open('necran-bolge-harita.webp','rb').read()).decode()
flow=[('Ẓafār','Kilisenin yakılması ve Habeşlilerin öldürülmesi'),('Necran (523)','Kuşatma, yemin bozma ve katliam'),('Ramla / el-Hîre','Himyer elçisinin mektubu (Ocak 524); el-Münzir ve Simeon'),('İskenderiye & Konstantinopolis','Simeon’un mektubu; İslam geleneğinde Devs Zû Sa‘lebân’ın ya da Necranlı bir kaçağın yardım arayışı'),('Adulis / Aksum','Müdahale çağrısı; Kral Kâleb / Elesbaan'),('Ẓafār (525)','Aksum’un deniz seferi')]
sec('harita',head('II')+'<p>'+inl(M['II'].split('### ')[0].replace('---',''))+'</p><div class="pills" id="presets"><button data-p="all">Tüm coğrafya</button><button data-p="yemen">523 Yemen & Necran</button><button data-p="aksum">525 Aksum seferi</button><button data-p="hire">524 Haber yolu</button></div><div class="mapg"><div class="card"><div id="mapbox"><svg id="map" role="img" aria-label="Necran olayının haritası"><image href="data:image/webp;base64,'+img+'" width="1100" height="1549" preserveAspectRatio="none"/><g id="routes" fill="none" stroke-linecap="round"></g><g id="pins"></g></svg><div class="zoom"><button id="zi" aria-label="Yakınlaştır">+</button><button id="zo" aria-label="Uzaklaştır">−</button></div></div><div class="legend"><span><i style="background:#dc2626"></i>523 Himyer harekâtı</span><span><i style="background:#7c2d12"></i>524 Haber</span><span><i style="background:#047857"></i>525 Aksum</span></div><small>Sürükle, + ve − ile yakınlaş ya da bir yere tıkla. Çizgiler yönü gösterir, gerçek yol güzergâhı değildir.</small></div><div class="card"><div id="pinfo" aria-live="polite"></div><hr><div class="kick">Konuma odaklan</div><div class="pills" id="ppills"></div></div></div><h3>Hareket ve Bilgi Akışı Rotaları</h3><ol class="flow">'+''.join('<li class="card"><b>%s</b><span>%s</span></li>'%x for x in flow)+'</ol><p class="muted">Harekâtın iki yan kolu: Ẓafār’dan güney Kızıldeniz kıyısına savunma, Necran’dan Bi’r Ḥimā’ya (Ja 1028 / Ry 507 / Ry 508 yazıtları).</p>')
# III
_,w=rows(M['III']);sec('dunya',head('III')+'<div class="g3">'+''.join('<div class="card"><div class="kick">%s</div><h4>%s</h4><p>%s</p><p class="muted">%s</p></div>'%tuple(inl(re.sub(r'^\*\*(.*)\*\*$',r'\1',c) if i==0 else c) for i,c in enumerate(r)) for r in w)+'</div>',True)
# IV
notes=[];main=[]
for p in re.sub(r'(?<=[.])([¹²³⁴⁵⁶])',lambda m:'^(%d)'%('¹²³⁴⁵⁶'.index(m[1])+1),M['IV']).split('\n\n'):
    p=p.strip()
    if p.startswith('> '):
        n=re.search(r'Kenar Notu (\d)',p)[1];notes.append('<aside id="not%s">%s</aside>'%(n,inl(p[2:])))
    elif p.startswith('### '):
        if 'Kenar Notları' not in p: main.append('<h3>'+inl(p[4:])+'</h3>')
    elif p and p!='---': main.append('<p>'+inl(p)+'</p>')
sec('anlati',head('IV')+'<div class="read"><div class="body">'+''.join(main)+'</div><div class="notes">'+''.join(notes)+'</div></div>')
# V
_,a=rows(sub(M['V'],'### 5.1. Doğrulanmış Ayet Metni — Burûc Suresi (85:1–12)'));pre=M['V'].split('### ')[0]
nt=[x for x in sub(M['V'],'### 5.3. Ayet Gruplarına Göre Tefsir ve Dilbilim Notları (Sefaria Modeli)').split('\n') if x.startswith('- ')]
assert len(nt)==4 and len(a)==12
def nf(n): return [i for i,ok in enumerate([n==4,n==4,n<=4,n==10]) if ok]
ay=''.join('<button class="ayah" data-n="%s"><span class="row"><code>Burûc %s</code><small>%s</small></span><span class="ar big" lang="ar" dir="rtl">%s</span><span>%s</span></button>'%(','.join(map(str,nf(i+1))),r[0].strip('*'),'Notu gör →' if nf(i+1) else '',r[1],inl(r[2])) for i,r in enumerate(a))
sec('buruc',head('V')+blocks(pre)+'<h3>Burûc Suresi 85:1–12: ayete tıkla, notunu gör</h3><p class="muted">'+inl(re.search(r'\*\(Kaynak: .*\)\*',M['V'])[0])+'</p><div class="ayg"><div class="card ayl">'+ay+'</div><div class="card sticky"><div class="kick" id="aytit">Tefsir ve dilbilim notları</div><div aria-live="polite">'+''.join('<div class="aynote">%s</div>'%inl(x[2:]) for x in nt)+'<p id="ayno" class="muted" hidden>Metinde bu ayet için ayrı bir not yok.</p></div><button id="ayall" class="pill">Bütün notları göster</button></div></div>'+blocks('### '+M['V'].split('### ')[2]),True)
# VI
sec('hadis',head('VI')+'<div class="prose">'+blocks(M['VI'])+'</div>')
# VII
kol=[('1. Himyer yazıtları (523)',["Komutan Şarah'îl Yaqbul Zû Yaz'an",'Ja 1028, Ry 507, Ry 508','522–523 seferi, Zafâr, Mendeb, Necran ablukası']),('2. Süryani mektupları (Ocak 524)',['Himyer elçisinin mektubu ve Necran haberleri','Beyt Arşamlı Simeon, Birinci Mektup','Zachariah VIII.3 ve Witakowski','Sonraki, bağımlılığı tartışmalı: 2. Mektup, Himyarites, Martyrium']),('3. Bizans tarihçileri (6. yy)',['Procopius I.20','John Malalas 18','Necran’ı anmazlar; katliama kol sayılmazlar']),('4. İbn İshâk kolu (8. yy)',['Vehb, Kurazî ve Necranlılar','İbn İshâk','İbn Hişâm · Taberî · İbn Kesîr']),('5. İbnü’l-Kelbî kolu (ö. 819)',['Hişâm b. Muhammed el-Kelbî','Taberî, Târîh c. 1, s. 545','Yanmış İncil ve Bizans gemileri'])]
bg=['Burûc 85:4–10, Suheyb hadisi ve Habbâb hadisi: Necran adı geçmez','Cosmas II: 518/519 mu, yaklaşık 525 mi, tartışmalı','RIE 191, CIH 621, Ist 7608 bis, CIH 541 ve Daniel 3']
sec('isnad',head('VII')+blocks(M['VII'].split('```')[0])+'<div class="g4">'+''.join('<div class="card kol"><div class="kick">%s</div>%s</div>'%(t,'<div class="arr">↓</div>'.join('<div class="step">%s</div>'%html.escape(s) for s in x)) for t,x in kol)+'</div><h3>Paralel / arka plan tanıkları (doğrudan Necran’ı anmaz)</h3><div class="g3">'+''.join('<div class="card dash">%s</div>'%x for x in bg)+'</div>'+blocks(M['VII'].split('```')[2]),True)
# VIII
ep=sub(M['VIII'],'### 8.1. Çağdaş Epigrafi ve Arkeoloji');ep,ja=ep.split('#### ',1);_,e=rows(ep)
tx=sub(M['VIII'],'### 8.2. Birincil Eski İslam Dışı Metinler');items=re.split(r'(?m)^\d\. ',tx)[1:];assert len(items)==6
lab=['Simeon 1. Mektup','Sonraki Süryani metinler','Cosmas','Procopius','Malalas','Daniel 3']
sec('vitrin',head('VIII')+'<h3>1. Çağdaş Epigrafi ve Arkeoloji</h3>'+blocks(ep.split('|')[0])+'<div class="g3">'+''.join('<div class="card"><div class="kick">%s</div><h4>%s</h4><p class="muted">%s</p><p>%s</p><p class="muted">%s</p></div>'%tuple(inl(x) for x in (r[1],re.sub(r'\*\*','',r[0]),r[2],r[3],r[4])) for r in e)+'</div>'+blocks('### '+ja)+'<h3>2. Birincil Eski İslam Dışı Metinler</h3><div class="pills" data-tabs="tx">'+''.join('<button data-i="%d">%s</button>'%(i,l) for i,l in enumerate(lab))+'</div>'+''.join('<div class="card tab prose" data-g="tx">%s</div>'%blocks('\n'.join(re.sub('^   ','',q) for q in x.split('\n')).replace(':\n- ',':\n\n- ',1)) for x in items))
# IX
nine=M['IX'].split('### ');ch=re.search(r'Bildirilen Sayı\n(.*?)\n```',M['IX'],re.S)[1].split('\n')
bars=''.join('<div class="bar%s"><div><span>%s%s</span><b>%s</b></div><i style="width:%.2f%%"></i></div>'%(' soft' if 'Yazıtlar' in n else '',n,' *' if 'Yazıtlar' in n else '',f'{int(v):,}'.replace(',','.'),max(.3,int(v)/200)) for n,v in (x.rsplit(',',1) for x in ch))
sec('kiyas',head('IX')+blocks('### '+nine[1])+blocks('### '+nine[2].split('```')[0])+'<div class="card">'+bars+'</div>',True)
# X
_,k=rows(M['X']);
sec('kisiler',head('X')+'<h3>1. Kilit Kişiler ve Topluluklar</h3><div class="pills" data-tabs="ki">'+''.join('<button data-i="%d">%s</button>'%(i,inl(re.sub(r'\s*\(.*?\)|\*','',r[0]))) for i,r in enumerate(k))+'</div>'+''.join('<div class="card tab" data-g="ki"><h4>%s</h4><p>%s</p><div class="g2"><div class="step"><b>İttifak / çatışma</b><br>%s</div><div class="step"><b>Kaynaklar</b><br>%s</div></div></div>'%tuple(map(inl,r)) for r in k)+'<h3>2. Kıssa Evrimi ve Metinlerarası Köprü</h3><div class="g3">'+''.join('<div class="card"><p>%s</p></div>'%inl(x[2:]) for x in M['X'].split('### 10.2.')[1].split('\n') if x.startswith('- '))+'</div>')
sec('akademi',head('XI')+'<div class="prose">'+blocks(M['XI'])+'</div>',True)
# XII
KN=dict(kuran="Kur'an",hadis='Hadis',siyer_tarih='Siyer & tarih',tefsir='Tefsir',epigrafi='Epigrafi',eski_metin='Eski metin',akademi='Akademi')
ON=dict(birincil_okundu='Aslı okundu',ceviri_okundu='Çevirisi okundu',ozet_okundu='Özeti okundu',ikincil_aktarim='Başka kaynaktan aktarıldı')
e_=html.escape
def card(r):
    u=r.get('baglanti') or '';links=re.findall(r'https?://[^\s;,|]+(?:,[^\s;|]+)*',u) if isinstance(u,str) else u
    return '<article id="t%s" class="card tan" data-k="%s" data-o="%s"><div class="row"><span class="kick">%s</span><small class="tag %s">%s</small></div><h4>%s</h4><p class="muted">%s<br>%s · %s</p><p dir="auto">%s</p>%s<p>%s</p></article>'%(r['id'][-2:],r['katman'],r['okuma_durumu'],KN[r['katman']],r['okuma_durumu'],ON[r['okuma_durumu']],e_(r['kaynak_adi']),e_(r['yazar_ravi']),e_(r['yer_no']),e_(r['tarih_tabakasi']),inl(r['ozet_ve_alinti']),'<details><summary>İhtilaf notu ▾</summary><p>%s</p></details>'%inl(r['ihtilaf_notu']) if r.get('ihtilaf_notu') else '',' · '.join('<a href="%s" target="_blank" rel="noopener">Kaynağı aç%s</a>'%(e_(x),' %d'%(i+1) if len(links)>1 else '') for i,x in enumerate(links)))
ks=[x for x in KN if any(r['katman']==x for r in rec)]
sec('arsiv',head('XII')+blocks(sub(M['XII'],'### 12.1. Tanık Kayıtları Özeti'))+'<div class="pills" id="kf"><button data-k="">Tümü (%d)</button>'%len(rec)+''.join('<button data-k="%s">%s (%d)</button>'%(x,KN[x],sum(r['katman']==x for r in rec)) for x in ks)+'</div><div class="filt"><select id="of" aria-label="Okunma durumu"><option value="">Bütün okunma durumları</option>'+''.join('<option value="%s">%s</option>'%x for x in ON.items())+'</select><input id="q" type="search" aria-label="Kaynaklarda ara" placeholder="Kaynaklarda ara (Ja 1028, Suheyb, Taberî)"><small id="cnt" aria-live="polite"></small></div><div class="g3" id="tg">'+''.join(map(card,rec))+'</div><h3>2. Okunmayan Temel Kaynaklar ve Nedenleri</h3><div class="prose">'+blocks(sub(M['XII'],'### 12.2. Okunmayan Temel Kaynaklar ve Nedenleri (`SABLON.md` Kural 2)').replace('`DENETİM: bekleniyor`',''))+'</div>')
nav=[('harita','Harita'),('dunya',"523'te Dünya"),('anlati','Monografi'),('buruc','Burûc'),('hadis','Hadis & Siyer'),('isnad','İsnad'),('vitrin','Vitrin'),('kiyas','Kıyas'),('kisiler','Kişiler'),('akademi','Akademi'),('arsiv','%d Tanık'%len(rec))]
css=open('stil.css').read()+'.tk{display:inline-block;font-size:.72em;line-height:1.5;padding:0 .4em;border:1px solid var(--bd);border-radius:6px;text-decoration:none;vertical-align:.12em}.tan{scroll-margin-top:90px}.tan:target{outline:3px solid var(--pr)}';js=(open('sayfa.js').read().replace("k=='adulis'?-8:0","k=='adulis'?-8:k=='muha'?-7:k=='mendeb'?9:0").replace("'aksum adulis muha'","'aksum adulis muha mendeb'")+"$$('a.tk').forEach(a=>a.addEventListener('click',()=>{kk='';$('#q').value='';$('#of').value='';flt()}));").replace('__PL__',json.dumps(pl,ensure_ascii=False))
out='<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Peygamber Atlası · #001 Necran (birleşik metin)</title><style>'+css+'</style></head><body><div id="prog"></div><header><div class="bar0"><b>PEYGAMBER ATLASI</b><nav>'+''.join('<a href="#%s">%s</a>'%x for x in nav)+'</nav><span class="fs"><button id="fm" aria-label="Yazıyı küçült">A−</button><button id="fp" aria-label="Yazıyı büyüt">A+</button></span></div></header><div class="draft">Birleşik taslak: bağımsız denetimden geçmedi, henüz onaylanmadı, sitede yayında değil.</div><main>'+'\n'.join(S)+'</main><script>'+js+'</script></body></html>'
open('BIRLESIK-necran.html','w',encoding='utf-8').write(out);print(len(out))
# kapsam denetimi
norm=lambda s:re.findall(r'\w+',re.sub(r'[ً-ٰٟۖ-ۭ]','',s))
from collections import Counter
vis=Counter(norm(html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'<script>.*?</script>|<style>.*?</style>|data:image[^"]+','',out,flags=re.S)))+' '+re.sub(r'<[^>]+>',' ',html.unescape(json.dumps(pl,ensure_ascii=False)))))
src=Counter(norm(re.sub(r'<[^>]+>|\]\([^)]*\)',' ',re.sub(r'```mermaid.*?```','',md,flags=re.S))))
print('eksik:',{w:n-vis[w] for w,n in src.items() if vis[w]<n})
