# Yayın taraması: kaldığımız yer

Son güncelleme: 26 Aralık 2026, 11:06 (İstanbul)

Bu iş kitapları, makaleleri, tezleri ve araştırma sitelerini tarar. İşe yarayanı okur, sayfa numarasıyla kayda geçirir.

## Kullanıcının isteği

- Konudaki her site, kitap ve makale taranacak, okunacak, yararlı olan sisteme eklenecek. Kolaya kaçılmayacak, acele yok, içerik Türkçe.
- Son isteği (26 Aralık, 10:04): "Sen bul o kitapları ya. Bende yok hiçbiri. İstesem de satın alamıyorum". Yani `temin-listesi.md` içindeki kitapların yasal açık kopyaları aranacak. Arama sürüyor; ilk sonuçlar `kaynak-taramasi/acik-tezler.md` dosyasında.

## Biten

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

1. Kitapların yerine geçecek açık tezler bulundu: `kaynak-taramasi/acik-tezler.md`. Sırayla indir ve oku (önce Akay, Gözeler, Demirci, Japarakunov, Sipahioğlu, Çonkor, Çalışkan). İndirmek için ortamın ağ iznine dspace.ankara.edu.tr, openaccess.marmara.edu.tr, acikerisim.fsm.edu.tr, openaccess.29mayis.edu.tr eklenmeli.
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
