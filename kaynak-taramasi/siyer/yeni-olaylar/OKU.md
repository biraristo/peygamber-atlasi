# Atlasta bulunmayan siyer olayları

Toplam 256 olay: hicret öncesi 45, hicret ve Bedir 40, Uhud'dan Hudeybiye'ye 31, Hayber'den vefata 60, heyetler 54, yılı bilinmeyenler 26.

| Dosya | İçinde ne var |
|---|---|
| `olaylar-1.txt` … `olaylar-6.txt` | Elle yazılan asıl kayıtlar. Değişiklik burada yapılır |
| `olaylar-yeni.json` | `cevir.py` ile üretilir, elle değiştirilmez |
| `cevir.py` | Metni çevirir, kimlik, ad, sıra ve kaynak alanlarını denetler |
| `aday-listesi.md` | Ayrı kayıt açılmayan adaylar ve nedenleri |

## Nasıl okunmalı

- Her atıfta gösterilen sayfa açıldı ve ilgili parça okundu. Eserlerin tamamı okunmadı.
- `belge`: `coklu` birden çok kaynakta geçer, bu bağımsız tanık sayısı değildir. `tek` tek bir habere dayanır. `zayif` zinciri sorunlu ya da tek kalmış haberdir. `tartismali` kaynakların sonucunda ya da zamanında ayrıldığı olaydır. Bu etiketler bizim yorumumuzdur, bir uzman bakmadı.
- `sira` 412 eski olay ile yenilerin birlikte dizilişidir. `sonra` yeni olayın hangi olaydan sonra geldiğini, başında `<` varsa hangisinden önce geldiğini gösterir.
- `ust` olayın daha geniş bir olayın parçası olduğunu gösterir.
- `ayet_baglari` 12 olayda 13 bağdır. Hepsinde kaynağın ayeti andığı ya da surenin olayı açıkça söylediği yerden bakıldı. Kaynağın anmadığı bir bağ (kaybolan deve, 7:188) çıkarıldı. Üç bağda dikkat gerekir: 85:4-8 için kaynaklar olayın adında ayrılır, 9:74 başka bir olaya da bağlanır, 2:255 iniş nedeni değil, olayda okunan ayettir.
- Heyetlerin çoğu tek kaynağa, İbn Sa'd'ın birinci cildine dayanır. Oradaki haberlerin önemli bir kısmı Vâkıdî ile İbnü'l-Kelbî'den gelir. Zâdü'l-meâd'daki heyet sayfaları çoğunlukla aynı bilgiyi aktarır, ayrı tanık sayılmadı.
- `yeni_kisiler` atlasın kişi listesinde açıklaması bulunmayan adlardır.
- Cilt ve sayfalar OpenITI metinlerinindir. Metinler depoya konmadı.
