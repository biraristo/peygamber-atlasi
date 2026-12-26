# Devam notu: kıssa verisi (veri kolu)

Son güncelleme: 26 Aralık 2026, komşu rivayetler eklendi. Bu notu okuyan yeni oturum işe buradan devam edebilir.

## Bu kol ne yapar?

Kur'an'daki bütün peygamber kıssalarının ve göndermelerinin tam dökümünü tutar. Her parça için tefsirlerden iniş sebebi, tarih, koşul ve "neden bu kıssa burada" açıklamasını toplar. Bir şey bulunamazsa bunu da açıkça yazar. Bağ ve tarih tablolarını yazmaz, onlar yöntem kolunundur. Site ya da tasarım yapmaz. `vahiy-zaman-cizgisi-proje.md` dosyasını değiştirmez. Bütün içerik Türkçedir. Tablo kuralları: `sistem/sema/sema.md`. Yöntem kolu T ve R numaralarına bağ verdi: var olan numaraların anlamı değişmez, kayıt dosyalarının yalnız sonuna satır eklenir.

## Bitenler

- 439 parça, 3.225 tanık, 201 rivayet, 7.135 "arandı" kaydı. Dosyalar: `sistem/veri/*.veri.csv`, ek listeler `veri/*.csv`.
- **Derveze'nin tefsiri** (*et-Tefsîrü'l-hadîs*, kaynak `derveze-hadis`, kısa kod `DZ`): kıssa geçen bölümler okundu ve işlendi. 439 parçanın hepsinde Derveze'den ya tanık ya da "bulunamadı" satırı var. Mukaddimenin kıssa ve sıralama bulguları da kayda geçti. Baştan sona okunmayan iki bölüm aşağıda.
- 23 rivayetin sahihlik hükmü Mevsûa'nın dipnotlarından tamamlandı. Rivayet hükümleri: 37 sahih, 10 hasen, 25 zayıf, 30 ihtilaflı, 99 hüküm bulunamadı.
- **206 komşu rivayet okundu** (kıssaların 2 ayet öncesi, 3 ayet sonrası). 62 yeni rivayet (`R-komsu-0001…0062`) ve 144 tanık (`T-komsu-0001…0144`) yazıldı. 206 yerin hepsinin sonucu: `veri/komsu-rivayet-okumasi.csv` (69 kaydedildi, 17 zaten kayıtlıydı, 70 yeni bilgi vermiyor, 50 kıssayla ilgisiz). Kısa rivayetler tam okundu. Çok uzunların önce başı ve sonu okundu; bunlardan kayda girenlerin metni tam okundu, girmeyenlerin ortası okunmadı.

## Yarım kalan

1. **Baştan sona okunmayan iki Derveze bölümü:** 7:138-162 (s. 464-517, Tevrat ile İncil üzerine uzun ara yazı) ve 9:29-35 (s. 403-415, cizye hükümleri). Kıssayla ilgili kısımları okundu, ama bu yüzden "bölüm okundu" işareti taşımazlar.
2. **Komşu rivayetlerin kaynağı tek kitap:** hepsi Mevsûa'dan okundu. 33 rivayetin sahihlik hükmü orada görülmedi, öteki kaynaklarda aranmadı.
3. **İsteğe bağlı:** Süyûtî, *el-İtkān* 6/2336'da İbn İshak ile Muhammed b. Ebû Muhammed yolunu bütünüyle "iyi yol, isnadı hasen" sayar (Mevsûa dipnotları: 2:99, 2:100, 5:18, 5:19, 9:74). Bu yoldan gelen yaklaşık dokuz rivayetin `hukmu_veren` alanına eklenebilir. Bu bilgi yöntem kolundan geldi, burada doğrulanmadı.

## Komşu rivayetlerden öne çıkanlar

Komşu ayetin rivayeti kıssanın iniş sebebi değildir. Bu yüzden çoğu `kosul` tanığıdır. Bağ tablosu değiştirilmedi, aşağıdakiler yöntem koluna bildirilir.

- **Mâide 11-13 (Mûsâ):** İkrime, Nadîroğulları'nın öldürme planı üzerine 5:11'den 5:13'e kadar indiğini söyler. Önceki kayıt bu ilişkiyi yalnız tefsir yorumu olarak biliyordu. Rivayet mürseldir.
- **Kasas 51-54 (Mûsâ):** Rifâa el-Kurazî "On kişiden biriyim" der (hasen). Bölümün son ayetini kapsar, ama Medine'yi düşündürür.
- **Bakara 142 (İbrâhim):** Yahudi önderler "İbrâhim'in milletinden olduğunu söylüyorsun, seni kıblenden ne çevirdi?" der (ihtilaflı zincir). 135-141'in ardındaki ayettir.
- **Âl-i İmrân 187 (Mûsâ, Îsâ):** İbn Abbas 187 ile 188'i birlikte Kitap ehline bağlar (Buhârî, Müslim). Ebû Saîd 188'i ikiyüzlülere bağlar (Buhârî, Müslim).
- **Tevbe 28-29 (Üzeyr, Îsâ):** Ebû Hüreyre ile Mücâhid hemen önündeki ayetleri 9. yıla koyar.
- **İsrâ 73 (Nûh):** Kureyş'in "Ayak takımını kov" isteği için yeni bir kök (Cübeyr b. Nüfeyr). Aynı ayet için rakip anlatılar var, hükmü bulunamadı.
- **Nahl 126 (İbrâhim, Mûsâ):** Surenin son üç ayeti Medine'ye konur, 120-124 Mekke'de kalır.

## Derveze'den öne çıkanlar

Hepsi `taniklar.veri.csv` içinde, alıntısıyla. "Döngüsel" sözü, tarihi ya da olayı ayetin kendi içeriğinden çıkardığı anlamına gelir.

- **Tekrar ilkesi (5:110):** Bir kıssa yineleniyorsa yeni bir vesile vardır. Sebe' 10-14 için de aynı şeyi söyler.
- **Ankebût 16-27:** İbrâhim'i öldürme planı ile "Rabbime hicret ediyorum" sözünü Kureyş'in Peygamber'i öldürme planına ve hicret hazırlığına bağlar.
- **Enbiyâ dizisi:** Hatice ile Ebû Tâlib'in ölümünden sonraki baskıya bağlar (tahmin).
- **Zuhruf 57:** İbnü'z-Ziba'râ rivayetini sıra çelişkisi yüzünden reddeder.
- **Yûsuf ve Zülkarneyn:** Soruyu Yahudilerin sorduğu rivayetini reddeder, soranların Müslümanlar olduğunu düşünür.
- **Bakara 124-129:** Kıblenin değişmesine bağlar. **Bakara 243:** savaştan çekinen Müslümanlara bağlar.
- **Âl-i İmrân 33-64:** Necran heyetini 2. yılın sonuna, Bedir ile Uhud arasına koyar; fetihten sonraki ahitnameyi ikinci bir geliş sayar.
- **Nisâ 171:** Necran heyeti rivayetini reddeder.
- **Mümtehine 4-6:** Hâtıb'ın mektubuna ve fetih öncesine (8. yıl) bağlar, sıra rivayetlerine uymaz.
- **Tevbe 113-114:** Ebû Tâlib rivayetini zaman uzaklığı yüzünden kabul etmez.
- **Mûsâ:** 7:163-171'i Medenî sayar. Mâide'nin Yahudilerle ilgili bölümlerini Hendek'ten önceye koyar. Hadîd 16'yı fetihten sonraya koyar, bu İbn Mes'ûd'un verdiği erken tarihle çelişir. Kehf 60-82'nin bağını zayıf bulur. Mûsâ'nın çokluğunu Hicaz'daki Yahudi topluluklarıyla açıklar.
- Sure sırası kısmen içeriğe dayanır. Bu yüzden sıralaması bağımsız tarih kanıtı sayılmamalıdır.

## 3.2 aktarım düzeltmeleri

T-kissa-0424, T-kissa-0425 ve T-okuma-0266 için hem CSV hem 02-kissa.txt ve 04-okuma.txt içindeki kaynak işaretleri düzeltildi. Eksik ham metinler yüzünden eski kayit.py yeniden çalıştırılmadı. Eşleşme ve sınırlar [yöntem notunda](../sistem/yontem/inceleme.md).

## Sıradaki adım

Son denetim 26 Aralık, 0 hata: yöntem kolu yeni Nûh tanıkları ekledikçe `kayit.py` yeniden çalıştırılmalı, yoksa "bulunamadı" satırları hata verir.

**`kayit.py` şu an yeniden çalışmıyor.** `02-kissa.txt` cümle numaralarıyla kayıt tutar. Bu numaralar `cikti/ozet/` dosyalarına bağlıdır, o dosyalar da depoda yok. Varsayılan sınırla yeniden üretilince numaralar tutmuyor (`KeyError: 12`, satır 117); ilk üretimde kullanılan sınırlar kayıtlı değil. Hiçbir şey yazmadan durur, veri bozulmaz. Yeni kayıt için uzun biçimli bir dosya aç ve yalnız onu ekle: `python3 betik/csv_ekle.py veri/kayit/05-komsu.txt`. Eski satırlara ve numaralara dokunmaz. Yalnız kendi tanıklarının "arandı" satırlarını düzeltir, başka kolun eklediklerini düzeltmez.

1. İstenirse 7:138-162 ile 9:29-35'in kalan sayfalarını bitir. Kalan sayfalar kıssayla doğrudan ilgili görünmüyor.
2. Yeni kayıtları `csv_ekle.py` ile ekle, denetimi çalıştır, bu notu güncelle.
3. Yöntem koluna Derveze'nin bittiğini ve "Derveze'den öne çıkanlar" listesini bildir (henüz bildirilmedi).

## Yeniden kurma

Çalışma dosyaları `veri/calisma/` içindedir (`peygamber-verisi-calisma.tgz` bunun 26 Aralık 08.36 kopyasıdır; `05-komsu.txt` ile `csv_ekle.py` onda yok). Betikler `/home/user/w` yolunu bekler: içeriği oraya aç, ya da betiklerdeki `/home/user/w` yolunu değiştir. Betikler `/mnt/project-files` altına yazar; depoda çalışırken bu yolu da depo klasörüne çevir.

Tefsir metinleri büyük ve telifli oldukları için konmadı. Yeniden indirmek için:

    cd /home/user/w && mkdir -p tefsir duz cikti
    cp betik/kitaplar_ana.txt betik/kitaplar.txt # indirilecek kitapların listesi
    bash betik/indir.sh                          # 24 tefsir, GitHub'daki spa5k/tafsir_api'den
    python3 betik/derle.py                       # duz/ klasörünü üretir
    mkdir -p derveze_ham && python3 betik/dz_indir.py 2 4960      # Derveze, yaklaşık 1,5 saat; inen sayfaları atlar
    python3 -I betik/dz_ayikla.py                # sayfaları ayet bölümlerine ayırır

Yeni ortamın ağ izinlerinde `shamela.ws` açık olmalıdır.

## Çalışma biçimi

    python3 betik/dz_kapsam.py musa              # hangi bölüm okundu, hangisi kaldı
    python3 -I betik/dz_oku.py 40:23             # bölümü okur (sure:başlangıç ayeti)
    python3 betik/pas.py 040-023-046-musa        # parçanın eldeki tanıkları
    python3 betik/ekle.py                        # satırları standart girdiden alır, kayıt dosyasına ekler
    python3 betik/kayit.py                       # CSV'leri üretir, alıntıları kaynakta arar
    python3 betik/yaz_pasaj.py
    cd /tmp && python3 /mnt/project-files/sistem/araclar/sistem.py denetle

Kayıt satırları:

- `T|parça|katman|KIT|sure:ayet|soz_kimin|kok|yön|Arapça alıntı|Türkçe|not` (katman: metin, tarih, kosul, sebep, bag, yenilik; yön: destekler, karsi-cikar, farkli-gorus, bilgi-verir)
- `A|parça|KIT|katman|bulunamadi|not`
- `O|KIT sure bölümün-ilk-ayeti`: yalnız baştan sona okunan bölüm için yazılır.
- Alıntı harekesiz yazılır ve metinde aynen bulunmalıdır. "ALINTI YOK" uyarısı çıkarsa alıntı ya da ayet düzeltilir.
- Sure girişi `sure:0`, mukaddime `0:0` diye gösterilir.
- Bölüm sınırları değişirse `cikti/bul_onbellek.json` içindeki `DZ|` kayıtları silinip `kayit.py` yeniden çalıştırılır.

## Kurallar

- Var olan T-kissa, T-okuma, T-tarih ve R-kissa numaralarının anlamı değişmez; yeni satır yalnız sona eklenir. Yöntem kolu bu numaralara bağ verdi.
- Tarihi ya da olayı ayetin içeriğinden çıkaran her tanığın notu "Döngüsel:" diye başlar.
- Okunmayan bölüm okundu diye işaretlenmez.
