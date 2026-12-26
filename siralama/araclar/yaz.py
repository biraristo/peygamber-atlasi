"""Sıralama tablolarını üretir: python3 yaz.py <çıktı klasörü>"""
import os,sys
BURASI=os.path.dirname(os.path.abspath(__file__)); KOK=os.path.dirname(os.path.dirname(BURASI)); sys.path.insert(0,BURASI)
import sys,csv,re,json,os
from diz import D,M,tek,KAH
OUT=sys.argv[1] if len(sys.argv)>1 else os.path.join(BURASI,'cikti')
os.makedirs(OUT,exist_ok=True)
IT='https://raw.githubusercontent.com/OpenITI/'
SURE={int(r['sure_no']):int(r['ayet_sayisi']) for r in csv.DictReader(open(KOK+'/sistem/veri/sureler.sistem.csv'))}
SAD={int(r['sure_no']):r['ad'] for r in csv.DictReader(open(KOK+'/sistem/veri/sureler.sistem.csv'))}
# ---------- kaynaklar
K=[]
def k(id,ad,yazar,vh,yil,dil,tur,adres,erisim,okuma,telif,no=''): K.append([id,ad,yazar,vh,yil,dil,tur,adres,erisim,okuma,telif,no])
def oi(p,b,f): return f'{IT}{p}/master/data/{b.split(".")[0]}/{b}/{b}.{f}'
KM='kamu-mali'; IB='ilgili-bolumler'
k('ibn-dureys-fezail',"Fezâilü'l-Kur'ân",'İbnü\'d-Dureys',294,906,'ar','ulumul-kuran',oi('0300AH','0294IbnDurays.FadailQuran','Shamela0009317-ara1'),'tam-metin',IB,KM,'17 numaralı rivayet, İbn Abbas listesinin eldeki en eski tam metni.')
k('zuhri-tenzil',"Tenzîlü'l-Kur'ân",'İbn Şihâb ez-Zührî (nispet edilir)',124,742,'ar','ulumul-kuran',oi('0125AH','0124IbnShihabZuhri.TanzilQuran','JK000872-ara2'),'tam-metin','tamami',KM,'Risalenin Zührî\'ye nispeti tartışmalıdır. Listenin metninde A\'râf iki kez yazılmış, Ahzâb düşmüştür.')
k('ibn-nedim-fihrist','el-Fihrist','İbnü\'n-Nedîm',385,995,'ar','tarih-tabakat',oi('0400AH','0385IbnNadim.Fihrist','Shia003355-ara1.mARkdown'),'tam-metin',IB,KM,'Nüzul listesi ile İbn Mesud ve Übey mushaflarının sırası buradadır. Hz. Ali mushafının sırası nüshadan düşmüştür.')
k('yakubi-tarih','Târîhu\'l-Ya\'kūbî','Ya\'kūbî',292,905,'ar','tarih-tabakat',oi('0300AH','0292Yacqubi.Tarikh','JK001493-ara1.mARkdown'),'tam-metin',IB,KM,'Kelbî yolu listesi ve Hz. Ali mushafının yedi cüzü.')
k('dani-beyan',"el-Beyân fî addi âyi'l-Kur'ân",'Ebû Amr ed-Dânî',444,1053,'ar','ulumul-kuran',oi('0450AH','0444AbuCamrDani.BayanFiCaddAyyQuran','JK001013-ara1'),'tam-metin',IB,KM)
k('beyhaki-delail',"Delâilü'n-nübüvve",'Beyhakî',458,1066,'ar','siyer',oi('0475AH','0458Bayhaqi.DalailNubuwwa','JK006838-ara1.mARkdown'),'tam-metin',IB,KM,'7. cilt, 142. sayfa. Beyhakî, listede üç surenin düştüğünü kendisi söyler.')
k('haskani-sevahid',"Şevâhidü't-tenzîl",'Hâkim el-Haskânî',490,1097,'ar','tefsir',oi('0500AH','0480IbnAhmadHakimHaskani.ShawahidTanzil','Shia002550Vols-ara1'),'tam-metin',IB,KM,'1062-1070 numaralı rivayetler listelerin senetlerini verir.')
k('tabersi-mecma',"Mecmau'l-beyân",'Tabersî',548,1154,'ar','tefsir',oi('0550AH','0548IbnHasanTabarsi.TafsirMajmacBayan','Tafsir04003-ara1'),'tam-metin',IB,KM,'Liste, İnsân suresi tefsirindedir.')
k('sehristani-mefatih',"Mefâtîhu'l-esrâr",'Şehristânî',548,1153,'ar','tefsir',oi('0550AH','0548Shahrastani.MafatihAsrar','Kraken210622021806-ara1'),'tam-metin',IB,KM,'Metin otomatik taramadır. Tablolar elle okundu ve Arpa 2017 ile karşılaştırıldı.')
k('ibnularabi-nasih',"en-Nâsih ve'l-mensûh",'Ebû Bekir İbnü\'l-Arabî',543,1148,'ar','ulumul-kuran',oi('0550AH','0543IbnCarabiIshbili.NasikhWaMansukh','Sham19Y0133367-ara1'),'tam-metin',IB,KM,'Mücâhid, Küreyb ve Hz. Âişe listeleri. Yazar, iniş sırasını kesin bilmeye yol olmadığını söyler.')
k('sehavi-cemal',"Cemâlü'l-kurrâ",'Alemüddin es-Sehâvî',643,1245,'ar','ulumul-kuran',oi('0650AH','0643CaliSakhawi.JamalQurra','Shamela0010460-ara1'),'tam-metin',IB,KM)
k('zerkesi-burhan',"el-Burhân fî ulûmi'l-Kur'ân",'Zerkeşî',794,1392,'ar','ulumul-kuran',oi('0800AH','0794BadrDinZarkashi.BurhanFiCulumQuran','JK000162-ara1'),'tam-metin',IB,KM)
k('firuzabadi-besair',"Besâiru zevi't-temyîz",'Fîrûzâbâdî',817,1415,'ar','ulumul-kuran',oi('0825AH','0817MajdDinFiruzabadi.BasairDhawiTamyiz','Shamela0009856-ara1'),'tam-metin',IB,KM)
k('makrizi-imta',"İmtâu'l-esmâ",'Makrîzî',845,1442,'ar','siyer',oi('0850AH','0845Maqrizi.ImtacAsmac','Shamela0001524-ara1'),'tam-metin',IB,KM,'Kuşeyrî\'den aktarılan liste boşlukludur.')
k('bikai-mesaid',"Mesâidü'n-nazar",'Bikâî',885,1480,'ar','ulumul-kuran',oi('0900AH','0885BurhanDinBiqaci.MasacidNazar','Shamela0001404-ara1'),'tam-metin',IB,KM,'Dânî\'nin Câbir b. Zeyd listesini aynen aktarır.')
k('suyuti-itkan',"el-İtkân fî ulûmi'l-Kur'ân",'Süyûtî',911,1505,'ar','ulumul-kuran',oi('0925AH','0911Suyuti.Itqan','JK001295-ara1'),'tam-metin',IB,KM,'Câbir b. Zeyd listesi, Ca\'berî kasidesi, İbn Mesud ve Übey tertipleri.')
k('diyarbekri-hamis',"Târîhu'l-hamîs",'Diyârbekrî',966,'','ar','siyer',oi('0975AH','0966HusaynDiyarbakri.TarikhKhamis','Masaha001961Vols-ara1'),'tam-metin',IB,KM,'Listeyi açıkça Hüseyin b. Vâkıd\'dan verir. Weil\'in kullandığı yazmanın kaynağı bu soydur.')
k('kermi-kalaid',"Kalâidü'l-mercân",'Mer\'î b. Yûsuf el-Kermî',1033,1624,'ar','ulumul-kuran',oi('1050AH','1033MarciKarmi.QalaidMarjan','JK000451-ara1'),'tam-metin',IB,KM)
k('ibn-akile-ziyade',"ez-Ziyâde ve'l-ihsân",'İbn Akîle',1150,1737,'ar','ulumul-kuran',oi('1150AH','1150IbnCaqila.Ziyada','Sham19Y0150960-ara1'),'tam-metin',IB,KM)
k('zencani-tarih',"Târîhu'l-Kur'ân",'Ebû Abdullah ez-Zencânî',1360,1941,'ar','ulumul-kuran',oi('1375AH','1360AbuCabdAllahZanjani.TarikhQuran','Hindawi091931968-ara1'),'tam-metin',IB,KM,'Nöldeke\'ye ait diye verdiği liste gerçekte İbn Abdülkâfî listesidir. Bu yanlış internette yaygındır.')
k('bakillani-intisar',"el-İntisâr li'l-Kur'ân",'Bâkıllânî',403,1013,'ar','ulumul-kuran',oi('0425AH','0403AbuBakrBaqillani.IntisarQuran','Shamela0001397-ara1'),'tam-metin','anahtar-kelime',KM,'Sahabe mushaflarının yalnız ilk surelerini anar.')
k('arpa-2017',"Şehristânî'de şahsî mushaflar",'Recep Arpa','',2017,'tr','makale','https://dergipark.org.tr/tr/download/article-file/354873','tam-metin',IB,'telifli','Şehristânî tablolarındaki eksik ve mükerrerleri doğrulamak için kullanıldı.')
k('gozeler-2017','Nüzul listeleri üzerine makale (AÜİFD 58:1)','Esra Gözeler','',2017,'tr','makale','https://dergipark.org.tr/tr/download/article-file/581161','tam-metin',IB,'telifli','Hz. Âişe, Küreyb, Mücâhid ve Katâde listeleri.')
k('kahraman-siirt','"Hz. Osman mushafı nüzul sırası" iddiası (Siirt İFD 4/1)','M. Şerif Kahraman','','','tr','makale','https://dergipark.org.tr/tr/download/article-file/649538','tam-metin',IB,'telifli','Türkiye\'de Hz. Osman\'a nispet edilen iniş sırasının gerçekte Mısır heyeti tertibi olduğunu gösterir.')
k('sicak-yasin','Nüzûl Sıralaması ve Metinsel İçerik Açısından Yâsîn Sûresinin Tarihlendirilmesi','Ahmet Sait Sıcak','',2020,'tr','makale','https://www.academia.edu/44776952','kismi-metin',IB,'telifli','Yâsîn\'in 25\'ten fazla listedeki yeri. Batılı listelerin sağlaması için kullanıldı.')
k('isfahan-ibn-vakid','İkrime-Hasan rivayetinin ortak halkası (İsfahan Üniversitesi, 78161)','İsfahan Üniversitesi dergisi','','','fa','makale','https://qhs.isu.ac.ir/article_78161','yalniz-ozet','ozet','belirsiz','Ortak halka Hüseyin b. Vâkıd (Merv, hicrî 2. yüzyıl).')
k('islamresearchgroup-2020','Who Wrote the Qur\'an? 3: The Structure of the Quran','The Islam Research Group','',2020,'en','kitap','https://islamresearchgroup.com/wp-content/uploads/2020/06/who-wrote-the-quran-3-the-structure-of-the-quran-.pdf','tam-metin',IB,'telifli','Weil, Nöldeke, Muir, Kahire ve Sadeghi tabloları. Metin özetleyici araçla okundu.')
k('okawa-ernst','Sure sıraları karşılaştırma tablosu (Ernst sınıflaması)','T. Okawa / C. Ernst','','','en','veri-kumesi','','kismi-metin',IB,'belirsiz','Nöldeke ve Kahire sıralarının üç aktarımından biri.')
k('haramrevert-indeks','comparative-religions sure dizini','haramrevert (GitHub)','','','en','veri-kumesi','https://github.com/haramrevert/comparative-religions','tam-metin',IB,'belirsiz','Kahire ve Nöldeke sıraları.')
k('bell-watt-giris','Bell\'s Introduction to the Qur\'an, 7. bölüm','W. Montgomery Watt - Richard Bell','',1970,'en','kitap','https://truthnet.org/islam/Watt/Chapter7.html','kismi-metin',IB,'telifli','Nöldeke dönemleri ve Bell\'in yöntemi.')
k('muir-coran','The Corân: Its Composition and Teaching','William Muir','',1878,'en','kitap','https://answering-islam.org/Books/Muir/Coran/p042.htm','tam-metin',IB,KM,'İkinci dönemde CXIII basılmış, ama verilen içerik İhlâs (112) suresidir; 113 ve 114 ayrıca sonda geçer.')
k('rodwell-koran','The Koran (sureler iniş sırasına göre)','J. M. Rodwell','',1861,'en','kitap','https://gutenberg.org/cache/epub/3434/pg3434-images.html','tam-metin',IB,KM,'Önsözde Nöldeke\'ye büyük ölçüde uyduğunu, eski surelerde konuya göre dizdiğini söyler.')
k('rahmat-2020','Menimbang Teori Kronologi Al-Qur\'an Sir William Muir dan Hubbert Grimme','Ali Fitriana Rahmat','',2020,'id','makale','https://ejurnal.iiq.ac.id/index.php/alfanar/article/download/174/136/','tam-metin',IB,'acik-lisans','Grimme listesini Mohammed II, s. 25-29\'dan aktarır.')
k('grimme-mohammed','Mohammed, II: Einleitung in den Koran','Hubert Grimme','',1895,'de','kitap','https://archive.org/details/mohammed00grimgoog','tam-metin',IB,KM,'Liste 25-29. sayfalardadır. Grimme eski düzeni olabildiğince koruduğunu söyler. Aynı yerde Nöldeke\'nin sırasını da tam yazar; bizdekiyle 114 surede aynıdır.')
k('weil-einleitung','Historisch-kritische Einleitung in den Koran','Gustav Weil','',1844,'de','kitap','https://archive.org/details/bub_gb_bzRHAAAAIAAJ','tam-metin',IB,KM,'Dönemler 54-79. sayfalardadır. Kitabın iki ayrı taraması karşılaştırıldı. Eski Alman harfleri yüzünden tarama metni hatalıdır; sure numaraları iki nüshada aynı çıktı.')
k('aldeeb-coran','Arapça Kur\'an, giriş ve karşılaştırma tablosu','Sami Aldeeb','',2015,'fr','kitap','https://www.sami-aldeeb.com/medias/2015/11/arabic-coran-preface-et-introduction.pdf','kismi-metin',IB,'telifli','Ezher, Nöldeke ve Blachère sıralarını yan yana verir. Ezher sütunu Kahire listesiyle 114 surede de aynı çıktı.')
k('blachere-coran','Le Coran: traduction selon un essai de reclassement des sourates','Régis Blachère','',1949,'fr','kitap','','ikinci-elden','okunmadi','telifli')
k('bell-quran','The Qur\'an, translated with a critical re-arrangement of the surahs','Richard Bell','',1939,'en','kitap','https://archive.org/details/in.ernet.dli.2015.217728','tam-metin',IB,'belirsiz','İki cilt, 1937 ve 1939; ilk cildin adresinde son sayı 217727\'dir. Sureleri değil ayet öbeklerini tarihler; surelere tek bir sıra vermez. Mûsâ pasajlarına verdiği dönemler okundu.')
k('bell-introduction-1953','Introduction to the Qur\'an','Richard Bell','',1953,'en','kitap','https://archive.org/details/in.gov.ignca.962','tam-metin',IB,'belirsiz','6. bölüm ve 110-114. sayfalardaki tablo Muir, Nöldeke, Grimme ve Mısır sıralarını yan yana verir. Bell tam bir iniş sırası kurmanın mümkün olmayabileceğini yazar.')
k('muir-hayat-1861','The Life of Mahomet, 3. cilt','William Muir','',1861,'en','siyer','https://archive.org/details/lifeofmahometwit03muir','tam-metin',IB,KM,'311-313. sayfalardaki ek, Medine surelerinin sırasını verir. 1878 listesiyle tek farkı Nûr ile Münâfikūn\'un yer değiştirmesidir; Ahzâb ekte anılmaz.')
k('muhammed-ali-1917','The Holy Qur-an (İngilizce çeviri ve tefsir)','Muhammad Ali','',1917,'en','tefsir','https://archive.org/details/in.ernet.dli.2015.41790','tam-metin',IB,'belirsiz','Her surenin girişindeki tarih notu tek tek okundu. Türkiye\'de Ömer Rıza Doğrul\'un Tanrı Buyruğu\'na kaynaklık eden eserdir.')
k('hirschfeld-researches','New Researches into the Composition and Exegesis of the Qoran','Hartwig Hirschfeld','',1902,'en','kitap','https://archive.org/details/newresearchesint00hirs','tam-metin',IB,KM,'Liste 143-145. sayfalardadır; sayfa görüntüsünden elle okundu. Ayet numaraları Flügel baskısına göredir, bugünkü sayıma Bell\'in dönüşüm tablosuyla çevrildi.')
k('sadeghi-2011','The Chronology of the Qur\'an: A Stylometric Research Program','Behnam Sadeghi','',2011,'en','makale','https://www.researchgate.net/publication/233496365','ikinci-elden','okunmadi','telifli')
k('neuwirth-erken-mekke','The Qur\'an: Text and Commentary, 1: Early Meccan Suras','Angelika Neuwirth','',2022,'en','kitap','https://dokumen.pub/the-quran-text-and-commentary-volume-1-early-meccan-suras-poetic-prophecy-9780300265545.html','kismi-metin',IB,'telifli','Almanca aslı 2011.')
k('corpus-coranicum-giris','Chronologisch-literaturwissenschaftlicher Kommentar zum Koran, genel giriş','Corpus Coranicum (Berlin-Brandenburg Akademisi)','',2021,'de','veri-kumesi','https://raw.githubusercontent.com/telota/corpus-coranicum-xml-raw-files/','tam-metin','tamami','belirsiz','Erken Mekke için Sinai, orta Mekke için Hartwig ve Neuwirth sırası.')
k('bazergan-surec',"Kur'an'ın Nüzul Süreci (Seyr-i Tahavvül-i Kur'ân)",'Mehdi Bâzergân','','','tr','kitap','','ikinci-elden','okunmadi','telifli','Fecr Yayınları çevirisi.')
k('nuzulkuran-blog',"Kur'an Surelerinin Nüzul Listesi (Bâzergân tablosu)",'nuzulkuran.blogspot.com','',2016,'tr','site','http://nuzulkuran.blogspot.com/2016/10/kuran-surelerinin-nuzul-listesi.html','tam-metin','tamami','telifli','Bâzergân\'ın kitabındaki yıl yıl tablonun dökümü, 213 satır. Kur\'an\'ın 6236 ayetinden yalnız En\'âm 165 eksik.')
k('derveze-hadis',"et-Tefsîru'l-hadîs",'Muhammed İzzet Derveze',1404,1984,'ar','tefsir','https://shamela.ws/book/23603','kismi-metin',IB,'telifli','İçindekiler sırası okundu. Kitabın önsözündeki liste ile tefsirde izlediği sıra aynı değildir.')
k('guven-cabiri',"Muhammed Âbid el-Câbirî ve Fehmü'l-Kur'âni'l-Hakîm","Şahin Güven",'',2011,'tr','makale','https://isamveri.org/pdfdrg/D02237/2011_20/2011_1_20_GUVENS.pdf','tam-metin',IB,'telifli','Câbirî\'nin 90 Mekkî ve 24 Medenî surelik sırasını tam verir.')
k('islamweb-mearic',"Meâricü't-tefekkür tanıtımı",'İslamweb','','','ar','site','https://www.islamweb.net/ar/article/210643/','tam-metin','tamami','telifli','Habenneke el-Meydânî\'nin 15 cildindeki sureleri sırayla sayar.')
k('huveys-beyan',"Beyânü'l-meânî",'Abdülkādir Molla Huveyş',1398,1978,'ar','tefsir','https://raw.githubusercontent.com/meshawi/Tdbr-AI-Hackathon/main/data/tafsir/quranpedia/surah/1/book-325.json','kismi-metin',IB,'belirsiz','Sure başlıklarındaki iniş numaraları okundu; 114 sureden 47\'sinin dosyasına ulaşıldı.')
k('kronolojik-kuran-blog','Sure sure nüzul sırası, M. İslamoğlu','krolonojikkuran.blogspot.com','',2012,'tr','site','https://krolonojikkuran.blogspot.com/','tam-metin',IB,'telifli','İslamoğlu\'na nispet eden bir blog dökümü; kitapla karşılaştırılmadı.')
k('eliacik-site','Tefsir Dersleri','R. İhsan Eliaçık','','','tr','site','https://www.ihsaneliacik.com/tefsir/','tam-metin',IB,'telifli')
k('istekuran-site',"Tebyînü'l-Kur'an",'Hakkı Yılmaz','','','tr','site','https://istekuran.net/','tam-metin',IB,'telifli','Sure sırası Kahire listesidir; ayrıca surelerin içini 722 necme böler.')
k('gencei-tertib','Tertîb ve târîh-i nüzûl-i sûrehâ','Cemâl Gencei','','','fa','site','https://jamal-ganjei.com/','tam-metin',IB,'telifli','Bâzergân\'dan başlar, surelerin ana fikrine göre yeniden dizer.')
# ---------- siralamalar
S=[];V=[]
def ekle(id,ad,sahibi,yil,tur,birim,tured,soy,ger,kissa,kay,asil,no,seq=None,bol=None,satir=None,ek=''):
    """bol: [(dönem adı, adet)...]; satir: [(sure,bas,son,sira,dönem,not)]"""
    if satir is None:
        o,d=tek(seq); satir=[]
        adlar=[]
        for a,n in (bol or []): adlar+=[a]*n
        if bol: assert len(adlar)==len(o),(id,len(adlar),len(o))
        for i,x in enumerate(o,1): satir.append((x,'','',i,adlar[i-1] if bol else '',''))
        if d: no=(no+' ' if no else '')+'Metinde iki kez geçen: '+', '.join(SAD[x] for x in d)+'; ilk geçtiği yer alındı.'
    var={r[0] for r in satir if r[3]!=''}
    eks=[x for x in range(1,115) if x not in var]
    et=';'.join(map(str,eks))
    S.append([id,ad,sahibi,yil,tur,birim,tured,soy,ger,kissa,kay,asil,et,no])
    for r in satir: V.append([id]+list(r))
RI='rivayet-iskeleti'
def rg(x): return x+' Bütün rivayet listeleri aynı iskeleti taşır: en uzak rivayet listesinde bile yan yana gelen sure çiftlerinin yarıdan fazlası İbn Abbas listesiyle aynıdır, bağımsız kurulmuş listelerde bu oran yüzde 1 ile 4 arasındadır. Şüphe kuralı gereği tek soy sayıldı.'
MM=lambda m,t:[('Mekke',m),('Medine',t-m)]
R='nuzul-rivayet'; bl='bilinmiyor'
ekle('ibn-abbas-ata','İbn Abbas listesi, Atâ el-Horasânî yolu','İbn Abbas (Atâ el-Horasânî)',757,R,'sure','',RI,rg('İskeletin en eski tam metni.'),bl,'ibn-dureys-fezail','asil','Fâtiha 5. sırada. İtkân ve İbn Akîle alıntılarında Fâtiha yoktur.',D['ibn-abbas-ata'],MM(86,114))
ekle('ibn-abbas-ata-tabersi','İbn Abbas listesi, Tabersî metni','İbn Abbas (Atâ el-Horasânî)',1154,R,'sure','ibn-abbas-ata',RI,rg('Aynı rivayetin başka nüshası.'),bl,'tabersi-mecma','asil','Lokmân\'dan sonra Kamer fazladan yazılmış; ilk yeri alındı.',D['ibn-abbas-ata-tabersi'],MM(85,113))
ekle('ibn-abbas-ata-maverdi','İbn Abbas listesi, Mâverdî metni','İbn Abbas (Atâ el-Horasânî)',1058,R,'sure','ibn-abbas-ata',RI,rg('Aynı rivayet, Şuayb b. Züreyk yolu.'),bl,'maverdi-nuket','asil','',D['ibn-abbas-ata-maverdi'],MM(84,111))
ekle('ibn-abbas-ata-sehavi','İbn Abbas listesi, Sehâvî metni','Atâ b. Ebî Müslim',1245,R,'sure','ibn-abbas-ata',RI,rg('Aynı rivayetin geç nüshası.'),bl,'sehavi-cemal','asil','Kamer yerine İnşikāk yazılmış; Kamer olarak alındı.',D['ibn-abbas-ata-sehavi'],MM(84,112))
ekle('zuhri','Zührî listesi','İbn Şihâb ez-Zührî (nispet edilir)',742,R,'sure','',RI,rg('İbn Abbas listesiyle yan yana çiftlerin yüzde 90\'ı ortak.'),bl,'zuhri-tenzil','asil','Medine bölümünde Ahzâb yerine A\'râf yazılmış; yeri büyük olasılıkla Ahzâb\'ındır, boş bırakıldı.',D['zuhri'],MM(84,113))
ekle('cabir-b-zeyd-dani','Câbir b. Zeyd listesi, Dânî metni','Câbir b. Zeyd',711,R,'sure','',RI,rg('İbn Abbas\'ın öğrencisi; yan yana çiftlerin yüzde 87\'si ortak.'),bl,'dani-beyan','asil','Nahl\'in ilk 40 ayeti Mekkî, kalanı Medenî sayılır. Bikâî aynı metni verir.',D['cabir-b-zeyd-dani'],MM(85,113))
ekle('cabir-b-zeyd-itkan','Câbir b. Zeyd listesi, İtkân metni','Câbir b. Zeyd',711,R,'sure','cabir-b-zeyd-dani',RI,rg('Aynı rivayetin bozuk nüshası.'),bl,'suyuti-itkan','asil','Medine bölümünden 10 sure düşmüş. Süyûtî bu sırayı garip bulur.',D['cabir-b-zeyd-itkan'])
ekle('caberi-takrib',"Ca'berî'nin Takrîbü'l-me'mûl kasidesi","Burhâneddin el-Ca'berî",1332,'nuzul-derleme','sure','cabir-b-zeyd-dani',RI,rg('Süyûtî, kasidenin Câbir b. Zeyd rivayetine dayandığını söyler.'),bl,'suyuti-itkan','asil','Beyitler tek tek çözüldü; 86 Mekkî, 28 Medenî sure tam çıktı.',D['caberi-takrib'],MM(86,114))
IA=[(1,5),(2,87),(3,88),(4,93),(5,91),(6,55),(7,39),(8,89),(9,114),(10,51),(11,52),(12,53),(13,97),(14,70),(15,54),(16,72),(17,50),(18,68),(19,44),(20,45),(21,71),(22,105),(23,76),(24,100),(25,42),(26,47),(27,48),(28,49),(29,85),(30,84),(31,57),(32,73),(33,90),(34,58),(35,43),(36,41),(37,56),(38,38),(39,59),(40,60),(41,61),(42,69),(43,62),(44,63),(45,64),(46,65),(47,96),(48,113),(49,108),(50,34),(51,66),(52,75),(53,23),(54,37),(55,43),(56,46),(57,95),(58,103),(59,98),(60,92),(61,108),(62,106),(63,102),(64,107),(65,96),(66,105),(67,76),(68,2),(69,77),(70,78),(71,73),(72,40),(73,3),(74,4),(75,31),(76,98),(77,33),(78,80),(79,81),(80,24),(81,7),(82,82),(83,86),(84,83),(85,27),(86,36),(87,8),(88,67),(89,10),(90,35),(91,26),(92,9),(93,11),(94,12),(95,28),(96,1),(97,25),(98,101),(99,94),(100,14),(101,30),(102,16),(103,13),(104,32),(105,19),(106,29),(107,17),(108,15),(109,18),(110,103),(111,6),(112,22),(113,20),(114,21)]
def ix(id,x): return tek(D[id])[0].index(x)
def mm(id,ilk): i=ix(id,ilk); return [('Mekke',i),('Medine',len(tek(D[id])[0])-i)]
ekle('ibn-asur-tahrir','İbn Âşûr\'un sure başlıklarında verdiği sıra','Muhammed Tâhir b. Âşûr',1984,'nuzul-derleme','sure','cabir-b-zeyd-dani;caberi-takrib',RI,rg('Müellif çoğu yerde açıkça Câbir b. Zeyd rivayetine dayanır.'),bl,'ibn-asur-tahrir','asil','Numaralar metinden tek tek okundu. Kendi içinde tam tutarlı değildir: Mü\'minûn ile Mülk\'ün ikisi de 76, Secde ile Nûh\'un ikisi de 73 sayılır.',
 satir=[(a,'','',b,'',{3:'Metinde 48 yazıyor; Bakara 87 ve Enfâl 89 dendiği için 88 olarak düzeltildi',36:'Numara görülmedi; Cin ile Furkān arasında olduğu yazıyor, 41 buradan çıkarıldı',55:'Kendi tercihi; Ca\'berî 98 der',76:'Medenî sayılırsa; Mekkî sayılırsa 30 ya da 31',74:'Câbir\'e göre 4, çoğunluğa göre 2',110:'İbn Abbas\'a göre 114'}.get(a,'')) for a,b in IA])
ekle('ikrime-hasan-beyhaki','İkrime ve Hasan-ı Basrî listesi','İkrime; Hasan-ı Basrî (Hüseyin b. Vâkıd yolu)',723,R,'sure','',RI,rg('Senedin ortak halkası Mervli Hüseyin b. Vâkıd\'dır.'),bl,'beyhaki-delail','asil','Beyhakî, Fâtiha, A\'râf ve Meryem\'in listeden düştüğünü söyler. Mutaffifîn Medine\'de sayılır.',D['ikrime-hasan-beyhaki'],mm('ikrime-hasan-beyhaki',83))
ekle('ibn-vakid-zerkesi','Zerkeşî\'nin verdiği liste','Zerkeşî (Nîsâbûrî ve Hüseyin b. Vâkıd çizgisi)',1392,'nuzul-derleme','sure','ikrime-hasan-beyhaki',RI,rg('Diyârbekrî aynı listeyi doğrudan Hüseyin b. Vâkıd\'dan verir.'),bl,'zerkesi-burhan','asil','Tevbe sonda değil, Mâide sondadır.',D['ibn-vakid-zerkesi'],MM(85,113))
ekle('firuzabadi-besair','Fîrûzâbâdî\'nin verdiği liste','Fîrûzâbâdî',1415,'nuzul-derleme','sure','ibn-vakid-zerkesi',RI,rg('Zerkeşî listesiyle neredeyse aynıdır.'),bl,'firuzabadi-besair','asil','',D['firuzabadi-besair'],MM(85,113))
ekle('kuseyri-makrizi','Kuşeyrî listesi, Makrîzî aktarımı','Kuşeyrî',1072,'nuzul-derleme','sure','ibn-vakid-zerkesi',RI,rg('Zerkeşî listesinin boşluklu bir aktarımıdır.'),bl,'makrizi-imta','ikinci-elden','Matbu metinde 11 sure yoktur; istinsah boşluğu olmalıdır.',D['kuseyri-makrizi'],mm('kuseyri-makrizi',2))
ekle('ibn-abdulkafi','İbn Abdülkâfî listesi','Ömer b. Muhammed b. Abdülkâfî',1010,'nuzul-derleme','sure','ibn-abbas-ata',RI,rg('İbn Abbas listesiyle aynıdır.'),bl,'zencani-tarih','ikinci-elden','Zencânî bu listeyi yanlışlıkla Nöldeke\'ye ait diye verir. Nöldeke\'nin kendi sıralamasıyla ilgisi yoktur.',D['ibn-abdulkafi'],MM(85,113))
ekle('kelbi-yakubi','Kelbî listesi, Ya\'kūbî metni','Muhammed b. Sâib el-Kelbî (Ebû Sâlih - İbn Abbas)',905,R,'sure','',RI,rg('Kelbî kolu ana gövdeden belirgin ayrılır (tau 0.82).'),bl,'yakubi-tarih','asil','Mutaffifîn Medine\'de sayılır.',D['kelbi-yakubi'],mm('kelbi-yakubi',83))
ekle('kelbi-sehristani','Kelbî listesi, Şehristânî tablosu','Muhammed b. Sâib el-Kelbî',1153,R,'sure','kelbi-yakubi',RI,rg('Ya\'kūbî\'deki Kelbî listesinin tam hâli.'),bl,'sehristani-mefatih','asil','Tablo Mekke-Medine sınırını göstermez.',D['kelbi-sehristani'])
ekle('mukatil-ricali','Mukātil listesi (hocalarından), Şehristânî tablosu','Mukātil b. Süleyman',1153,R,'sure','kelbi-yakubi',RI,rg('Kelbî koluna yakındır (tau 0.89).'),bl,'sehristani-mefatih','asil','93. sıradaki Haşr, Kelbî listesine bakılarak tamamlandı.',D['mukatil-ricali'])
ekle('mukatil-ali','Mukātil listesi (Hz. Ali\'ye nispet), Şehristânî tablosu','Mukātil b. Süleyman, Hz. Ali\'ye nispetle',1153,R,'sure','',RI,rg('Rivayet listeleri içinde ana gövdeden en uzak olanıdır (tau 0.74), yine de çiftlerin yüzde 57\'si ortaktır.'),bl,'sehristani-mefatih','asil','Fâtiha, Zuhruf, Teğābün ve Beled yazılmamış.',D['mukatil-ali'])
ekle('ibn-vakid-sehristani','İbn Vâkıd listesi, Şehristânî tablosu','Hüseyin b. Vâkıd',1153,R,'sure','ikrime-hasan-beyhaki',RI,rg('Zerkeşî\'nin verdiği listenin aynı kolu.'),bl,'sehristani-mefatih','asil','',D['ibn-vakid-sehristani'])
ekle('cafer-sadik-sehristani','Ca\'fer es-Sâdık listesi, Şehristânî tablosu','Ca\'fer es-Sâdık (nispet edilir)',1153,R,'sure','ibn-vakid-sehristani',RI,rg('İbn Vâkıd tablosuyla birebir aynıdır.'),bl,'sehristani-mefatih','asil','Zencânî bunu iniş listesi değil "Ca\'fer es-Sâdık mushafı" diye tanıtır; Şehristânî\'nin kendi başlığı iniş sırasıdır.',D['cafer-sadik-sehristani'])
ekle('numan-fihrist','İbnü\'n-Nedîm\'in verdiği liste','Muhammed b. Nu\'mân b. Beşîr (Vâkıdî, Ma\'mer, Zührî yolu); Medine bölümü Atâ - İbn Abbas',995,R,'sure','',RI,rg('Çiftlerin yüzde 76\'sı ortak. Medine bölümü zaten İbn Abbas listesidir.'),bl,'ibn-nedim-fihrist','asil','Fâtiha, Ahzâb, Sâd ve Beyyine metinde yok. A\'râf\'ın Medine bölümündeki ikinci geçişi büyük olasılıkla Ahzâb yerine yazılmıştır.',D['numan-fihrist'],mm('numan-fihrist',2))
ekle('mucahid-ibnularabi','Mücâhid listesi','Mücâhid b. Cebr',721,R,'sure','numan-fihrist',RI,rg('İbnü\'n-Nedîm\'deki Mekke bölümünün kardeşidir.'),bl,'ibnularabi-nasih','asil','Yalnız Mekkî sureler.',D['mucahid-ibnularabi'],[('Mekke',80)])
ekle('kureyb-ibnularabi','Küreyb listesi','Küreyb, İbn Abbas\'tan',716,R,'sure','ibn-abbas-ata',RI,rg('İbn Abbas\'ın başka bir öğrencisi; tau 0.99.'),bl,'ibnularabi-nasih','asil','Leyl ikinci sıradadır.',D['kureyb-ibnularabi'],mm('kureyb-ibnularabi',2))
ekle('aise-kasim','Hz. Âişe\'ye nispet edilen kısa liste','Hz. Âişe (Kāsım b. Muhammed yolu)',678,R,'sure','',RI,rg('Yalnız 15 sure; ayrı soy sayılamayacak kadar kısa.'),bl,'ibnularabi-nasih','asil','Rivayet 16 sure der, metinde 15 ad vardır.',D['aise-kasim'],[('Mekke',15)])
ekle('misir-1924','Mısır (Kahire) mushafı heyetinin iniş sırası','el-Ezher heyeti, Kahire',1924,'nuzul-derleme','sure','ibn-abbas-ata;ibn-vakid-zerkesi',RI,rg('Mekke bölümü İbn Abbas listesiyle birebir aynıdır.'),bl,'aldeeb-coran','ikinci-elden','Bugün mushaf başlıklarında yazan ve "standart" denen sıradır. İlk baskı görülmedi; üç ayrı aktarım 114 surede de aynı çıktı. Türkiye\'de "Hz. Osman mushafına göre iniş sırası" diye dolaşan liste de budur.',D['misir-1924'],MM(86,114))
ME='metin-tarih-elestirisi';ND='noldeke'
W1=[(96,1,5),(74,1,7),(73,1,8),(26,212,218),106,111,(15,94,99),81,53,68,87,92,89,93,94,103,100,108,102,107,105,113,114,112,80,97,91,85,90,95,101,75,104,77,86,70,78,79,82,84,56,88,52,69,83,99]
W2=[(109,),((15,1,93),),1,51,36,50,54,44,19,20,21,23,25,67,37,38,43,71,55,76]
W3=[7,72,35,27,28,17,10,11,12,6,31,34,39,40,32,42,45,46,18,16,14,41,30,29,13,64]
W4=[2,98,62,65,22,4,8,47,57,3,59,(24,63),(33,58),48,110,61,60,49,66,9,5]
WN={(26,212,218):'Tarama metninde "112-118" okunuyor. İçerik "yakın akrabanı uyar" ayetleridir; 212-218 diye düzeltildi',(15,94,99):'Metinde "son altı ayet"',81:'53 ile aynı zamanda sayar',53:'81 ile aynı zamanda sayar; 19-20. ayetleri Habeşistan hicretinden sonraya, 30-32. ayetleri geç Mekke\'ye koyar',109:'İkinci dönemde, der; dönem içindeki yerini söylemez',(15,1,93):'İkinci dönemde, der; dönem içindeki yerini söylemez',50:'Rivayet listesinden bilerek ayırıp ikinci döneme alır',70:'Buradan sonra rivayet listesinden ayrılıp "kendi yolunda" gider',24:'63 ile aynı zamanda sayar',63:'24 ile aynı zamanda sayar',33:'58 ile yaklaşık aynı zamanda sayar',58:'33 ile yaklaşık aynı zamanda sayar'}
def wsat():
    o=[];n=0
    for ad_,L in (('1. Mekke',W1),('2. Mekke',W2),('3. Mekke',W3),('Medine',W4)):
        if ad_=='2. Mekke':
            n+=1; o+= [(109,'','',n+.5,ad_,WN[109]),(15,1,93,n+.5,ad_,WN[(15,1,93)])]; n+=1; L=L[2:]
        for x in L:
            if isinstance(x,tuple) and len(x)==2:
                for y in x: o.append((y,'','',n+1.5,ad_,WN.get(y,'')))
                n+=2; continue
            n+=1
            if isinstance(x,tuple): o.append((x[0],x[1],x[2],n,ad_,WN.get(x,'')))
            else: o.append((x,'','',n,ad_,WN.get(x,'')))
    o+=[(96,6,19,'','','Yalnız ilk beş ayeti en başa koyar; devamı için yer vermez'),(74,8,56,'','','Yalnız ilk yedi ayeti en başa koyar; 31. ayeti çok daha geç sayar, devamı için yer vermez'),(73,9,19,'','','Daha sonra indi, der; yer vermez'),(73,20,20,'','Medine','Medine\'de indi, der; yer vermez'),(26,1,211,'','','Kalan kısmın dönemi hiçbir listede açıkça yazmaz'),(26,219,227,'','','Kalan kısmın dönemi hiçbir listede açıkça yazmaz')]
    return [(a,b if b!='' else 1,c if c!='' else SURE[a],d,e,f) for a,b,c,d,e,f in o]
ekle('weil-1844','Weil sıralaması','Gustav Weil',1844,ME,'parca','ibn-vakid-zerkesi',ND,'Üslup ve muhtevaya göre üç Mekke dönemini ilk kuran Weil\'dir; Nöldeke bu çerçeveyi devraldı. İlk dönemin yarısında Diyârbekrî\'deki rivayet listesini izlediğini kendisi söyler, bu yüzden iki soy arasında bir köprüdür.','kismen','weil-einleitung','asil','Kitabın aslından okundu. Mekke dönemlerinin içinde kesin sıra veremeyeceğini, benzer sureleri rivayet listesinin sırasıyla dizdiğini kendisi yazar. İkinci dönemin ölçütlerinden biri peygamber kıssalarının çoğalmasıdır. İnternette dolaşan aktarımda Tekvîr, Kâfirûn, Kāf ve Mücâdele\'nin yeri yanlıştır.',satir=wsat())
ekle('noldeke-schwally','Nöldeke-Schwally sıralaması','Theodor Nöldeke; Friedrich Schwally',1909,ME,'sure','weil-1844',ND,'Batı\'daki metin eleştirisi soyunun ana listesi. Rivayet listeleriyle ortak yan yana çift yüzde 1. Ayet uzunluğu ve üslubu da ölçüt aldığı için ayet-uzunlugu soyuyla tam bağımsız değildir (tau 0.77).','kismen','islamresearchgroup-2020','ikinci-elden','Orta Mekke dönemini ayıran ölçütlerden biri uzun peygamber kıssalarıdır; kıssa tarihlemesinde döngü riski taşır. Dört aktarım karşılaştırıldı.',D['noldeke-schwally'],[('1. Mekke',48),('2. Mekke',21),('3. Mekke',21),('Medine',24)])
ekle('rodwell-1861','Rodwell sıralaması','J. M. Rodwell',1861,ME,'sure','noldeke-schwally',ND,'Önsözünde Nöldeke\'ye büyük ölçüde uyduğunu yazar (tau 0.92).','kismen','rodwell-koran','asil','',D['rodwell-1861'])
mp=[]
for s,v in sorted(BL.items(),key=lambda a:a[1]) if (BL:=__import__('diz').BL) else []:
    mp.append((s,'','',v,'',{96:'İlk parçası 1., ikinci parçası 32. sırada',74:'İlk parçası 2., ikinci parçası 36. sırada',76:'Kaynakta "34 bis"'}.get(s,'')))
ekle('blachere-1949','Blachère sıralaması','Régis Blachère',1949,ME,'sure','noldeke-schwally',ND,'Nöldeke çerçevesini izler (tau 0.88).','kismen','aldeeb-coran','ikinci-elden','Alak ve Müddessir ikiye bölünür. Bölünme ayetleri kaynakta yazmadığı için burada yalnız ilk parçanın yeri verildi.',satir=mp)
go,_=tek(D['grimme-1895']); gr=[];ad=['1. Mekke','2. Mekke','3. Mekke','Medine'];b=0
g0=D['grimme-1895'];cut=[g0.index(114)+2]
don={}
c1=g0.index(113)+1; c2=g0.index(14)+1; c3=g0.index(2)
for i,x in enumerate(g0):
    p=1 if i<c1 else 2 if i<c2 else 3 if i<c3 else 4
    don.setdefault(x,p)
from collections import Counter
print('Grimme',Counter(don.values()))
gm=[y for y in g0 if don[y]==4]; gsn={y:i for i,y in enumerate(dict.fromkeys(gm),4)}
ekle('grimme-1895','Grimme sıralaması','Hubert Grimme',1895,ME,'sure','weil-1844',ND,'Öğretinin gelişimine göre dizer, dönem çerçevesini Weil ve Nöldeke\'den alır. Bağımsız sayılabileceği şüphelidir; kural gereği aynı soyda tutuldu.','kismen','grimme-mohammed','asil','Kitabın aslından okundu. Mekke dönemlerinin içinde mushaf düzeni tersinden sürer ve zaman bilgisi taşımaz; bu yüzden aynı Mekke dönemindeki sureler eşit sıra aldı. Medine surelerini olaylara göre dizer. Ankebût ve Mâide iki yerde anılır, ilk yeri alındı.',
 satir=[(x,'','',p if p<4 else gsn[x],ad[p-1],{29:'İlk 12 ayeti Medine bölümünde, Âl-i İmrân\'dan sonra',5:'1-14. ayetleri Medine bölümünün sonunda, Fetih\'ten sonra'}.get(x,'')) for x,p in don.items()])
mo=D['muir-1878']
ekle('muir-1878','Muir sıralaması','William Muir',1878,'siyer-eslemesi','sure','','muir','Altı dönemini Hz. Muhammed\'in hayatı üzerine kendi çalışmasından kurar; rivayet listeleriyle çiftlerinin yüzde 4\'ü, Nöldeke ile hiçbiri ortak değil. Weil\'i bildiği için bağımsızlığı tam değildir (Nöldeke ile tau 0.70).','kismen','muir-coran','asil','İhlâs 20. sırada kabul edildi (kitapta 113 basılmış, açıklaması İhlâs\'ı anlatır). Felak ve Nâs için Muir tarih vermez, sona koyar; burada da sırasız bırakıldı.',
 satir=[(x,'','','' if x in(113,114) else i,('1. Mekke 1','2. Mekke 2'),'') for i,x in enumerate([y for y in mo if y not in(113,114)]+[113,114],1)])
# Muir dönemleri
mu=[r for r in V if r[0]=='muir-1878']; V[:]=[r for r in V if r[0]!='muir-1878']
sn=[(18,'1. dönem'),(4,'2. dönem'),(19,'3. dönem'),(22,'4. dönem'),(30,'5. dönem'),(21,'Medine')]
seq=[y for y in mo];dm={};i=0
for n,a in sn:
    for x in seq[i:i+n]: dm[x]=a
    i+=n
for r in mu: r[5]=dm.get(r[1],'') if r[1] not in(113,114) else 'belirsiz'; V.append(r)
TT=lambda gr: [(x,'','',i,a,'') for i,(a,l) in enumerate(gr,1) for x in l]
nw=[('Ia',[93,94,97,108,105,106]),('Ib',[102,107,111,104]),('Ic',[103,99,100,101,95]),('IIa',[89,91,92,90]),('IIb',[87,96]),('IIc',[82,81,84,86,85]),('IIIa',[73,74,80,79]),('IIIb',[75,70,78,88]),('IIIc',[83,77]),('IVa',[51,69,68]),('IVb',[55,56,53,52])]
ekle('neuwirth-erken-mekke','Neuwirth\'in erken Mekke sıralaması','Angelika Neuwirth',2011,ME,'sure','noldeke-schwally',ND,'Nöldeke\'nin birinci dönemini kendi içinde yeniden dizer.','kismen','neuwirth-erken-mekke','asil','Yalnız erken Mekke. Alt gruptaki sureler eşit sıra aldı. Kendi listesinde Nöldeke\'nin bazı erken sureleri yoktur.',satir=TT(nw))
cc=[('erken Mekke 1',[93,94,95,97,*range(99,109),111]),('erken Mekke 2',[81,82,84,85,86,87,88,89,90,91,92,96]),('erken Mekke 3',[53,74,75,77,78,79,80]),('erken Mekke 4',[51,52,55,56,68,73,83])]
rows=TT(cc);n=4
for a,l in [('erken orta Mekke',[1,54,37,15,50,20,26,71,44,76,38,19]),('geç orta Mekke',[17,43,36,25,23,114,27,72,67,21,18]),('geç Mekke (planlanan)',[32,41,45,16,30,11,14,12,40,28,39,29,31,42,10,34,35,7,46,6,13,113])]:
    for x in l: n+=1; rows.append((x,'','',n,a,''))
ekle('corpus-coranicum','Corpus Coranicum şerh sırası','Nicolai Sinai; Nora K. Schmid; Dirk Hartwig; Angelika Neuwirth',2021,ME,'sure','noldeke-schwally;neuwirth-erken-mekke',ND,'Nöldeke dönemlerini esas alır, erken Mekke\'yi yapı ve ayet uzunluğuyla yeniden kurar.','kismen','corpus-coranicum-giris','asil','Erken Mekke gruplarının sınırı metindeki dizilişten çıkarıldı. Medine henüz işlenmemiş; geç Mekke için yalnız plan verilir.',satir=rows)
SY='siyer-eslemesi'
ekle('derveze','Derveze\'nin tefsirde izlediği sıra','Muhammed İzzet Derveze',1963,'nuzul-derleme','sure','misir-1924',RI,rg('Mısır heyetinin listesinden yola çıkar, 5 sureyi Mekke sonuna alır ve Medine sırasını değiştirir.'),'kismen','derveze-hadis','asil','Önsözdeki liste ile tefsirde izlenen sıra farklıdır; burada izlenen sıra var.',D['derveze'],[('Mekke',ix('derveze',2)),('Medine',114-ix('derveze',2))])
HV="1:5,2:87,3:89,4:92,5:112,6:55,7:39,8:88,9:113,10:51,11:52,12:53,14:72,15:54,17:50,18:69,19:44,21:73,25:42,26:47,28:49,31:57,33:90,35:43,37:56,38:38,41:61,42:62,43:63,45:65,49:106,51:67,52:76,53:23,55:97,57:94,58:105,59:101,60:91,66:107,74:4,83:86,84:83,87:8,93:11,94:12,98:100,99:93,103:13"
hv=[tuple(map(int,x.split(':'))) for x in HV.split(',')]
ekle('huveys-beyan','Molla Huveyş\'in Beyânü\'l-meânî sırası','Abdülkādir Molla Huveyş',1965,'nuzul-derleme','sure','misir-1924',RI,rg('Okunabilen bütün numaralar Mısır listesiyle aynıdır.'),bl,'huveys-beyan','asil','Yalnız metinde görülen numaralar yazıldı; ulaşılamayan sureler boş bırakıldı.',satir=[(a,'','',b,'','Metinde 98 yazım hatası' if a==8 else '') for a,b in hv])
ekle('habenneke','Habenneke el-Meydânî\'nin Meâricü\'t-tefekkür sırası','Abdurrahman Hasan Habenneke el-Meydânî',2000,'nuzul-derleme','sure','misir-1924',RI,rg('Mısır listesinin Mekke bölümünü izler.'),bl,'islamweb-mearic','ikinci-elden','Tefsir Mekkî surelerle ve Bakara ile sona erer; müellif Medine bölümünü tamamlayamamıştır.',D['habenneke'],[('Mekke',86),('Medine',1)])
ekle('saidi','Abdülmüteâl es-Saîdî sırası','Abdülmüteâl es-Saîdî',1959,SY,'sure','misir-1924',RI,rg('Sıra Mısır listesiyle aynıdır; yalnız yedi siyer dönemi ekler.'),bl,'reynolds-chronologie' if False else 'saidi-nazm','ikinci-elden','',D['saidi'],None)
cb=D['cabiri']; 
def cbs():
    sira=0;o=[]
    for x in cb:
        if x==96: sira+=1;o+= [(96,1,5,sira,'Mekke 1. aşama','')]
        elif x==74: sira+=1;o+=[(74,1,10,sira,'Mekke 1. aşama','')]
        else:
            sira+=1;o.append((x,'','',sira,'Mekke' if len(o)<91 else 'Medine',''))
            if x==90:
                sira+=1;o.append((96,6,19,sira,'Mekke 2. aşama',''));sira+=1;o.append((74,11,56,sira,'Mekke 2. aşama',''))
    # dönem adlarını düzelt
    i2=cb.index(2)
    i17=cb.index(22)
    return [(a,b,c,d,(e if 'aşama' in e else ('Medine' if cb.index(a)>i17 else 'Mekke')),f) for a,b,c,d,e,f in o]
ekle('cabiri','Câbirî sıralaması','Muhammed Âbid el-Câbirî',2008,SY,'parca','misir-1924',RI,rg('Mısır listesini siyerin aşamalarına göre düzeltir (tau 0.86).'),'evet','guven-cabiri','ikinci-elden','Sureleri konularına bakarak siyer aşamalarına yerleştirir. Alak ve Müddessir ikiye bölünür. 90 Mekkî, 24 Medenî sure sayar.',satir=cbs())
ekle('islamoglu','Mustafa İslamoğlu sıralaması','Mustafa İslamoğlu',2008,'nuzul-derleme','sure','misir-1924;noldeke-schwally',RI,rg('Çiftlerin yarısı rivayet iskeletinden gelir, ama Nöldeke\'ye de yaklaşır (tau 0.70): iki soyun karışımıdır, ayrı tanık sayılmaz.'),'kismen','kronolojik-kuran-blog','ikinci-elden','Blog dökümünden alındı; kitapla karşılaştırılmalı.',D['islamoglu'])
ekle('eliacik','R. İhsan Eliaçık sıralaması','R. İhsan Eliaçık',2006,'nuzul-derleme','sure','misir-1924',RI,rg('Mısır listesiyle birebir aynıdır.'),bl,'eliacik-site','asil','',D['eliacik'])
ekle('hakki-yilmaz','Hakkı Yılmaz sıralaması','Hakkı Yılmaz',2010,'nuzul-derleme','sure','misir-1924',RI,rg('Sure sırası Mısır listesiyle aynıdır.'),bl,'istekuran-site','asil','İnfitâr ile İnşikāk\'ı bir sayar. Surelerin içini 722 necme bölen asıl listesine ulaşılamadı; eklenirse ayrıca değerlendirilmeli.',D['hakki-yilmaz'])
dg=[('610-614',[1,*range(17,22),*range(50,57),*range(67,110),*range(111,115)]),('614-619',[29,30,31,32,*range(34,47)]),('620-622',[6,7,*range(10,17),22,23,25,26,27,28]),('622-624',[2,8,47,61,62,64]),('625-626',[3,58,59]),('627-630',[4,5,24,33,48,57,60,63,65]),('631-632',[9,49,66,110])]
ekle('dogrul-1934','Ömer Rıza Doğrul (Tanrı Buyruğu) dönemleri','Ömer Rıza Doğrul; Muhammed Ali Lahorî',1934,SY,'sure','muhammed-ali-1917','muhammed-ali','Muhammed Ali Lahorî\'nin dönem ayrımını Türkçeye taşır. Muhammad Ali\'nin 1917 baskısı okununca bağ doğrulandı: iki liste birbirine öteki bütün listelerden daha yakındır (tau 0.81), bu yüzden ikisi tek soy sayıldı.',bl,'conkor-donem','ikinci-elden','Yalnız dönem verir; aynı dönemdeki sureler eşit sıra aldı. 1917 baskısından farkı: İsrâ-Enbiyâ arası erken döneme, Hâ-mîm sureleri orta döneme, Şuarâ-Kasas arası geç döneme alınmıştır.',satir=TT(dg))
md=[('610-612',[(96,1,5),(74,1,7),76,1,68,111,81,87,92,93,94,103,100,108,102,105,106,113,114,112,80,97,91,95,101,99,75,104,77,88,71,67,69,70,78,79,82,84,83]),('613-614',[55,(73,1,19),(96,6,19),(74,8,56),86,50,51,109,34,89,38,52]),('614-619',[85,90,54,53,72,36,25,35,19,20,56,26,27,28,37,31,39,40,41,42,43,44,45,18,21,23,32,30,29]),('619-622',[46,16,14,7,17,10,11,12,13,15,6,(22,1,24)])]
ekle('mevdudi','Mevdûdî\'nin Mekke dönemleri','Ebü\'l-A\'lâ Mevdûdî',1972,SY,'parca','misir-1924','mevdudi','Mekke\'yi dört siyer evresine böler ve sureleri konularına bakarak yerleştirir. Başlangıçta rivayet listelerini kullanır; bu yüzden bağımsızlığı şüphelidir.','evet','conkor-donem','ikinci-elden','Yalnız Mekkî sureler ve yalnız evre bilgisi; aynı evredekiler eşit sıra aldı.',
 satir=[((x if isinstance(x,int) else x[0]),('' if isinstance(x,int) else x[1]),('' if isinstance(x,int) else x[2]),i,a,'') for i,(a,l) in enumerate(md,1) for x in l])
UO='uslup-olcumu';AU='ayet-uzunlugu'
bz=[]
for ln in open(os.path.join(BURASI,'bazergan_tablosu.txt')):
    p=ln.strip().split('|')
    if len(p)<4: continue
    sr,su,ay,yl=int(p[0]),int(p[1]),p[2],p[3]
    for seg in ay.split(','):
        seg=seg.strip()
        if seg=='T': a,b=1,SURE[su]
        elif '-' in seg: a,b=map(int,seg.split('-'))
        else: a=b=int(seg)
        bz.append((su,a,b,sr,f'{yl}. yıl',''))
ekle('bazergan','Bâzergân\'ın parçalı sıralaması','Mehdi Bâzergân',1976,UO,'parca','',AU,'Ayet uzunluğunun zamanla arttığı varsayımına dayanır; projenin kendi ölçümüyle aynı ilkedir.','hayir','nuzulkuran-blog','ikinci-elden','Sureleri 194\'ten fazla parçaya böler ve 23 yıla yayar. Tabloda yalnız En\'âm 165 eksik. İlk yılın ölçeğini rivayet edilen ilk ve son vahiylere bağlar.',satir=bz)
SDT={1:"53:1-22, 53:24-25, 70:5-18, 74:8-30, 74:32-56, 77, 78:1-36, 79:1-26, 80, 84, 89:1-14, 89:27-30, 91:11-15, 92, 93, 104, 106, 107, 109, 114",
2:"1, 23:1-11, 26:52-227, 37, 44:43-59, 53:33-62, 55:1-7, 55:10-27, 55:46-77, 56, 68:1-16, 69:1-3, 69:13-37, 69:38-52, 70:19-35, 75, 79:27-46, 82:6-19, 83, 86:1-10, 87:8-19, 88:6-7, 88:17-26, 89:15-26, 90, 96:6-19, 95, 99, 100, 101, 102:3-8, 105, 111, 113",
3:"15:1-5, 15:49-99, 19:75-98, 20:1-52, 38:67-88, 43:66-80, 44:1-42, 51:7-60, 52:9-49, 54, 55:8-9, 55:28-45, 68:17-52, 69:4-12, 70:1-4, 70:36-44, 71, 73:1-19, 97",
4:"15:6-48, 23:12-118, 26:1-51, 36, 38:1-25, 38:30-66, 41:1-8, 50, 76, 103:3",
5:"2:1-20, 2:153-157, 2:159-163, 2:204-209, 2:244-245, 6:1-30, 6:74-82, 6:105-117, 7:59-155, 7:177-206, 10:71-109, 11, 12, 14:42-52, 16:1-32, 16:41-64, 16:98-105, 16:120-128, 17:1-8, 17:9-52, 17:61-65, 17:71-111, 18:1-8, 18:60-110, 19:1-74, 20:53-135, 21, 22:18-29, 22:42-69, 24:46-57, 25, 27, 28:1-46, 28:47-75, 28:85-88, 29, 30, 31:1-11, 32, 33:1-3, 33:7-8, 33:41-48, 33:63-68, 34:10-54, 38:26-29, 39:29-37, 39:53-66, 40:1-6, 40:51-60, 41:9-36, 43:1-65, 43:81-89, 45, 64, 67, 72, 74:31, 78:37-40, 85:8-11, 98",
6:"2:40-152, 2:190-195, 3, 4:44-57, 4:131-175, 5:7-11, 5:20-26, 5:33-40, 5:51-86, 6:31-73, 6:83-104, 6:118-134, 6:154-165, 7:1-58, 7:156-176, 8, 9:38-129, 10:1-70, 13, 14:1-5, 14:7-30, 14:32-41, 16:33-40, 16:65-97, 16:106-119, 17:53-60, 17:66-70, 18:29-59, 22:1-17, 22:30-41, 22:70-78, 24:1-34, 28:76-84, 31:12-34, 33:4-6, 33:9-40, 33:49-52, 33:56-62, 33:69-73, 34:1-9, 35:4-7, 35:9-11, 35:13-17, 35:19-45, 39:1-28, 39:38-52, 39:67-75, 40:7-50, 40:61-85, 41:37-54, 42, 46:1-14, 46:27-28, 47, 48, 49, 53:26-32, 57, 61, 62, 63, 65:8-12, 73:20",
7:"2:21-29, 2:158, 2:164-189, 2:196-203, 2:210-243, 2:246-286, 4:1-43, 4:58-130, 4:176, 5:1-6, 5:12-19, 5:27-32, 5:41-50, 5:87-120, 6:135-153, 9:1-37, 14:6, 14:31, 18:9-28, 24:35-45, 24:58-64, 33:53-55, 35:1-3, 35:8, 35:12, 35:18, 46:15-26, 46:29-35, 58, 60, 65:1-7, 66, 110"}
sd=[]
for p,t in SDT.items():
    for q in t.split(', '):
        if ':' in q:
            s_,r_=q.split(':'); s_=int(s_)
            a,b=(map(int,r_.split('-')) if '-' in r_ else (int(r_),int(r_)))
        else: s_=int(q);a,b=1,SURE[int(q)]
        sd.append((s_,a,b,p,f'{p}. evre','Kaynakta "13-3" basılmış, 13-37 okundu' if (s_,a)==(69,13) else ''))
ekle('sadeghi-2011','Sadeghi\'nin yedi evresi','Behnam Sadeghi',2011,UO,'parca','bazergan',AU,'Bâzergân\'ın parçalarını alır, kelime ve ek sıklığıyla sınar. Yöntemi ayet uzunluğundan ayrı olsa da başlangıç sırası Bâzergân\'dır; bağımsız sayılmadı.','hayir','islamresearchgroup-2020','ikinci-elden','Sadeghi bazı evrelerin sırasını kesin görmez. Nakaratlar ve tek başına duran kısa ayetler hesaba katılmamış, tabloda yoktur. Beş kısa sure (59, 81, 94, 108, 112) okunan dökümde geçmiyor.',satir=sd)
ekle('gencei','Cemâl Gencei sıralaması','Cemâl Gencei',2015,UO,'sure','bazergan',AU,'Bâzergân\'ın listesinden başlar, sonra surelerin ana fikri ve baştaki harflere göre yeniden dizer.','evet','gencei-tertib','asil','',D['ganjei'],[(f'{i}. evre',n) for i,n in enumerate([13,11,15,11,9,9,9,11,12,14],1)])
MT='mushaf-tertibi'
def mus(id,ad,sah,yil,soy,ger,kay,asil,no,key,tured=''): ekle(id,ad,sah,yil,MT,'sure',tured,soy,ger,'hayir' if id=='resmi-mushaf' else bl,kay,asil,no,M[key])
mus('resmi-mushaf','Resmî mushaf tertibi (Hz. Osman)','Hz. Osman heyeti',650,'osman-mushafi','Elde aslı bulunan tek tam tertip.','quran-json','asil','İniş sırası değildir; oy kullanmaz.','resmi-mushaf')
IM='İbn Mesud mushafına nispet edilen tertibin bir aktarımı. Aslı yoktur; aktarımlar birbirini tam tutmaz.'
mus('ibn-mesud-fihrist','İbn Mesud mushafı, İbnü\'n-Nedîm aktarımı','Abdullah b. Mesud (nispet)',995,'ibn-mesud-mushafi',IM,'ibn-nedim-fihrist','ikinci-elden','Metin 110 sure olduğunu söyler, 105 ad sayar. İbnü\'n-Nedîm gördüğü İbn Mesud mushaflarından ikisinin birbirini tutmadığını yazar.','ibn-mesud-fihrist')
mus('ibn-mesud-itkan','İbn Mesud mushafı, Süyûtî (İbn Eşte) aktarımı','Abdullah b. Mesud (nispet)',1505,'ibn-mesud-mushafi',IM,'suyuti-itkan','ikinci-elden','Fâtiha, Felak ve Nâs yoktur; bu, rivayetin kendisinde söylenir. Kāf, Hadîd ve Hâkka nüshadan düşmüş olmalıdır.','ibn-mesud-itkan')
mus('ibn-mesud-sehristani','İbn Mesud mushafı, Şehristânî tablosu','Abdullah b. Mesud (nispet)',1153,'ibn-mesud-mushafi',IM,'sehristani-mefatih','ikinci-elden','','ibn-mesud-sehristani')
UB='Übey b. Kâ\'b mushafına nispet edilen tertibin bir aktarımı. Aslı yoktur.'
mus('ubey-itkan','Übey mushafı, Süyûtî (İbn Eşte) aktarımı','Übey b. Kâ\'b (nispet)',1505,'ubey-mushafi',UB,'suyuti-itkan','ikinci-elden','Hal\' ve Hafd duaları da yazılıdır; bunlar sure numarası almadığı için tabloya girmedi.','ubey-itkan')
mus('ubey-fihrist','Übey mushafı, İbnü\'n-Nedîm aktarımı','Übey b. Kâ\'b (nispet)',995,'ubey-mushafi',UB,'ibn-nedim-fihrist','ikinci-elden','Metin 116 sure olduğunu söyler; adlardan 98\'i çözülebildi.','ubey-fihrist')
mus('ubey-sehristani','Übey mushafı, Şehristânî tablosu','Übey b. Kâ\'b (nispet)',1153,'ubey-mushafi',UB,'sehristani-mefatih','ikinci-elden','Tabloda mükerrer yazılan üç yer Arpa 2017 ile düzeltildi.','ubey-sehristani')
mus('berki-sehristani','Berkî\'ye nispet edilen tertip, Şehristânî tablosu','Ebû Abdullah el-Berkî',1153,'berki-tertibi','Resmî tertiple ilgisi yoktur (tau 0\'a yakın).','sehristani-mefatih','ikinci-elden','Duhân\'ın mükerrer olduğu yer Mü\'min diye düzeltildi.','berki-sehristani')
mus('ali-yakubi','Hz. Ali mushafı, Ya\'kūbî aktarımı','Hz. Ali (nispet)',905,'ali-mushafi','Yedi cüzlük düzen. İbn Vâzıh tablosu bunun aynısıdır; İbn Vâzıh zaten Ya\'kūbî\'dir.','yakubi-tarih','ikinci-elden','İniş sırasıyla ilgisi görünmüyor. Bâkıllânî ve İbn Fâris ise Hz. Ali mushafının Alak ile başladığını söyler; iki bilgi uyuşmaz.','ali-yakubi')
mus('ibn-vazih-sehristani','İbn Vâzıh tertibi, Şehristânî tablosu','İbn Vâzıh (Ya\'kūbî)',1153,'ali-mushafi','Ya\'kūbî\'deki Hz. Ali düzeninin tam hâli.','sehristani-mefatih','ikinci-elden','Mükerrer yazılan beş yer Arpa 2017 ile düzeltildi.','ibn-vazih-sehristani','ali-yakubi')
# ---------- özgün kitaplardan eklenenler
import hirs
_o,_n=hirs.satirlar(SURE); _hs=[]
_gor=set()
for s_,a_,b_,i_,g_,n_ in _o:
    if (s_,a_) in _gor: a_+=1
    _gor.add((s_,a_)); _hs.append((s_,a_,b_,i_,g_,n_))
_hs+=[(53,19,23,'','','Sonradan eklenmiş sayar, yer vermez'),(48,29,29,'','','Sonradan eklenmiş sayar, yer vermez'),(3,144,144,'','','Sonradan eklenmiş sayar, yer vermez'),(7,174,174,'','','Listede görülmedi'),(25,73,77,'','','Listede görülmedi; 6. gruptaki parçanın devamı olabilir')]
ekle('hirschfeld-1902','Hirschfeld sıralaması','Hartwig Hirschfeld',1902,ME,'parca','','hirschfeld','Vahiyleri konu ve anlatım türüne göre ayet öbekleri hâlinde dizer: ilk çağrı, pekiştirme, hitabet, kıssa, tasvir, hüküm. Bell, Nöldeke\'den kökten ayrıldığını yazar.','evet','hirschfeld-researches','asil','Kıssaları başlı başına bir evre sayar, yani tarihi kıssanın varlığından çıkarır; döngü olacağı için kıssa tarihlemesinde oy kullanmaz. Mekke\'nin altı grubu birbirini kesin izlemez, türdür. Ayet numaraları Flügel sayımından bugünkü sayıma çevrildi; birkaç yerde sınır bir ayet oynayabilir. 5:109-120 kitapta iki kez yazılıdır, ilk yeri alındı.',satir=_hs)
_mu=[y for y in mo if y not in(113,114)]; _mk=_mu[:_mu.index(98)]
_mb=[2,47,57,8,58,65,98,62,59,24,63,48,61,4,3,5,33,60,66,49,9]
ekle('muir-bell','Muir sıralaması, Bell\'in 1953 tablosundaki biçim','William Muir (Richard Bell aktarımı)',1953,'siyer-eslemesi','sure','muir-1878','muir','Mekke bölümü Muir\'in 1878 listesiyle aynıdır; yalnız Medine sureleri başka dizilir.','kismen','bell-introduction-1953','ikinci-elden','Bell bu sıranın hangi baskıdan geldiğini yazmaz. Muir\'in 1861 ve 1878 listeleri birbirini tuttuğu için onlar esas alınmalıdır. Felak ve Nâs tarihsizdir.',satir=[(x,'','',i,'Mekke','') for i,x in enumerate(_mk,1)]+[(x,'','',len(_mk)+i,'Medine','') for i,x in enumerate(_mb,1)]+[(113,'','','','','Tarihsiz'),(114,'','','','','Tarihsiz')])
_ma={1:([1,19,20,25,34,35,37,38,39,40,41,42,43,44,45,46,50,51,52,53,54,55,56,68,70,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,99,100,101,102,103,104,105,106,107,108,109,111,112,113,114],'Erken Mekke'),
 1.5:([29,36],'Erken ya da orta Mekke'),2:([18,21,26,27,28,30,31,32],'Orta Mekke'),3:([6,7,10,11,12,13,14,15,16,17,22,23,72],'Geç Mekke'),
 4:([47,64],'Medine, Bedir öncesi'),5:([8,62],'Medine, hicrî 2'),6:([3,63],'Medine, hicrî 3'),7:([4,33,58,59,61],'Medine, hicrî 4'),8:([24],'Medine, hicrî 5'),9:([5,48,65],'Medine, hicrî 6 dolayı'),10:([66],'Medine, hicrî 7'),11:([60],'Medine, hicrî 8'),12:([9,49],'Medine, hicrî 9'),13:([110],'Medine, hicrî 10')}
_mn={29:'Erken Mekke\'nin sonu ya da orta dönemin başı',36:'"Erken değilse en azından orta dönem"',19:'Mûsâ ve Îsâ bölümünün Habeşistan\'da okunmuş olmasına dayanır',20:'Meryem ile aynı dönem',17:'Geç dönemin başları',15:'Kendi grubundan biraz daha erken olabilir',33:'Hendek\'i Buhârî\'ye dayanarak hicrî 4\'e koyar; evlilik bölümleri en geç 7',5:'Ana bölüm hicrî 5-7',58:'Ahzâb\'dan biraz önce',72:'Hicretten iki yıl önce',70:'En geç erken dönemin sonu',38:'Erken dönemin sonu',96:'İlk beş ayeti ilk vahiydir',74:'İkinci vahiy sayar',68:'Müddessir\'den hemen sonra koyar',100:'Tarihi kendi grubuyla aynı sayar',94:'Bir önceki sureye bağlar; ayrı tarih yazmaz',99:'Kâria için "tarihi bununla aynı" der; ayrı tarih yazmaz',86:'"En erken vahiyler arasında sayılır"',98:'',2:'',57:'',67:'',69:'',71:''}
_ms=[]
for _r,(_l,_d) in _ma.items():
    for _x in _l: _ms.append((_x,'','',_r,_d,_mn.get(_x,'')))
_ms+=[(2,'','','','Medine','Medine\'nin başları olduğunu söyler; öteki surelerle sırası açık değil'),(57,'','','','Medine','Mekke\'nin fethinden söz ettiği için Nöldeke\'nin tarihini reddeder; yıl vermez'),(98,'','','','Mekke','Mekkî sayar, "en erkenlerden olmayabilir" der'),(67,'','','','Mekke','48 surelik son grup için "çoğu en erken dönemdendir" der; bu sureye ayrı tarih yazmaz'),(69,'','','','Mekke','Kalem\'den açıkça sonra olduğunu söyler; dönem adı vermez'),(71,'','','','Mekke','İçinde bulunduğu grupla aynı zaman, der')]
ekle('muhammed-ali-1917','Muhammad Ali\'nin dönem tespitleri','Muhammad Ali (Lahor)',1917,'siyer-eslemesi','sure','','muhammed-ali','Üç Mekke dönemini kendisi tanımlar (Habeşistan hicretine kadar, hicretten dört yıl öncesine kadar, son dört yıl). Muir, Nöldeke ve Rodwell\'e sure sure itiraz eder, rivayet listesini de izlemez; siyer olaylarına ve baştaki ortak harflere bakar.','hayir','muhammed-ali-1917','asil','Kesin sıra vermeyi "yararsız iş" sayar, yalnız dönem verir; aynı dönemdeki sureler eşit sıra aldı. Tarihini açıkça yazmadığı altı surenin sırası boş bırakıldı.',satir=_ms)
_bm=[(44,17,33,1,'Mekke','16-32 (Flügel). Şuarâ\'daki anlatımdan daha eski görür'),(79,15,26,1,'Mekke',''),(27,7,14,1,'Mekke, sonradan elden geçmiş','İlk biçimini Tâhâ\'dakinden eski görür; bugünkü biçim surenin girişiyle aynı zaman'),(17,101,104,2,'Geç Mekke (?)','Mi\'râc ayetinin devamı olabilir'),(53,36,49,2,'Geç Mekke (?)',''),(43,46,56,2.5,'Geç Mekke ya da erken Medine',''),(46,10,10,2.5,'Geç Mekke ya da çok erken Medine',''),
 (26,10,68,3,'Erken Medine, Mekkî temel üzerine',''),(20,9,98,3,'Erken Medine, son biçimiyle','Çekirdeği daha eski; Hârûn, çocukluk ve buzağı bölümlerini sonraki eklemeler sayar'),(7,103,171,3,'Erken Medine','Büyücüler bölümüne kadar Şuarâ\'ya dayanır; kavmin tarihi Bakara\'dakinden eski'),(10,75,93,3,'Medine, hicrî 2-3 dolayı','Hârûn\'suz eski bir anlatıma dayanır'),(11,96,99,3,'Erken Medine','Elçi kıssaları dizisine sonradan eklenmiş'),(14,5,8,3,'Medine','Yahudilere çağrının henüz bırakılmadığı zaman'),(17,2,8,3,'Medine','Yahudilere uyarı'),(19,51,53,3,'Medine, eski notlara dayanır',''),(21,48,50,3,'Medine',''),(23,45,49,3,'Erken Medine','Daha eski bir biçime dayanıyor olabilir'),(28,3,46,3,'Erken Medine, büyük ölçüde eski anlatımlara dayanır','Kıssa üç kez tekrarlanmış olabilir'),(32,23,25,3,'Erken Medine',''),(40,23,46,3,'Erken Medine',''),(41,45,45,3,'Medine, hicrî 2',''),(51,38,40,3,'Erken Medine','İbrâhîm kıssasıyla aynı zaman'),(61,5,5,3,'Erken Medine',''),(2,49,74,3,'Medine, hicrî 1-2','Önce dostça, sonra düşmanca anlamda genişletilmiş'),(4,153,155,3,'Medine, hicrî 2 dolayı','Birkaç kez sertleştirilerek elden geçmiş'),(5,12,13,3,'Medine, hicrî 2',''),(5,20,26,3,'Medine, hicrî 2','Savaşa karşı çıkan Yahudilere cevap olabilir'),
 (28,76,82,4,'Medine, Mûsâ kıssasından sonra eklenmiş','Kārûn kıssası'),
 (18,60,82,'','','Mağara gençleri kıssasıyla yaklaşık aynı zaman (Mekke?)'),(37,114,122,'','','Tarih yazmaz'),(73,15,16,'','','11-14. ayetlerden eski olabilir, der; dönem yazmaz'),(25,35,36,'','','Önceki parçaların elden geçirildiği zaman; dönem yazmaz'),(33,69,69,'','','Tarihi belirsiz, der'),(89,10,14,'','','Dönem yazmaz')]
ekle('bell-musa-1939','Bell\'in Mûsâ pasajlarına verdiği dönemler','Richard Bell',1939,ME,'parca','','bell','Sureleri değil küçük ayet öbeklerini tarihler; kafiye kırılması, anlatım değişikliği ve Yahudilerle ilişkiye bakar. Nöldeke dönemlerini izlemez.','evet','bell-quran','asil','Yalnız Mûsâ pasajları alındı; öteki surelere bakılmadı. Sıra dört basamaktır: 1 Mekke, 2 geç Mekke, 3 erken Medine, 4 sonraki ek. Bell tarihi büyük ölçüde kıssanın Yahudilere dönük dilinden çıkarır; döngü olacağı için kıssa tarihlemesinde oy kullanmaz. Uzun Mûsâ kıssalarının bugünkü biçimini Medine\'ye koyması öteki bütün listelerden ayrılır.',satir=_bm)
k('saidi-nazm',"en-Nazmü'l-fennî fi'l-Kur'ân","Abdülmüteâl es-Saîdî",'',1959,'ar','kitap','','ikinci-elden','okunmadi','telifli','Sıra ve dönemler ikincil bir makaleden alındı.')
k('kahire-1924','Mısır mushafı, 1924 baskısı','el-Ezher heyeti','',1924,'ar','kitap','','ulasilamadi','okunmadi',KM,'İniş numaralarının ilk basıldığı yer. Taranmış nüshası görülmedi.')
k('zeki-duman-beyan',"Beyânü'l-Hak",'M. Zeki Duman','',2006,'tr','tefsir','','ulasilamadi','okunmadi','telifli','İkinci elden yalnız iki yer biliniyor: Müddessir 2, Fâtiha 5. Tam liste bulunamadı.')
k('andarabi-idah',"el-Îzâh fi'l-kırâât",'Ahmed el-Enderâbî',500,1107,'ar','ulumul-kuran',oi('0500AH','0500AhmadAndarabi.IdahFiQiraat','ShamAY0036795-ara1') ,'kismi-metin','anahtar-kelime',KM,'10. babda iniş listesi olduğu biliniyor; eldeki nüshada o bab bulunamadı.')
k('hazin-lubab',"Lübâbü't-te'vîl",'Hâzin',741,1341,'ar','tefsir',oi('0750AH','0741KhazinBaghdadi.LubabTawil','Shamela0023628-ara1'),'tam-metin','anahtar-kelime',KM,'Liste girişte olmalı; bu nüshada giriş bölümü yok.')
def yazf(ad,bas,rows):
    with open(f'{OUT}/{ad}.siralama.csv','w',encoding='utf8',newline='') as f:
        w=csv.writer(f,lineterminator='\n'); w.writerow(bas); w.writerows(rows)
yazf('kaynaklar','kaynak_id,ad,yazar,vefat_hicri,yil,dil,tur,adres,erisim,okuma,telif,not'.split(','),K)
yazf('siralamalar','siralama_id,ad,sahibi,yil,tur,birim,turedigi,soy,soy_gerekcesi,kissa_icerigi_kullaniyor,asil_kaynak_id,asil_mi,eksik_sureler,not'.split(','),S)
def say(x): return '' if x=='' else (int(x) if float(x)==int(x) else x)
yazf('sira_degerleri','siralama_id,sure_no,ayet_bas,ayet_son,sira,donem,not'.split(','),[[r[0],r[1],r[2],r[3],say(r[4]),r[5],r[6]] for r in V])
print(len(K),'kaynak',len(S),'sıralama',len(V),'değer', len({s[7] for s in S}),'soy')
