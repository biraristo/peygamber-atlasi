# Devam notu

26 Aralık 2026. Çalışma önceki Claude hesabında haftalık kota dolduğu için burada bırakıldı. O hesaptaki sohbetler bu depodan görünmez; bilinmesi gereken her şey bu dosyada ve `devam/` klasöründedir. Kota dolana kadar iş kolları çalışmayı sürdürdü. Bu dosya ile `devam/` altındaki bir not çelişirse `devam/` altındaki daha günceldir.

## Kısaca durum

| İş kolu | Durum | Ayrıntı |
|---|---|---|
| Sıralamalar | Bitti. 60 liste, sekiz soy | `devam/siralamalar.md`, `siralama/rapor.md` |
| Kıssa verisi | 439 bölümün hepsi listede, ilk okuma turu bitti. Derveze'nin tefsirinde Mûsâ'nın 93 bölümünden 64'ü okundu, 29'u kaldı | `devam/kissalar.md` |
| Yöntem ve bağlar | Mûsâ (93 bölüm, 216 bağ) ve İbrâhim (44 bölüm, 110 bağ) yazıldı. İbrâhim'in sonucu belgelere işlenmedi | `devam/sistem.md` |
| Yayın taraması | 96 eser ve 46 site kayıtlı, 13 çalışma tam metinden okundu. Eksik kitapların yasal açık kopyaları aranacak | `devam/yayinlar.md` |
| Uzman kontrolü | Başlamadı. Bir tefsir uzmanı gerekli | |
| Site | Başlamadı. Proje sahibi istemeden başlanmaz | |

## Sıradaki adımlar

1. `python3 sistem/araclar/sistem.py denetle` çalıştır. Bu not yazılırken sonuç 20.417 kayıtta 0 hata, 211 uyarıydı.
2. Tarih aralığı hesabındaki açığın kapandığını doğrula (`devam/sistem.md`, "Yarım kalanlar", 2. madde).
3. İbrâhim'in sonucunu yöntem kitabına ve proje dosyasına işle.
4. Bağları aynı yöntemle sırayla yaz: Nûh, Yûsuf, Îsâ, sonra ötekiler.
5. `kaynak-taramasi/temin-listesi.md` içindeki kitapların yasal açık kopyalarını ara. Derveze'nin tefsirini ve kalan makaleleri okumayı bitir, çıkanı bağlara kat.
6. Richard Bell'in karşı görüşünü tart: uzun Mûsâ kıssalarının bugünkü biçimini Medine'nin ilk yıllarına koyar. Doğruysa Mûsâ'nın Mekke-Medine karşılaştırması zayıflar.

### Makalelerden tanık eklerken `kok` sütunu

Bu sütun yalnız üç şey alır:

- Sözü makalenin yazarı kendisi söylüyorsa `kendi`.
- Söz kayıtlı bir tanıktan geliyorsa o tanığın numarası (`T-kissa-…`, `T-okuma-…`, `T-sistem-…`).
- Bir rivayetse rivayetin numarası (`R-kissa-…`, `R-sistem-…`).

Makale bir tefsiri aktarıyorsa önce `taniklar.veri.csv` içinde aynı ayet ve aynı tefsir için kayıt ara. Yoksa `kok` = `kendi`, `soz_kimin` = `adiyla-aktarim` yap, kaynağın adını `not` sütununa taşı. Kök yanlış olursa aynı söz iki bağımsız kanıt gibi sayılır.

## Şu ana kadarki ana sonuçlar

- **Kime söylendiği çoğu zaman bulunuyor.** Mûsâ'nın 93 bölümünün hepsinde en az bir muhatap var.
- **Hangi olay üzerine söylendiği Mekke'de çoğunlukla bulunamıyor.** Mûsâ'da Mekke için 25 iddiadan 1'i, Medine için 40 iddiadan 24'ü ayakta kaldı. Mekke surelerine tek bir yıl verilemiyor.
- **Mûsâ Medine'de kendi topluluğuyla daha çok anlatılıyor,** ama öteki peygamberlerde de aynı kayma var.
- **"İlk işaret edilen peygamber Yûnus'tur" sonucunu** yalnız rivayet listeleri veriyor.

## Kitap arayışı

Proje sahibi Derveze'nin *Kur'an'a Göre Hz. Muhammed'in Hayatı* kitabını özellikle sordu. İnternetteki taramalar kişisel yüklemeler olduğu için okunmadı. Kitaplar onda yok, satın da alamıyor; yasal açık kopyalarını Claude arayacak. Tam liste: `kaynak-taramasi/temin-listesi.md`.

## Yeni ortamda gerekebilecek ayarlar

Metin indirmek için ağ izni gereken siteler: `shamela.ws` (Derveze'nin tefsiri), `archive.org` (ve `ia601807.us.archive.org` gibi sunucuları), `dergipark.org.tr`, `www.acarindex.com`, `gcris.pau.edu.tr`, `api.crossref.org`. Yalnız eldeki kayıtlarla çalışılacaksa gerekmez.

İndirilen tefsir ve makale metinleri depoda yok. Nasıl yeniden indirileceği `devam/` altındaki notlarda yazılı.
