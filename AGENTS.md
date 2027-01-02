# Peygamber Atlası

## Geçerli düzen (2 Ocak 2027)

Önce [KURALLAR.md](KURALLAR.md) ve [DEVAM.md](DEVAM.md) okunur. Proje sahibi bütün eski iş bölümünü durdurdu: aynı anda yalnız bir ajan çalışır, yeni iş onun isteğiyle başlar. 27 Aralık 2026 tarihli "Gemini ve Claude yazar, ChatGPT denetler" bölüşümü ve "biten her adım hemen siteye çıkar" izni artık geçerli değildir. Siteye çıkacak değişiklik için onay alınır. Site: https://peygamber-atlasi.bunyaminatalay07.workers.dev

Aşağıdaki kurallar KURALLAR.md ile çelişirse KURALLAR.md geçerlidir.

## Kesintiye karşı kayıt

Her oturumun başında DEVAM.md ile güncel uzak dalı ve varsa daha yeni `ara/` dallarını karşılaştır. [Ara kayıt düzenini](devam/ortak-calisma.md#ara-kayit) uygula. İşi alır almaz düzenleyeceğin kaynaklarda yerel izlemeyi başlat. Her küçük adımı bitirince sonucu ve sıradaki adımı kaydet, doğrulayıp çalışma dalına gönder ve uzak kaydı doğrula. Oturum sonunu bekleme. Kota kesintisinde yalnızca karşı tarafa ulaşmış kayıtlar diğer asistan tarafından görülebilir.

## Başlangıç

Proje kökünde önce `python3 devam/devir.py` çalıştır. Ardından `CLAUDE.md`, `DEVAM.md`, `devam/ortak-calisma.md`, ilgili kol notu ve araştırma yöntemini oku. Aynı iş için tek yazıcı kullan. Her küçük adımı sınayıp sonuçla birlikte devir kaydını aynı commit içinde sakla. Yeni bir oturum önceki konuşmaları görmeyebilir.
