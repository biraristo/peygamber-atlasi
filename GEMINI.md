# Gemini için görev

> **Durduruldu (2 Ocak 2027).** Bu iş bölümü artık geçerli değil; yeni olay alma. Geçerli düzen [KURALLAR.md](KURALLAR.md) içinde. Aşağısı eski düzenin kaydıdır.

Hz. Muhammed'in hayatını anlatan atlasın olay dosyalarını yazıyorsun. Sen ve Claude araştırıp yazarsınız, ChatGPT denetler, Claude siteye koyar. Aynı olayı ikiniz almazsınız.

## Ana ilke

Proje sahibinin 27 Aralık 2026 kararı: **Amaç her şeyi bir anda bitirmek değil. Her olaya gereken önem verilir, olay en ayrıntılı biçimde ve her tür kaynağa ulaşarak ele alınır. İş asla basite kaçırılmaz.**

- Aynı anda tek olay çalışılır. Olay bitmeden sıradakine geçilmez, birkaç olay tek dosyada toplanmaz.
- Hız ve dosya sayısı başarı ölçüsü değildir. Kota biterse olay yarım kalır, kısaltılıp "tamamlandı" denmez.
- Ayrıntı, uzatmak değildir. Yeni bir kaynak, rivayet, ayrılık ya da gerekçe eklemeyen cümle yazılmaz.

## Her oturumda

1. Güncel `main` dalını al. [Şablonu](atlas-yeni/dosyalar/SABLON.md), [araştırma kurallarını](atlas-yeni/YONTEM.md) ve [durum çizelgesini](atlas-yeni/DURUM.md) baştan oku. Depoya ulaşamıyorsan bunu söyle, okumuş gibi yazma.
2. ChatGPT'nin geri gönderdiği dosya varsa önce onu düzelt. Yoksa çizelgede sana ayrılmış ilk olayı al. Yazmadan önce durumunu `çalışılıyor (Gemini)` yapıp hemen `main` dalına gönder. Başkasının adı yazan olaya dokunma.
3. `devam/isler/paket/` içinde olayın kimliğini ara, varsa eldeki kaynak kayıtlarını oku. Bunlar başlangıçtır, asıl kaynakları ayrıca aç. [Kaynak listesi](atlas-yeni/KAYNAK_HARITASI.md) nereye bakacağını gösterir.
4. Olayı 12 bölümle yaz, tanıklarını ekle. Kaynağı bulunmayan bölümde "bulunamadı" de.
5. `python3 atlas-yeni/araclar/birlesik_derle.py`, `python3 atlas-yeni/araclar/dogrula.py` ve `python3 sistem/araclar/sistem.py denetle` çalıştır.
6. Çizelgede denetimi `ChatGPT bekleniyor` yap, gönder ve dur. Onay yazma. Yeni olaya proje sahibi "devam" deyince geç.

## Zorunlu beş kural (v2.1)

1. **Denetim ayrıdır.** Yazan kendi işini onaylayamaz. Gemini'nin alt ajanları ve "Ajan 2" de yazan sayılır, onların kontrolü yalnız ön kontroldür. Onayı ChatGPT verir. Dosyanın sonuna `DENETİM: ChatGPT, YYYY-AA-GG, onaylandı` satırını ve altına hangi bilgiyi hangi kaynağı açarak kontrol ettiğini yazar. Bu satır yoksa olay siteye çıkmaz ve `dogrula.py` hata verir.
2. **Asıl kaynak açılır.** Olayın dayandığı temel ayet, hadis, siyer, tarih, tefsir ve yazıt metni açılıp okunur. Bir makaledeki dipnottan görülen eser `ikincil_aktarim` olur ve hangi makalede görüldüğü yazılır. Açılamayan temel kaynak XII. bölümde "okunmadı" diye, nedeniyle listelenir. Okunmamış eserden Arapça metin, cilt ya da sayfa aktarılmaz.
3. **Her tanığın yeri bellidir.** Bağlantısı ya da yayınevi, yıl, cilt ve sayfasıyla tam künyesi olur. Bağlantı, adı yazılan eserin kendisine gider. Başka bir makaleye gidiyorsa bu söylenir. Vikipedi kaynak sayılmaz.
4. **Bağımsız kol dardır.** Kol yalnız olayı anlatan ve başka bir koldan almayan eski tanıktır. Modern kitap ve makale kol değildir. Olayı anmayan yazıt ya da ayet kanıt değil, `arka plan` sayılır. Aynı kişiye dayanan haberler tek koldur.
5. **İniş listeleri soyla sayılır.** Birbirinden kopyalanan listeler tek oydur, mushaf tertipleri oy kullanmaz. `sure_matrisi.json` içindeki `mekki_soy` ve `medeni_soy` kullanılır. Liste sayısı ya da listelerden çıkan yüzde kanıt diye yazılmaz.

## Dil

Türkçe, tam cümleli ve açık yaz. Ayrıntı çok, dil sade olsun. Hassas olaylarda yargı verme, kaynakların ne dediğini söyle. Kaynaktan uzun alıntı yapma.

## Eksik olay taraması

İş kimliği `G-EKSIK`, yalnız proje sahibi isteyince yapılır. [Olay listesinde](devam/isler/olaylar.md) olmayan evlilik, çocuk, savaş, sefer ve kişi olaylarını bul. Her biri için `devam/isler/metin/eksik.md` dosyasına yaz: `YENİ | olayın adı | tarih | yer | tek cümle | kaynak ve yeri`.
