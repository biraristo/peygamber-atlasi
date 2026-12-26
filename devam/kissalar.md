# Devam notu: kıssa verisi (veri kolu)

Son güncelleme: 26 Aralık 2026, 08.15 (UTC). Bu notu okuyan yeni oturum işe buradan devam edebilir.

## Bu kol ne yapar?

Kur'an'daki bütün peygamber kıssalarının ve göndermelerinin tam dökümünü tutar. Her parça için tefsirlerden iniş sebebi, tarih, koşul ve "neden bu kıssa burada" açıklamasını toplar. Bir şey bulunamazsa bunu da açıkça yazar. Bağ ve tarih tablolarını yazmaz, onlar yöntem kolunundur. Site ya da tasarım yapmaz. `vahiy-zaman-cizgisi-proje.md` dosyasını değiştirmez. Bütün içerik Türkçedir. Tablo kuralları: `sistem/sema/sema.md`.

## Bitenler

- 439 parça (93'ü Mûsâ), 24 tefsirden toplanan tanıklar, 139 rivayet ve "arandı, bulunamadı" kayıtları. Dosyalar: `sistem/veri/*.veri.csv`, ek listeler `veri/*.csv`.
- Denetim (26 Aralık 08.05): bu kolun dosyalarında 0 hata.

## Yarım kalan: Derveze'nin tefsiri

İzzet Derveze'nin *et-Tefsîrü'l-hadîs*'i tanık olarak işleniyor (kaynak `derveze-hadis`, kısa kod `DZ`). Açık metin: https://shamela.ws/book/23603 (yaklaşık 4.960 sayfa).

- 178 parçaya 399 tanık yazıldı: T-okuma-0554 ile T-okuma-0952 arası.
- Mûsâ'da 93 parçanın 64'ü bitti. **Kalan 29:** 5:12-13, 5:20-26, 5:41-45, 5:60, 5:66-68, 9:111, 14:5-8, 16:118, 16:124, 18:60-82, 21:48-50, 23:45-49, 32:23-25, 40:23-46, 40:53-55, 41:45, 42:13, 42:51, 43:46-56, 44:17-33, 45:16-17, 46:10, 46:12, 46:29-32, 48:29, 51:38-40, 52:1, 57:16. (5:41-45 iki parçadır.)
- Öbür peygamberlerde 232 parçaya henüz bakılmadı. Okunup da bir şey bulunmayan parça için ayrıca "bulunamadı" satırı yazılmalı.
- Okundu ama kayda geçmedi: mukaddime. Üç bulgu var. (1) S. 146: Mûsâ, Firavun ve İsrâiloğulları kıssalarının öbürlerinden uzun gelmesinin hikmeti, Hicaz'daki büyük Yahudi topluluklarının varlığı ve bu çevreyle sıkı bağı olabilir. (2) S. 162-178: Kıssaları dinleyenler zaten biliyordu; kıssalar hikâye için değil öğüt için geldi. (3) S. 13 ve 19-20: Bütün surelerin doğru iniş sırasını belirlemek mümkün değildir; beş sureyi içeriğine bakarak Mekkî saydı, Medenî sırayı kendi gerekçeleriyle yeniden dizdi.
- Yalnız bir bölümü okunduğu için "bölüm okundu" sayılmayan yer: 7:138-162 (s. 445-463 okundu, 463-516 Tevrat ve İncil üzerine uzun bir ara yazıdır).

## Yöntem kolu için bulgular (Mûsâ bağlarını etkiler)

1. **7:163-171'i Medenî sayar.** 163-170 için rivayet ile içeriği birlikte kullanır, 171 yalnız kendi çıkarımıdır. 007-103-171-musa parçası bu durumda Mekkî ile Medenî ayetleri birlikte taşır. 7:157-158'i ise Mekkî sayar.
2. **"Neden en çok Mûsâ?"** Cevabı: Hicaz'daki Yahudi toplulukları (mukaddime s. 146; 73:15, 87:18, 7:163).
3. **2:49:** Aynı kıssa Mekke'de Araplara örnek, Medine'de Yahudilere kınamadır.
4. **Açık "neden Mûsâ" cevapları:** 4:153 (gökten kitap isteği ataların isteğine bağlanır), 61:5 (savaş sözünü tutmayanlar, Ahzâb 69 ile eş sayılır), 28:76 (Mekkelilerin geçim kaygısı), 2:108, 2:211, 11:96-99 (önderlerin peşinden giden halk), 27:14 (bile bile inkâr).
5. **Karşı açıklama, 28:3-46:** Surenin doğrudan kıssayla başlamasını birinin Mûsâ'nın gençliğini sormasına bağlar; kıssanın kendisi için anlatılmış olabileceğini de söyler. Rivayeti yoktur, döngüseldir.
6. **Medenî rivayetlerini içeriğe bakarak geri çevirdiği ayetler:** 6:91, 10:94-96, 11:17, 19:58, 26:197. Hepsi döngüsel diye işaretlendi.
7. **Bazı sebep rivayetlerini metne uymaz bulur:** 2:108, 3:84, 3:187, 6:91, 7:157, 28:47, 53:33.
8. Sure sırası kısmen içeriğe dayanır; bu yüzden onun sıralaması ve dönem yargıları bağımsız tarih kanıtı sayılmamalıdır.

## Sıradaki adım

1. Kalan sayfaları indir, 29 Mûsâ parçasını bitir.
2. Mukaddimeyi kaydet.
3. Öbür peygamberleri oku.
4. Betikleri çalıştır, denetle, bu notu güncelle.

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
