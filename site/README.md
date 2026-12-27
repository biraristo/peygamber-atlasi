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
| `sayfa/` | Arayüz: `index.html` iskelet, `stil.css`, `ana.js` ve `yol.js` davranış. `arayuz.py` bunları birleştirir. `sahne/` dönem manzaraları, `sahne_ciz.py` onları gerçek araziden çizer |
| `kronoloji.py` | Olayların tarih başlıkları ve sırası. Öne çıkanlar `metin/one-cikan.txt`, açılış cümleleri `metin/cumle.txt`. Denetlenmiş metinler `devam/isler/metin/` klasöründen kendiliğinden gelir |

`harita/derle.py` içindeki ders listesine (`yukle` işlevi) yeni bir ders eklenince site onu kendiliğinden gösterir. Başlık ve siyer notu `ek.py` içindeki `DERS_ADI` sözlüğüne yazılır.

## Hangi kayıt nerede görünür

| Depodaki dosya | Sitedeki yeri |
|---|---|
| `devam/gelismeler.csv` | Ana sayfadaki “Son gelişme” ve `#gelisme` |
| `sistem/veri/` içindeki bağ, tanık ve bölüm dosyaları | Peygamber sayfaları ve ayet sayfaları |
| `sistem/ayetler/` içindeki notlar | Ayet sayfası, derslerde okuma notu |
| `harita/` içindeki ders sahneleri (`yusuf.csv`, `kasas.csv`) ve `birlikte.csv` | `#ders` ve ayet sayfası |
| `harita/veri/vahiy.json` | Ayet sayfasındaki hadis ve yayın listesi |
| `kaynak-taramasi/siyer/`, `olaylar/` | Olayların altındaki kaynak sözleri |
| `kaynak-taramasi/siyer/yeni-olaylar/olaylar-yeni.json` ve `site/metin/` | Hayatı çizgisindeki olaylar |
| `kaynak-taramasi/ayet-inis/` | Ayet sayfasındaki iniş rivayetleri |
| `sistem/veri/` içindeki gerekçeler, rivayet hükümleri, tarih sözleri ve 60 sıralama listesi | `kayit.py` ile ayet sayfasındaki “Denetim kayıtları” ve sure sayfasındaki sıralama bölümü |
| Tanık ve rivayetlerdeki `asil_metin` | Sözün altındaki “Arapça aslı” düğmesi. Metin `asil/` klasöründen, düğmeye basılınca iner |
