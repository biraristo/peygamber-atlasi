# Atlas 3.7 · Kasas 1–46 ve siyer dizinleri

27 Aralık 2026. MUSA-37 çalışması ana dalın ec1a3df kaydından başladı. Önceki [3.6 devir notu](atlas-36.md) ve [kaynak değerlendirmesi](kaynak-07.md) korunuyor. Nüzûl sıralamalarına, güven kararlarına ve ikinci tur kodlarına dokunulmadı.

## Derste kullanma

Kıssalar bölümünde **Mûsâ · Medyen’den Tûr’a** seçeneği Kasas 23’ü açar. İlk ayet için ilk sahneyi seçin. Suyun izini sürerken 7, 23 ve 40. ayetlerde suyun anlatıdaki işlevini karşılaştırın. **Medyen** düğmesinden haritaya geçin. İşaret bölgeseldir. Kuyunun gerçek konumu, izlenen yol ve kadınların babasının kimliği bu işaretten çıkarılamaz. Tûr’un geleneksel karşılığı aynı sınırlamayla gösterilir. Ders resmi temsilîdir.

- `#ders/28:23` adresi Mûsâ dersini, eski `#ders/18` adresi Yûsuf dersini açar. İki dersin sahne sınırları ayrı CSV dosyalarında tutulur. İlgili ayetleri dersten ayrılmadan açıp okuyabilirsiniz.
- Kasas 1–2 giriş olarak eklendi. Mûsâ pasajı 3–46, Hârûn pasajı 34–35 olarak kaldı. Özgün okuma notları meal değildir. [Kur’an Yolu](https://kuran.diyanet.gov.tr/tefsir/sure/28) karşılaştırmaları için [kaynak listesine](../sistem/ayetler/atiflar.csv) bakın.
- BG-musa-0141, Kasas 7 ve 85’te dönüş vaadi arasında yorum bağı kurar. BG-musa-0142 ve 0143’te belirli bir olayın kıssanın inişine yol açtığı gösterilemedi. Bu ayrım ders ekranındaki dayanak ve karşı görüşlerden izlenebilir.
- 239 farklı ayetin toplam 246 özel notu var. İniş taramasındaki 748 ayet ayrı bir kümedir. Kasas 1–46 bu ikinci dizinde yer almıyor. Rivayet bulunmadığı sonucuna varılamaz.

## Kaynak dizinleri

1. Ayetler → İniş rivayetleri. 748 ayette 1.343 ikincil özet var. [16 aday](../kaynak-taramasi/ayet-inis/OKU.md) ayrıca açıklanır. Sıhhat hükmünün boş olması, metin eşleşmesi veya tekrar sayısı doğruluk güvencesi vermez.
2. Siyer → Ek olaylar. [256 kaydın](../kaynak-taramasi/siyer/yeni-olaylar/OKU.md) 202’si [yer adı eşlemesi](../harita/ek-yerler.csv) üzerinden mevcut harita işaretlerine bağlandı. 54 olayda işaret yok. Bunlar 56 çekirdek olaydan ayrı tutulur. 12 ek olaydaki 13 açık ayet bağlantısı iki yönde okunabilir. Kayıtlar yalnız adı eşleşti diye bir nüzûl sebebine dönüştürülmez.
3. Siyer → Kaynaklar. [424 olay kodu](../kaynak-taramasi/olaylar/OKU.md) için 234 eserden 1.896 kayıt var. 1.890 kısmi okuma ve 6 ikincil aktarım ayrı etiketlenir. 389 kod mevcut 403 siyer dosyasıyla ortaktır. Geri kalanlar doğrudan kaynak dizininden okunur. Kısa örnek cümle olayın resmî adı sayılmaz. 27 Aralık 2026 taramasından sonra toplam 585 olay kodu, 235 eser ve 2.273 kayıttır, bu satırdaki öteki sayılar önceki sürüme aittir.

## Doğrulama ve devir

```bash
python3 devam/devir.py kontrol
python3 harita/derle.py
python3 harita/denetle.py ../Denetim
python3 sistem/araclar/kitap.py ../Ayet_ve_Olay_Atlasi_3_7.epub
```

HTML harita ve tüm araştırma dizinlerini içerir. EPUB iki ders, 6.236 ayet, karşılaştırma bağlantıları ve iniş rivayetlerini içerir. Altı CSV dökümünde ana olaylar, ek olaylar ve kaynak notları ayrı tutulur.

Sonraki iş için Kasas 47–88 aralığını öneriyoruz. 47–51’deki Mûsâ pasajını, 76–82’deki Kārûn sahnesini ve 85. ayetteki dönüş yorumunu ayırın. İniş dizininde 55, 83, 86 ve 88’i kontrol edin. Dersin 46. ayetteki sonunu ve saha testlerini birlikte güncelleyin. İkinci turda 374 bağımsız okuma açık.
