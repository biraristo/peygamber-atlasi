# Ortak tasarım

Patron `olaylar/001-necran/necran-yolculuk.html` sayfasını beğendi. Her olay bu dilde ve bu ayrıntıda sunulur.

- **Kalfalar HTML yazmaz.** Yalnız `metin.md` ve `taniklar.jsonl` verir. Sayfayı Atlas ortak üreticiyle yapar, bu yüzden bütün modellerin işi aynı görünür.
- **Metin kırpılmaz.** Uzun ayrıntı açılır kenar notuna ya da kaynak odasına gider. Üretici, metindeki her kelimenin sayfada olduğunu denetler.
- **Sıra:** gece göğü (öncesi), harita ve sahneler (olay), şafak (siyere uzanan iz), haşiye sayfası (âyet ortada, notlar çevrede), kaynak odası (kalan bütün modüller ve bütün tanıklar).
- **Olaya uyarlama:** yolculuğu olmayan olayda tek yer yakın çekim gösterilir. Doğrudan ilgili âyet yoksa âyet sayfası uydurulmaz, ortaya olayın ana rivayeti konur.
- **Kaynak numarası:** düz çerçeve aslı ya da çevirisi okundu, kesik çerçeve özet ya da başka kaynaktan. Bu, bilginin kesinlik derecesi değildir.
- **Renk ve yazı:** gece `#171b38`, altın `#ffd166`, kâğıt `#fffdf9`, mürekkep `#1d1a26`. Readex Pro ve Amiri Quran.
- **Yasak:** Hz. Peygamber'in ve sahâbenin tasviri.
- **Deneme:** 1280 ve 390 piksel genişlikte taşma, hata, kırık bağlantı ve eksik kelime olmaz. Ekran görüntüsüne gözle bakılır.

## Üretici

`python3 sablon/tasarim/uret.py olaylar/<no>-<ad>` sayfayı üretir. `metin.md`, `taniklar.jsonl` ve olaya özel ayarları tutan `sayfa.json` dosyasını okur. Ayar dosyasını Atlas yazar. Örnek: `olaylar/001-necran/sayfa.json`. Eski `yolculuk.py` yalnız karşılaştırma için durur.

`sayfa.json` alanları:

- **sekme, cikti, devam:** tarayıcı başlığı, dosya adı, sayfa sonundaki "yol buradan nereye uzanır" cümlesi. **durum:** alt yazı; yazılmazsa "Taslak, bağımsız denetimden geçmedi" çıkar.
- **once, sahneler, sonra:** Modül IV paragraflarını sırayla paylaşır. `adet` birden fazla paragraf alır. Toplam tutmazsa üretici durur ve paragrafları listeler.
- **sahneler:** `yil`, `baslik`, `kisa` (harita altı etiketi), `bak` [boylam, enlem, yükseklik derecesi], `vurgu` (yerler), `yalniz` (öteki yerleri gizle), `ek`. Boş bırakılırsa harita çıkmaz, anlatı düz akar.
- **harita:** `katman` (genel, dunya, bolge, mekke-bolge, mekke-sehir, medine-bolge, medine-sehir; alttan üste), `yerler` {ad: b boylam, e enlem, sol, sessiz}, `yollar` (yer adları, arada isteğe bağlı [boylam, enlem] kavis noktası; sonda çıplak nokta varsa çizgi orada yarım kalır; `kesik: true` kesik çizgi çizer), `tarif`.
- **orta:** ortadaki âyet (`tablo`: bölüm numarası) ya da rivayet (`satirlar`: ar, tr, isteğe bağlı `kim` etiketi; ar ve tr metinde aynen geçmeli), `sol` ve `sag` notları. Yoksa Modül V kaynak odasına "Kur'an ile bağı" olarak girer.
- **kenar:** `once`, `sahneler` ve `sonra` öğelerinde başlık listesi. Metindeki numarasız `> **Başlık.** metin` notlarını o sahnede açılır kenar notu yapar. Yerleşmeyen not kalırsa üretici durur.
- **sema_al:** Modül IV'ün başındaki ilk N paragrafı (şema ve açıklaması) "Kaynaklar yan yana" altına, "Anlatının dalları" olarak taşır.
- Not başlığı olarak numarasız kalın başlık da ("Açık sorular") kullanılabilir. Metindeki "Modül VI" ve "9.1" göndermeleri hedef sayfada varsa kendiliğinden bağlantı olur.
- Not kaynağı olarak numarasız `### Başlık` ve `IX#1` (modülün 1. tablosu) da yazılabilir. `tur: "baslikli"` çok sütunlu tabloda her hücreyi sütun adıyla verir. `**Kenar notu 1.**` biçimi de açılır kenar notu olur.
- **akis, kollar, oda, ornek:** isteğe bağlı elle düzen. Yazılmazsa metindeki şemalar kendiliğinden karta çevrilir.

## Harita kaynağı

`sablon/harita/` dosyaları projenin kendi haritalarıdır (GitHub `dcf961a`). Bölge haritaları: AWS Terrain Tiles (SRTM, GMTED2010, ETOPO1) ve Natural Earth. Mekke ve Medine: Copernicus uydu yüksekliği. Kaynak yazısını üretici her haritalı sayfanın "Olayın geçtiği yerler" bölümüne koyar, silinmez.
