import csv
V="/mnt/project-files/sistem/veri/"
def yaz(ad,bas,sat):
    with open(V+ad+".sistem.csv","w",encoding="utf-8",newline="") as f:
        w=csv.writer(f,lineterminator="\n"); w.writerow(bas); w.writerows(sat)
N="Özetleyici araçla okundu; birebir alıntı yapılacaksa asıl metne dönülmeli."
td=[("muhammed","Muhammed (peygamberlik dönemi)","Mustafa Fayda"),("omer","Ömer","TDV İslâm Ansiklopedisi"),("taha-suresi","Tâhâ sûresi","TDV İslâm Ansiklopedisi"),
("meryem-suresi","Meryem sûresi","TDV İslâm Ansiklopedisi"),("mirac","Mi'râc","TDV İslâm Ansiklopedisi"),("kible","Kıble","TDV İslâm Ansiklopedisi"),("rum-suresi","Rûm sûresi","TDV İslâm Ansiklopedisi"),
("kalem-suresi","Kalem sûresi","TDV İslâm Ansiklopedisi"),("senetul-huzn","Senetü'l-hüzn","TDV İslâm Ansiklopedisi"),("etiyopya","Etiyopya","TDV İslâm Ansiklopedisi"),("hamza","Hamza","TDV İslâm Ansiklopedisi"),
("ebu-talib","Ebû Tâlib","TDV İslâm Ansiklopedisi"),("hicret","Hicret","TDV İslâm Ansiklopedisi"),("akabe-biatlari","Akabe Biatları","TDV İslâm Ansiklopedisi"),("tebuk-gazvesi","Tebük Gazvesi","TDV İslâm Ansiklopedisi"),
("hudeybiye-antlasmasi","Hudeybiye Antlaşması","TDV İslâm Ansiklopedisi"),("necran","Necran","TDV İslâm Ansiklopedisi"),("bizans","Bizans","TDV İslâm Ansiklopedisi")]
K=[[f"tdv-{s}",a,y,"","","tr","ansiklopedi",f"https://islamansiklopedisi.org.tr/{s}","tam-metin","ilgili-bolumler","telifli",N] for s,a,y in td]
D="https://dergipark.org.tr/"
K+=[
["reynolds-2011","Le problème de la chronologie du Coran","Gabriel Said Reynolds","",2011,"fr","makale","https://almuslih.org/wp-content/uploads/Library/Reynolds,%20G%20-%20Le%20probl%C3%A8me.pdf","tam-metin","ilgili-bolumler","telifli",N],
["quran-json","quran-json 3.1.2: Kur'an metni ve sure bilgileri","Risan Bagja Pradana","",2022,"ar","veri-kumesi","https://registry.npmjs.org/quran-json","tam-metin","tamami","acik-lisans","Osmanî yazımlı Arapça metin; harf sayımı ve ad taraması için kullanıldı."],
["rippin-1988","The Function of Asbāb al-nuzūl in Qur'ānic Exegesis","Andrew Rippin","",1988,"en","makale","https://www.iis.ac.uk/wp-content/uploads/2024/10/the-function-of-asbab-al-nuzul-in-qur-anic-exegesis.pdf","tam-metin","ilgili-bolumler","telifli",N],
["dye-2021","Concepts and Methods in the Study of the Qur'ān","Guillaume Dye","",2021,"en","makale","https://almuslih.org/wp-content/uploads/2024/10/Dye-G-Concepts-and-Methods.pdf","tam-metin","ilgili-bolumler","acik-lisans",N],
["sinai-iki-yorum-2018","Two Types of Inner-Qur'ānic Interpretation","Nicolai Sinai","",2018,"en","kitap","https://www.academia.edu/35655499","kismi-metin","ilgili-bolumler","telifli",N+" Son sayfaları okunmadı."],
["klar-bakara","Lexical Layers vs Structural Paradigms in the Opening of Sūrat al-Baqara","Marianna Klar","","","en","makale","https://ora.ox.ac.uk/objects/uuid:ac56527f-96b3-4bcd-896d-d92c39016998/files/s2v23vv44v","kismi-metin","ilgili-bolumler","belirsiz",N+" Son bölümü okunmadı."],
["gorke-motzki-schoeler-2012","First Century Sources for the Life of Muḥammad? A Debate","Andreas Görke, Harald Motzki, Gregor Schoeler","",2012,"en","makale","https://www.pure.ed.ac.uk/ws/files/12692843/First_Century_Sources_for_the_Life_of_Muhammad_a_debate.pdf","kismi-metin","ilgili-bolumler","telifli",N+" Son bölümü okunmadı."],
["gamga-2024","Esbâb-ı Nüzûlü Tespit Konusunda Tefsir Kaynaklarında Karşılaşılan Problemler","Mustafa Oktay Gamga","",2024,"tr","makale",D+"en/download/article-file/4165838","tam-metin","ilgili-bolumler","acik-lisans",N],
["guvel-2024","Kur'an Sûrelerinin Bütünlüğü ve Tarihlendirilmesi Sorunu Üzerine Bir Değerlendirme","Orhan Güvel","",2024,"tr","makale",D+"en/download/article-file/3782342","tam-metin","ilgili-bolumler","acik-lisans",N],
["conkor-2016","Surelerin Belirli Dönemlere ve Olaylara İzâfesi","Burhan Çonkor","",2016,"tr","makale",D+"en/download/article-file/222034","tam-metin","ilgili-bolumler","acik-lisans",N],
["erdogan-2023","Kur'an Kıssaları ve Hz. Peygamberin Sîreti Bağlamında Sûreleri Tarihlendirme Denemesi: Nûh Kıssası ve Hicret Örneği","Elif Erdoğan","",2023,"tr","makale",D+"en/download/article-file/3307062","tam-metin","ilgili-bolumler","acik-lisans",N],
["ethem-topyay-2022","Mekke'de Hz. Muhammed'i Teselli Eden Kıssalar (Hz. Musa Örneğinde Karşılaştırmalı Tahlil)","Mürsel Ethem, Yusuf Topyay","",2022,"tr","makale",D+"tr/download/article-file/2337921","tam-metin","ilgili-bolumler","acik-lisans",N],
["unsal-2018","Nüzul-Sîret İlişkisi Bağlamında Tâhâ Sûresi'nin Temel Vurguları","Fatıma Ünsal","",2018,"tr","makale",D+"tr/download/article-file/613867","tam-metin","ilgili-bolumler","acik-lisans",N],
["senyayla-2024","Boykot Sayfasının Tahribi Üzerine Bir Değerlendirme","Gencal Şenyayla","",2024,"tr","makale",D+"tr/pub/siyer/article/1418246","yalniz-ozet","ozet","acik-lisans",""],
["arpagus-2026","Hac Sûresinin Nüzûl Kronolojilerindeki Yerini Tespitte Sebeb-i Nüzûl Rivâyetlerine Analitik Bir Yaklaşım","Faysal Arpaguş","",2026,"tr","makale",D+"en/pub/daad/article/1845339","yalniz-ozet","ozet","acik-lisans",""],
]
ESIT={'reynolds-2011','unsal-2018','erdogan-2023','ethem-topyay-2022','conkor-2016'}
mev=ESIT|{r["kaynak_id"] for f in ("veri","yayin") for r in csv.DictReader(open(V+f"kaynaklar.{f}.csv",encoding="utf-8-sig"))}
print("cakisan:",[k[0] for k in K if k[0] in mev]); K=[k for k in K if k[0] not in mev]
yaz("kaynaklar","kaynak_id,ad,yazar,vefat_hicri,yil,dil,tur,adres,erisim,okuma,telif,not".split(","),K)
M="tdv-muhammed"
O=[
["O-ilk-vahiy","İlk vahiy",610,610,"Ramazan'ın son on günü. Yıl siyer geleneğine dayanır, başlangıç anlatısı Urve rivayetlerinde de vardır.","kuran-disi",M+";gorke-motzki-schoeler-2012","orta"],
["O-acik-davet","Açık davet",613,614,"Üç yıl süren gizli davetten sonra, peygamberliğin dördüncü yılı.","karisik",M,"dusuk"],
["O-habes-1","Habeşistan'a birinci hicret",615,615,"On beş kişilik ilk grup. Göçün kendisi iyi belgeli, yılı daha az.","kuran-disi",f"{M};tdv-hicret;tdv-etiyopya;gorke-motzki-schoeler-2012","orta"],
["O-habes-2","Habeşistan'a ikinci hicret",616,616,"Yetmişten fazla kişinin katılması.","kuran-disi","tdv-hicret","dusuk"],
["O-hamza","Hz. Hamza'nın Müslüman oluşu",612,616,"İki rivayet var: peygamberliğin 2. yılı (612) ya da 6. yılı (616).","kuran-disi",f"tdv-hamza;{M}","dusuk"],
["O-omer","Hz. Ömer'in Müslüman oluşu",616,616,"Yıl İbn Sa'd'a dayanır. Olayda hangi surenin okunduğu tartışmalı: Tâhâ ya da Hâkka.","kuran-disi","tdv-omer","dusuk"],
["O-boykot","Boykot",616,620,"Başlangıç 616 ya da 617, bitiş 619 ya da 620. Süre çoğunlukla üç yıl, daha kısa diyen de var.","kuran-disi",f"{M};tdv-senetul-huzn;senyayla-2024","orta"],
["O-huzun-yili","Hz. Hatice ve Ebû Tâlib'in vefatı",619,620,"TDV 19 Nisan 620 ve bir ay sonrasını verir. 'Hicretten üç yıl önce' diyen rivayet 619'a denk gelir.","kuran-disi",f"tdv-senetul-huzn;tdv-ebu-talib;{M}","orta"],
["O-taif","Tâif yolculuğu",619,620,"Ebû Tâlib'in vefatından sonra; gün verilmez.","kuran-disi",M,"orta"],
["O-isra","İsrâ ve Mi'râc",619,621,"Kaynaklar tarihte uyuşmaz; en çok kabul gören, hicretten yaklaşık bir yıl önce.","karisik",f"tdv-mirac;gorke-motzki-schoeler-2012","dusuk"],
["O-akabe","Akabe görüşmeleri ve biatları",620,622,"620 ilk görüşme, 621 birinci, 622 ikinci biat.","kuran-disi",f"tdv-akabe-biatlari;{M}","orta"],
["O-hicret","Medine'ye hicret",622,622,"Eylül 622. Günlerde ayrılık var, yılda yok.","kuran-disi",f"{M};tdv-hicret","yuksek"],
["O-kible","Kıblenin Kâbe'ye çevrilmesi",623.9,624.2,"Hicretten 16-17 ay sonra; öteki rakamlar zayıf sayılır.","karisik","tdv-kible","orta"],
["O-bedir","Bedir",624,624,"Mart 624.","kuran-disi",f"{M};gorke-motzki-schoeler-2012","yuksek"],
["O-uhud","Uhud",625,625,"Mart 625; günde ayrılık var.","kuran-disi",f"{M};gorke-motzki-schoeler-2012","yuksek"],
["O-hendek","Hendek",627,627,"Mart-Nisan 627.","kuran-disi",M,"yuksek"],
["O-hudeybiye","Hudeybiye",628,628,"Mart 628.","kuran-disi",f"tdv-hudeybiye-antlasmasi;{M};gorke-motzki-schoeler-2012","yuksek"],
["O-hayber","Hayber",628,628,"Mayıs-Temmuz 628.","kuran-disi",M,"yuksek"],
["O-fetih","Mekke'nin fethi",630,630,"Ocak 630.","kuran-disi",f"{M};gorke-motzki-schoeler-2012","yuksek"],
["O-tebuk","Tebük",630,630,"Ekim-Aralık 630. Özgün proje dosyasındaki 631 buna göre düzeltildi.","kuran-disi",f"tdv-tebuk-gazvesi;{M}","yuksek"],
["O-heyetler","Heyetler yılı",630,632,"Hicretin 9. ve 10. yılları.","kuran-disi",M,"orta"],
["O-necran","Necran heyeti",631,631,"Muhtemelen 9/631. Âl-i İmrân'ın başıyla ilişkisi ayrıca sınanmalı.","kuran-disi","tdv-necran","dusuk"],
["O-veda","Vedâ haccı",632,632,"Şubat-Mart 632.","kuran-disi",M,"yuksek"],
["O-vefat","Hz. Muhammed'in vefatı",632,632,"Haziran 632.","kuran-disi",M,"yuksek"],
["O-bizans-yenilgisi","Bizans'ın Sâsânîlere yenilmesi",611,619,"Antakya 611, Dımaşk 613, Kudüs 614, Mısır 619. İslam kaynaklarından bağımsız biliniyor.","kuran-disi","tdv-bizans","yuksek"],
["O-bizans-zaferi","Bizans'ın karşı saldırısı ve zaferi",622,629,"622'de başlar, savaş 629'da biter.","kuran-disi","tdv-bizans","yuksek"],
]
yaz("siyer_olaylari","olay_id,ad,en_erken,en_gec,anlatim,tarih_dayanagi,kaynaklar,guven".split(","),O)
C=[
["KS-gorev-basi","Görevin başlangıcı","peygamber",610,613,"Çevre çok küçük, çağrı henüz açık değil; örgütlü baskı yok","kismen",M],
["KS-alay","Açık davet sonrası alay ve suçlama","peygamber",613,622,"'Mecnun, şair, büyücü' sözleri. Mekke'nin bütün geri kalanına yayılır, dönem ayırmaz","kismen",M],
["KS-iskence","Güçsüz Müslümanlara işkence","muminler",613,617,"Kabilesi korumayan kişilere bedensel baskı","hayir",f"{M};gorke-motzki-schoeler-2012"],
["KS-habes","Habeşistan'da sığınma","muminler",615,628,"Topluluğun bir kısmı Hristiyan bir hükümdarın korumasında","hayir","tdv-hicret;tdv-etiyopya"],
["KS-guclenme","Hamza ve Ömer'in katılması","muminler",612,617,"Açıkta namaz kılabilme, güç dengesinin değişmesi","hayir","tdv-hamza;tdv-omer"],
["KS-boykot","Boykot","hepsi",616,620,"Hâşimoğullarıyla alışveriş ve evliliğin kesilmesi, mahallede açlık","hayir",f"{M};senyayla-2024"],
["KS-himayesiz","Koruyucunun kaybı ve Tâif","peygamber",619,621,"Eşin ve koruyan amcanın ölümü, başka bir kentte reddedilme","hayir",f"tdv-senetul-huzn;tdv-ebu-talib;{M}"],
["KS-yurt-arayisi","Yeni yurt arayışı","peygamber",620,622,"Yesriblilerle gizli görüşme ve davet sözü","hayir","tdv-akabe-biatlari"],
["KS-oldurme-plani","Öldürme planı ve Mekke'den çıkış","peygamber",622,622,"Öldürme kararı, gece çıkışı, saklanma","hayir","tdv-hicret"],
["KS-medine-kurulus","Medine'de kuruluş","muminler",622,624,"Muhacirlerin yerleşmesi, Kudüs'e dönük namaz, Yahudilerle ilk komşuluk","kismen",f"{M};tdv-kible"],
["KS-yahudi-tartisma","Medine Yahudileriyle tartışma","ehl-i-kitap",622,628,"Tevrat'ı bilen bir muhatapla yüz yüze tartışma, sonunda silahlı çatışma","kismen",M],
["KS-savas","Kureyş'le savaş yılları","muminler",624,627,"Savaşa çağrı, geri duranlar, ganimet ve esir","kismen",M],
["KS-uhud","Uhud yenilgisi","muminler",625,626,"Kayıp, emir dinlememe, moral bozukluğu","kismen",M],
["KS-ic-gerilim","Medine'de iç gerilim","munafiklar",625,631,"Görünüşte inananların muhalefeti, Peygamber'i ve ailesini inciten sözler","kismen",M],
["KS-kusatma","Hendek kuşatması","muminler",627,627,"Kentin kuşatılması","kismen",M],
["KS-baris","Hudeybiye barışı","muminler",628,630,"Savaşsızlık, düşman tarafta kalan akrabalar","kismen",f"tdv-hudeybiye-antlasmasi;{M}"],
["KS-fetih","Mekke'ye dönüş","hepsi",630,630,"Yenen tarafın eski düşmanlarıyla karşılaşması","hayir",M],
["KS-hristiyan","Hristiyan heyetleriyle görüşme","ehl-i-kitap",630,632,"Hz. Îsâ'nın konumu üzerine yüz yüze tartışma","kismen",f"tdv-necran;{M}"],
]
yaz("kosullar","kosul_id,ad,taraf,en_erken,en_gec,ayirt_edici,yalniz_kurandan,kaynaklar".split(","),C)
G=[
["cagri-ve-gorev","Çağrı ve görevlendirme","elci-allah","Allah'ın elçiyi seçmesi, ona seslenmesi, göreve göndermesi. Elçinin halka seslenmesi buraya girmez."],
["elcinin-korkusu","Elçinin korkusu, darlığı ya da yalvarışı","elci-allah","Elçi korkar, daralır, Allah'tan yardım ister. Kavmine beddua da buraya girer."],
["ilahi-destek","Allah'ın elçiyi yatıştırması","elci-allah","'Korkma', 'sizinleyim', 'üzülme', dileğin verilmesi."],
["kitap-verilmesi","Elçiye kitap ya da sayfa verilmesi","elci-allah","Kitap, levha, sayfa, furkan verildiğinin söylenmesi."],
["belge-mucize","Belge ve mucize","elci-allah","Asa, el, dokuz âyet, deve gibi işaretlerin gösterilmesi. Karşı tarafın buna tepkisi ayrıca hasım eksenine yazılır."],
["elcinin-hatasi","Elçinin hatası ve bağışlanması","elci-allah","Elçinin kendi yanlışı, pişmanlığı, sınanması."],
["hasma-cagri","İnkârcılara çağrı ve tartışma","elci-hasim","Elçinin karşı çıkan topluma ya da hükümdara sözü ve onların karşılığı."],
["yalanlama-ve-alay","Yalanlama, alay, büyücü ya da deli deme","elci-hasim","Elçinin sözünün reddi ve ona ad takılması."],
["tehdit-ve-zulum","Tehdit, işkence, öldürme ya da sürme isteği","elci-hasim","Elçiye ya da inananlara yönelen fiilî baskı ve tehdit."],
["buyuklenme","Servet ve güçle büyüklenme","elci-hasim","Hükümdarın ya da ileri gelenlerin mülk, sayı ve güçle övünmesi."],
["topluluk-itaatsizligi","Elçinin kendi topluluğunun itaatsizliği","elci-kavmi","Elçiyi izleyenlerin şikâyeti, sözünden dönmesi, emri tutmaması, buzağı ve benzeri sapma. İnkârcı kavim buraya girmez."],
["ahit-ve-hukum","Toplulukla ahit ve hükümler","elci-kavmi","İzleyen topluluktan söz alınması, yasa ve kural verilmesi."],
["nimet-hatirlatma","Topluluğa nimet hatırlatma","elci-kavmi","İzleyen topluluğa verilen nimetlerin sayılması."],
["topluluk-ihtilafi","Topluluğun sonradan ayrılığa düşmesi","elci-kavmi","Kitap verildikten sonra bölünme, kitabı gizleme ya da taşımama."],
["sabreden-topluluk","İnanan topluluğun sabrı ve az oluşu","elci-kavmi","İnananların azlığı, sabra çağrılması, gizli inanan kişi, büyücülerin imanı."],
["aile-destegi","Ailenin desteği","elci-ailesi","Kardeş, eş, anne, çocuk yardımı ya da müjdesi."],
["aile-ayriligi","Ailede inanç ayrılığı","elci-ailesi","İnanmayan baba, oğul ya da eş."],
["helak","İnkârcıların sonu","sonuc-ceza","Boğulma, yakalanma, yok olma, ahiret cezası."],
["kurtulus","Elçinin ve inananların kurtuluşu","sonuc-kurtulus","Kurtarılma, yurda yerleştirilme, yerine geçirilme, selam ve övgü."],
["ortak-mesaj","Öncekilerle aynı mesaj","ogreti","Elçilerin aynı dini getirmesi, aralarında ayrım yapılmaması, Kur'an'ın önceki kitapla birlikte anılması."],
["ahiret-ve-sorumluluk","Ahiret ve kişisel sorumluluk","ogreti","Hesap, karşılık, herkesin kendi yükünü taşıması."],
["yaratilis-ve-tevhit","Yaratılış ve tek ilah anlatımı","ogreti","Elçinin sözü içinde göğün, yerin, yağmurun Allah'ın işi olarak sayılması."],
["ara-olay","Ana çizginin dışındaki olay","diger","Bebeklik, yolculuk, evlilik, saltanat, bilge kul gibi yalnız bir iki yerde geçen anlatımlar."],
]
yaz("motifler","motif_id,ad,eksen,tanim".split(","),G)
E="aktarim_olc.py ölçümü, yedi sure (7, 20, 53, 54, 68, 73, 87): altı kelimelik dizilerinin %{}'i önceki eserde aynen var, %{}'i daha eski öteki eserlerde yok"
A={"sevkani-feth|suyuti-durr":("15,4","12,8"),"suyuti-durr|taberi-tefsir":("7,7","6,8"),"alusi-ruh|ebussuud-tefsir":("6,8","6,3"),"sevkani-feth|kurtubi-tefsir":("6,2","5,1"),"ebussuud-tefsir|zemahseri-kessaf":("3,6","2,9"),"alusi-ruh|suyuti-durr":("2,8","2,0"),
"razi-tefsir|zemahseri-kessaf":("1,7","1,7"),"ibn-atiyye-muharrer|taberi-tefsir":("1,7","1,5"),"kurtubi-tefsir|ibn-atiyye-muharrer":("1,5","1,2")}
B=[]
for k,(o,z) in A.items():
    a,v=k.split("|"); f=float(o.replace(",","."))
    B.append([a,v,"metin-aktarimi" if f>=5 else "surekli-basvuru" if f>=2.5 else "zaman-zaman",E.format(o,z),"yuksek" if f>=5 else "orta" if f>=2.5 else "dusuk"])
yaz("kaynak_baglari","alan_id,veren_id,derece,dayanak,guven".split(","),B)
