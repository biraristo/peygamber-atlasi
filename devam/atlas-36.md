# Atlas 3.6 · Yûsuf, harita ve araştırma dökümü

27 Aralık 2026. [3.5 harita ve lisans notları](harita-35.md), [atıf denetimi](kaynak-07.md) ve [devir düzeni](ortak-calisma.md) birlikte okunmalı. Kronoloji kilitleri, önceki bağ kararları ve ikinci tur örneklemi korundu.

## Okuma

Kıssalar → Yûsuf · Rüyadan kavuşmaya. Örnek adresler `#ders/18`, `#ders/25`, `#ders/93`. Kan, yırtık ve müjde sahnelerini karşılaştırın. Küçük ekranda açılır listeyle sahne seçilir. Yazdır düğmesi tek ayet dersini verir. Genişletilen kaynak notları da basılabilir. Kıssa ve siyer bölümünden ilgili rivayete, itiraza ve tarih aralığına geçin.

- 111 ayet için ayrı okuma, 12 ders sorusu ve ayetler arası bağlantılar eklendi. Bölümlendirme bir öğretim önerisidir. Yûsuf 1–2 giriş ayetleridir. Araştırma verisindeki 3–111 pasajı değiştirilmedi. Resim temsilîdir. Kuyu ve ev için koordinat uydurulmadı.
- 42, 52 ve 53. ayetlerdeki yorum farklılıkları için [Kur’an Yolu 42](https://kuran.diyanet.gov.tr/tefsir/Y%C3%BBsuf-suresi/1638/42-ayet-tefsiri) ve [52–53](https://kuran.diyanet.gov.tr/tefsir/Y%C3%BBsuf-suresi/1648/52-53-ayet-tefsiri) ile karşılaştırın. Notlar Türkçe meal yerine geçmez. quran-json 3.1.2 Türkçe verisinde 12:81 için 83. ayetin anlamının görülmesi üzerine bu dış veri teslimden çıkarıldı.
- Önceki 78 ayete dört kaynak okuması ve Yûsuf eklendi. 193 farklı ayette toplam 200 not var. Diğer 6.043 ayetin tümü dizinde. Otomatik kapsam bilgisinden uzman incelemesi sonucu çıkarılamaz.
- Vahiy dizini ve Mekke haritaları korundu. 224 yer kartı, 220 konum, 77 bağlantılı yer, 371 ayrı ayet, 48 harita bağlantılı olay var. Diğer 8 olayın neden işaretlenmediği siyer dizininde görülebilir. Konum bir seferin çıkış noktası, haberin hedefi veya yalnız bölge olabilir. 14 olayın açıklaması harita/konum.csv içinde.
- Her pasajda iddialar, dayanak kümeleri ve ikinci tur bilgisi görünür. 439 pasajdan 65’i ikinci tur örnekleminde. Döküm, önceki bağımsız kodlamanın yerine geçmez. Karar sayımında aynı iddia birden çok ayeti kapsayabilir.

## Yeniden üretim

Proje dizininde Python 3 ile çalışır. Tarayıcıda gzip açabilen güncel bir sürüm gerekir. Çevrimdışı HTML ve EPUB için ham kitap veya ağ gerekmez.

```bash
python3 devam/devir.py kontrol
python3 harita/derle.py
python3 harita/denetle.py ../Denetim
python3 sistem/araclar/kitap.py ../Ayet_ve_Olay_Atlasi_3_6.epub
```

Denetim dizinindeki üç UTF-8 CSV dosyasını içe aktarırken adres ve kimlik sütunlarını metin olarak seçin. İki kümeli yorum, kararın bağlı olduğu dayanaklardan biri çıkarıldığında tekrar bakılacak satırdır. Birinci tarama tek ve ortak ayet başlıklarını ayırır. Çelişen anlatılar aynı olay için ayrı tutulur.

## Sıradaki çalışma

İlk iş olarak Kasas 1–46’daki Mûsâ anlatısının mevcut not ve konumlarını kontrol et. Boş ayetlere Yûsuf örneği gibi kaynaklı okumalar ekle. Hangi yerin açıkça geçtiğini ayrıca yaz. Mevcut okuma ve tarih kararlarını koru. Yeni derslerde Yûsuf’a özel görünümün ortak bileşene dönüştürülmesi gerekir.

Ayrı araştırma işleri arasında Mevsûat’ın atıf yaptığı Mukātil IV, 452–453 baskısı, İbn Asâkir XLII, 52 yolu ve Burûc 17–18 için Vâhidî öncesi senet var. 374 pasajın bağımsız yeniden kodlanması açık. Denetim tabloları ilk tur sonuçlarını içerir ve kör kodlamadan önce okunmamalıdır.

## GitHub eşlemesi · ESLEME-36

Ana dalın `7c6e439` kaydı esas alındı. [Claude’un 3.5 birleştirmesi](birlesim-35.md) ve sonrasında eklenen veri dosyaları korundu. KAYNAK-07 ve Yûsuf dersleri bu tabana uygulandı. Önceki 3.5 ve 3.6 paketlerini bu sürüme yeniden uygulamayın. Yeni oturumda en güncel ana dalı ve DEVAM.md sıra numarasını kontrol edin.

- Siyer dizinindeki 403 olayda 61 eserden 2.916 kısmi okuma var. Son 178 kayıt da okunduğundan eşleşme listesi boş. `python3 sistem/araclar/ayet.py aktar ../Dizin` başlıkları korur ve varsa bağlı kaynak bilgisini de yazar.
- Arka plan verisi 436 kayıttan oluşuyor. 748 ayetin iniş sebebi notları, 256 ek olay ve 424 olayın kaynak taraması kendi dizinlerinde korundu. Bunları 193 notlu ayet ve haritadaki 56 çekirdek olay ile toplamayın. Kümeler örtüşebilir.
- Bir sonraki içerik çalışmasında Kasas 1–46 için önce `kaynak-taramasi/ayet-inis/ayet-inis.json` ve mevcut Atlas kartlarını karşılaştırın. İniş sebebi taramasındaki bir notu ayetin tek yorumu olarak aktarmayın.
