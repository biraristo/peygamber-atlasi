# Kıssa, siyer ve harita · 3.5

27 Aralık 2026. HARITA-08, kullanıcının isteğiyle KAYNAK-07 önüne alındı. Asıl 3.4 kararları, tarih kilitleri ve 3.4 kaynak denetimi korundu. Devir başlığı iş sırasının tek güncel kaydıdır.

## Okur için

Proje kökünde `python3 harita/derle.py` çalıştır ve harita/index.html dosyasını güncel bir tarayıcıda aç. Teslimdeki bağımsız HTML hazırdır. Ağ bağlantısı yalnız dış kaynak sayfaları için gerekir. Bir dosya önizleyicisinde JavaScript kapalıysa dosyayı indirip tarayıcıda aç.

- Başlangıçta İsrâ 59, Semûd ve Safâ isteği birlikte gösterilir. Hicr kartı önceki topluluğun coğrafyasını, Safâ kartı siyerdeki talebin konusunu verir. Safâ, ilgili rivayette talebin yöneldiği dağdır. Talebin nerede dile getirildiği bu noktadan çıkarılamaz.
- Kıssalar sekmesinde 31 başlıkta 439 pasaj var. Hz. Muhammed ayrı siyer dizininde yer alır. Başlıkların 24’ü adı geçen peygamberler kümesinden, diğer başlıklar arasında peygamberliği tartışılan veya adı belirtilmeyen kişiler de bulunuyor. Pasajlar mushaf, Mısır veya Nöldeke sırasına göre dizilebilir.
- Her pasajdaki **Siyerle karşılaştır** seçeneği kilitli tarih önerisini, 1.204 araştırma bağından o pasajın olay iddialarını ve ayrıca tarih aralığı kesişen olayları gösterir. Tarih aralığının kesişmesi, özel nüzûl sebebi olarak sayılmaz. Sadece destek bulan olayların kayıtlı yerleri seçilir. Genel harita açıkken hiçbir noktanın seçilmemiş olması mümkündür.
- Örnekler arasında Hûd 29, Şuarâ 114, En‘âm 52, Mâide 41–45, Kasas 23, Bakara 127 ve Âl-i İmrân 121–123 var. 3:123’te Bedir hatırlatıldığından bu ayet Uhud noktasına eklenmedi.
- Siyer sekmesinde 56 çekirdek olay, ayrıca 403 olay dosyasındaki kısmi okumalar var. Vahiy ve Mekke kimlikleri çekirdek kayıtların yerine geçirilmedi. İkinci tur uzman incelemesi ayrı.

## Harita kaynağı

[biraristo/Mekke](https://github.com/biraristo/Mekke/tree/0ed489d8f600e87cc8503f75f8fdb071d0215243), site/dunya altındaki icerik, data, assets/harita ve js/app.js. Bir bölgesel ve altı yerleşim için ikişer ölçekten toplam 13 özgün arazi görseli. Hicaz koordinatları kaynak projenin doğrusal enlem ve boylam dönüşümünü, alt haritalar metre cinsinden x ve z değerlerini kullanır. Harita, 3B oyunun ayrı bir 2B araştırma görünümüdür. Oyun kodu çalıştırılmaz.

100 bölgesel ve 124 yerel kart. Aynı yer farklı ölçekte görünebilir. 220 işaret var. Bezr ve Küdâ için konum saptanmadı. Yerel Ukâz ve Mecenne kayıtları yalnız rota sonuyla verildiğinden işaretsiz bırakıldı. Bölgesel karşılıkları var. Rota yakınındaki temsilî kayıtlarda yakınlık noktası kullanıldı. 12 kabile bölgesi yaklaşık. Dokuz yolun her biri arazi modeli, bunların hiçbiri kesin tarihî iz sayılmaz.

İlk elle eşleme [baglar.txt](../harita/baglar.txt) içinde. 75 mekân kartında en az bir ek bağlantı bulunuyor. 361 ayet, 42 çekirdek olay ve 75 kısmi okuma dosyasıyla bağlantı var. Bu ayetlerin bir kısmı 16 başlıktaki 60 kıssa pasajıyla örtüşür. Eşleme şehir, sahne, ayetteki yer adı veya bir rivayette anılan yer için yapılmış olabilir. Kaynak gösterilmeden kesin olay konumu veya iniş noktası eklenmez. Özellikle Medyen, Tûr, Beytüllahm, Lût ve Rakîm geleneksel veya aday konumlardır. Mevcut bir şehrin koordinatının bilinmesi, kıssayla ilişkiyi doğrulamaz. Hicr ve Medyen için ek başvuru yerleri [Buhârî 3378](https://sunnah.com/bukhari/60/52) ve [TDV Medyen](https://islamansiklopedisi.org.tr/medyen).

Contains modified Copernicus DEM data. © DLR e.V. (2010–2014) and © Airbus Defence and Space GmbH (2014–2018) provided under COPERNICUS by the European Union and ESA. All rights reserved. Mekke projesinin docs/VERI_VE_DOGRULUK.md dosyasındaki model ve kaynak açıklamaları da dikkate alınmalıdır.

## Vahiy kaynağı

[biraristo/Vahiy-](https://github.com/biraristo/Vahiy-/tree/05831121b3997d372c69f799fca2d85fa1f4761f), site/data. Renkler site/app.css içindeki kâğıt, lacivert ve altın tonlarından alındı. Özgün Atlas zaman tüneli kaynağı mevcut olmadığı için yeni, bağımsız bir görünüm eklendi.

| Katman | Aktarım ve sınır |
|---|---|
| K0 ve K1 | 6.236 adres tam eşleştirildi. Sayfa, cüz, sûre tertipleri, 1.651 kök, 4.574 Quranpedia konu kaydı ve ortak ifade adresleri. Arapça ayet metni Atlas kopyasından |
| K2 | 173 tefsir veya açıklama kaynağının 734.284 ayet ve eser eşleşmesi. Bir başlık, kitabın tümünün okunduğunu göstermez |
| X ve K3 | 8.293 kaynak künyesi, 6.195.664 otomatik alıntının alan bazında sayımı. Tarih veya kaynak uygulamanın esbâb ve nesih seçkisinden 792 eserde 126.239 eşleşme. 6.166 ayette bu gruba ait iz var. Vahiy’in sağladığı örnek cilt ve sayfalar gösterilir |
| K4 ve K7 | 485 HadeethEnc hadis kaydına 742 bağlantı. 84.421 rivayet ve 42.616 ihtilaf kaydının ayet bazında sayımı. Fâtiha için yedi makine özeti |
| K6 | Corpus Coranicum, Texte aus der Umwelt des Korans, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). 713 kaynak başlığı, konum ve yazar bilgileri ile 7.031 ayet ilişkisi. Asıl kayıtlar [Corpus Coranicum](https://corpuscoranicum.de) üzerinden açılır. 3.4 çalışmasındaki 166 tematik karşılaştırma ayrı gösterilir |
| K8 ve K9 | Crossref’ten 550 yayına 1.148 olası atıf. 18:86 için makine tarafından düzenlenen görüş özeti. Yalnız aday olarak kullanılmalı |

Tam metin kütüphanesi, oyun motoru, sunucu kodu ve ham arşivler teslimde yok. Dosyaları özel çalışma alanında tut. Yeni bağlar ve kaynakların hakları yayın öncesi gözden geçirilmeli.

## Yeniden üretim ve devir

```bash
python3 devam/devir.py
python3 devam/devir.py kontrol
python3 harita/derle.py ../Peygamber_Atlasi_3_5.html
```

İki özgün GitHub ZIP dosyasından ara verileri yeniden almak için ayrı bir çalışma dalında `python3 harita/aktar.py Mekke-main.zip Vahiy--main.zip` çalıştır. Sürüm kimliği uymayan arşivlerde önce şema değişikliklerini kontrol et. Güncel veriler depoya dahildir. Günlük kullanım bu iki arşive bağlı değildir. Şu an GitHub’a otomatik yazma veya kota izleyerek oturum açma yok.

Sırada KAYNAK-07 var. BG-salih-0026 ve BG-suleyman-0002 için kaynak köklerini karşılaştır. T-sistem-0242 dipnotu ile T-kissa-0458 ve 0891 aktarım yollarını ayrıca denetle. Sonraki harita turunda eşleştirilmemiş olaylar için yer kanıtı ara. Mısır gibi geniş coğrafyaları tek bir şehir veya saraya sabitleme.
