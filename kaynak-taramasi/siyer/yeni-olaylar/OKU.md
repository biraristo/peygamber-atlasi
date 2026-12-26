# Atlasta bulunmayan siyer olayları

Hicret öncesi 45, hicret ve Bedir çevresi 40 olay. Kalanlar parça parça ekleniyor.

| Dosya | İçinde ne var |
|---|---|
| `olaylar-1.txt` | Elle yazılan asıl kayıtlar. Değişiklik burada yapılır |
| `olaylar-yeni.json` | `cevir.py` ile üretilir, elle değiştirilmez |
| `cevir.py` | Metni çevirir, kimlik, ad, sıra ve kaynak alanlarını denetler |
| `aday-listesi.md` | Henüz yazılmamış adaylar |

## Nasıl okunmalı

- Her atıfta gösterilen sayfa açıldı ve ilgili parça okundu. Eserlerin tamamı okunmadı.
- `belge`: `coklu` birden çok kaynakta geçer, bu bağımsız tanık sayısı değildir. `tek` tek bir habere dayanır. `zayif` zinciri sorunlu ya da tek kalmış haberdir. `tartismali` kaynakların sonucunda ya da zamanında ayrıldığı olaydır. Bu etiketler bizim yorumumuzdur, bir uzman bakmadı.
- `sira` 412 eski olay ile 45 yenisinin birlikte dizilişidir. `sonra` yeni olayın hangi olaydan sonra geldiğini, başında `<` varsa hangisinden önce geldiğini gösterir.
- `ust` olayın daha geniş bir olayın parçası olduğunu gösterir.
- `ayet_baglari` kaynağın ya da konunun işaret ettiği ayetlerdir, atlasın denetlenmiş bağları arasına katılmadı.
- `yeni_kisiler` atlasın kişi listesinde açıklaması bulunmayan adlardır.
- Cilt ve sayfalar OpenITI metinlerinindir. Metinler depoya konmadı.
