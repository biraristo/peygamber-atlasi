# İş bölümü

| Kim | İşi | Yazdığı yer |
|---|---|---|
| Gemini | Kaynak kayıtlarını okur, olay metinlerini yazar, eksik olayları bulur | Yanıtını proje sahibi ChatGPT'ye yapıştırır |
| ChatGPT | Gemini metnini kaynağıyla karşılaştırır, düzeltir, sırayı ve tarihleri denetler, `main` dalına koyar | `devam/isler/metin/` |
| Claude | Arayüzü yapar, denetlenmiş metni siteye bağlar | `site/` |

Bütün işler [isler.csv](isler.csv) içinde. `durum`: `bekliyor`, `çalışılıyor`, `denetimde`, `bitti`. Almadan önce güncel `main` dalını çek, satırı `çalışılıyor` yapıp hemen gönder. Başkasının işine ya da dosyasına yazma. Gemini depoya yazamıyorsa onun satırlarını ChatGPT günceller.

## ChatGPT'nin denetimi

1. Proje sahibi Gemini'nin yanıtını yapıştırır. Yanıtı `devam/isler/metin/01.md` gibi paket numarasıyla kaydet. Biçimi [GEMINI.md](../../GEMINI.md) içinde.
2. Her olayı `devam/isler/paket/` içindeki kayıtlarla karşılaştır. Kaynağı olmayan tarih, sayı, isim ya da rivayeti çıkar. Paket yetmiyorsa kaynağın kendisini aç.
3. Olayın sonuna `DENETİM: ChatGPT, 2026-12-28, uygun` ya da `düzeltildi: neyi değiştirdiğin` yaz. Doğrulanamıyorsa `DENETİM: ChatGPT, tarih, uygun değil: neden`. Siteye yalnız `uygun` ve `düzeltildi` çıkar.
4. `python3 site/derle.py` çalıştır, `G-` ve `K-` satırlarını `bitti` yap, [site yayını kuralıyla](../ortak-calisma.md#site-yayini) `main` dalına gönder.

Gemini metni gelmediyse `K-SIRA` işini yap: `metin/sira.csv` dosyasına `kimlik,donem,once,sonra,gerekce,kaynak` sütunlarıyla yaz. `donem` değerleri: once, baslangic, baski, kayip, medine1, medine2, belirsiz. `once` bu olaydan önce geleni, `sonra` sonra geleni gösterir. Tarih uydurma, dayanak yoksa `belirsiz` bırak.

Metinler bir tefsir ve siyer uzmanı görmeden kesin sayılmaz.
