import re,os,io,contextlib,html,random,json
from collections import Counter
T=os.path.dirname(os.path.abspath(__file__));os.chdir(T+'/../html')
u={}
with contextlib.redirect_stdout(io.StringIO()): exec(open('uret-birlesik.py',encoding='utf-8').read(),u)
os.chdir(T)
y=open('yap.py',encoding='utf-8').read();g={};exec(y[:y.index('AY=[')],g)
F,ORTAK,IMG=g['F'],g['ORTAK'],g['IMG']
M,S,blocks,inl,rows,sub,rec=[u[k] for k in('M','S','blocks','inl','rows','sub','rec')]
body={re.search('id="(\\w+)"',s)[1]:re.sub(r'^<div class="kick">.*?</h2>','',re.search(r'<div class="wrap">(.*)</div></section>$',s,re.S)[1],flags=re.S) for s in S}
# --- anlatı
sup='¹²³⁴⁵⁶';notlar={};par=[]
for p in M['IV'].split('\n\n'):
    p=p.strip()
    if p.startswith('> '):
        m=re.match(r'> \*\*Kenar Notu (\d) \((.*?)\):\*\* (.*)',p,re.S);notlar[m[1]]=(m[2],m[3])
    elif p and p!='---' and not p.startswith('###'): par.append(p)
assert len(par)==9 and len(notlar)==6,(len(par),len(notlar))
def P(p):
    ns=[str(sup.index(c)+1) for c in re.findall('(?<=[.])['+sup+']',p)]
    return '<p>'+inl(re.sub('(?<=[.])['+sup+']','',p))+'</p>'+''.join('<details class="kenar"><summary>Kenar notu: %s</summary><p>%s</p></details>'%(inl(notlar[n][0]),inl(notlar[n][1])) for n in ns)
B0=[('4. yüzyıldan 6. yüzyıla','Kızıldeniz’in iki yakasında iki güç'),('Yaklaşık 519','Boşalan taht ve Yûsuf’un yükselişi')]
SC=[('522–523','Başkentte kilise yakıldı, boğaz kapatıldı','522 Zafâr'),('523','Söz verildi, şehir açıldı, söz bozuldu','523 Kuşatma'),('523','Necran’ın önderleri öldürüldü','523 Necran'),('524','Haber kuzeye ulaştı','524 Ramla'),('525','Aksum ordusu denizi geçti','525 Yemen')]
B1=['Peygamber’in hayatına uzanan iki iz','Ayet ile Necran arasındaki bağ']
kart=lambda yil,b,p:'<li>%s<article><h2>%s</h2>%s</article></li>'%('<div class="yil">%s</div>'%yil if yil else '',b,P(p))
once=''.join(kart(*B0[i],par[i]) for i in(0,1))
sahne=''.join('<li><p class="yil">%s</p><h2>%s</h2>%s%s</li>'%(a,b,P(par[2+i]),'<p class="uzak">İskenderiye ve Konstantinopolis bu haritanın kuzeybatısında, sınırların dışında kalır.</p>' if i==3 else '') for i,(a,b,_) in enumerate(SC))
sonra=''.join(kart('',B1[i],par[7+i]) for i in(0,1))
# --- haşiye
_,ay=rows(sub(M['V'],'### 5.1. Doğrulanmış Ayet Metni — Burûc Suresi (85:1–12)'))
n53=[x[2:] for x in sub(M['V'],'### 5.3. Ayet Gruplarına Göre Tefsir ve Dilbilim Notları (Sefaria Modeli)').split('\n') if x.startswith('- ')]
b63=sub(M['VI'],'### 6.3. Klasik Tefsir İhtilafları (Burûc 85:4–10)');_,gor=rows(b63)
b63m=[x[2:] for x in b63.split('\n') if x.startswith('- ')];giris63=[x for x in b63.split('\n') if x.strip()][0]
assert (len(ay),len(n53),len(gor),len(b63m))==(12,4,5,4)
hn=[('4',inl(n53[0])),('4',inl(n53[1])),('1,2,3,4',inl(n53[2])),('10',inl(n53[3]))]
gn=[('4,5,6,7','<b class="gb">%s</b><i class="yer">%s</i><br>%s %s'%(inl(r[1].replace('**','')),inl(r[2].replace('**','')),inl(r[3]),inl('('+r[4]+')'))) for r in gor]
mn=[('4',inl(x)) for x in b63m]
kut=lambda L:''.join('<div class="not" data-a="%s">%s</div>'%x for x in L)
ayet=''.join('<button class="ay" data-n="%d"><span class="ar" lang="ar">%s</span><span class="me">%s<small>85:%d</small></span></button>'%(i+1,r[1],inl(r[2]),i+1) for i,r in enumerate(ay))
kaynakA=inl(re.search(r'\*\(Kaynak: .*\)\*',M['V'])[0])
hasiye='<div class="yaprak"><div class="cerceve"><div class="yan"><h3>Beş klasik görüş</h3>'+kut(gn)+kut(mn[3:])+'</div><div class="m">'+ayet+'</div><div class="yan"><h3>Dil ve tefsir notları</h3>'+kut(hn)+kut(mn[:3])+'</div></div></div><p class="ipucu" id="ip" aria-live="polite">Bir ayete dokunun, onunla ilgili notlar işaretlensin.</p>'
nuz='<div class="dar">'+blocks(M['V'].split('### ')[0])+'<p>'+inl(giris63)+'</p><p class="muted">'+kaynakA+'</p>'+blocks('### '+M['V'].split('### ')[2].replace('5.2. ',''))+'</div>'
# --- kaynak odası
yer='<p>'+inl(M['II'].split('### ')[0].replace('---',''))+'</p>'+blocks('### '+M['II'].split('### ')[1])+'<h3>Hareket ve haber yolları</h3>'+re.search(r'<ol class="flow">.*?</ol><p class="muted">.*?</p>',body['harita'],re.S)[0]
i0,i1=M['I'].split('### ',1)
oda=[('tarih','Tarihler nasıl hesaplandı?',blocks('### '+i1)+'<h3>Kayıt bilgileri</h3>'+blocks(i0)),('yerler','Olayın geçtiği yerler',yer),('dunya','O yıllarda dünyada ne oluyordu?',body['dunya']),('kisiler','Kişiler ve topluluklar',body['kisiler']),('rivayet','Hadis, siyer ve tarih kitapları','<div class="prose">'+blocks(M['VI'].split('### 6.3.')[0])+'</div>'),('tas','Taş yazıtlar ve eski metinler',body['vitrin']),('kiyas','Kaynaklar yan yana',body['kiyas']),('kollar','Bilgi bize hangi yollardan ulaştı?',body['isnad']),('akademi','Bugünkü araştırmalar ve açık sorular',body['akademi']),('arsiv','Bütün kaynaklar',body['arsiv'])]
odah='<div class="oda"><nav class="ic" aria-label="Bölümler"><b>Kaynak odası</b>'+''.join('<a href="#%s">%s</a>'%(a,b) for a,b,_ in oda)+'</nav><div>'+''.join('<section id="%s"><h2>%s</h2>%s</section>'%x for x in oda)+'</div></div>'
random.seed(7)
def nk():
    while 1:
        a,b=random.randint(1,99),random.randint(1,92)
        if b>62 or a<17 or a>83:return a,b
ys=','.join('radial-gradient(circle at %d%% %d%%,#fff%s 0 %.1fpx,transparent %.1fpx)'%(*nk(),random.choice(['','b','8']),r,r+.6) for r in [random.choice([.7,1,1.4]) for _ in range(46)])
guven=re.search(r'\*\*Güven Derecesi:\*\* (.*)',M['I'])[1]
govde='''<nav class="ust" aria-label="Sayfa"><a href="#ust">Başlangıç</a><a href="#olay">Olay</a><a href="#ayet">Ayet</a><a href="#tarih">Kaynak odası</a></nav><main>
<div class="gece"><div class="gok"></div><header class="kapak"><h1>'''+inl(u['f']('Başlık'))+'</h1><p>'+inl(u['f']('CÜMLE'))+'''</p><p class="anahtar"><span class="tk">15</span> metni okundu <span class="tk ak">30</span> özetinden ya da başka kaynaktan alındı. Numaraya dokunun, bilgiyi kimin verdiği açılsın.</p></header><ol class="yol">'''+once+'''</ol></div>
<div class="duzen" id="olay"><div class="harita"><svg id="h" preserveAspectRatio="xMidYMid slice" role="img" aria-label="Kızıldeniz ve Arabistan haritası"><defs><linearGradient id="a"><stop stop-color="#171b38"/><stop offset=".16" stop-color="#171b38" stop-opacity="0"/><stop offset=".84" stop-color="#171b38" stop-opacity="0"/><stop offset="1" stop-color="#171b38"/></linearGradient><linearGradient id="b" x2="0" y2="1"><stop stop-color="#171b38"/><stop offset=".05" stop-color="#171b38" stop-opacity="0"/><stop offset=".95" stop-color="#171b38" stop-opacity="0"/><stop offset="1" stop-color="#171b38"/></linearGradient></defs><image href="'''+IMG+'''" width="1100" height="1549"/><rect width="1101" height="1549" fill="#171b38" opacity=".2"/><rect x="-1" width="1102" height="1549" fill="url(#a)"/><rect y="-1" width="1100" height="1551" fill="url(#b)"/><g id="r"></g><g id="n"></g></svg><div class="zaman" id="z">'''+''.join('<button>%s</button>'%c for *_,c in SC)+'</div></div><ol class="metin">'+sahne+'''</ol></div>
<div class="safak"><ol class="yol">'''+sonra+'''</ol></div>
<section class="ayet" id="ayet"><header><h2>Hendek sahipleri kimdi?</h2><p>Ayet ortada, on dört yüzyılın cevapları çevresinde.</p></header>'''+hasiye+nuz+'</section>'+odah+'''
<footer><p>Yol buradan Ebrehe’nin seferlerine ve Fil Olayı’na uzanır.</p><small>Taslak. Bağımsız denetimden geçmedi, sitede yayında değil.</small></footer></main><dialog id="d" aria-label="Kaynak"><button id="dk">Kapat</button><div id="di"></div></dialog>'''
# künye düğmeleri
govde=re.sub(r'(<h[34][^>]*>)\s*\d+(?:\.\d+)*\.\s+',r'\1',govde)
R={r['id'][-2:]:r for r in rec}
tk=r'<a class="tk"[^>]*>\d\d</a>'
govde=re.sub(r'[\[(]\s*('+tk+r'(?:[,;\s]+'+tk+r')*)\s*[\])]',lambda m:'<span class="tks">'+re.sub(r'</a>[,;\s]+<a','</a> <a',m[1])+'</span>',govde)
def dug(m):
    r=R[m[1]];return '<a class="tk%s" href="#t%s" title="%s">%s</a>'%('' if r['okuma_durumu'] in('birincil_okundu','ceviri_okundu') else ' ak',m[1],html.escape(r['kaynak_adi'],quote=True),m[1])
govde=re.sub(r'<a class="tk"[^>]*>(\d\d)</a>',dug,govde)
AD={'birincil_okundu':'aslı okundu','ceviri_okundu':'çevirisi okundu','ozet_okundu':'özeti okundu','ikincil_aktarim':'başka kaynaktan aktarıldı','ihtilafli':'ihtilaflı','yuksek':'yüksek'}
for k,v in AD.items(): govde=govde.replace('<code>%s</code>'%k,v)
css='''html{scroll-behavior:smooth;scroll-padding-top:76px;background:#171b38}.ust a:hover{background:#ffffff1c}
.tks{white-space:normal}.tk{display:inline-block;min-width:1.9em;text-align:center;font-size:.7em;font-weight:500;line-height:1.55;padding:0 .4em;border:1.5px solid currentColor;border-radius:7px;text-decoration:none;vertical-align:.14em;color:#7a5200}.tk.ak{border-style:dashed}a.tk:hover{background:var(--altin);color:var(--murekkep)}
.gece .kapak .tk,.metin .tk{color:var(--isik)}.metin a.tk:hover{color:var(--murekkep)}
.gece{position:relative;background:linear-gradient(#171b38 0,#1d1f45 55%,#171b38 100%)}.gok{position:absolute;inset:0 0 auto;height:860px;background:'''+ys+'''}
.kapak{position:relative;padding:88px 24px 0;text-align:center;color:#fff;display:flex;flex-direction:column;align-items:center}.kapak h1{font-size:clamp(32px,4.8vw,56px);font-weight:600;max-width:20ch}.kapak p{max-width:50ch;margin-top:20px;font-size:18px;color:#e6e3f2}.kapak .anahtar{font-size:15px;max-width:58ch}.kapak:after{content:"";height:110px;width:4px;margin-top:34px;background:linear-gradient(transparent,var(--isik))}
.yol{position:relative;max-width:900px;margin:auto;padding:0 24px 70px}.yol:before{content:"";position:absolute;left:50%;top:0;bottom:0;width:4px;margin-left:-2px;background:var(--isik);box-shadow:0 0 18px #ffd16699}.yol li{position:relative;padding-bottom:56px}.yil{font-weight:600}.yol .yil{position:relative;width:max-content;max-width:100%;margin:0 auto 28px;padding:8px 28px;border:2px solid var(--isik);border-radius:20px;background:var(--gece);color:#fff;font-size:28px;line-height:1.35;box-shadow:0 0 26px #ffd16655}
.yol article{position:relative;background:var(--kagit);border-radius:18px;padding:36px 44px}.yol h2{font-size:28px;font-weight:600;margin-bottom:12px}
.kenar{margin-top:16px;border-top:1px solid var(--cizgi);padding-top:10px;font-size:15px}summary{cursor:pointer;font-weight:600;min-height:32px}.metin .kenar{border-color:#ffffff3d;color:#d9d5e8}
.duzen{display:grid;grid-template-columns:minmax(400px,43%) 1fr;color:#fff;background:var(--gece)}.harita{position:sticky;top:57px;height:calc(100vh - 57px);order:2;overflow:hidden;background:var(--gece)}.harita svg{width:100%;height:100%;display:block}.harita image{filter:brightness(.84) saturate(.8) contrast(1.1)}.harita text{fill:#fff;font-weight:600;paint-order:stroke;stroke:#171b38;stroke-linejoin:round}.sonuk{opacity:.4}.rota{fill:none;stroke:var(--altin);stroke-linecap:round;stroke-dasharray:1;stroke-dashoffset:1;transition:stroke-dashoffset 1.6s .3s ease-in-out}.rota.on{stroke-dashoffset:0}
.zaman{position:absolute;inset:auto 0 0;padding:44px 24px 16px;display:flex;background:linear-gradient(transparent,#12162ee6 55%)}.zaman button{flex:1;background:none;border:0;border-top:3px solid #ffffff55;color:#cfcbe2;padding:10px 4px 0 0;text-align:left;font-size:14px;min-height:46px}.zaman button.on{border-color:var(--altin);color:#fff;font-weight:600}
.metin{padding:0 40px 0 max(28px,4vw)}.metin li{min-height:calc(100vh - 57px);padding:50px 0;display:flex;flex-direction:column;justify-content:center;opacity:.55;transition:opacity .4s}.metin li.on,.metin li:focus-within{opacity:1}.metin .yil{color:var(--altin);font-size:46px;line-height:1.1}.metin h2{font-size:28px;font-weight:600;margin:10px 0 14px}.uzak{margin-top:14px;font-size:14px;color:#cfcbe2}
.safak{background:linear-gradient(#171b38,#3d3a78 35%,#b5677a 80%,#e9b48c);padding-top:90px}.safak .yol{padding-bottom:50px}
.ayet{position:relative;background:#f1ece2;padding-bottom:70px}.ayet:before{content:"";position:absolute;z-index:1;top:-14px;left:50%;width:28px;height:28px;margin-left:-14px;border-radius:50%;background:var(--altin);box-shadow:0 0 40px 14px #ffd16699}.ayet header{background:var(--gece);color:#fff;text-align:center;padding:76px 24px 150px}.ayet header h2{font-size:clamp(30px,4.4vw,48px);font-weight:600}.ayet header p{margin-top:12px;color:#dcd8ec}
.yaprak{max-width:1240px;margin:-100px auto 0;background:var(--kagit);padding:14px;box-shadow:0 18px 50px #171b3826}.cerceve{border:3px double #b98a2c;display:grid;grid-template-columns:1fr minmax(0,440px) 1fr}.yan h3{font-size:20px;font-weight:600;padding:22px 24px 14px}.not{padding:18px 24px;border-top:1px solid #d9bf85;font-size:15px;line-height:1.7;transition:background .25s}.not.on{background:#fff0c9}.gb{font-size:16px;font-weight:600}.not .yer{display:block;font-style:normal;color:#7a5200;margin-bottom:-1.4em}
.m{background:var(--gece);border:solid #b98a2c;border-width:0 1px;padding:20px 18px}.ay{display:block;width:100%;border:0;border-bottom:1px solid #ffffff2b;background:none;color:#fff;padding:14px 10px 18px;text-align:center}.ay:last-child{border:0}.ay .ar{display:block;font-size:28px}.ay .me{display:block;font-size:15px;color:#e2deef;line-height:1.6}.ay small{display:block;color:var(--isik);font-size:13px;margin-top:4px}.ay:hover{background:#ffffff14}.ay.on .ar{color:var(--altin)}.ay em{font-style:normal;color:#bdb8d2}
.ipucu{text-align:center;font-size:15px;color:var(--soluk);padding:18px 20px 0}.dar{max-width:960px;margin:46px auto 0;padding:0 24px}
.oda{background:var(--kagit);display:grid;grid-template-columns:220px minmax(0,1fr);gap:52px;padding:80px max(24px,calc(50vw - 640px)) 60px}.ic{position:sticky;top:90px;align-self:start;display:flex;flex-direction:column;font-size:15px;line-height:1.4}.ic b{font-size:19px;font-weight:600;margin-bottom:8px}.ic a{color:var(--soluk);text-decoration:none;padding:8px 0 8px 14px;border-left:3px solid var(--cizgi)}.ic a:hover,.ic a.on{color:var(--murekkep);border-color:var(--altin);font-weight:500}
.oda section{padding-bottom:78px}.oda h2{font-size:34px;font-weight:600;margin-bottom:22px}h3{font-size:22px;font-weight:600;margin:40px 0 14px}.oda h2+h3,.dar h3{margin-top:26px}h4{font-size:18px;font-weight:600;line-height:1.35;margin:24px 0 8px}.oda p+p{margin-top:12px}.oda p,.oda li,.dar li{font-size:16px}.oda ul,.oda ol,.dar ul{padding-left:20px}.oda ol{list-style:decimal}.oda li{margin:8px 0}.muted,.oda small{color:var(--soluk)}.oda a,.dar a{color:#7a3b00}.kick{color:#8a5a00;font-size:14px;font-weight:600}
.tw{overflow-x:auto;margin:16px 0}table{border-collapse:collapse;width:100%;min-width:720px;font-size:15px;line-height:1.6;text-align:left}.dar table{min-width:0}th,td{vertical-align:top;padding:14px 18px 14px 0;border-bottom:1px solid #d8cfbd}thead th{font-weight:600;border-bottom:3px solid var(--gece)}
code{font-family:ui-monospace,Menlo,monospace;font-size:.88em;background:#f1ece2;padding:1px 5px;border-radius:5px}.metin code{background:#ffffff1c}bdi.ar{font-size:1.15em;line-height:1.9}blockquote{padding:14px 18px;background:#f1ece2;border-radius:12px;margin:12px 0}blockquote bdi.ar{font-size:21px;line-height:2.2}
.g2,.g3,.g4{display:grid;gap:14px;margin:16px 0;grid-template-columns:repeat(auto-fit,minmax(min(100%,290px),1fr))}.g4{grid-template-columns:repeat(auto-fit,minmax(min(100%,230px),1fr))}.oda .card{display:block;border:1px solid var(--cizgi);border-radius:16px;padding:22px 24px;background:#fff;margin:0}.oda .tab,.oda details.card{margin:14px 0}.card h4{margin-top:4px}.dash{border-style:dashed!important}[data-tabs]{display:none}.step{padding:6px 0;font-size:15px}.arr{color:#b98a2c}.oda ol.flow{list-style:none;padding:0;display:grid;gap:12px;grid-template-columns:repeat(auto-fit,minmax(min(100%,250px),1fr))}.flow li{margin:0!important}.flow span{display:block}.row{display:flex;justify-content:space-between;gap:10px}summary small{margin-left:12px;font-weight:400}
.bar{margin:16px 0}.bar div{display:flex;justify-content:space-between;gap:12px}.bar i{display:block;height:12px;border-radius:6px;background:var(--altin);border:1px solid #b98a2c}
.pills{display:flex;flex-wrap:wrap;gap:8px;margin:14px 0}.pills[data-tabs]{display:none}.pills button{background:none;border:1px solid #b9b1a3;border-radius:12px;padding:8px 14px;min-height:44px;font-size:15px}.pills .on{background:var(--gece);color:#fff}.filt{display:flex;flex-wrap:wrap;gap:12px;align-items:center;margin-bottom:16px}.filt select,.filt input{font:inherit;font-size:16px;padding:10px 12px;border:1px solid #b9b1a3;border-radius:12px;background:#fff;color:inherit;max-width:100%}.filt input{flex:1 1 260px}[hidden]{display:none!important}
#d{border:0;border-radius:18px;padding:26px 30px 30px;max-width:560px;width:calc(100% - 28px);max-height:80vh;background:var(--kagit);color:var(--murekkep);font-size:16px}#d::backdrop{background:#12162ebf}#dk{float:right;border:1px solid #b9b1a3;background:none;border-radius:12px;padding:8px 16px;min-height:44px}#d h4{font-size:22px;clear:both;margin:14px 0 8px}#d p{margin-top:10px}#d a{color:#7a3b00}#d .row{padding-top:10px;justify-content:flex-start;flex-wrap:wrap}
footer{background:var(--gece);color:#fff;text-align:center;padding:0 24px 60px}footer:before{content:"";display:block;width:4px;height:110px;margin:0 auto 26px;background:linear-gradient(var(--isik),transparent)}footer p{font-size:22px;font-weight:500}footer small{display:block;margin-top:14px;color:#cfcbe2}
@media(max-width:900px){.cerceve{display:flex;flex-direction:column}.m{order:-1;border-width:0 0 1px}.yaprak{margin:-100px 10px 0;padding:8px}.oda{display:block;padding:44px 20px}.ic{position:static;margin-bottom:50px}.duzen{display:block}.harita{height:38vh;z-index:3;border-bottom:2px solid var(--altin)}.zaman{padding:22px 14px 4px}.zaman button{font-size:12px;line-height:1.3}.metin{padding:0 20px}.metin li{min-height:0;padding:44px 0;opacity:1}.metin .yil{font-size:36px}.metin h2{font-size:24px}.yol{padding:0 14px 40px}.yol article{padding:26px 22px}.yol h2{font-size:24px}.yol .yil{font-size:22px}.kapak{padding-top:52px}.oda h2{font-size:27px}.row{flex-wrap:wrap}}
'''
js='''const q=s=>[...document.querySelectorAll(s)],$=s=>document.querySelector(s);
const P={Ramla:[695,112],"Bi’r Himâ":[700,1059],Necran:[683,1113],Zafâr:[697,1340],"el-Muhâ":[626,1402],"Bâbü’l-Mendeb":[631,1448],Adulis:[407,1267],Aksum:[350,1346]},svg=$('#h');
const R=[['0','M697 1340Q670 1390 626 1402Q618 1425 631 1448'],['1,2','M697 1340Q650 1220 683 1113Q700 1090 700 1059'],['3','M683 1113Q790 600 695 112'],['4','M350 1346Q370 1300 407 1267Q500 1370 626 1402Q670 1390 697 1340']];
const V=[[640,1395,360],[690,1225,540],[690,1150,330],[690,730,1500],[530,1330,560]],G=[['Zafâr','el-Muhâ','Bâbü’l-Mendeb'],['Necran','Zafâr','Bi’r Himâ'],['Necran'],['Ramla','Necran'],['Aksum','Adulis','el-Muhâ','Zafâr']];
$('#r').innerHTML=R.map(([i,d])=>`<path class="rota" data-i="${i}" pathLength="1" d="${d}"/>`).join('');let v=null,an=0,ak=-1;
function ciz(){const w=svg.clientWidth,h=svg.clientHeight,k=v[2]/h,W=w*k;svg.setAttribute('viewBox',[v[0]-W/2,v[1]-v[2]/2,W,v[2]].join(' '));q('.rota').forEach(p=>p.style.strokeWidth=4*k);
$('#n').innerHTML=Object.entries(P).map(([a,[x,y]])=>{const on=G[ak].includes(a);if(!on&&(ak==3||a[0]=='B'||a=='el-Muhâ'))return'';const L=a=='Aksum'||a=='el-Muhâ'||a[1]=='â';return`<g class="${on?'':'sonuk'}">${on?`<circle cx="${x}" cy="${y}" r="${15*k}" fill="#ffd166" opacity=".3"/>`:''}<circle cx="${x}" cy="${y}" r="${6*k}" fill="${on?'#ffd166':'#fff'}" stroke="#171b38" stroke-width="${2*k}"/><text x="${x+(L?-14:14)*k}" y="${y+6*k}" text-anchor="${L?'end':'start'}" font-size="${(on?17:14)*k}" stroke-width="${4*k}">${a}</text></g>`}).join('')}
const sade=matchMedia('(prefers-reduced-motion:reduce)').matches,L=q('.metin li');
function git(i){if(i==ak)return;ak=i;const b=v||V[i],s=V[i],t0=performance.now();cancelAnimationFrame(an);L.forEach((l,j)=>l.classList.toggle('on',j==i));q('.zaman button').forEach((l,j)=>l.classList.toggle('on',j==i));q('.rota').forEach(p=>p.classList.toggle('on',p.dataset.i.split(',').includes(''+i)));
const f=t=>{let u=sade?1:Math.max(0,Math.min(1,(t-t0)/1100));u=u*u*(3-2*u);v=b.map((x,j)=>x+(s[j]-x)*u);ciz();if(u<1)an=requestAnimationFrame(f)};v=b;ciz();an=requestAnimationFrame(f)}
q('.zaman button').forEach((b,i)=>b.onclick=()=>{const m=innerWidth<901?57+innerHeight*.38:57;scrollTo({top:L[i].getBoundingClientRect().top+scrollY-m+2,behavior:sade?'auto':'smooth'})});
const IC=q('.ic a'),SE=IC.map(a=>$(a.getAttribute('href')));
function bak(){const c=innerHeight*(innerWidth<901?.62:.55);let i=0;L.forEach((l,j)=>{if(l.getBoundingClientRect().top<c)i=j});git(i);let k=-1;SE.forEach((s,j)=>{if(s.getBoundingClientRect().top<160)k=j});IC.forEach((a,j)=>a.classList.toggle('on',j==k))}addEventListener('scroll',bak,{passive:true});addEventListener('resize',ciz);bak();
q('.ay').forEach(b=>b.onclick=()=>{q('.ay').forEach(x=>x.classList.toggle('on',x==b));let n=0;q('.not').forEach(x=>{const o=x.dataset.a.split(',').includes(b.dataset.n);x.classList.toggle('on',o);n+=o});$('#ip').textContent='85:'+b.dataset.n+(n?' için '+n+' not işaretlendi.':' için metinde ayrı bir not yok.')});
const D=$('#d');document.addEventListener('click',e=>{const a=e.target.closest('a.tk');if(a){e.preventDefault();const k=$(a.getAttribute('href')).cloneNode(true);k.querySelectorAll('details').forEach(x=>x.open=true);$('#di').innerHTML=k.innerHTML;if(!D.open)D.showModal();D.scrollTop=0}else if(e.target==D)D.close()});$('#dk').onclick=()=>D.close();
let kk='';const nz=s=>s.toLocaleLowerCase('tr').normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').replace(/ı/g,'i').replace(/[’'ʿʾ]/g,'');function flt(){const s=nz($('#q').value),o=$('#of').value;let n=0;q('.tan').forEach(c=>{const ok=(!kk||c.dataset.k==kk)&&(!o||c.dataset.o==o)&&(!s||nz(c.textContent).includes(s));c.hidden=!ok;n+=ok});$('#cnt').textContent=n+' kaynak gösteriliyor';q('#kf button').forEach(b=>b.classList.toggle('on',b.dataset.k==kk))}q('#kf button').forEach(b=>b.onclick=()=>{kk=b.dataset.k;flt()});$('#q').oninput=flt;$('#of').onchange=flt;flt();'''
out='<!doctype html><html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Necran 523, Peygamber Atlası</title><style>'+F+ORTAK+css+'</style></head><body id="ust">'+govde+'<script>'+js+'</script></body></html>'
open('necran-yolculuk.html','w',encoding='utf-8').write(out);print(len(out)//1024,'KB')
# kapsam: metindeki her satırdaki kelimeler
W=lambda s:re.findall(r'\w+',re.sub(r'[ً-ٰٟۖ-ۭ]','',s))
vis=' '.join(W(html.unescape(re.sub(r'<[^>]+>','',re.sub(r'</(p|td|th|li|h\d|div|small|b|summary|button|span|a|i)>|<br>',' ',govde)))))
vc=Counter(vis.split());md=re.sub(r'```.*?```','',u['md'],flags=re.S)
for k,v in AD.items(): md=md.replace('`%s`'%k,v)
sc=Counter(W(re.sub(r'<[^>]+>|\]\([^)]*\)|T-523-necran-','  ',md)));print('eksik:',{w:n-vc[w] for w,n in sc.items() if vc[w]<n})
js_=' '.join(W(' '.join(str(r[k]) for r in rec for k in('kaynak_adi','yazar_ravi','yer_no','ozet_ve_alinti','ihtilaf_notu'))))
print('kaynak eksik:',{w for w in js_.split() if w not in vc})
