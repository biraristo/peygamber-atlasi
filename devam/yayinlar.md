# Yayın taraması: kaldığımız yer

Son güncelleme: 26 Aralık 2026 (alanın temel eserleri okunduktan sonra)

Bu iş kitapları, makaleleri, tezleri ve araştırma sitelerini tarar. İşe yarayanı okur, sayfa numarasıyla kayda geçirir.

## Kullanıcının isteği

- Konudaki her site, kitap ve makale taranacak, okunacak, yararlı olan sisteme eklenecek. Kolaya kaçılmayacak, acele yok, içerik Türkçe.
- Son isteği (26 Aralık, 10:04): "Sen bul o kitapları ya. Bende yok hiçbiri. İstesem de satın alamıyorum". Yani `temin-listesi.md` içindeki kitapların yasal açık kopyaları aranacak. Arama sürüyor; ilk sonuçlar `kaynak-taramasi/acik-tezler.md` dosyasında.

- 26 Aralık, 11:18: makalelerin kullandığı kaynaklar da araştırma verisi sayılacak ("Makalelere bu gözle bak").
- 26 Aralık, 11:19: "Kapsamı dünya olarak al". Yalnız Türkçe değil, bütün diller taranacak.
- 26 Aralık, 11:25: "Sadece bu konu üzerinde yoğunlaşan projeler bile vardır yani. Onları bul". Sonuç: `kaynak-taramasi/projeler.md`.
- Sci-Hub önerdi. Yasal olmadığı için kullanılmadı ve kendisine söylendi.

- 26 Aralık, 12:01: "Önemli olan dilde değil akademide ki ağırlık. Yani klasik eserler modern çalışmalar vs her şeyi kapsayan bir çalışma olmalı". Okuma sırası buna göre: önce temel klasik ve modern eserler.

## 3.2 güncellemesi

Depo kökünde `python3 -I kaynak-taramasi/ham/araclar/build.py` yerel notlardan çalışır. Zellentin’in s. 40’taki beşikte konuşma değerlendirmesi ve s. 26 dipnot 17’nin konumu kontrol edildi. [Karşılaştırma](karsilastirma-01.md). İlk sürümün diğer betiklerindeki mutlak yolları çalıştırmadan önce kontrol et.

## Olayların hadis, tefsir ve araştırma kaynakları

- Sonuç ve kalan olayların listesi: `kaynak-taramasi/olaylar/OKU.md`. Veri aynı klasörde.
- **Kalan:** Mekke yıllarına sonradan eklenen 65 kayıt taranmadı. Medine yılları bitti, 40 olayın karşılığı görülmedi (`kaynak-taramasi/olaylar/OKU.md`).

## Yayınlardan çıkan sonuç

- **Okunacak sonuç: `kaynak-taramasi/yayinlardan-sonuclar.md`.** Bütün peygamberler ve Lokmân için klasik ile modern görüş yan yana; dayanakları ve açılamayan eserler orada.
- Nöldeke-Schwally I, Horovitz, Speyer, Snouck Hurgronje, Grimme II ve Bell 1926'nın yalnız ilgili sayfaları okundu. Archive.org'da metin `/stream/` adresinden açılıyor, `/download/` adresi ağ iznine takılıyor.
- **Kalan:** Sprenger ve Muir (açık, yalnız kelime aranarak tarandı, kayda girmedi); Hirschfeld 1902'nin kalan bölümleri. Watt, Paret, Câbirî ve Tottoli 2002 arandı, izinli açık kopya bulunamadı; yerlerine açık makaleler okundu.
- Makale alıntısı eklerken: `python3 -I araclar/tanik_ekle.py ../tanik15.jsonl METIN_KLASORU`.

## Corpus Coranicum: kıssa surelerinin hepsi okundu

Berlin-Brandenburg Bilimler Akademisi'nin iniş sırasına göre Almanca Kur'an yorumu. Bulunan projeler içinde konuya en yakın olanı.

- Metinler: `kaynak-taramasi/corpus-coranicum/sNNN.txt` (84 sure, açıklaması `OKU.md`). Lisans CC BY-SA 4.0, kaynak gösterilmeli.
- Yeniden indirme: `git clone --depth 1 https://github.com/telota/corpus-coranicum-tei`, sonra `python3 -I araclar/cc.py KAYNAK CIKIS`. Okuma: `python3 -I araclar/ccanaliz.py KLASOR 017 018`.
- **Okunacak sonuç: `kaynak-taramasi/corpus-coranicum-sonuc.md`.** Kime söylendiği, neye cevap olduğu ve o sırada ne olduğu, sure sure tabloda.
- Tarihleme, içerik ve durum bölümleri okunup kaydedilen sureler: 15, 17, 18, 19, 20, 21, 23, 25, 26, 27, 36, 37, 38, 43, 44, 50, 53, 54, 68, 71, 73, 79, 85, 87, 89, 91, 105. Okunan ama kıssa için ayrı kayıt gerektirmeyen: 51, 69.
- 17, 18, 19, 21, 25, 27 ve 43'ün ayet ayet yorumunda yalnız kıssa bölümlerinin durum, dönem ve olayla ilgili paragrafları okundu.
- **Kalan:** bu yedi surenin öteki yorum paragrafları; 15, 20, 23, 26, 36, 37, 38, 44, 50, 54 ve 71'in ayet ayet yorumları.
- En yeni bulgu: İsrâ, Kehf ve Neml'in Bizans ile Sâsânî savaşına (610'dan sonra) ve Kudüs'ün 614'te alınmasına cevap olarak okunması. Üçü de aynı ekipten ve Ghaffar 2019'dan çıkar, tek kaynak sayılır. Ghaffar'ın kitabı okunmadı, açık kopyası aranmalı.
- Bu savaş sistemde `O-bizans-yenilgisi` (611-619) olarak kayıtlı. İsrâ 2-8, Kehf 83-98 ve Neml 15-44 ile bağı, karşı kanıtlarıyla birlikte sistem kolunun işi.
- Geç Mekke surelerinin yalnız bölüm planı var, Medine sureleri yok.
- Alıntı eklerken `tanik*.jsonl` satırına `dosya` (ör. `cc/s017`) ve `yer` yazılır. Metinler `/home/user/pdf/cc/` altında aranır; yeni makinede oraya kopyala. Makale metinleri elde yoksa `araclar/tanik_ekle.py` yalnız yeni Corpus Coranicum alıntılarını denetleyip tablonun sonuna ekler; `tanik.py` o durumda öteki alıntıları düşürür.
- Uyarı: bu yorumun sure sırası kısmen kıssalara dayanır, bağımsız tarih kanıtı sayılmaz.

## Biten

- Güncel toplam: 136 eser, 408 iddia, metinle karşılaştırılmış 219 alıntı. Aşağıdaki sayılar ilk turdandır.
- Sipahioğlu ve Çalışkan tezleri okundu. Dünya dillerinden Kalbasi 2025, Sanei 2025, Varzandeh-Dewi 2023, Akbar 2022, Rizk 2021, Cuciniello 2019 ve başkaları okundu (`ham/notes12.jsonl`, `notes13.jsonl`; her kaydın `durum` alanı ne kadar okunduğunu söyler).
- 3.756 kaynakça kaydı çıkarıldı: `ham/kaynakca.tsv`, `ham/atif.txt`.
- Araç özetiyle okunup tabloya girmeyenler: `kaynak-taramasi/kayda-girmemis-bulgular.md`.

- Yedi dilde ilk tur arama: 96 eser, 186 iddia, 46 site.
- Derveze üzerine yazılmış açık çalışmalar okundu. Kendi kitapları izinli açık bir yerde bulunamadı.
- Ham metinden okunan 13 çalışma: Kılıç (Derveze), Poonawala, Doğan (Kalem), Ünsal (Tâhâ), Ethem-Topyay (Musa), Dönmez (Yusuf), Döner-Aldanma (Yusuf), Kılınçlı (Âdem), Erdoğan (Nuh), Kotan (siret), Adıgüzel (Tâlût), Çonkor'un iki makalesi (dönemler, nüzul rivayetleri).
- 81 alıntı, makale metniyle tek tek karşılaştırıldı. `denetle` komutu 0 hata veriyor.

## Şimdiye kadarki sonuç

- Kıssa ile dönem arasındaki bağların çoğu genel: baskı ve teselli. Tek bir olaya bağlayanlar çoğunlukla benzerliğe ya da içerikten çıkarılmış tarihe dayanıyor (döngü).
- En sağlam bağlar iki türlü: surenin kendi içinde müşriklerin sözüyle kıssadaki sözün eşleşmesi; ilk Müslümanların kıssayı kendi olaylarına uygulaması (Bedir ile Tâlût ordusu, kıtlık ile Yusuf'un yedi yılı). İkincisi iniş ortamını değil, sonraki kullanımı gösterir.
- Çonkor: sıkıntı ve teselli dili Mekke'nin başında, ortasında ve sonunda aynıdır, bu yüzden sureyi tarihlemeye yetmez (Mütefekkir 5/9, s. 59-60).
- Mevdûdî ve Câbirî tarihleri kısmen içerikten çıkar. Bu tarihler bağa kanıt sayılamaz.

## Yarım kalan

- İnen 70 makaleden kalanların ham metinden okunması. Sıra: Koçyiğit, Topal, Gözeler (makale), x582, Demir, Kurt, Türcan, Söylemez, x-isr1, x-ibr1, x-su dosyaları. Sonra az çalışılmış peygamberler: Süleyman, Eyyub, Zekeriya, Yahya, İsa, Lut, Hud, İdris, İlyas.
- `kaynaklar.yayin.csv` içinde "araçla tarandı" yazan eserlerin alıntıları doğrulanmadı.
- `sistem/veri/kaynak_baglari.yayin.csv` açılmadı.
- Destekleyen ve çürüten bulguların karşılaştırması yazılmadı.
- `temin-listesi.md` taslak hâlinde. Eklenecek: Derveze, Kur'an'a Göre Hz. Muhammed'in Hayatı, çev. Mehmet Yolcu, 2016 baskısı.

## Sıradaki adım

1. Açık tezleri oku ve kaydet.
   - Açık tezler (`acik-tezler.md`): Gözeler, Demirci, Japarakunov, Çonkor, E. Demir, Arslan, Hondi, Halefullah.
   - Yeni hesabın ortamında ağ izni baştan verilmeli: dspace.ankara.edu.tr, openaccess.marmara.edu.tr, acikerisim.fsm.edu.tr, openaccess.29mayis.edu.tr, ora.ox.ac.uk, dergipark.org.tr, archive.org, gcris.pau.edu.tr, api.crossref.org.
   - Dünya kapsamı için istenecek, henüz istenmemiş izinler: dash.harvard.edu, orca.cardiff.ac.uk, knowledge.uchicago.edu, core.ac.uk, www.mdpi.com, www.degruyterbrill.com, ejournal.uin-suka.ac.id, escholarship.mcgill.ca, digital.ub.uni-paderborn.de, repository.najah.edu, journals.ekb.eg, ensani.ir, jqst.ut.ac.ir, qd.razavi.ac.ir, archimede.unistra.fr, luminosoa.org, mizanproject.org, academiccommons.columbia.edu, etheses.whiterose.ac.uk, api.openalex.org.
2. Bulunanları oku, kayda geçir, kullanıcıya hangisi bulundu hangisi bulunamadı açıkça söyle.
3. Yarım kalan okumalara yukarıdaki sırayla devam et.
4. Yöntem işine dört konuda özet gönder: surelerin tarihleme ölçüleri; sebep rivayetlerinin tarih değeri; kıssa ile siret bağına itirazlar; bir peygamberin anlatımının döneme göre değişimini ölçen çalışmalar.

## Dosyalar

- `kaynak-taramasi/iddialar.csv`, `platformlar.csv`, `temin-listesi.md`: okunacak sonuçlar.
- `sistem/veri/kaynaklar.yayin.csv`, `taniklar.yayin.csv`: sistemin tabloları. Elle değiştirilmez, betikler üretir.
- `kaynak-taramasi/ham/notes*.jsonl`: her eserin notu. Aynı eser için sonraki dosya öncekinin üstüne yazar.
- `kaynak-taramasi/ham/tanik*.jsonl`: alıntılar. `kok` kaynağın adı, `kok_id` sistemdeki kayıtlı tanık ya da rivayet numarası (yoksa yazılmaz).
- `kaynak-taramasi/ham/sayfa.json`: hangi alıntının hangi metin dosyasında arandığı ve dosyanın ilk sayfasının basılı numarası.
- `kaynak-taramasi/ham/indirilen-makaleler.txt` ve `araclar/indir.py`: makaleleri yeniden indirir.
- `araclar/oku.py`: metni sayfa numarasıyla okur. `araclar/tanik.py`: alıntıları metinle karşılaştırıp tabloyu yazar. `araclar/build.py`: kaynak ve iddia tablolarını yazar.
- Betiklerdeki yollar `/home/user/work` ve `/home/user/pdf` diye yazılı. Yeni makinede `ham` içindekileri bu klasöre kopyalamak yeter.

## Kurallar

- Yalnız yasal olarak açık metin okunur. Kişisel yüklenmiş kitap taramaları kullanılmaz.
- Okunmayan eser okundu gibi yazılmaz. Her alıntı metinde aranıp doğrulanır.
- `vahiy-zaman-cizgisi-proje.md` dosyasını yöntem işi günceller, buradan değiştirilmez.
- Tabloları değiştirdikten sonra `sistem` klasöründe `python3 araclar/sistem.py denetle kaynaklar kaynak_baglari taniklar` çalıştırılır.

## Açılmamış adaylar

DergiPark numaraları: 605524, 862428, 846536, 1000327 (Musa); 1845339 (İbrahim); 679743, 1548129, 1694326 (İsrailoğulları); 488412, 487560, 322503, 249258, 436382, 644437 (tarihleme); 583752, 638933, 1798850 (sebep rivayetleri); 654892 (Câbirî, Halefullah, Öztürk).
Diğerleri: Rippin, iis.ac.uk "the function of asbab al-nuzul"; doi 10.1515/opth-2022-0213 (Yusuf); ORA d17de5bc-c42b-4a55-afe6-11c6137583db (İbrahim); core.ac.uk 480477243 ve 481565739; KURAMER 2c8689f5 (siyer kronolojisi); Horovitz 1926 ve Nöldeke, Geschichte des Qorans (telif süresi dolmuş, archive.org).
