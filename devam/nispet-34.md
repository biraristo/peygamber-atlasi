# Derleme alıntılarında söz kime ait?

Claude’un [30 satırlık listesi](devir-3-2-kontrol.md) [satır satır karşılaştırıldı](../sistem/ayetler/nispet.csv). Her satır ayrı bir tanık fişidir. Aynı ifadeler birden çok peygamber için kaydedilmiş olabilir.

| Sonuç | Fiş sayısı | İnceleme |
|---|---:|---|
| Metin karşılığı | 26 | 24 fiş Mukātil Q27755, bir fiş Taberî Q4 II, 408, bir fiş İbn Atıyye Q350 III, 427 |
| Naklin metni bulundu | 1 | T-kissa-0528, İbn Kesîr Q136 III, 406. Enes’e nispetin sıhhatine itiraz da aynı yerde |
| Benzer ifade | 2 | T-kissa-0458 için Q4 II, 407’de nakledilen diğer görüş, T-kissa-0891 için Q4 XXIII, 639’da Katâde haberi. Aynı lafız veya zincir kesinleştirilemedi |
| Açık | 1 | T-sistem-0242 derleme heyetinin değerlendirmesi olabilir. Dipnotun tamamı yeniden görülmeli |

Metin karşılığı, kitabın belirtilen sayfasında o sözün bulunduğunu gösterir. Derlemenin hangi aracı kitapları kullandığını, rivayetin sıhhatini ya da yorumun doğruluğunu tek başına belirlemez. Yerler dijital nüshaların cilt ve sayfa değerleri. 27 eşleşmenin tekrarı için kayıtlı dosya özetleriyle uyuşan dört Quranpedia arşivi yeterli.

```bash
python3 sistem/araclar/nispet.py ham-metin/qp
```

Araç HTML işaretlerini, hareke ve yazım farklarını, dipnot numaralarını ve salavat kısaltmasını sadeleştirir. İki anlam yakınlığı ayrıca okunmalıdır. Ham dosyalar pakete konmaz.

## Kararların etkisi

İlk tur fişlerini koruduk. Mevsûat’ın kendi sözü olarak görünen kayıtları bağımsız oy hesabına almıyoruz. Asıl tanığa veya rivayet kaydına bağlanırsa sayım o kökten yapılır. Bir editör hükmü tespit edilirse o hükmün tanıklık değeri ayrıca tartışılmalı.

385 orta güvenli müfessir bağı iki küme eşiğini korudu. Tam iki kümesi olanların sayısı 184’ten 186’ya çıktı. Tek bir eser çıkarıldığında eşiği kaybedebilenlerin sayısı 186’dan 188’e yükseldi. Yeni iki dosya şunlar.

- **BG-salih-0026**. T-kissa-0738 için Mukātil’de karşılık var. Taberî ve Derveze iki ayrı destek olarak kaldı.
- **BG-suleyman-0002**. T-kissa-0457 için Taberî’de karşılık var. Zemahşerî ve Derveze iki ayrı destek olarak kaldı. Taberî’nin tartıştığı diğer görüşü kendi tercihi saymamak gerekir.

Bu iki kaynak için bağımsız asıl tanık açmadan önce aynı sözün zaten kayıtlı olup olmadığını, bağın gerekçesini ve karşı görüşü kontrol et. Sonra güncel denetim raporunu yeniden üret.
