# Ayet ve olay atlası · 3.3

26 Aralık 2026. 114 sûre ve 6.236 ayet adresinin tamamı denetlendi. Bu sürümde 63 ayet için 69 ayrı okuma fişi var. 6.173 ayette henüz bu tür fiş yok. Önceki kıssa araştırması ve bu yeni okuma birbirinden farklıdır. Hiçbir sayı uzman incelemesi anlamına gelmez.

## İlk örnek

[İsrâ 59 görseli](../sistem/ayetler/gorsel/Kissa_ve_Siyer.png) ve [Mâide 41–50](maide-05.md). Şuarâ 155–157’de su paylaşımı, uyarı ve devenin öldürülmesi anlatılır. İsrâ 59 olayı bütün ayrıntılarıyla tekrarlamaz. Önceki toplulukların işaretleri reddettiği açıklanırken Semûd ve deve anılır. Safâ isteği Taberî’nin İbn Abbas’tan naklettiği haberde gelir. M-126-1 aynı habere bir erişim daha sağlar. Bağımsız tanık sayılmaz. Derveze’nin itirazı korunur. BG-salih-0019 orta güvenle ayakta, BG-salih-0020 gösterilemedi. İkisi de tek yıl belirlemez.

Şems 1–15’in her ayetine fiş yazıldı. Yemin, sonuç ve geçmiş topluluk anlatısı ayrıldı. Burûc 17’de Atâ, 18’de İbn Abbas nispeti var. Vâhidî, el-Basît XXIII, 397’deki 7 ve 8. dipnotlarda kaynak bulunamadığı belirtiliyor. Kayıt doğrulandı, isnat hâlâ açık. Âl-i İmrân 46, Meryem 29–33 ve Mâide 110’da duyuru, sahne ve hatırlatma ayrıldı. İlk tur motifleri değişmedi.

## Çalıştırma

Python 3.10 veya sonrası yeterli. Paket kurmak veya ağa bağlanmak gerekmiyor.

```bash
python3 sistem/araclar/ayet.py rapor
python3 sistem/araclar/ayet.py 17:59 --iz
python3 sistem/araclar/ayet.py O-safa-istegi
python3 sistem/araclar/ayet.py kalan
python3 sistem/araclar/ayet.py aktar ../Veri
python3 sistem/araclar/kitap.py ../Atlas.epub
python3 devam/devir.py kontrol
```

## Katmanlar

- Ayet metni depodaki veri/calisma/metin/simple.json dosyasından aynen gelir. Sûre başına adresler sureler tablosuyla karşılaştırılır. Harici basılı mushafla kelime kelime karşılaştırma yapılmadı.
- 439 kıssa pasajı, 1.204 bağ, 3.696 tanık ve 227 eski rivayet korunur. Bir pasaj kaydı o aralıkta aranabilir. Sadece belli bir ayeti hedefliyorsa sınır daraltılır. 205 olay iddiasının 171’inde bir siyer kimliği var. Diğerlerini otomatik eşleştirme. 56 siyer kaydının sekizine bu kimlikle bağlı kıssa iddiası yok.
- 110 takvim aralığı 72 farklı olay kimliğine bağlı. Bunlar 56 siyer kaydından ayrı bir listedir. A ve R, olay_aktar.py içindeki sınıflardır. A metin ilişkilendirmesi, R en az dört tefsir koşuluyla içe aktarılmış kayıttır. Dört nakil tek kökten gelebilir. Kilitli tarihlere dokunulmadı. 107 ayrı dönem önerisi itirazlarıyla aktarılır.
- [Ayet fişlerinde](../sistem/ayetler/okuma.csv) tür, inceleme, dayanak ve sınır ayrı yazılır. “Açık atıf” anlatının ayeti anmasıdır. Tarihsel kesinlik, isnat veya yorumun doğruluğu için ayrıca çalışılır.
- [Esbâb derlemesi](https://github.com/mostafaahmed97/asbab-al-nuzul-dataset/tree/8657704d68fcd9043c8fbf1b7206962e925fd15b), İbrâhim Muhammed el-Ali’nin çalışmasına dayandırılmıştır. MIT bildirimi sistem/ayetler/MIT.txt. 200 gruptaki 303 girdinin tamamına ayrı Türkçe başlık verildi. Bunlar konu dizinidir. Kısa paralel atıflar, bildirilen benzerlikler ve tekrarlar ayrı tarihsel olay sayılmaz. M-126-1, all.json sırasıyla 126. grubun birinci anlatısıdır. 280 ayrı ayete erişilir. Tüm metinlerin tahrici, çevirisi, baskı karşılaştırması yapılmadı.
- [Özgün adresler](../sistem/ayetler/derleme.csv) ile [başlıklar](../sistem/ayetler/basliklar.csv) parça özetinden eşlenir. 12 girdide erişim adresleri gerekçeyle değişir. 6:161 → 160, 9:109 → 108, 49:18 → 17 ve 93:5 → 4 metin karşılaştırmasına dayanır. Alak 20 geçersizdir. Kesintili adresler aralık gibi doldurulmaz. Başka yanlış numaralar bulunabilir.
- [Quranpedia](https://quranpedia.net) · OsoulCenter · [25 Aralık 2026 sürümlü arşiv](https://quranpedia.net/dumps?lang=en). O günkü indirme listesindeki tefsir başlıklı 147 dosyanın ve iki esbâb dosyasının tümü tarandı. Bir eserin farklı baskıları dahil. Konu dizininden seçilen tarihî üst başlıklar 73 ayette 85 iz verir. Örneğin 3:121 hem Bedir hem Uhud altında çıkar. Tek başına hüküm kurulmaz.
- Otomatik taramada 579.891 ayrı dosya/cilt/sayfa/metin birleşimi var. 72.516 iz, esbâb dosyalarındaki tüm parçaları ve tefsirlerde seçilen Arapça kalıp veya olay sözcüğü bulunan parçaları içerir. Bir sayfanın birden çok başlığa bağlandığı yerde aynı sayfa yalnız bir kez saklanır. Tek ayet başlıklı 3.434 ayette en az bir nüzûl kalıbı bulundu. İtiraz sözcüğü tek başına bu sayıya girmez. Eşleşme komşu ayete, başka olaya, hatta eleştirilen görüşe ait olabilir. İki sayfaya bölünen bir ifade gözden kaçabilir. Metnin tamamını okumadan tanığa çevirme.
- Projenin önceden kayıtlı 298 kaynağı on dilde. Okuma düzeyleri değişiyor. [Ek bağlantılar](../sistem/ayetler/atiflar.csv). Corpus Coranicum için [atıf ve lisans](../kaynak-taramasi/corpus-coranicum/OKU.md) korunur. Yeni toplu tarama Arapçadır. Bütün dünya literatürünün incelendiği iddia edilmez.

## Yeniden üretim

Hazır dizinler ham kitaplara ihtiyaç duymaz. Denetim amaçlı çıkarım için ham-metin/qp altında her tafsir-book-N.json.gz ve asbab-book-N.json.gz dosyasını N.gz adıyla, topics.json.gz ve topics-index.json.gz dosyalarını topics.gz ve topics-index.gz olarak tut. Ek olarak sabit revizyondaki data/structured/json/all.json dosyasını bu klasöre koy. Dosya SHA-256 değerlerini arsiv.csv ve ek_dosyalar.csv ile karşılaştır. Kaynak sürümü değişirse ayrı klasörde üret ve eski başlıkları tek tek uzlaştır.

```bash
python3 sistem/araclar/tara.py ham-metin/qp ham-metin/yeni
python3 sistem/araclar/konular.py
```

İlk komut dört tabloyu yeni klasörde üretir. İkinci komut konular.csv ve ek_dosyalar.csv dosyalarını yerinde yeniler. Kitapları veya ham alıntıları depoya koyma. Bir izdeki parca değeri, metnin UTF-8 SHA-256 özetinin ilk 16 onaltılık karakteridir. Eski baskı ve katalog sayfalarını ayırır.

## 3.3 devri · 3.4 sürümünde işlendi

Önce Nûh kıssasını işle. Hûd 27–31, Şuarâ 111–115 ve En‘âm 52’yi ayrı fişlere ayır. Sa‘d rivayetinin açıkça hangi ayeti andığını denetle. BG-nuh-0021 ve BG-nuh-0049 için tematik benzerlik ile özel iniş sebebini ayrı yaz. Kalan liste yeni inceleme fişi bulunmayan ayetleri gösterir. Uzman denetimi, rivayet senetleri ve önceki ikinci tur çalışması ayrıca açık.

[Güncel inceleme](nuh-06.md) · [Kaynak denetimi](nispet-34.md) · [Devir](../DEVAM.md)
