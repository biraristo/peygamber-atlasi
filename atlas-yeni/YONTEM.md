# Peygamber Atlası (Sıfırdan Bağımsız Kurulum) — Yöntem ve Devir Rehberi

Bu klasör (`atlas-yeni/`), mevcut depo verilerine (`sistem/`, `site/`, `kaynak-taramasi/`) bakılmadan, sıfırdan ve bağımsız olarak kurulan bütüncül **Siyer + Vahiy + Kıssa + Birincil Eski Kaynaklar + Dünya Akademisi** veri sistemidir.

Amaç:
1. 571 öncesinden 632'ye kadar (ve doğrudan tek bir olaya bağlanmayan anlatılar dâhil) Hz. Muhammed'in hayatını, inen ayetleri, örnek verilen geçmiş peygamber kıssalarını, klasik İslâmî kaynakları, eski kutsal/tarihî birincil metinleri ve modern dünya akademik literatürünü **birbirine bağlı tek bir bilgi grafiği** olarak kurmak.
2. Her aşamayı bağımsız, doğrulanmış ve küçük parçalar hâlinde tamamlamak.
3. Çalışma tamamlandığında (veya her büyük aşama sonunda) mevcut `sistem/` ve `site/` verileriyle otomatik karşılaştırarak eksikleri, çelişkileri ve hataları ortaya çıkarmak.

---

## Ana ilke

Proje sahibinin 27 Aralık 2026 kararı: **Amaç her şeyi bir anda bitirmek değil. Her olaya gereken önem verilir, olay en ayrıntılı biçimde ve her tür kaynağa ulaşarak ele alınır. İş asla basite kaçırılmaz.**

- Aynı anda tek olay çalışılır. Olay bitmeden sıradakine geçilmez, birkaç olay tek dosyada toplanmaz.
- Hız ve dosya sayısı başarı ölçüsü değildir. Kota biterse olay yarım kalır, kısaltılıp "tamamlandı" denmez.
- Ayrıntı, uzatmak değildir. Yeni bir kaynak, rivayet, ayrılık ya da gerekçe eklemeyen cümle yazılmaz.

Zorunlu beş kural [şablonun başında](dosyalar/SABLON.md).

---

## 1. Veri Mimarisi (6 Birbirine Bağlı Katman)

Tüm veri dosyaları `atlas-yeni/veri/` altında UTF-8 JSON / JSONL biçimindedir. Her kayıt benzersiz bir kimliğe (`id`) sahiptir ve katmanlar birbirine bu kimliklerle bağlanır:

| Katman | Dosya | Ne tutar? |
|---|---|---|
| 1. Dönemler | `donemler.json` | 571 öncesinden 632'ye kadar 7 tarihî dönem + tek bir döneme bağlanamayan anlatılar için `donemsiz` kategorisi. |
| 2. Olaylar | `olaylar.jsonl` | Siyer kronolojisindeki her olay: kimlik, dönem, tarih/aralık, tarih güveni, yer/koordinat, tek cümle, bütüncül anlatım, kaynak ayrılıkları, giren/çıkan kişiler, önceki/sonraki olay zinciri. |
| 3. Sureler ve Sıralamalar | `sureler.json` | 114 surenin çoklu iniş sıralaması (Mısır/İbn Abbas, Nöldeke-Schwally, Bell, Bazargan, Derveze vb.) ve dönem uyumu. |
| 4. Kıssalar ve Peygamber Pasajları | `kissalar.jsonl` | Geçmiş peygamberlere ve eski topluluklara dair Kur'an pasajları: hangi peygamber/konu, hangi sure:ayet, hangi iniş dönemi, o dönemde kime (Peygamber, müminler, inkârcılar, Ehl-i Kitap, münafıklar) ne mesaj verdiği, hangi olay/koşulla kesiştiği. |
| 5. Klasik İslâmî Kaynaklar | `klasik_kaynaklar.jsonl` | Siyer, tarih, hadis, tefsir ve esbâb-ı nüzûl kayıtları. **Kök kuralı:** Aynı haberi başka bir kaynaktan aktaran eser ayrı bağımsız kanıt sayılmaz; `kok_id` veya `aktarim_yolu` açıkça yazılır. |
| 6. Eski Birincil Metinler | `eski_kaynaklar.jsonl` | Tevrat/Tanah, İnciller, Talmud, Midraş, Apokrifa, Süryani metinleri (Efrem, Yakub Serûgî, İskendername/Ye'cûc-Me'cûc vb.), Avesta/Zerdüştlük, Güney Arabistan/Arapça yazıtlar ve antik tarihçiler (Prokopios, Josephus vb.). Doğrudan birincil metin referansıyla: eski metinde ne geçer, Kur'an'da ne geçer, ortak ve farklı yanlar, Arabistan'da bilinirlik kanıtı. |
| 7. Modern Dünya Akademisi | `akademik.jsonl` | Türkçe, İngilizce, Almanca, Arapça, Farsça, Fransızca makale, tez, kitap ve projeler (URL/DOI, okuma düzeyi, temel bulgu, hangi `olay_id` / `kissa_id` / `ayet` ile bağlı olduğu). |
| 8. Çapraz Bağlar | `baglar.jsonl` | `olay ↔ ayet`, `olay ↔ kissa`, `kissa ↔ eski_kaynak`, `olay ↔ klasik_kaynak`, `olay/kissa ↔ akademik` ilişkileri. Her bağın türü (`dogrudan_nuzul`, `donem_ortami`, `sonraki_uygulama`, `eski_paralel`, `tarihi_arka_plan`, `elestiri_ayrilik`), güven derecesi (`yuksek`, `orta`, `dusuk`, `reddedildi`) ve gerekçesi zorunludur. |

---

## 2. Araştırma ve Doğrulama Kuralları

1. **Kaynak uydurulmaz:** Açılıp okunmayan hiçbir sayfa, hadis numarası, cilt/sayfa veya URL kaynak gösterilmez. Her kayıt için `erisim_yolu` (URL/DOI/arşiv kimliği) ve `okuma_durumu` (`birincil_okundu`, `ceviri_okundu`, `ozet_okundu`) açıkça belirtilir.
2. **Tarih ile bağ ayrıdır:** Bir surenin veya kıssanın tarihi yalnızca içeriğine bakılarak uydurulmaz. Tarih güveni ve bağ güveni ayrı alanlardır.
3. **Kök ayrımı:** On geç dönem eserin İbn İshak'tan veya Vâkıdî'den aktardığı tek bir rivayet on bağımsız kanıt değildir; kaynak zinciri/kökü gösterilir.
4. **Benzerlik ≠ alıntı:** Eski kutsal kitaplarda veya Avesta/Süryani metinlerinde paralel bir anlatı bulunması, doğrudan alıntı kanıtı olarak sunulmaz; "önceki metin", "Kur'an'daki anlatım", "ortak yön", "farklı yön" ve "bölgesel dolaşım kanıtı" ayrı alanlarda tarafsız yazılır.
5. **Doğrudan olaya bağlanmayan anlatılar:** Peygamber'in hayatındaki tek bir somut olaya bağlanmayan ayet veya kıssalar zorla bir olaya yapıştırılmaz; ait olduğu dönem veya `donemsiz` altında kendi bağlamıyla tutulur.
6. **Yasal kaynak sınırı:** Yalnızca yasal ve açık erişimli kaynaklar kullanılır (Sci-Hub vb. kullanılmaz).
7. **Her aşamada doğrulama:** Veri eklenen her adımdan sonra `python3 atlas-yeni/araclar/dogrula.py` çalıştırılır; 0 hata alınmadan commit/push yapılmaz.

---

## 3. Claude ve ChatGPT İçin Devir Protokolü

Herhangi bir asistan (Gemini, Claude veya ChatGPT) bu çalışmayı kaldığı yerden devralırken şu sırayı izler:

1. `git pull --rebase` ile güncel `main` dalını al.
2. `atlas-yeni/DURUM.md` dosyasını oku: en son tamamlanan aşamayı, aktif aşamadaki kalan kaynakları ve sıradaki somut adımı gör.
3. `python3 atlas-yeni/araclar/dogrula.py` çalıştır ve mevcut verinin 0 hata verdiğini doğrula.
4. Yalnızca **tek bir olayı** işle. Bitmeden sıradakine geçme.
5. İş bittiğinde:
   - `python3 atlas-yeni/araclar/dogrula.py` ile doğrula,
   - `atlas-yeni/DURUM.md` dosyasını (tamamlanan iş, eklenen kayıt sayıları, sıradaki adım) güncelle,
   - Değişiklikleri tek bir temiz commit ile GitHub `main` dalına gönder.
