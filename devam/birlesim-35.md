# 3.5 sürümünün atlasla birleştirilmesi

27 Aralık 2026. ChatGPT'nin 3.5 paketi, ana dal `3436393` ile aynı tabandan yapılmıştı. 3.3, 3.4 ve 3.5 çalışmaları değiştirilmeden eklendi. Paketteki dosyaların tamamı özet değerleriyle karşılaştırıldı, eksik yok.

## Çakışan tek alan: önceki dinlerin arka planı

3.5, arka plan çalışmasının ara sürümünü (`15f0280`, 166 kayıt) içeriyordu. Yerine tam sürüm (436 kayıt) kondu. ChatGPT'nin araç düzeltmeleri korundu: tablolar başka bir klasöre de yazılabiliyor, açılamayan metinler "ikincil" yerine "acilmadi" görünüyor. Harita ve ayet dizini artık tam sürümü okur.

| | 3.5 paketinde | Şimdi |
|---|---|---|
| Kayıt | 166 | 436 |
| Ayet aralığı | 571 | 2.424 |
| Bağlı ayet | 1.539 | 3.517 |
| Kaynak bağlantısı | 444 | 1.140 |

`devam/atlas-34.md` ve `devam/harita-35.md` içindeki 166 sayısı o günkü sürüme aittir.

## İki haritanın olay yerleri

`harita/esleme.csv`, 3.5 haritasındaki 75 olay dosyasının 107 yer bağını site haritasındaki (Mekke haritası kolu) yerlerle karşılaştırır. Sınır: aynı kayıt ya da 1 km içi "ayni", 15 km içi "yakin", ötesi "farkli".

Farklı çıkan dört olay hata sayılmadı, iki yer de korunmalı:

- `kible`: 3.5 kıblenin yöneldiği Kudüs ve Kâbe'yi, site ayetin anlatıldığı mescitleri gösterir.
- `ucler`: 3.5 geri kalınan Tebük seferini, site olayın geçtiği Medine'yi gösterir.
- `esir`: 3.5 Bedir'i, site esirlerin götürüldüğü Medine'yi gösterir.
- `elciler`: 3.5 Mekke'yi, site Hudeybiye'yi gösterir. Kaynağa bakılmalı.

3.5'in bağları çoğunlukla ayet ve mekân ilişkisidir. İniş yeri kanıtı değildir.
