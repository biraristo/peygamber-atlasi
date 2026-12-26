# Ayetlerin iniş sebebi rivayetleri

`ayet-inis.json`: siyer olaylarına bağlanmamış 748 ayet için 1.343 kısa not. Kaynak, Vahiy sitesindeki Mevsûatü't-tefsîri'l-me'sûr rivayetleridir.

## Kapsam
- Aday 764 ayetti. 16'sında rivayet yalnız yorum taşıyor ya da başka kaydı yineliyordu, `eksik` alanında duruyor. Bu “sebep yok” demek değildir.
- Ayet başına en çok üç ayrı anlatım seçildi. Çok benzerlerinin sayısı `benzer_sayisi` alanında.
- Yalnız metni eski bir kitapta makineyle bulunan rivayetler alındı.

## Alanlar
- `ne`: sözün kısa Türkçe özeti. Olayın gerçekten olduğunu göstermez.
- `kok`: sözün ilk söyleyeni. 332 not Mukātil'den, 241 not İbn Abbas'tan. Aynı kökten gelenler ayrı kanıt sayılmaz.
- `sihhat` ve `sihhat_notu`: hüküm ve hükmü veren, Mevsûa dipnotundan. İkisi birlikte gösterilmeli. 921 notta hüküm görülmedi, bu sağlam demek değildir.
- `eser` ve `yer`: metnin bulunduğu kitap ve yeri. `kitaplar`: bulunduğu bütün kitaplar.
- `okuma`: hepsi `ikincil`. Kitabın kendi sayfası açılmadı.

## Denetim
- Numara, alan, ilk söyleyen ve hüküm değerleri makineyle denetlendi, açık hata kalmadı.
- 63 not Arapça aslıyla yeniden karşılaştırıldı. 1'inde anlam ters yazılmıştı (Ahzâb 6), düzeltildi. Kalan notlarda da az sayıda hata olabilir.
- Uzun rivayetlerde çoğu zaman metnin başı ve sonu okundu, ortası atlandı.
- Bu notlar bir tefsir uzmanına gösterilmedi. Kayıtlar `sistem/veri/` tablolarına aktarılmadı.
