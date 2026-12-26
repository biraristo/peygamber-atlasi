import json,os
GUVEN=["yuksek","orta","dusuk","bilinmiyor"]
EH=["evet","hayir","kismen","bilinmiyor"]
def s(ad,tip,ack,zorunlu=False,**k):
    d={"ad":ad,"tip":tip,"zorunlu":zorunlu,"aciklama":ack}; d.update(k); return d
T=[]
def t(ad,dalga,sorumlu,ozet,anahtar,sutunlar,kurallar=()):
    T.append({"tablo":ad,"dalga":dalga,"sorumlu":sorumlu,"ozet":ozet,"anahtar":anahtar,"sutunlar":sutunlar,"kurallar":list(kurallar)})

t("sureler",1,"sistem","114 surenin değişmez kimliği. Mushaf numarası ve Kûfe ayet sayımı esas alınır.",["sure_no"],[
 s("sure_no","tamsayi","Mushaf sırası, 1-114",True,en_az=1,en_cok=114),
 s("ad","metin","Türkçe sure adı",True),
 s("ayet_sayisi","tamsayi","Kûfe sayımına göre ayet sayısı",True,en_az=3,en_cok=286)])

t("peygamberler",1,"sistem","Kıssası izlenen kişiler ve kısa adları.",["peygamber"],[
 s("peygamber","kisa_ad","Dosyalarda kullanılan kısa ad (musa, ibrahim, yunus)",True),
 s("ad","metin","Türkçe tam yazım",True),
 s("kume","secim","25 peygamberden mi, peygamberliği tartışmalı mı, adı verilmeyen elçi mi",True,secenekler=["yirmi-bes","tartismali","adsiz"]),
 s("not","metin","Açıklama")])

t("kaynaklar",1,"herkes","Kullanılan her eser, liste, veri kümesi ve site. Okunmayan ve ulaşılamayan da yazılır.",["kaynak_id"],[
 s("kaynak_id","kisa_ad","Yazar ve eser kısa adı: taberi-tefsir, vahidi-esbab, sinai-2017",True),
 s("ad","metin","Eserin adı",True),
 s("yazar","metin","Yazar ya da kurum",True),
 s("vefat_hicri","tamsayi","Klasik yazarlarda hicrî vefat yılı"),
 s("yil","tamsayi","Klasik yazarlarda miladî vefat yılı, modern eserlerde yayın yılı"),
 s("dil","metin","Okunan metnin dili: ar, tr, en, de, fr",True),
 s("tur","secim","Eserin türü",True,secenekler=["tefsir","esbab-i-nuzul","siyer","hadis","ulumul-kuran","tarih-tabakat","kitap","makale","tez","ansiklopedi","veri-kumesi","site"]),
 s("adres","metin","Metnin okunduğu adres"),
 s("erisim","secim","Metnin ne kadarına ulaşıldı",True,secenekler=["tam-metin","kismi-metin","yalniz-ozet","ikinci-elden","ulasilamadi"]),
 s("okuma","secim","Gerçekte ne kadarı okundu",True,secenekler=["tamami","ilgili-bolumler","ozet","anahtar-kelime","okunmadi"]),
 s("telif","secim","Metnin kullanım durumu",True,secenekler=["kamu-mali","acik-lisans","telifli","belirsiz"]),
 s("not","metin","Eksik cilt, baskı farkı, güvenilirlik uyarısı")],
 ["erisim yalniz-ozet, ikinci-elden ya da ulasilamadi ise okuma 'tamami' olamaz."])

t("kaynak_baglari",1,"yayın","Hangi eser hangisinden aktarıyor. Tanık sayarken kökleri birleştirmek için kullanılır.",["alan_id","veren_id"],[
 s("alan_id","kisa_ad","Aktaran eser",True,baglanti="kaynaklar.kaynak_id"),
 s("veren_id","kisa_ad","Kendisinden aktarılan eser",True,baglanti="kaynaklar.kaynak_id"),
 s("derece","secim","Bağımlılığın türü",True,secenekler=["metin-aktarimi","surekli-basvuru","gorus-takibi","zaman-zaman"]),
 s("dayanak","metin","Bunu nereden biliyoruz: eserin kendi ifadesi, araştırma, metin karşılaştırması",True),
 s("guven","secim","Bu tespitin güveni",True,secenekler=GUVEN)])

t("siralamalar",1,"sıralama","Toplanan her sıralama: iniş listeleri, akademik sıralamalar, mushaf tertipleri.",["siralama_id"],[
 s("siralama_id","kisa_ad","Kısa ad: misir-1924, noldeke-schwally, ibn-abbas-ata",True),
 s("ad","metin","Sıralamanın adı",True),
 s("sahibi","metin","Düzenleyen ya da kendisinden aktarılan kişi",True),
 s("yil","tamsayi","Miladî yayın ya da vefat yılı"),
 s("tur","secim","Neye göre dizilmiş",True,secenekler=["nuzul-rivayet","nuzul-derleme","metin-tarih-elestirisi","uslup-olcumu","siyer-eslemesi","mushaf-tertibi"]),
 s("birim","secim","Sure mi diziyor, sure parçası mı",True,secenekler=["sure","parca"]),
 s("turedigi","kisa_ad_listesi","Dayandığı ya da düzelttiği sıralamalar; birden çoksa ; ile ayır",baglanti="siralamalar.siralama_id"),
 s("soy","kisa_ad","Bağımsızlık ailesi. Aynı soydaki listeler tek oy sayılır",True),
 s("soy_gerekcesi","metin","Neden bu soya kondu: ortak ravi, açık alıntı, sıra benzerliği",True),
 s("kissa_icerigi_kullaniyor","secim","Tarihlerken surenin konusunu ya da kıssasını ölçüt almış mı",True,secenekler=EH),
 s("asil_kaynak_id","kisa_ad","Listenin okunduğu eser",True,baglanti="kaynaklar.kaynak_id"),
 s("asil_mi","secim","Liste kendi kaynağından mı, başka eserden mi alındı",True,secenekler=["asil","ikinci-elden"]),
 s("eksik_sureler","metin","Listede yer almayan sureler"),
 s("not","metin","Nüsha farkı, bilinen hata")],
 ["mushaf-tertibi türündeki sıralamalar tarih kanıtı olarak kullanılamaz."])

t("sira_degerleri",1,"sıralama","Her sıralamanın her sureye ya da parçaya verdiği yer.",["siralama_id","sure_no","ayet_bas"],[
 s("siralama_id","kisa_ad","Sıralama",True,baglanti="siralamalar.siralama_id"),
 s("sure_no","tamsayi","Sure",True,baglanti="sureler.sure_no"),
 s("ayet_bas","tamsayi","Parçalı listelerde başlangıç ayeti; bütün sure için boş"),
 s("ayet_son","tamsayi","Parçalı listelerde bitiş ayeti; bütün sure için boş"),
 s("sira","ondalik","Listedeki yer. Eşit yerdekilere aynı sayı"),
 s("donem","metin","Listenin kendi verdiği dönem adı"),
 s("not","metin","Şüphe, nüsha farkı")])

t("pasajlar",1,"veri","Kıssa envanteri. Bir satır = bir surede bir peygamberin kesintisiz bir anlatımı ya da anılışı.",["pasaj_id"],[
 s("pasaj_id","pasaj_id","Sure-başlangıç-bitiş-peygamber: 068-048-050-yunus",True),
 s("sure_no","tamsayi","Sure",True,baglanti="sureler.sure_no"),
 s("ayet_bas","tamsayi","İlk ayet",True),
 s("ayet_son","tamsayi","Son ayet",True),
 s("peygamber","kisa_ad","Peygamberin kısa adı",True,baglanti="peygamberler.peygamber"),
 s("anilis","secim","Peygambere nasıl işaret ediliyor",True,secenekler=["ad","lakap-ya-da-sifat","adsiz-elci","yalniz-kavmi-ya-da-hasmi"]),
 s("hacim","secim","Anlatımın büyüklüğü",True,secenekler=["uzun-kissa","sahne","kisa-isaret","liste-icinde","yalniz-ad"]),
 s("sahne","metin","Ne anlatılıyor, bir cümle; yorum katılmaz",True),
 s("cerceve","metin","Kıssadan hemen önceki ve sonraki ayetlerde kime ne deniyor. Bağ için en güçlü ipucu burada"),
 s("birim_id","metin","Ait olduğu nüzul birimi",baglanti="nuzul_birimleri.birim_id"),
 s("sinir_dayanagi","metin","Başlangıç ve bitiş neye göre seçildi"),
 s("sinir_guveni","secim","Sınırın güveni",True,secenekler=GUVEN),
 s("not","metin","")],
 ["pasaj_id sütunlarla aynı bilgiyi taşır, denetim bunu karşılaştırır.","Ayet numarası surenin ayet sayısını aşamaz.","Bir ayet birden çok peygamberi anıyorsa her peygamber için ayrı satır açılır."])

t("ad_gecisleri",1,"veri","Peygamber adlarının Arapça metindeki her geçişi.",["sure_no","ayet","peygamber","gecis_no"],[
 s("sure_no","tamsayi","Sure",True,baglanti="sureler.sure_no"),
 s("ayet","tamsayi","Ayet",True),
 s("peygamber","kisa_ad","Peygamber",True,baglanti="peygamberler.peygamber"),
 s("gecis_no","tamsayi","Aynı ayette kaçıncı geçiş",True),
 s("yazim","metin","Metindeki Arapça biçim",True),
 s("kullanim","secim","Ad ne için geçiyor",True,secenekler=["kissa","anma","hitap","liste","soy-ifadesi","kavim-adi"]),
 s("pasaj_id","pasaj_id","Hangi pasajın içinde",baglanti="pasajlar.pasaj_id")],
 ["soy-ifadesi: Âdemoğulları, İbrahim ailesi gibi kullanımlar. Peygamberin anılma sayısına katılmaz, ayrı sayılır."])

t("nuzul_birimleri",1,"veri","Tarih verilen parça. Çoğu sure tek birimdir; parça parça indiği söylenen sureler bölünür.",["birim_id"],[
 s("birim_id","metin","B-068 (bütün sure) ya da B-096-a, B-096-b",True,desen=r"^B-\d{3}(-[a-z])?$"),
 s("sure_no","tamsayi","Sure",True,baglanti="sureler.sure_no"),
 s("ayet_bas","tamsayi","İlk ayet",True),
 s("ayet_son","tamsayi","Son ayet",True),
 s("bolunme","secim","Bu parçanın ayrı indiği ne kadar kabul görüyor",True,secenekler=["butun-sure","genel-kabul","tartismali"]),
 s("dayanak","metin","Bölünmeyi söyleyen kaynak ve yeri"),
 s("not","metin","")],
 ["Bölünme kıssanın konusuna bakılarak yapılmaz; rivayet, ayet sonu düzeni ya da araştırma gerekir."])

t("rivayetler",1,"veri","Tek tek rivayetler. Aynı rivayet on kitapta geçse de burada bir satırdır.",["rivayet_id"],[
 s("rivayet_id","metin","R-0001 biçiminde, kol adıyla: R-musa-0001",True,desen=r"^R-[a-z0-9]+-\d{4}$"),
 s("ozet","metin","Rivayetin Türkçe özeti",True),
 s("asil_metin","metin","Arapça metnin ilgili kısa parçası"),
 s("ilk_soyleyen","metin","Zincirin ulaştığı en eski kişi",True),
 s("tabaka","secim","İlk söyleyen olaya ne kadar yakın",True,secenekler=["olayin-tanigi-sahabi","tanik-olmayan-sahabi","tabii","daha-sonraki","belirsiz"]),
 s("isnad","secim","Zincirin durumu",True,secenekler=["kesintisiz","kesik","zincirsiz","bilinmiyor"]),
 s("sihhat","secim","Hadisçilerin hükmü",True,secenekler=["sahih","hasen","zayif","uydurma","ihtilafli","hukum-bulunamadi"]),
 s("hukmu_veren","metin","Hükmü veren kişi, eser ve yer"),
 s("kalip","secim","Rivayet sebebi nasıl söylüyor",True,secenekler=["olay-uzerine-indi","hakkinda-indi","olayda-okundu","dogrudan-soz-yok"]),
 s("olay_id","metin","Söz edilen siyer olayı",baglanti="siyer_olaylari.olay_id"),
 s("not","metin","")],
 ["'hakkinda-indi' kalıbı çoğu zaman tarih değil yorum bildirir; tek başına tarih kanıtı olamaz.","'olayda-okundu' (Peygamber o olayda bu ayeti okudu) ayetin o gün indiğini göstermez.","sihhat doluysa ve hukum-bulunamadi değilse hukmu_veren zorunludur."])

t("taniklar",1,"veri ve yayın","Bir kaynağın bir pasaj için söylediği tek bir şey. Sistemin temel kanıt birimi.",["tanik_id"],[
 s("tanik_id","metin","Kol adı ve sayı: T-musa-0001",True,desen=r"^T-[a-z0-9]+-\d{4}$"),
 s("pasaj_id","pasaj_id","İlgili pasaj",baglanti="pasajlar.pasaj_id"),
 s("birim_id","metin","Söz surenin ya da parçanın bütünü içinse",baglanti="nuzul_birimleri.birim_id"),
 s("katman","secim","Hangi katman için kanıt",True,secenekler=["metin","tarih","kosul","sebep","bag","yenilik"]),
 s("kaynak_id","kisa_ad","Eser",True,baglanti="kaynaklar.kaynak_id"),
 s("yer","metin","Cilt-sayfa ya da hangi ayetin tefsiri (20:9)",True),
 s("asil_metin","metin","Özgün dilde kısa alıntı; aynen",True),
 s("turkce","metin","Alıntının Türkçe karşılığı; yorum katılmaz",True),
 s("soz_kimin","secim","Söz yazarın kendisinin mi, başkasından mı",True,secenekler=["yazarin-kendi-sozu","adiyla-aktarim","adsiz-aktarim","rivayet"]),
 s("kok","metin","Sözün en eski sahibi: rivayet_id, başka bir tanik_id ya da 'kendi'",True),
 s("yon","secim","Kaynak ne yapıyor",True,secenekler=["destekler","karsi-cikar","farkli-gorus","bilgi-verir"]),
 s("okuma","secim","Bölüm okundu mu, yalnız kelime mi arandı",True,secenekler=["bolum-okundu","yalniz-kelime"]),
 s("not","metin","")],
 ["pasaj_id ya da birim_id'den en az biri dolu olur.","okuma yalniz-kelime olan tanık hiçbir bağa ya da tarihe kanıt gösterilemez.","soz_kimin rivayet ise kok bir rivayet_id olur."])

t("aramalar",1,"veri ve yayın","Neye bakıldı, ne bulunamadı. 'Rivayet yok' ile 'henüz bakılmadı' ayrımını bu tablo sağlar.",["pasaj_id","kaynak_id","katman"],[
 s("pasaj_id","pasaj_id","Pasaj",True,baglanti="pasajlar.pasaj_id"),
 s("kaynak_id","kisa_ad","Bakılan eser",True,baglanti="kaynaklar.kaynak_id"),
 s("katman","secim","Ne arandı",True,secenekler=["metin","tarih","kosul","sebep","bag","yenilik"]),
 s("sonuc","secim","Sonuç",True,secenekler=["bulundu","bulunamadi","metin-yok"]),
 s("not","metin","Örnek: eserde bu ayetin tefsiri atlanmış")])

t("siyer_olaylari",2,"sistem","610-632 çizgisinin sabit noktaları ve ne kadar sabit oldukları.",["olay_id"],[
 s("olay_id","metin","O-bedir, O-taif",True,desen=r"^O-[a-z0-9-]+$"),
 s("ad","metin","Olay",True),
 s("en_erken","ondalik","Kaynakların verdiği en erken yıl",True),
 s("en_gec","ondalik","Kaynakların verdiği en geç yıl",True),
 s("anlatim","metin","Tarih ve tartışması",True),
 s("tarih_dayanagi","secim","Tarih neye dayanıyor",True,secenekler=["kuran-disi","kurana-dayali","karisik","bilinmiyor"]),
 s("kaynaklar","kisa_ad_listesi","Kaynaklar",True,baglanti="kaynaklar.kaynak_id"),
 s("guven","secim","Tarihin güveni",True,secenekler=GUVEN)])

t("kosullar",2,"sistem","Belirli bir aralıkta yaşanan durum: boykot, alay, himayesizlik.",["kosul_id"],[
 s("kosul_id","metin","KS-boykot",True,desen=r"^KS-[a-z0-9-]+$"),
 s("ad","metin","Koşul",True),
 s("taraf","secim","Kimin durumu",True,secenekler=["peygamber","muminler","karsi-cikanlar","ehl-i-kitap","munafiklar","hepsi"]),
 s("en_erken","ondalik","Başlangıç, yıl",True),
 s("en_gec","ondalik","Bitiş, yıl",True),
 s("ayirt_edici","metin","Bu dönemi ötekilerden ayıran somut özellik",True),
 s("yalniz_kurandan","secim","Bu koşulu yalnız Kur'an'dan mı biliyoruz",True,secenekler=["evet","hayir","kismen"]),
 s("kaynaklar","kisa_ad_listesi","Kaynaklar",True,baglanti="kaynaklar.kaynak_id")],
 ["yalniz_kurandan evet ise bu koşul dönem ve olay bağında tek dayanak olamaz; döngü olur."])

t("tarihler",2,"sistem","Bir nüzul birimi için önerilen tarih. Rakip tarihler ayrı satırdır.",["tarih_id"],[
 s("tarih_id","metin","TR-068-1",True,desen=r"^TR-\d{3}[a-z]?-\d+$"),
 s("birim_id","metin","Nüzul birimi",True,baglanti="nuzul_birimleri.birim_id"),
 s("durum","secim","Esas alınan mı, rakip mi",True,secenekler=["esas","rakip"]),
 s("en_erken","ondalik","Aralığın başı, yıl",True),
 s("en_gec","ondalik","Aralığın sonu, yıl",True),
 s("dayanak_turu","secim","Tarih neye dayanıyor",True,secenekler=["ayette-anilan-olay","sebep-rivayeti","siralama-uzlasisi","uslup-olcumu","icerik","yalniz-tek-liste"]),
 s("kissa_icerigi_kullanildi","secim","Tarih kıssanın konusundan mı çıkarıldı",True,secenekler=EH),
 s("taniklar","id_listesi","Dayandığı tanıklar",baglanti="taniklar.tanik_id"),
 s("destekleyen_soylar","kisa_ad_listesi","Bu aralığı destekleyen sıralama soyları"),
 s("karsi_soylar","kisa_ad_listesi","Bu aralığa uymayan sıralama soyları"),
 s("guven","secim","Tarih güveni",True,secenekler=GUVEN),
 s("gerekce","metin","Güven notunun nedeni",True),
 s("kilit_tarihi","tarih","Tarihin kilitlendiği gün. Kilitlenmeden dönem ya da olay bağı yazılamaz")],
 ["kissa_icerigi_kullanildi evet ise bu tarih hiçbir dönem ya da olay bağına dayanak olamaz."])

t("baglar",2,"sistem ve veri","Kıssa ile o günkü durum arasındaki ilişki iddiası.",["bag_id"],[
 s("bag_id","metin","BG-musa-0001",True,desen=r"^BG-[a-z0-9]+-\d{4}$"),
 s("pasaj_id","pasaj_id","Pasaj",True,baglanti="pasajlar.pasaj_id"),
 s("duzey","secim","İddianın gücü",True,secenekler=["muhatap","donem","olay","bag-bulunamadi"]),
 s("muhatap","secim","Söz kime",True,secenekler=["peygamber","muminler","karsi-cikanlar","ehl-i-kitap","munafiklar","birden-cok","belirsiz"]),
 s("iddia","metin","Kıssa o duruma ne söylüyor, bir iki cümle",True),
 s("dayanak","secim","En güçlü dayanak",True,secenekler=["ayette-acik","rivayet","mufessir","yorum"]),
 s("taniklar","id_listesi","Destekleyen tanıklar",baglanti="taniklar.tanik_id"),
 s("karsi_taniklar","id_listesi","Karşı çıkan ya da başka açıklayan tanıklar",baglanti="taniklar.tanik_id"),
 s("tarih_id","metin","Kilitli tarih kaydı (dönem ve olay düzeyinde zorunlu)",baglanti="tarihler.tarih_id"),
 s("kosul_id","metin","Bağlandığı koşul",baglanti="kosullar.kosul_id"),
 s("olay_id","metin","Bağlandığı olay",baglanti="siyer_olaylari.olay_id"),
 s("baska_donemler","metin","Bu iddia başka hangi dönemlere uyar"),
 s("ayirt_edici_oge","metin","Pasajda yalnız bu döneme uyan somut öge; yoksa 'yok'"),
 s("yanlis_olur","metin","Ne çıkarsa bu bağ yanlış sayılır; bakılabilir bir şey yazılır"),
 s("rakip_aciklama","metin","Bağ olmadan da bu kıssa neden burada olabilir"),
 s("on_kayit","tarih","İddianın kanıt aranmadan önce yazıldığı gün"),
 s("sonuc","secim","Sınama sonucu",True,secenekler=["sinanmadi","ayakta","zayifladi","curudu","bag-bulunamadi"]),
 s("guven","secim","Bağ güveni",True,secenekler=GUVEN),
 s("gerekce","metin","Güven notunun nedeni",True)],
 ["Dönem ve olay bağının güveni tarih güvenini aşamaz.","ayirt_edici_oge 'yok' ise bağ en çok muhatap düzeyinde kalır.","dayanak yorum ise güven en çok dusuk olur.","baska_donemler, yanlis_olur ve rakip_aciklama dönem ve olay bağında zorunludur."])

t("motifler",2,"sistem","Kıssaların içindeki konuların ortak listesi.",["motif_id"],[
 s("motif_id","kisa_ad","musa-firavunla-tartisma, ortak-yalanlama",True),
 s("ad","metin","Türkçe ad",True),
 s("eksen","secim","Kiminle ilişki anlatılıyor",True,secenekler=["elci-hasim","elci-kavmi","elci-allah","elci-ailesi","sonuc-ceza","sonuc-kurtulus","ogreti","diger"]),
 s("tanim","metin","Ne zaman işaretlenir, ne zaman işaretlenmez",True)])

t("ayet_motifleri",2,"sistem ve veri","Hangi ayette hangi motif var. Ağırlık kayması bundan hesaplanır.",["pasaj_id","ayet","motif_id","kodlayan"],[
 s("pasaj_id","pasaj_id","Pasaj",True,baglanti="pasajlar.pasaj_id"),
 s("ayet","tamsayi","Ayet",True),
 s("motif_id","kisa_ad","Motif",True,baglanti="motifler.motif_id"),
 s("kodlayan","metin","Kodlamayı yapan tur: tur-1, tur-2",True)],
 ["Kodlama tarih bilgisine bakılmadan yapılır.","En az iki ayrı turda kodlanır, uyuşma ölçülür."])

sema={"ad":"Vahiy zaman çizgisi kayıt şeması","surum":"1.0","tarih":"2026-12-26",
"yazim":{"bicim":"CSV, UTF-8, virgül ayraçlı, ilk satır sütun adları","dosya_adi":"<tablo>.<kol>.csv (örnek: pasajlar.veri.csv, kaynaklar.yayin.csv)","liste_ayraci":";","bos":"Bilinmeyen değer boş bırakılır, tahmin yazılmaz","klasor":"/mnt/project-files/sistem/veri/"},
"tipler":{"kisa_ad":"küçük harf, Türkçe karaktersiz, tireli: ibn-asur","pasaj_id":"SSS-BBB-SSS-peygamber: 068-048-050-yunus","tarih":"YYYY-AA-GG","tamsayi":"tam sayı","ondalik":"ondalıklı sayı, nokta ile","metin":"serbest metin","secim":"yalnız listelenen seçenekler","kisa_ad_listesi":"; ile ayrılmış kısa adlar","id_listesi":"; ile ayrılmış kimlikler"},
"tablolar":T}
os.makedirs("/mnt/project-files/sistem/sema",exist_ok=True); os.makedirs("/mnt/project-files/sistem/veri",exist_ok=True); os.makedirs("/mnt/project-files/sistem/araclar",exist_ok=True)
json.dump(sema,open("/mnt/project-files/sistem/sema/sema.json","w"),ensure_ascii=False,indent=1)
print(len(T), sum(len(x["sutunlar"]) for x in T))
