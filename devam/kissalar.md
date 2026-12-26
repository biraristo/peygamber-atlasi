# Devam notu: kıssa verisi (veri kolu)

Son güncelleme: 26 Aralık 2026, 08.35 (UTC). Bu notu okuyan yeni oturum işe buradan devam edebilir.

## Bu kol ne yapar?

Kur'an'daki bütün peygamber kıssalarının ve göndermelerinin tam dökümünü tutar. Her parça için tefsirlerden iniş sebebi, tarih, koşul ve "neden bu kıssa burada" açıklamasını toplar. Bir şey bulunamazsa bunu da açıkça yazar. Bağ ve tarih tablolarını yazmaz, onlar yöntem kolunundur. Site ya da tasarım yapmaz. `vahiy-zaman-cizgisi-proje.md` dosyasını değiştirmez. Bütün içerik Türkçedir. Tablo kuralları: `sistem/sema/sema.md`. Yöntem kolu T ve R numaralarına bağ verdi: var olan numaraların anlamı değişmez, kayıt dosyalarının yalnız sonuna satır eklenir.

## Bitenler

- 439 parça, 3.009 tanık, 139 rivayet, 6.962 "arandı" kaydı. Dosyalar: `sistem/veri/*.veri.csv`, ek listeler `veri/*.csv`.
- **Derveze'nin tefsiri** (*et-Tefsîrü'l-hadîs*, kaynak `derveze-hadis`, kısa kod `DZ`): kıssa geçen bölümler okundu ve işlendi. Mûsâ'nın 93 parçasının 93'ü, öbür peygamberlerin de neredeyse tümü bitti. İki istisna aşağıda.
- 23 rivayetin sahihlik hükmü Mevsûa'nın dipnotlarından tamamlandı. Rivayet hükümleri: 30 sahih, 8 hasen, 16 zayıf, 19 ihtilaflı, 66 hüküm bulunamadı.

## Yarım kalan

1. **Baştan sona okunmayan iki Derveze bölümü:** 7:138-162 (s. 464-517, Tevrat ile İncil üzerine uzun ara yazı) ve 9:29-35 (s. 403-415, cizye hükümleri). Kıssayla ilgili kısımları okundu, ama bu yüzden "bölüm okundu" işareti taşımazlar.
2. **Derveze'den kaydı olmayan 25 parça** (bölümleri okundu, satırı yazılmadı): 2:87 Îsâ, 4:54 İbrâhim, 4:156 Îsâ, 6:84-90'daki 14 peygamber, 6:155 Îsâ, 7:111 Hârûn, 14:39 İshak, 21:71-73 (Lût, İshak, Yakub), 29:31 İbrâhim. Bağ yoksa "bulunamadı" satırı yazılmalı.
3. **Mukaddimenin üç bulgusu kayda geçmedi:** (a) S. 146: Mûsâ ve İsrâiloğulları kıssalarının uzunluğunun hikmeti Hicaz'daki büyük Yahudi toplulukları olabilir. (b) S. 162-178: Kıssaları dinleyenler zaten biliyordu, kıssalar öğüt için geldi. (c) S. 13, 19-20: Bütün surelerin doğru iniş sırasını belirlemek mümkün değildir.
4. **206 komşu rivayet okunmadı:** kıssaların 2 ayet öncesi ile 3 ayet sonrasında Mevsûa'nın iniş rivayeti verdiği yerler. Liste: `veri/calisma/veri/komsu_nuzul_206.txt`. Bir ayet için okuma: `python3 betik/mvnuz.py "2 76 Arapça-anahtar"`.
5. **İsteğe bağlı:** Süyûtî, *el-İtkān* 6/2336'da İbn İshak ile Muhammed b. Ebû Muhammed yolunu bütünüyle "iyi yol, isnadı hasen" sayar (Mevsûa dipnotları: 2:99, 2:100, 5:18, 5:19, 9:74). Bu yoldan gelen yaklaşık dokuz rivayetin `hukmu_veren` alanına eklenebilir. Bu bilgi yöntem kolundan geldi, burada doğrulanmadı.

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

## Sıradaki adım

1. 25 parçanın satırlarını yaz, mukaddimeyi kaydet.
2. Kalan iki bölümü bitir.
3. 206 komşu rivayeti oku, ilgili olanları kaydet.
4. `cikti/bul_onbellek.json` içindeki `DZ|` anahtarlarını yalnız bölüm sınırları değişirse sil. `kayit.py`, `yaz_pasaj.py`, `durum.py` ve denetimi çalıştır, bu notu güncelle, yöntem koluna haber ver.

## Yeniden kurma

Çalışma dosyaları `veri/calisma/` içindedir (aynısı `peygamber-verisi-calisma.tgz`). Betikler `/home/user/w` yolunu bekler: içeriği oraya aç, ya da betiklerdeki `/home/user/w` yolunu değiştir. Betikler `/mnt/project-files` altına yazar; depoda çalışırken bu yolu da depo klasörüne çevir.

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
- Sure girişi `sure:0`, mukaddime `0:0` diye gösterilir (mukaddime henüz denenmedi).
- Bölüm sınırları değişirse `cikti/bul_onbellek.json` içindeki `DZ|` kayıtları silinip `kayit.py` yeniden çalıştırılır.

## Kurallar

- Var olan T-kissa, T-okuma, T-tarih ve R-kissa numaralarının anlamı değişmez; yeni satır yalnız sona eklenir. Yöntem kolu bu numaralara bağ verdi.
- Tarihi ya da olayı ayetin içeriğinden çıkaran her tanığın notu "Döngüsel:" diye başlar.
- Okunmayan bölüm okundu diye işaretlenmez.
