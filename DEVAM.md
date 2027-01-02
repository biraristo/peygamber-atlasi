# Devam notu

## Güncel durum · 2 Ocak 2027

Şu an çalışan iş yok. Yeni iş proje sahibinin isteğiyle başlar. Kurallar: [KURALLAR.md](KURALLAR.md). Kararların nedeni: [karar geçmişi](devam/karar-gecmisi.md).

| İş | Nerede kaldı? | Sıradaki adım |
|---|---|---|
| Mûsâ makalesi | Antik Mısır bölümü yazıldı ve denetlendi. Çevre halklar yazılıyor, denetlenmedi. 9 bölümün yalnız kısa ilk metni var, 12 bölüm yazılmadı | Mezopotamya kısmını bitir, bölümü denetle, sonra 1. bölüm |
| Hızır makalesi | Yazıldı | 908 modern alıntının kontrolü, 97 eksik sayfa numarası |
| Siyer makaleleri | 948 başlık yazıldı; 30 Aralık sayımında 696'sı ayrı gözle denetlenmişti | 252 denetim, 357 derinlik kontrolü |
| Kıssa bağları (bu depo) | 439 bölüm değerlendirildi, 105'inde ikinci kontrol yapıldı | Uzman kontrolü |
| Öteki peygamberler | 27 kişi için genel hasat hazır | Her biri için ayrıntılı hasat, sonra makale |

Makaleler, eserler ve hasat veritabanları büyüklükleri, telif durumu ve yayımlanmamış olmaları nedeniyle bu depoda değil, proje sahibinin bilgisayarındadır.

---

Buradan sonrası 27 Aralık 2026'ya kadarki kayıttır.

## Claude ve ChatGPT için güncel devir

<!-- atlas-devir -->
- Sıra = 25
- Durum = açık
- Yazan = Claude
- İş = SESLENIS-01
- Son kayıt = Bütün 439 bölümde ayetin doğrudan seslendiği kişi kontrol edildi, 19 bölüme Peygamber muhatap olarak eklendi. Tam ikinci kontrol 105, yalnız dar kontrol 334 bölüm.
- Sıradaki adım = Bir tefsir uzmanına önce müminlere ilişkin bağları ile dönem ve olay bağlarını göster. Bölümleri baştan yargılama.
- Dayanak = devam/ikinci-tur-02.md
<!-- atlas-devir -->

[Devir kuralı](devam/ortak-calisma.md) · [Güncel tarama](devam/arastirma-denetimi.md) · [Güven geçmişi](devam/guven-gecmisi.csv)

[Mâide incelemesi](devam/maide-05.md) ve [ayet dizini](devam/ayet-atlasi.md) bu çalışma dalında birleştirildi. [30 atfın incelemesi](devam/nispet-34.md) ve [3.4 kullanım notu](devam/atlas-34.md) eklendi.

Güncel durum [3.7 kullanım ve devir notunda](devam/atlas-37.md). Kaynakların güncel değerlendirmesi [KAYNAK-07](devam/kaynak-07.md) dosyasında. Eski özetlerdeki sayılar ilgili sürümü anlatır.

## Önceki oturumun özeti

26 Aralık 2026. Aşağıdaki özet önceki sürüme aittir. Ayrıntılar her iş kolunun notundadır.

## Kısaca durum

| İş kolu | Durum | Ayrıntı |
|---|---|---|
| Sıralamalar | Bitti. 60 liste, sekiz soy | `devam/siralamalar.md`, `siralama/rapor.md` |
| Kıssa verisi | 439 bölümün hepsi listede, bütün kollarda 3.696 tanık. Derveze'nin tefsiri ve 206 komşu rivayet işlendi | `devam/kissalar.md` |
| Yöntem ve bağlar | **İlk tur bitti, tam ikinci tur 105 bölümde, dar sesleniş kontrolü 439 bölümde yapıldı.** 439 bölümün hepsi sınandı, 1.226 bağ yazıldı. Sırada uzman kontrolü var | `devam/sistem.md` |
| Yayın taraması | Corpus Coranicum'un kalan sureleri okundu, bütün peygamberler için klasik ve modern görüşler karşılaştırıldı. Güncel sayılar ve açılamayan eserler notta | `devam/yayinlar.md`, `kaynak-taramasi/yayinlardan-sonuclar.md` |
| Önceki dinlerin arka planı | İlk tarama bitti. 436 kayıt, 114 surenin hepsinde. Açılamayan 107 metin ve görülmeyen ayetler sırada | `devam/arka-plan.md`, `sistem/arka-plan/OKU.md` |
| Uzman kontrolü | Başlamadı. Bir tefsir uzmanı gerekli | |
| Site | Proje sahibinin isteğiyle kuruldu. `main` her güncellendiğinde Cloudflare yeniden yayınlar. Arayüzü Claude yazar | `site/README.md` |

## Sıradaki adımlar

1. `python3 sistem/araclar/sistem.py denetle` çalıştır. Bu not yazılırken 0 hata vardı.
2. **Önceki araştırmaların sonuçlarını** her peygamberde önce topla, sonra bizim sınamamızla karşılaştır. Tablo proje dosyasının 8. bölümünde.
3. **Bağları güçlendir:** birleşen kolların tanıkları eklendi, ikinci tur 105 bölümde yapıldı. Son parti ve kalan 334 bölüm için öneri [ikinci tur notunda](devam/ikinci-tur-02.md).
4. `kaynak-taramasi/acik-tezler.md` içindeki tezleri oku. Tam sıra `devam/yayinlar.md` içinde.
5. Müminler ile dönem ve olay bağlarını bir tefsir uzmanına göster; ikinci turda en oynak çıkan iki başlık bunlar.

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
- **Kıssaların işi şehirle birlikte değişiyor.** Örtüşen bölümler birleşince 272 ayrı yer kalıyor. Mekke'de bunların %93'ü karşı çıkanlara, %69'u Peygamber'e, %32'si müminlere dönüyor; Medine'de %69'u Kitap ehline, %47'si müminlere.
- **Mekke'de 116 dönem ve olay iddiasının 19'u, Medine'de 103'ün 62'si ayakta kaldı.** Hüzün Yılı, öldürme planı ve hicret hiçbir kıssa için sağlam biçimde gösterilemedi; hicretle ilgili tek ayakta kalan bağ düşük güvenli.
- **Yoksul inananların küçümsenmesi** Mekke'nin en çok yinelenen koşulu: Nûh, Âdem ve Sâlih'te dört ayrı yer.
- **"İlk işaret edilen peygamber Yûnus'tur" sonucunu** yalnız rivayet listeleri veriyor.

## Siyer ve tarih eserleri

`kaynak-taramasi/siyer/` klasöründe 403 olay için 61 eserden kısmen okunmuş 2.916 söz var. Eserlerin ayrıldığı yerler ve ayet bağlarının bu eserlerdeki karşılığı da orada. Nasıl okunacağı `OKU.md` içinde. Kayıtlar `sistem/veri/` tablolarına aktarılmadı.

## Ayetlerin iniş sebepleri

`kaynak-taramasi/ayet-inis/` klasöründe, siyer olaylarına bağlanmamış 748 ayet için 1.343 kısa rivayet notu var. Her notta ilk söyleyen, kitap, yer ve varsa hadis hükmü yazılı. Kapsamı ve denetimi `OKU.md` içinde. Sitede ayet sayfalarında gösteriliyor.

## Kitap arayışı

Proje sahibi Derveze'nin *Kur'an'a Göre Hz. Muhammed'in Hayatı* kitabını özellikle sordu. İnternetteki taramalar kişisel yüklemeler olduğu için okunmadı. Kitaplar onda yok, satın da alamıyor; yasal açık kopyalarını Claude arayacak. Tam liste: `kaynak-taramasi/temin-listesi.md`.

## Yeni ortamda gerekebilecek ayarlar

Metin indirmek için ağ izni gereken siteler: `shamela.ws` (Derveze'nin tefsiri), `archive.org` (ve `ia601807.us.archive.org` gibi sunucuları), `dergipark.org.tr`, `www.acarindex.com`, `gcris.pau.edu.tr`, `api.crossref.org`. Açık tezler için ayrıca: `dspace.ankara.edu.tr`, `openaccess.marmara.edu.tr`, `acikerisim.fsm.edu.tr`, `openaccess.29mayis.edu.tr`. Dünya dillerindeki yayınlar için gereken uzun liste `devam/yayinlar.md` içinde. Yalnız eldeki kayıtlarla çalışılacaksa gerekmez.

İndirilen tefsir ve makale metinleri depoda yok. Tek istisna `kaynak-taramasi/corpus-coranicum/`: Corpus Coranicum'un sure yorumları. Lisansı CC BY-SA 4.0, `OKU.md` içindeki kaynak notu dosyalarla birlikte kalmalı. Nasıl yeniden indirileceği `devam/` altındaki notlarda yazılı.
