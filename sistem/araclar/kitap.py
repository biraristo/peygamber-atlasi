"""Atlas verilerinden çevrimdışı okunabilen EPUB 3 üretir."""
import sys
from html import escape
from zipfile import ZipFile, ZIP_DEFLATED
from pathlib import Path
from ayet import Atlas, D, oku, aralik, sinir, parcala

CSS = """
body{font-family:serif;line-height:1.45;margin:5%}
h1,h2,h3,nav,.ust,small{font-family:sans-serif}
h1{font-size:1.75em;color:#164d4a;line-height:1.2}
h2{font-size:1.2em;margin-top:1.6em;padding-top:.6em;border-top:1px solid #a28652;color:#175957}
h3{font-size:1em}p{margin:.4em 0}a{color:#136360}
.ust{font-size:.8em;letter-spacing:.1em;color:#97602a}
.ar{font-size:1.35em;line-height:2.05;text-align:right;margin:.55em 0}
small{font-size:.8em}aside{border-left:3px solid #a28652;padding-left:.7em;margin:1em 0}
li{margin:.38em 0}
"""
def link(url,baslik):
    return f'<a href="{escape(url)}">{escape(baslik)}</a>'


def hedef(k):
    s,a = k.split(':')
    return 's'+s+'.xhtml#a'+a


def p(s):
    return '<p>'+s+'</p>'


def xml(s):
    return '<?xml version="1.0" encoding="utf-8"?>'+s


def belge(ad,metin):
    return xml('<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" xml:lang="tr" lang="tr"><head><title>'+escape(ad)+'</title><link rel="stylesheet" type="text/css" href="stil.css"/></head><body><p class="ust">PEYGAMBER ATLASI · 3.7</p><h1>'+escape(ad)+'</h1>'+metin+'</body></html>')


def bolum(at,s,birlikte,inis):
    par = []
    for a in range(1,int(at.sure[s]['ayet_sayisi'])+1):
        k = s+':'+str(a)
        d = at.a[k]
        par.append(f'<h2 id="a{a}">{k} · {at.durum(k)}</h2>')
        par.append('<p class="ar" xml:lang="ar" lang="ar" dir="rtl">'+escape(at.ayet[k])+'</p>')
        for r in d['okuma']:
            par.append('<aside><strong>'+escape(r['konu'])+' · '+escape(r['tur'])+'</strong>'+p(escape(r['inceleme']+' '+r['sinir']))+p('<small>'+link('kaynak.xhtml',r['dayanak'])+'</small>')+'</aside>')
        if k in birlikte:
            par.append(p('Karşılaştır · '+' · '.join(link(hedef(z),z) for z in birlikte[k])))
        if k in inis['ayetler']:
            par.append(p('<b>İniş rivayetleri</b> · Mevsûat üzerinden ikincil notlar. Metin benzerliği sıhhati kanıtlamaz.'))
            for aktarim in inis['ayetler'][k]:
                eser=inis['eserler'][aktarim['eser']]
                bilgi=[eser['yazar'],eser['ad'],aktarim['yer'],aktarim['kok'],
                       aktarim['sihhat'] or 'Hüküm belirtilmemiş',aktarim['sihhat_notu']]
                par.append(p(escape(aktarim['ne']))+p('<small>'+escape(' · '.join(filter(None,bilgi)))+'</small>'))
        for r in d['rivayet']:
            par.append(p('<b>Derleme</b> · '+link('riv.xhtml#'+r['kayit'],r['baslik'])+' · '+r['kayit']))
        for r in d['takvim']:
            par.append(p('<b>Takvim</b> · '+link('zaman.xhtml#z'+str(at.z.index(r)),r['olay_adi'])+' · '+sinir(r,True)))
        for r in d['istisna']:
            par.append(p('<b>Ayrı dönem önerisi</b> · '+sinir(r,True)+' · '+escape(r['ne']+' '+r['itiraz']+' ('+r['dayanak']+')')))
        for r in d['pasaj']:
            par.append(p('<b>Kıssa</b> · '+sinir(r)+' · '+escape(r['sahne'])))
        for r in d['bag']:
            if r['duzey']=='olay':
                ad = 'Olay iddiası · '+r['kapsam']+' · '+r['sonuc'].replace('gosterilemedi','gösterilemedi').replace('curudu','çürüdü')
                par.append(p(link('bag.xhtml#'+r['bag_id'],ad)+' · '+escape(r['iddia'])))
        for r in d['siyer_izi']:
            par.append(p('Siyer taraması · '+link('tarama.xhtml#'+r['olay'],r['olay']+' · '+r['kapsam'])+' · '+r['tur']))
        for r in d['arka_plan']:
            par.append(p('Metin karşılaştırması · '+link('metin.xhtml#'+r['kimlik'],r['konu']+' · '+r['kapsam'])))
        if d['konular']:
            par.append(p('Dizin konusu · '+escape(' / '.join(dict.fromkeys(r['konu'] for r in d['konular'])))))
        # Bir tek ayete indekslenmiş parçaları, çoklu başlıklardan kesin biçimde ayır.
        def oncelik(r):
            return (r['kitap'] not in ('460','2919'),not r['kalip'],int(r['kitap']))
        for ad,etiket in [('tek','Tek ayet başlığı'),('ortak','Ortak başlık')]:
            iz = sorted(d[ad],key=oncelik)
            if not iz:
                continue
            ornek = []
            for r in iz[:2]:
                q = 'Q'+r['kitap']
                ornek.append(link('arsiv.xhtml#'+q,q+' '+(r['cilt'] or '–')+'/'+(r['sayfa'] or '–'))+' '+escape((r['kalip'] or r['konu'] or 'esbâb').replace(';',' · ')))
            par.append(p('<small>'+etiket+' · '+str(len(iz))+' arama izi · '+' / '.join(ornek)+'</small>'))
        par.append(p('<small>'+str(len(at.kapsam[k]))+' dosyada başlık · '+link('nav.xhtml','İçindekiler')+' · '+link('giris.xhtml','Yöntem')+'</small>'))
    return ''.join(par)


def aralik_linki(ar):
    return link(hedef(ar.split('-')[0]),ar.replace('-', '–'))


def siyer_taramasi(ek):
    yield p('Her başlık bir olay kodudur. Bir kaynaktaki ayet anımı ile o olay hakkında okunan parçaları ayrı ayrı inceleyin. Aynı haberi aktaran eserler ayrı tanık sayılmaz. Sayfa numaraları OpenITI nüshalarına aittir.')
    yield p('Örnek · '+link('tarama.xhtml#yoksul','Yoksul inananlar')+' · '+link('tarama.xhtml#safa','Safâ talebi'))
    for i in sorted(ek.okuma.keys() | ek.iz.keys()):
        yield '<h2 id="'+escape(i)+'">'+escape(i)+'</h2>'
        for ar,yerler in ek.iz.get(i,{}).items():
            yield p(aralik_linki(ar)+' · Otomatik tarama')
            for indi,bas in [(True,'İniş kalıbı adayı'),(False,'Kalıp saptanmadı')]:
                yer = [ek.ad(r) for r in yerler if r['indi']==indi]
                if yer:
                    yield p('<small>'+bas+' · '+escape(' / '.join(yer))+'</small>')
        if i not in ek.okuma:
            yield p('Bu kod için kısmi okuma kaydı yok. Tarama sonucu inceleme bekliyor.')
        else:
            yield p('<b>Olay dosyasından kısmi okumalar</b> · Farklı ayetleri de içerebilir.')
            for r in ek.okuma[i]:
                yield p('<strong>'+escape(ek.ad(r))+'</strong> · '+escape(r['ne']))
                if r['ayrilik']:
                    yield p('Ayrım · '+escape(r['ayrilik']))
                if r['kok']:
                    yield p('<small>Aktarılan kişi · '+escape(r['kok'])+'</small>')
        if ek.eslesme.get(i):
            yield p(str(len(ek.eslesme[i]))+' ek metin eşleşmesi okunmadı.')


def karsilastirmalar(ek):
    from karsilastir import baslik
    tur = {'asil-dilden':'asıl dil', 'ingilizce-ceviriden':'İngilizce çeviri',
           'asil-metinle-karsilastirildi':'asıl metinle karşılaştırıldı',
           'yayindaki-ceviri':'yayındaki çeviri', 'acilmadi':'metin açılmadı'}
    donem = {'evet':'Kur’an öncesi','hayir':'Kur’an sonrası','tartismali':'tarih tartışmalı'}
    yield p('Benzerlik aktarım kanıtı değildir. Eserin yazılı biçiminin tarihine ve okuma düzeyine dikkat edin. Saptamalar belirtilen pasajlar içindir.')
    for i,r in ek.kayit.items():
        yield '<h2 id="'+escape(i)+'">'+escape(r['konu'])+'</h2>'
        yield p(' · '.join(aralik_linki(baslik(*ar)) for ar in r['ayetler']))
        for k,ad in [('onceki','Diğer metinler'),('kuran','Kur’an'),('ortak','Ortak nokta'),('fark','Fark'),('itiraz','İtiraz')]:
            if r.get(k):
                yield p('<b>'+ad+'</b> · '+escape(r[k]))
        yield p('Benzerliğe duyulan güven · '+{'yuksek':'yüksek','orta':'orta','dusuk':'düşük'}[r['guven']])
        yield p(escape(r.get('bilinirlik') or 'Mekke veya Medine’de bilindiğine dair bu kayıtta özel kanıt yok.'))
        for m,aciklama in ek.kaynak[i]:
            e=ek.kunye[m['eser']]
            ad=e['ad']+' · '+m['yer']
            yield p((link(m['adres'],ad) if m['adres'] else escape(ad))+' · '+escape(aciklama))
            yield p('<small>'+escape(' · '.join([e['tarih'],donem[e['kuran_oncesi']],tur[m['okuma']]]))+'</small>')
        if r['yazan']:
            yield p('<small>'+escape(r['yazan'])+'</small>')


def nuh(at):
    yield p('Nûh’un kavminden ileri gelenler, ona uyanları küçümser. Peki bu sahnenin anlatıldığı ayetler, Mekke’de benzer bir talep dile getirildiği için mi indi?')
    yield p('Sa‘d’ın aktardığı olayda altı kişinin uzaklaştırılması istenir. Müslim’in iki anlatımında işaret edilen ayet En‘âm 52’dir. Nûh’un cevabıyla kurulan benzerlik, iki kıssanın iniş gününü belirlemeye yetmez.')
    for ad,s,ilk,son in [('Hûd',11,27,31),('Şuarâ',26,111,115),('En‘âm',6,51,54),('Kehf',18,28,28)]:
        yield '<h2>'+ad+'</h2>'
        for a in range(ilk,son+1):
            k=f'{s}:{a}'
            for r in at.a[k]['okuma']:
                yield p(link(hedef(k),k)+' · <b>'+escape(r['konu'])+'</b>')
                yield p(escape(r['inceleme']+' '+r['sinir']))
                yield p('<small>'+link('kaynak.xhtml',r['dayanak'])+'</small>')
    yield p('Kaynakları karşılaştırın · '+link('https://sunnah.com/muslim:2413a','Müslim 2413a')+' · '+link('https://sunnah.com/muslim/44/71','2413b')+' · '+link('arsiv.xhtml#Q460','el-Muharrer I, 526–530'))
    yield p(link('tarama.xhtml#yoksul','Siyer taraması')+' · '+link('metin.xhtml#nuh-uyarici','Uyarıcı olarak Nûh')+' · '+link('bag.xhtml#BG-nuh-0021','Hûd iddiası')+' · '+link('bag.xhtml#BG-nuh-0049','Şuarâ iddiası'))


def eser(at,dosya):
    import json
    birlikte={r['adres']:r['baglar'].split() for r in oku(D.parents[1]/'harita/birlikte.csv')}
    inis=json.loads((D.parents[1]/'kaynak-taramasi/ayet-inis/ayet-inis.json').read_bytes())
    sayfa = {}
    def ek(i,ad,s):
        sayfa[i]=(ad,belge(ad,s))
    ek('giris','Ayet ve olay rehberi',
        p('27 Aralık 2026 · Araştırma baskısı')+
        p('114 sûrenin 6.236 ayeti için hazırlanan bu dizinde önce Arapça metin, ardından varsa inceleme, olay ve kaynak kayıtları yer alır. Metin depodaki simple.json dosyasından aynen alınmıştır. Bu bir araştırma dizinidir. Arapça metni basılı bir mushafla ayrıca kontrol edin.')+
        p('Ders · '+link('kasas.xhtml','Mûsâ, Kasas 1–88 ve 23 ders sorusu'))+
        p('Ders · '+link('yusuf.xhtml','Yûsuf sûresi, 12 sahne ve 111 okuma notu'))+
        p('Kıssa · '+link('nuh.xhtml','Nûh kıssası ve altı kişinin uzaklaştırılması talebi'))+
        p('Siyer taraması okura kaynak yerini gösterir. İniş kalıbı bir bilgisayar eşleşmesidir. Ayetin bir aralığa girmesi her cümlenin tek tek o ayeti anlattığını göstermez.')+
        p('Başlangıç için '+link(hedef('5:42'),'Mâide 42')+', '+link(hedef('3:121'),'Âl-i İmrân 121')+' ve '+link(hedef('85:18'),'Burûc 18')+' kayıtlarını karşılaştırın.')+
        p('Bir olayın anlatıldığı tarih, ayetin indiği tarihi tek başına vermez. Kıssa ve takvim bilgisi yazılı aralığa aittir. Bir olay iddiasının ayakta kalması uzman onayı anlamına gelmez.')+
        p('M kodları tek bir derlemedeki kayıtların Türkçe konu başlıklarıdır. Bir başlık birden fazla ayete bağlanabilir. Metin benzerliği ve aynı haberi aktaran kitaplar bağımsız kanıt sayılmaz.')+
        p('Q kodu Quranpedia dosya numarasıdır. Yanındaki iki sayı cilt ve sayfayı gösterir. Arama izlerinde en fazla iki örnek gösterilir. “Nispet”, “ardından”, “sebep” ve “itiraz ihtimali” otomatik sözcük eşleşmeleridir. Bir sayfa başka bir ayete değinebilir. Bir iz bulunmaması olay olmadığı anlamına gelmez.')+
        p('Ayrıntılı veri, kaynak yerleri ve henüz incelenmemiş kayıtlar güncelleme paketindedir. '+link('nav.xhtml','İçindekiler')))
    for ad,no,baslik,bag in [('kasas','28','Mûsâ · Medyen’den Kārûn’a','BG-musa-0143'),
                             ('yusuf','12','Yûsuf · Rüyadan kavuşmaya','BG-yusuf-0008')]:
        ders=[p('Bu sahneler ders için önerilmiş bir bölümlemedir. Okuma notları meal yerine geçmez.')]
        for j,x in enumerate(oku(D.parents[1]/('harita/'+ad+'.csv')),1):
            ders.append('<h2>'+str(j)+' · '+escape(x['ad'])+'</h2>'+p(escape(x['soru'])))
            ders.append(p(' · '.join(link(hedef(no+':'+str(i)),str(i)) for i in range(int(x['bas']),int(x['son'])+1))))
        if no=='12':
            ders.append(p(link('siyer.xhtml#O-kissa-istegi','Kıssa anlatma isteği')))
        else:
            ders.append(p('Mûsâ’nın dönüşüyle ilgili yorum ile sûrenin hicret yolculuğunda indiği iddiası ayrı değerlendirilir.'))
            ders.append(p(escape(at.bag['BG-musa-0141']['gerekce'])))
        ders.append(p(link('bag.xhtml#'+bag,'Rivayetin değerlendirmesi')))
        ek(ad,baslik,''.join(ders))
    ek('nuh','Nûh kıssası · Kimleri uzaklaştırmak istediler?', ''.join(nuh(at)))
    ek('tarama','Siyer kaynaklarında olaylar', ''.join(siyer_taramasi(at.ek)))
    ek('metin','Önceki ve sonraki metinlerle karşılaştırmalar', ''.join(karsilastirmalar(at.ek)))
    notlar = [p('Derlemede geçen bir sözü ayrıca bağımsız tanık saymıyoruz. Buradaki yerler dijital metin karşılığıdır. Hangi yoldan aktarıldığı her zaman bilinmiyor.')]
    for r in oku(D/'nispet.csv'):
        kaynak = link('arsiv.xhtml#Q'+r['kitap'],'Q'+r['kitap']) if r['kitap'] else link('https://tafsir.app/mathoor/'+r['adres'].replace(':','/'),'Mevsûat')
        notlar.append('<h3>'+link(hedef(r['adres']),r['adres'])+' · '+r['tanik_id']+'</h3>'+
                       p(escape(r['karsilik'])+' · '+kaynak+' · '+escape(r['yer']))+p(escape(r['sinir'])))
    ek('nispet','Otuz alıntı · Söz kime ait?', ''.join(notlar))
    gorsel = {'Kissa_ve_Siyer':('Semûd’un devesi ve Safâ tepesi','17:59'), 'Maide_Davalari':('Mâide’de iki dava','5:42')}
    for i,(ad,k) in gorsel.items():
        ek(i,ad,'<img src="'+i+'.png" style="width:100%" alt="'+ad+'"/>'+p(link(hedef(k),'İlgili ayet ve kaynaklar · '+k)))
    z=[]
    for j,r in enumerate(at.z):
        k=aralik(r,True)[0]
        z.append(f'<h2 id="z{j}">'+link(hedef(k),sinir(r,True))+' · '+escape(r['olay_adi'])+'</h2>'+p(escape(r['ne']))+p('Olay için önerilen yıl · '+r['en_erken']+'–'+r['en_gec']+' · '+('Metinle ilişkilendirme' if r['sinif']=='A' else 'Tefsirler üzerinden ilişkilendirme')))
    ek('zaman','Olaylar ve ayet aralıkları',''.join(z))
    s=[]
    konum={'O-'+x['olay']:x['aciklama'] for x in oku(D.parents[1]/'harita/konum.csv')}
    for i,r in at.olay.items():
        s.append('<h2 id="'+i+'">'+escape(r['ad'])+'</h2>'+p(escape(r['anlatim']))+p('Olay · '+r['en_erken']+'–'+r['en_gec']+' · '+escape(r['guven']))+p(' '.join(link('kaynak.xhtml#'+a,a) for a in parcala(r['kaynaklar']))))
        if i in konum:s.append(p(escape(konum[i])))
        s.append(p(' · '.join(link('bag.xhtml#'+b['bag_id'],b['kapsam']) for b in at.olaybag[i]) or 'Bu kimlikle bağlı kıssa iddiası yok.'))
    ek('siyer','Siyer kayıtları',''.join(s))
    s=[]
    for b in at.bag.values():
        if b['duzey']!='olay':
            continue
        k=b['kapsam'].split('–')[0]
        s.append('<h2 id="'+b['bag_id']+'">'+link(hedef(k),b['kapsam'])+' · '+b['bag_id']+'</h2>'+p(escape(b['iddia']))+p(escape(b['sonuc']+' · '+b['guven']+' · '+b['gerekce'])))
        for ad,etiket in [('taniklar','Dayanak'),('karsi_taniklar','Karşı görüş')]:
            for no in parcala(b[ad]):
                t=at.tanik[no]
                s.append(p(etiket+' · '+link('kaynak.xhtml#'+t['kaynak_id'],t['kaynak_id'])+' · '+escape(t['yer'])+' · '+no))
    ek('bag','Sınanmış olay iddiaları',''.join(s))
    s=[]
    for i,r in at.baslik.items():
        s.append('<h2 id="'+i+'">'+i+' · '+escape(r['baslik'])+'</h2>'+p(' · '.join(link(hedef(a),a) for a in parcala(r['dizin']))))
        if r['aciklama']:
            s.append(p('Derlemedeki adresler · '+at.derleme[i]['adresler'].replace(';',', ')+'. '+r['aciklama']))
    ek('riv','Rivayet başlıkları',''.join(s))
    for i in range(1,115):
        ek('s'+str(i),str(i)+' · '+at.sure[str(i)]['ad'],bolum(at,str(i),birlikte,inis))
    s=[p(link(r['adres'],r['ad'])) for r in oku(D/'atiflar.csv')]
    s.append(p('Önceki proje kataloğunda okuma düzeyleri değişir. Bağlantılar çevrimiçi erişim gerektirir.'))
    for r in at.v['kaynaklar']:
        ad=r['ad']
        s.append('<h3 id="'+r['kaynak_id']+'">'+(link(r['adres'],ad) if r['adres'].startswith(('http://','https://')) else escape(ad))+'</h3>'+p(escape(' · '.join([r['yazar'],r['dil'],r['okuma'],r['kaynak_id']]))))
    ek('kaynak','Kaynaklar ve atıflar',''.join(s))
    ek('arsiv','Quranpedia dosyaları',p(link('https://quranpedia.net','Quranpedia · OsoulCenter')+' · 25 Aralık 2026. Aynı eserin farklı baskıları ayrı dosyalardır.')+''.join('<h3 id="Q'+q+'">Q'+q+' · '+r['tur']+'</h3>'+p('<span dir="rtl" lang="ar">'+escape(' · '.join(filter(None,[r['eser'],r['yazar'],r['yayinci'],r['baski']])))+'</span>')+p(r['baslik']+' ayet başlığı') for q,r in at.kitap.items())+'<pre>'+escape((D/'MIT.txt').read_text())+'</pre>')
    nav='<nav epub:type="toc"><ol>'+''.join('<li>'+link(i+'.xhtml',ad)+'</li>' for i,(ad,_) in sayfa.items())+'</ol></nav>'
    with ZipFile(dosya,'w') as f:
        f.writestr('mimetype','application/epub+zip')
        def put(yol,metin):
            f.writestr(yol,metin,compress_type=ZIP_DEFLATED)
        put('META-INF/container.xml',xml('<container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container"><rootfiles><rootfile full-path="atlas.opf" media-type="application/oebps-package+xml"/></rootfiles></container>'))
        put('stil.css',CSS)
        put('nav.xhtml',belge('İçindekiler',nav))
        opf='<package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="kimlik"><metadata xmlns:dc="http://purl.org/dc/elements/1.1/"><dc:identifier id="kimlik">urn:uuid:ba0590e5-034c-4df8-9482-3de9280e29ad</dc:identifier><dc:title>Peygamber Atlası · Ayet ve olay rehberi 3.7</dc:title><dc:language>tr</dc:language><meta property="dcterms:modified">2026-12-27T00:00:00Z</meta></metadata><manifest><item href="stil.css" id="css" media-type="text/css"/><item properties="nav" href="nav.xhtml" id="nav" media-type="application/xhtml+xml"/>'
        for i in gorsel:
            put(i+'.png',(D/'gorsel'/(i+'.png')).read_bytes())
            opf+=f'<item href="{i}.png" id="img{i}" media-type="image/png"/>'
        for i,(_,say) in sayfa.items():
            put(i+'.xhtml',say)
            opf+=f'<item href="{i}.xhtml" id="{i}" media-type="application/xhtml+xml"/>'
        put('atlas.opf',xml(opf+'</manifest><spine><itemref idref="nav"/>'+''.join(f'<itemref idref="{i}"/>' for i in sayfa)+'</spine></package>'))

if __name__=='__main__':
    eser(Atlas(),Path(sys.argv[1]))
