# Devam notu

26 Aralık 2026. Çalışma önceki Claude hesabında haftalık kota dolduğu için burada bırakıldı. O hesaptaki sohbetler bu depodan görünmez; bilinmesi gereken her şey bu dosyada ve `devam/` klasöründedir. Kota dolana kadar iş kolları çalışmayı sürdürdü. Bu dosya ile `devam/` altındaki bir not çelişirse `devam/` altındaki daha günceldir.

## Kısaca durum

| İş kolu | Durum | Ayrıntı |
|---|---|---|
| Sıralamalar | Bitti. 60 liste, sekiz soy | `devam/siralamalar.md`, `siralama/rapor.md` |
| Kıssa verisi | 439 bölümün hepsi listede, 3.009 tanık. Derveze'nin tefsiri neredeyse bitti, 25 parçanın kaydı eksik | `devam/kissalar.md` |
| Yöntem ve bağlar | Mûsâ (93 bölüm, 227 bağ) ve İbrâhim (44 bölüm, 110 bağ) bitti, belgelere işlendi. **Sırada Nûh var** (34 bölüm) | `devam/sistem.md` |
| Yayın taraması | 96 eser ve 46 site kayıtlı, 13 çalışma tam metinden okundu. Ulaşılamayan kitapların yerine geçecek açık tezler bulundu | `devam/yayinlar.md`, `kaynak-taramasi/acik-tezler.md` |
| Uzman kontrolü | Başlamadı. Bir tefsir uzmanı gerekli | |
| Site | Başlamadı. Proje sahibi istemeden başlanmaz | |

## Sıradaki adımlar

1. `python3 sistem/araclar/sistem.py denetle` çalıştır. Son gönderimde `aramalar.veri.csv` 18 hata veriyordu: yeni tanık eklenen satırlarda "bulunamadi" sözü eskimiş. `veri/calisma/betik/kayit.py` yeniden çalışınca düzelir.
2. **Nûh'un 34 bölümünün bağlarını yaz.** Adımlar `devam/sistem.md` içinde, "Bir peygamber için sıra" başlığında. Sonra Yûsuf, Îsâ ve ötekiler, birer birer.
3. Derveze'den kaydı eksik 25 parçayı ve tefsirin mukaddimesini kaydet (`devam/kissalar.md`).
4. `kaynak-taramasi/acik-tezler.md` içindeki tezleri indirip oku, sonra kalan makalelere geç (`devam/yayinlar.md`).
5. Derveze'nin ve yayınların yeni tanıklarını Mûsâ ve İbrâhim bağlarına kat.

### Makalelerden tanık eklerken `kok` sütunu

Bu sütun yalnız üç şey alır:

- Sözü makalenin yazarı kendisi söylüyorsa `kendi`.
- Söz kayıtlı bir tanıktan geliyorsa o tanığın numarası (`T-kissa-…`, `T-okuma-…`, `T-sistem-…`).
- Bir rivayetse rivayetin numarası (`R-kissa-…`, `R-sistem-…`).

Makale bir tefsiri aktarıyorsa önce `taniklar.veri.csv` içinde aynı ayet ve aynı tefsir için kayıt ara. Yoksa `kok` = `kendi`, `soz_kimin` = `adiyla-aktarim` yap, kaynağın adını `not` sütununa taşı. Kök yanlış olursa aynı söz iki bağımsız kanıt gibi sayılır.

## Şu ana kadarki ana sonuçlar

- **Kime söylendiği çoğu zaman bulunuyor.** Mûsâ'nın 93 bölümünün hepsinde en az bir muhatap var.
- **Hangi olay üzerine söylendiği Mekke'de çoğunlukla bulunamıyor.** Mûsâ'da Mekke için 27 iddiadan 2'si, Medine için 47 iddiadan 32'si ayakta kaldı. İbrâhim'de Mekke için 6 iddianın hiçbiri, Medine için 24 iddiadan 13'ü ayakta kaldı. Mekke surelerine tek bir yıl verilemiyor.
- **Mûsâ Medine'de kendi topluluğuyla daha çok anlatılıyor,** ama öteki peygamberlerde de aynı kayma var.
- **"İlk işaret edilen peygamber Yûnus'tur" sonucunu** yalnız rivayet listeleri veriyor.

## Kitap arayışı

Proje sahibi Derveze'nin *Kur'an'a Göre Hz. Muhammed'in Hayatı* kitabını özellikle sordu. İnternetteki taramalar kişisel yüklemeler olduğu için okunmadı. Kitaplar onda yok, satın da alamıyor; yasal açık kopyalarını Claude arayacak. Tam liste: `kaynak-taramasi/temin-listesi.md`.

## Yeni ortamda gerekebilecek ayarlar

Metin indirmek için ağ izni gereken siteler: `shamela.ws` (Derveze'nin tefsiri), `archive.org` (ve `ia601807.us.archive.org` gibi sunucuları), `dergipark.org.tr`, `www.acarindex.com`, `gcris.pau.edu.tr`, `api.crossref.org`. Açık tezler için ayrıca: `dspace.ankara.edu.tr`, `openaccess.marmara.edu.tr`, `acikerisim.fsm.edu.tr`, `openaccess.29mayis.edu.tr`. Yalnız eldeki kayıtlarla çalışılacaksa gerekmez.

İndirilen tefsir ve makale metinleri depoda yok. Nasıl yeniden indirileceği `devam/` altındaki notlarda yazılı.
