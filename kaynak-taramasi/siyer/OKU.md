# Siyer ve tarih eserleriyle olay karşılaştırması

Atlastaki 412 olayın 403'ü için erken siyer, meğâzî, tarih, delâil, tabakat ve şehir tarihi eserlerinde ne yazdığı burada. Katalogdaki 61 eserin hepsinden toplam 2.916 kısmi okuma kaydedildi. Yalnız eşleşme olarak kalan kayıt yok. Ayrı taramada yer alan tabhalife künyesi araclar/eserler.py dosyasında.

| Dosya | İçinde ne var |
|---|---|
| `olaylar.json` | Olay olay kayıtlar: eser, cilt ve sayfa, ne dediği, ötekilerden nerede ayrıldığı, haberin dayandığı kişi |
| `ayrisan-yerler.md` | 302 olayda eserlerin tarih, sayı, kişi ya da neden bakımından ayrıldığı yerler |
| `baglar-siyer.json` | Atlastaki 522 olay-ayet bağından hangilerinin bu eserlerde olayın anlatıldığı yerde geçtiği |
| `siyerde-gorulmeyenler.md` | Taramada görülmeyen dokuz olay |
| `okuma/` | Elle yazılan kayıtlar (`y*.txt`, ikinci tur `z*.txt`) ve arama sözleri (`s*.txt`) |
| `yeni-olaylar/` | Atlasta bulunmayan 45 yeni olay ve henüz yazılmamış adaylar |
| `araclar/` | Arama, karşılaştırma ve birleştirme betikleri |

## Nasıl okunmalı

- `okuma` alanı `kismi` ise eserdeki ilgili parça okundu, eserin ya da bölümün tamamı okunmadı.
- `okuma` alanı `eslesme` olan kayıt kalmadı. Son 178 kayıtta eserin ötekilerden ayrılan bölümü ve olayın başı okundu, ortak cümleler program tarafından kısaltılmıştı.
- Eserlerin çoğu İbn İshak ile Vâkıdî'den aktarır. On eserin aynı haberi vermesi on tanık demek değildir. `kok` alanı bunun için var, yalnız metinde bir aktarma sözüne bağlı adlar yazılır.
- `baglar-siyer.json` bir metin taramasıdır. 255 bağın ayeti olayın anlatıldığı yerde görüldü, 216’sında program en az bir yerde iniş kalıbı işaretledi. Bu işaret gözle doğrulanmalı. `indi: false` olan yerde program iniş kalıbı saptamadı. Örneğin yoksul kaydında İbn Ebû Şeybe 32518 için bu işaret yok, kısmi okumada ise iniş sözü kaydedilmiş. Rastgele 14 yer gözle bakıldı, hepsi tuttu. Listede olmayan bağ "yok" değil, "taramada görülmedi" demektir.

Metinler OpenITI arşivinden indirildi ve depoya konmadı. Cilt ve sayfa numaraları o arşivdeki baskınındır. Betikler `ham-metin/siyer/` klasöründe çalışır ve olay listesini proje klasöründeki `tasarim/zaman-tuneli/v2/veri.json` dosyasından alır.
