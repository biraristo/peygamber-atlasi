# Peygamber Atlası
## Kesintiye karşı kayıt

Her oturumun başında DEVAM.md ile güncel uzak dalı ve varsa daha yeni `ara/` dallarını karşılaştır. [Ara kayıt düzenini](devam/ortak-calisma.md#ara-kayit) uygula. İşi alır almaz düzenleyeceğin kaynaklarda yerel izlemeyi başlat. Her küçük adımı bitirince sonucu ve sıradaki adımı kaydet, doğrulayıp yetkili ortak GitHub dalına hemen gönder ve uzak kaydı doğrula. Oturum sonunu bekleme. Kota kesintisinde yalnızca karşı tarafa ulaşmış kayıtlar diğer asistan tarafından görülebilir.

## İş bölümü

Proje sahibi 27 Aralık 2026'da işleri böldü: Gemini ve Claude araştırıp yazar, ChatGPT denetler, Claude arayüzü yapar. Yazan, olayı önce çizelgede üstlenir. Olaylar tek tek, [şablondaki](atlas-yeni/dosyalar/SABLON.md) ana ilke ve beş kuralla, en ayrıntılı biçimde yazılır. İş asla basite kaçırılmaz. Sıra [atlas-yeni/DURUM.md](atlas-yeni/DURUM.md) içinde. Kendi işini [iş listesinden](devam/isler/isler.csv) al, kuralları [devam/isler/README.md](devam/isler/README.md) içinde oku. Bu bölümdeki işler DEVAM.md başlığındaki tek yazıcı sırasını beklemez, çünkü dosyaları ayrıdır.

## Her adım siteye çıkar

Proje sahibinin kalıcı isteği (27 Aralık 2026): Claude ve ChatGPT bitirdiği her adımı hemen `main` dalına alır. Proje sahibi gelişmeyi canlı sitede görür: https://peygamber-atlasi.bunyaminatalay07.workers.dev

Adımları [site yayını kuralında](devam/ortak-calisma.md#site-yayini) oku ve uygula.

## Başlangıç

Proje kökünde önce `python3 devam/devir.py` çalıştır. Ardından `CLAUDE.md`, `DEVAM.md`, `devam/ortak-calisma.md`, ilgili kol notu ve araştırma yöntemini oku. Aynı iş için tek yazıcı kullan. Her küçük adımı sınayıp sonuçla birlikte devir kaydını aynı commit içinde sakla. Yeni bir oturum önceki konuşmaları görmeyebilir.
