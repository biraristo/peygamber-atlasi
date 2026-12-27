# Hayatı ve kıssalar sitesi

Site depodaki verilerden kurulur: `python3 site/derle.py`. Çıktı `site/cikti/` klasörüne yazılır ve depoya konmaz. Yalnız Python 3.12 ya da üstü gerekir.

`main` dalı her güncellendiğinde Cloudflare siteyi yeniden kurup yayınlar. Ayar `wrangler.jsonc` dosyasındadır.

| Dosya | İşi |
|---|---|
| `ortam.py` | Yollar, Kur'an metni ve mealin indirilmesi (özetiyle doğrulanır) |
| `metin/`, `kur.py`, `yap.py`, `kaynak.py` | Olaylar ve anlatımları |
| `yolculuk.py`, `tanik.py` | Peygamber kıssaları, kaynakların sözleri, ayet kayıtları |
| `ek.py` | `harita/` içindeki dersler, hadis ve yayın kayıtları |
| `harita_yer.py`, `harita/` | Harita yerleri ve görselleri |
| `sayfa/` | Arayüz. `arayuz.py`, `temel.html` ile `yol.js` dosyalarını birleştirir |

`harita/derle.py` içindeki ders listesine (`yukle` işlevi) yeni bir ders eklenince site onu kendiliğinden gösterir. Başlık ve siyer notu `ek.py` içindeki `DERS_ADI` sözlüğüne yazılır.
