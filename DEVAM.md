# Devam notu

26 Aralık 2026. Çalışma önceki Claude hesabında haftalık kota dolduğu için burada bırakıldı. O hesaptaki sohbetler bu depodan görünmez; bilinmesi gereken her şey bu dosyada ve `devam/` klasöründedir. Kota dolana kadar iş kolları çalışmayı sürdürdü. Bu dosya ile `devam/` altındaki bir not çelişirse `devam/` altındaki daha günceldir.

## Kısaca durum

| İş kolu | Durum | Ayrıntı |
|---|---|---|
| Sıralamalar | Bitti. 60 liste, sekiz soy | `devam/siralamalar.md`, `siralama/rapor.md` |
| Kıssa verisi | 439 bölümün hepsi listede, 3.009 tanık. Derveze'nin tefsiri işlendi. 206 komşu rivayet okunmadı | `devam/kissalar.md` |
| Yöntem ve bağlar | **İlk tur bitti.** 439 bölümün hepsi sınandı, 1.085 bağ yazıldı ve bütün peygamberler yan yana karşılaştırıldı. Sırada ikinci tur ve uzman kontrolü var | `devam/sistem.md` |
| Yayın taraması | 113 eser, 46 site ve 253 iddia kayıtlı. Berlin'deki Corpus Coranicum'un iniş sırasına göre yorumu okunuyor, 15 sure kaldı | `devam/yayinlar.md`, `kaynak-taramasi/acik-tezler.md` |
| Uzman kontrolü | Başlamadı. Bir tefsir uzmanı gerekli | |
| Site | Başlamadı. Proje sahibi istemeden başlanmaz | |

## Sıradaki adımlar

1. `python3 sistem/araclar/sistem.py denetle` çalıştır. Bu not yazılırken 0 hata vardı.
2. **Önceki araştırmaların sonuçlarını** her peygamberde önce topla, sonra bizim sınamamızla karşılaştır. Tablo proje dosyasının 8. bölümünde.
3. **Bağları güçlendir:** birleşen kolların yeni tanıklarını ekle, sonra ikinci kodlama turunu yap. Liste `devam/sistem.md` içinde.
4. Corpus Coranicum'un kalan surelerini oku, sonra `kaynak-taramasi/acik-tezler.md` içindeki tezlere geç. Tam sıra `devam/yayinlar.md` içinde.
5. 206 komşu rivayeti oku (`devam/kissalar.md`).
6. Derveze'nin, yayınların ve Corpus Coranicum'un yeni açıklamalarını Mûsâ, İbrâhim ve Nûh bağlarına kat.

### Makalelerden tanık eklerken `kok` sütunu

Bu sütun yalnız üç şey alır:

- Sözü makalenin yazarı kendisi söylüyorsa `kendi`.
- Söz kayıtlı bir tanıktan geliyorsa o tanığın numarası (`T-kissa-…`, `T-okuma-…`, `T-sistem-…`).
- Bir rivayetse rivayetin numarası (`R-kissa-…`, `R-sistem-…`).

Makale bir tefsiri aktarıyorsa önce `taniklar.veri.csv` içinde aynı ayet ve aynı tefsir için kayıt ara. Yoksa `kok` = `kendi`, `soz_kimin` = `adiyla-aktarim` yap, kaynağın adını `not` sütununa taşı. Kök yanlış olursa aynı söz iki bağımsız kanıt gibi sayılır.

## Şu ana kadarki ana sonuçlar

- **Kime söylendiği çoğu zaman bulunuyor.** Mûsâ'nın 93 bölümünün hepsinde en az bir muhatap var.
- **Hangi olay üzerine söylendiği Mekke'de çoğunlukla bulunamıyor.** Mûsâ'da Mekke için 27 iddiadan 2'si, Medine için 47 iddiadan 32'si ayakta kaldı. İbrâhim'de Mekke için 6 iddianın hiçbiri, Medine için 24 iddiadan 13'ü ayakta kaldı. Nûh'ta toplam 23 iddiadan 6'sı ayakta kaldı. Mekke surelerine tek bir yıl verilemiyor.
- **Mûsâ Medine'de kendi topluluğuyla daha çok anlatılıyor,** ama öteki peygamberlerde de aynı kayma var.
- **Nûh'ta dikkat çeken bulgu:** "İnananları kovacak değilim" sözü (Hûd 27-31, Şuarâ 111-115), Kureyş önderlerinin yoksul müminleri kovma isteğine karşılık geliyor. Güven orta, yıl vermiyor.
- **Yûsuf suresi için sekiz ayrı açıklama sınandı, ikisi ayakta kaldı.** Müslümanların kıssa istemesi üzerine inmesi (orta) ve Peygamber'in kendi akrabasından düşmanlık görmesi (düşük). Boykot, Hüzün Yılı ve hicret planı gösterilemedi, çünkü üçünde de yıl için bağımsız kanıt yok.
- **Âdem kıssası her surede başka bir yönüyle anlatılıyor.** Sâd'da büyüklenen Kureyş önderlerine, A'râf'ta Kâbe'yi çıplak tavaf edenlere, Kehf'te yoksulları küçümseyenlere, Tâhâ'da Peygamber'in kendisine.
- **Lût'ta uyarı somuttur:** Kureyş kervanları o yıkıntıların yanından geçiyordu (Sâffât 137-138). Kovma tehdidi ise bir yıla bağlanamadı.
- **Sâlih, Hûd ve Şuayb Mekkelilerin tanıdığı yurtların elçileridir.** Semûd'un devesi, "Safâ'yı altın yap" diyenlere cevap olarak anılır (İsrâ 59, orta). Şuayb'ın kavmi gibi Kureyş de gelenleri elçiden uzak tutuyordu (A'râf 86, orta).
- **Kıssaların işi şehirle birlikte değişiyor.** Örtüşen bölümler birleşince 272 ayrı yer kalıyor. Mekke'de bunların %89'u karşı çıkanlara, %61'i Peygamber'e dönüyor; Medine'de %69'u Kitap ehline, %45'i müminlere.
- **Mekke'de 111 dönem ve olay iddiasının 20'si, Medine'de 103'ün 62'si ayakta kaldı.** Hüzün Yılı, öldürme planı ve hicret hiçbir kıssa için sağlam biçimde gösterilemedi; hicretle ilgili tek ayakta kalan bağ düşük güvenli.
- **Yoksul inananların küçümsenmesi** Mekke'nin en çok yinelenen koşulu: Nûh, Âdem ve Sâlih'te dört ayrı yer.
- **"İlk işaret edilen peygamber Yûnus'tur" sonucunu** yalnız rivayet listeleri veriyor.

## Kitap arayışı

Proje sahibi Derveze'nin *Kur'an'a Göre Hz. Muhammed'in Hayatı* kitabını özellikle sordu. İnternetteki taramalar kişisel yüklemeler olduğu için okunmadı. Kitaplar onda yok, satın da alamıyor; yasal açık kopyalarını Claude arayacak. Tam liste: `kaynak-taramasi/temin-listesi.md`.

## Yeni ortamda gerekebilecek ayarlar

Metin indirmek için ağ izni gereken siteler: `shamela.ws` (Derveze'nin tefsiri), `archive.org` (ve `ia601807.us.archive.org` gibi sunucuları), `dergipark.org.tr`, `www.acarindex.com`, `gcris.pau.edu.tr`, `api.crossref.org`. Açık tezler için ayrıca: `dspace.ankara.edu.tr`, `openaccess.marmara.edu.tr`, `acikerisim.fsm.edu.tr`, `openaccess.29mayis.edu.tr`. Dünya dillerindeki yayınlar için gereken uzun liste `devam/yayinlar.md` içinde. Yalnız eldeki kayıtlarla çalışılacaksa gerekmez.

İndirilen tefsir ve makale metinleri depoda yok. Tek istisna `kaynak-taramasi/corpus-coranicum/`: Corpus Coranicum'un sure yorumları. Lisansı CC BY-SA 4.0, `OKU.md` içindeki kaynak notu dosyalarla birlikte kalmalı. Nasıl yeniden indirileceği `devam/` altındaki notlarda yazılı.
