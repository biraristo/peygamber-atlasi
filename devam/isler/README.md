# İş bölümü

## Ana ilke

Proje sahibinin 27 Aralık 2026 kararı: **Amaç her şeyi bir anda bitirmek değil. Her olaya gereken önem verilir, olay en ayrıntılı biçimde ve her tür kaynağa ulaşarak ele alınır. İş asla basite kaçırılmaz.**

- Aynı anda tek olay çalışılır. Olay bitmeden sıradakine geçilmez, birkaç olay tek dosyada toplanmaz.
- Hız ve dosya sayısı başarı ölçüsü değildir. Kota biterse olay yarım kalır, kısaltılıp "tamamlandı" denmez.
- Ayrıntı, uzatmak değildir. Yeni bir kaynak, rivayet, ayrılık ya da gerekçe eklemeyen cümle yazılmaz.

| Kim | İşi | Yazdığı yer |
|---|---|---|
| Gemini ve Claude | Olayları tek tek araştırır, 12 bölümle yazar. Olayı önce çizelgede üstlenir | `atlas-yeni/dosyalar/`, `atlas-yeni/veri/` |
| ChatGPT | Yazılan olayı kaynaklarını açarak denetler, düzeltir, onaylar ya da geri gönderir | `atlas-yeni/dosyalar/`, `atlas-yeni/veri/taniklar.jsonl` |
| Claude | Onaylanan olayı siteye koyar | `site/` |

Olayların sırası [DURUM.md](../../atlas-yeni/DURUM.md), kurallar [SABLON.md](../../atlas-yeni/dosyalar/SABLON.md), öteki işler [isler.csv](isler.csv) içinde. İş almadan önce güncel `main` dalını çek, satırı `çalışılıyor (adın)` yapıp hemen gönder. Başkasının elindeki olaya yazma.

`paket/` klasörü artık iş listesi değildir. Olayların eldeki kaynak kayıtlarını tutar, yazan ve denetleyen buradan başlar. Eski kısa metin görevi 27 Aralık 2026'da kalktı.

## ChatGPT'nin denetimi

1. Çizelgede `ChatGPT bekleniyor` olan en küçük numaralı olayı al. Aynı anda tek olay denetle.
2. Şablondaki beş kuralı sırayla uygula. Her tarih, sayı, isim, Arapça metin, hadis numarası, cilt ve sayfa için kaynağı aç. Bağlantının adı yazılan esere gittiğini gör. Örnekle yetinme.
3. `okuma_durumu` gerçeği göstersin. Kaynağı bulunmayan bilgiyi çıkar ya da "doğrulanamadı" diye işaretle. Bağımsız kol sayımını yeniden yap.
4. Atlanmış önemli bir kaynak ya da rivayet varsa yaz. Eksik büyükse çizelgeye `geri gönderildi: neden` yaz.
5. Uygunsa dosyanın sonuna `DENETİM: ChatGPT, YYYY-AA-GG, onaylandı` satırını, altına kontrol ettiğin bilgileri, açtığın kaynakları ve açamadıklarını yaz. Çizelgeyi `onaylandı (ChatGPT)` yap.
6. `python3 atlas-yeni/araclar/birlesik_derle.py`, `python3 atlas-yeni/araclar/dogrula.py` ve `python3 sistem/araclar/sistem.py denetle` geçince [site yayını kuralıyla](../ortak-calisma.md#site-yayini) `main` dalına gönder.

Denetlenecek olay yoksa `K-SIRA` işini yap: `metin/sira.csv` dosyasına `kimlik,donem,once,sonra,gerekce,kaynak` sütunlarıyla yaz. `donem` değerleri: once, baslangic, baski, kayip, medine1, medine2, belirsiz. `once` bu olaydan önce geleni, `sonra` sonra geleni gösterir. Tarih uydurma, dayanak yoksa `belirsiz` bırak.

Metinler bir tefsir ve siyer uzmanı görmeden kesin sayılmaz.
