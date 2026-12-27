# Peygamber Atlası — Olay Bazlı Altın Standart Kural ve Şablon Anayasası (v2.1)

> **Statü:** Zorunlu Proje Anayasası (Proje sahibi 27 Aralık 2026'da bu düzeni seçti. v2.1 ana ilkeyi ve beş kuralı ekler.)  
> **Kapsam:** 610 öncesi arka plandan 632 vefatına kadar (`Bölüm 1` – `Bölüm 6`) her tekil tarihî olayın araştırılması, yazılması, doğrulanması, veri tabanına işlenmesi ve canlı sitede sunulması.  
> **Geçerlilik:** Gemini (Araştırma & Yazım), ChatGPT (Kaynak & Rivayet Denetimi), Claude (Canlı Site & Arayüz Uygulaması).

---

## Ana ilke

Proje sahibinin 27 Aralık 2026 kararı: **Amaç her şeyi bir anda bitirmek değil. Her olaya gereken önem verilir, olay en ayrıntılı biçimde ve her tür kaynağa ulaşarak ele alınır. İş asla basite kaçırılmaz.**

- Aynı anda tek olay çalışılır. Olay bitmeden sıradakine geçilmez, birkaç olay tek dosyada toplanmaz.
- Hız ve dosya sayısı başarı ölçüsü değildir. Kota biterse olay yarım kalır, kısaltılıp "tamamlandı" denmez.
- Ayrıntı, uzatmak değildir. Yeni bir kaynak, rivayet, ayrılık ya da gerekçe eklemeyen cümle yazılmaz.

## Zorunlu beş kural (v2.1)

1. **Denetim ayrıdır.** Yazan kendi işini onaylayamaz. Gemini'nin ya da Claude'un alt ajanları ve "Ajan 2" de yazan sayılır, onların kontrolü yalnız ön kontroldür. Onayı ChatGPT verir. Dosyanın sonuna `DENETİM: ChatGPT, YYYY-AA-GG, onaylandı` satırını ve altına hangi bilgiyi hangi kaynağı açarak kontrol ettiğini yazar. Bu satır yoksa olay siteye çıkmaz ve `dogrula.py` hata verir.
2. **Asıl kaynak açılır.** Olayın dayandığı temel ayet, hadis, siyer, tarih, tefsir ve yazıt metni açılıp okunur. Bir makaledeki dipnottan görülen eser `ikincil_aktarim` olur ve hangi makalede görüldüğü yazılır. Açılamayan temel kaynak XII. bölümde "okunmadı" diye, nedeniyle listelenir. Okunmamış eserden Arapça metin, cilt ya da sayfa aktarılmaz.
3. **Her tanığın yeri bellidir.** Bağlantısı ya da yayınevi, yıl, cilt ve sayfasıyla tam künyesi olur. Bağlantı, adı yazılan eserin kendisine gider. Başka bir makaleye gidiyorsa bu söylenir. Vikipedi kaynak sayılmaz.
4. **Bağımsız kol dardır.** Kol yalnız olayı anlatan ve başka bir koldan almayan eski tanıktır. Modern kitap ve makale kol değildir. Olayı anmayan yazıt ya da ayet kanıt değil, `arka plan` sayılır. Aynı kişiye dayanan haberler tek koldur.
5. **İniş listeleri soyla sayılır.** Birbirinden kopyalanan listeler tek oydur, mushaf tertipleri oy kullanmaz. `sure_matrisi.json` içindeki `mekki_soy` ve `medeni_soy` kullanılır. Liste sayısı ya da listelerden çıkan yüzde kanıt diye yazılmaz.

---

## 1. Temel Felsefe: Neden Her Olay Bu Standartta İşlenir?

Peygamber Atlası bir "özet ansiklopedisi" değil; **birincil kaynaklara dayalı, çok katmanlı, mekânsal (haritalı), karşılaştırmalı ve akademik atıf verilebilir bir dijital beşerî bilimler (Digital Humanities) atlasıdır.**

Her olay şu 4 temel ilke üzerine kurulur:
1. **Tam Derinlik, Sıfır Yüzeysellik:** Kısa 3–4 cümlelik özetler yasaktır. Her olay, okuyucuya hem akıcı bir tarih anlatısı hem de o anlatının dayandığı bütün birincil belgeleri (ayet, hadis, siyer, tefsir, taş yazıtı, eski metin, modern akademi) tek ekranda sunar.
2. **Kaynak Profili Esnekliği + Kural Kesinliği:** Her olayın kaynak profili farklıdır:
   - *610 öncesi Güney Arabistan olaylarında* (Necran, Me'rib, Fil) Sabîce/Ge'ez taş yazıtları ve Süryani/Bizans kronikleri baskındır.
   - *Mekke dönemi olaylarında* (İlk Vahiy, Açık Davet, İşkence, Boykot, İsrâ) Kur'an nüzul sırası (60 sıralama), Kütüb-i Sitte, İbn İshâk/İbn Sa'd/Ezrakî ve geçmiş peygamber kıssalarının evrimi baskındır.
   - *Medine dönemi olaylarında* (Medine Vesikası, Bedir, Uhud, Hendek, Hudeybiye, Necran Heyeti) Vâkıdî/meğâzî, ahkâm ayetleri, kabile ittifak haritaları ve Medine topografyası baskındır.
   - **Kesin Kural:** Bir modül o olayda mevcut değilse (ör. 613 Safâ tepesi daveti için çağdaş taş yazıtı yoksa) **asla zorlama veya uydurma bilgi yazılmaz**; o modül açıkça `"Bu olay için çağdaş epigrafik/İslam dışı birincil kayıt tespit edilmemiştir"` ibaresiyle dürüstçe kapatılır ve ağırlık mevcut birincil katmanlara verilir.
3. **Sıfır Uydurma ve Dürüst Erişim Etiketi:** Hadis numarası, cilt/sayfa, Arapça metin, yazıt kodu veya URL doğrulanmadan yazılmaz. Her tanık kaydında `okuma_durumu` dürüstçe işaretlenir: `birincil_okundu` | `ceviri_okundu` | `ozet_okundu` | `ikincil_aktarim`.
4. **Tarafsızlık ve İhtilaf Şeffaflığı:** Klasik İslam içi mezhep/müfessir ihtilafları (ör. 5 farklı Ashâb-ı Uhdûd görüşü, Fil Olayı 552 vs. 570 tarihlemesi) ve modern eleştirel tezler yargı dağıtmadan, kanıtlarıyla yan yana sunulur. Benzerlik ile "ödünç alma/etkileşim" iddiası birbirinden kesin olarak ayrılır.

---

## 2. Her Olay İçin Zorunlu Dosya Çıktıları

Bir olay tamamlandığında şu **3 çıktı** üretilir ve doğrulanıp `origin/main` dalına gönderilir:

| Çıktı | Dosya Yolu | Görevi |
|---|---|---|
| **1. Derin Monografi Dosyası** | `atlas-yeni/dosyalar/<NNN>-<olay_id>.md` | 12 modüllü uzun, editoryal ve akademik tam metin |
| **2. Yapılandırılmış Tanıklar** | `atlas-yeni/veri/taniklar.jsonl` | Olayın makinece okunabilir tüm birincil/ikincil tanıkları (SQLite FTS5 + doğrulayıcıya girer) |
| **3. Canlı Site / Önizleme** | `atlas-yeni/onizleme/olay-<NNN>-<slug>.html` *(pilot/referans)* veya canlı site verisi | Projenin gerçek haritası (`site/harita/`) + 12 modüllü müze-dergi arayüzü |

*(Ayrıca her olay bitiminde `atlas-yeni/DURUM.md` içindeki Olay Bazlı Derinleştirme Çizelgesi güncellenir.)*

---

## 3. Zorunlu 12 Modüllü Olay Mimarisi (İçerik + Sunum Standardı)

Aşağıdaki 12 modül, hem `.md` monografi dosyasının hem de canlı site olay sayfasının standart iskeletidir. Altın Standart pilot örneği: [`001-O-523-necran.md`](001-O-523-necran.md) ve [`../onizleme/olay-001-necran.html`](../onizleme/olay-001-necran.html).

### Modül I — Kimlik, Tarihleme Analizi ve Takvim Çevirisi
- **Site satırları:** `CÜMLE:` olayı hiç bilmeyene ne olduğunu söyleyen tek cümle, en çok 20 kelime. `SİTE KİMLİĞİ:` [`olaylar.md`](../../devam/isler/olaylar.md) içindeki kimlik, yoksa `yeni`.
- **Zorunlu Alanlar:** `olay_id`, `donem_id`, olay başlığı, kesin veya aralık tarih, güven derecesi (`yuksek` | `orta` | `dusuk`), coğrafi koordinat (`lat`, `lon`).
- **Tarihleme Çatışması Kuralı:** Olayın birden fazla tarihlemesi varsa (ör. Himyer 633 vs. Selevkos 835; Fil 552 vs. 570; Bedir Ramazan H. 2) hepsi delilleriyle yan yana verilir.
- **Takvim Çevirisi:** İlgili takvimler (Miladi, Hicrî / HÖ, Himyer, Selevkos) eşleştirilir.

### Modül II — Gerçek Coğrafya ve Harita Katmanı (`site/harita/` Zorunluluğu)
- **Zorunlu Kaynak:** Şematik/çizim harita yerine daima projenin kendi gerçek arazi haritası ([`site/harita/kare/arazi.json`](../../site/harita/kare/arazi.json) + `g0/g1/g2/hicaz/mekke/medine` karoları) kullanılır.
- **Zorunlu Unsurlar:**
  - Gerçek enlem-boylam pinleri (olay yeri + bağlantılı şehirler/rotalar),
  - Hareket/sefer/göç/vahiy rotaları (varsa zaman katmanlarıyla),
  - Yakınlaştır/uzaklaştır (zoom), sürükle-kaydır (pan) ve hazır bölge odakları,
  - Her şehir noktasına tıklayınca o yerin bu olaydaki rolü ve birincil kaynakları.

### Modül III — Eşzamanlı Dünya Tarihi Bandı (Synchronoptic World Band)
- Olay yaşanırken aynı yıllarda çevredeki büyük merkezlerde ne oluyordu?
- Standart 5 eksen (olaya göre uyarlanır): **Bizans (Konstantinopolis)** · **Sâsânî (Medâin)** · **Aksum / Yemen** · **Hîre / Gassân (Sınır Krallıkları)** · **Mekke / Medine (Hicaz)**.
- Amaç: Siyeri boşlukta değil, Geç Antik Çağ dünya tarihinin içinde okutmak.

### Modül IV — Uzun Editoryal Monografi + Kenar Notları (Edward Tufte Sidenotes)
- Kısa madde işaretleri yerine **akıcı, edebi, akademik bir tarih anlatısı** (en az 500–1200 kelime; büyük dönüm noktalarında daha uzun).
- **Yapı:** Öncesi (nedenler/arka plan) → Olayın akışı (sahneler) → Hemen sonraki sonuçlar → Peygamber'in hayatı ve vahiy için uzun vadeli anlamı.
- **Kenar Notları (Sidenotes):** Masaüstünde metnin sağ boşluğunda; kavram etimolojisi, isnad notları, paralel rivayetler ve kritik akademik uyarılar metni bölmeden akıtılır.

### Modül V — Kur'an Bağlantısı (Sefaria Modeli + 60 Nüzul Sıralaması Bandı)
- **Ayet Metni:** İlgili pasajın doğrulanmış **Arapça tam metni** + **sade Türkçe anlamı**.
- **Sefaria Etkileşimi:** Okuyucu her ayet grubuna tıkladığında, o ayete özel sahabe/tâbiîn tefsir ihtilafları ve siyer bağlamı yan panelde açılır.
- **60 Nüzul Sıralaması Bandı:** [`atlas-yeni/birlesik/sure_matrisi.json`](../birlesik/sure_matrisi.json) verisinden ilgili surenin gerçek istatistikleri çekilir: soylara göre Mekkî/Medenî sayısı (`mekki_soy`, `medeni_soy`), Mısır sırası, medyan sıra, en erken–en geç sıra, Nöldeke dönemi.
- **Bağlantı Derecesi:** `dogrudan` (açık nüzul sebebi) | `telmih` (güçlü işaret) | `ihtilafli` | `bag_yok` (Kur'an'da geçmeyen saf tarihî olay).

### Modül VI — Klasik Hadis, Siyer, Tarih ve Tabakât (Orijinal Metin + Türkçe)
- **Hadis:** Kütüb-i Sitte ve erken musannefat (Buhârî, Müslim, Tirmizî, Ebû Dâvûd, Nesâî, İbn Mâce, Ahmed b. Hanbel, Beyhakî *Delâil*). Her rivayette: sahabî râvî, tam isnad hattı, hadis no, sıhhat durumu ve temel Arapça cümleler ("Orijinal Metni Gör" açılır kutusuyla).
- **Siyer & Tarih:** İbn İshâk / İbn Hişâm (*es-Sîre*), Taberî (*Târîh*), İbn Sa'd (*et-Tabakât*), Vâkıdî (*el-Meğâzî*), Belâzürî (*Ensâb*/*Fütûh*), Ezrakî (*Ahbâru Mekke*), Süheylî (*er-Ravdu'l-Ünüf*), İbn Kesîr (*el-Bidâye*).
- **Tefsir İhtilafları:** Mukâtil, Taberî (*Câmiu'l-beyân*), Vâhidî (*Esbâbü'n-nüzûl*), Zemahşerî, Râzî, Kurtubî, İbn Kesîr'deki tüm sahabe/tâbiîn görüş ayrılıkları listelenir.

### Modül VII — N Bağımsız Aktarım ve İsnad Ağacı (Transmission Graph)
- Olayın bize kaç bağımsız koldan ulaştığını gösteren görsel şecere (ör. Taş Yazıtı / İslam Dışı Çağdaş Metin / Merfû Hadis Senedi / Klasik Siyer-Tarih Râvîleri).
- Amaç: Tek bir rivayete mi, yoksa birbirinden bağımsız birkaç kola mı dayandığını tek bakışta göstermek.

### Modül VIII — Çağdaş Epigrafi, Arkeoloji ve Birincil Eski Metinler Vitrini
- **Epigrafi & Arkeoloji:** DASI, OCIANA, CIH, Ry, Ja, RIE, Murayghān, Nemâre, el-Uhdûd, Me'rib vb. katalog kodları, tarihleri, dilleri ve transliterasyon anahtar kelimeleri.
- **Eski Kutsal & Tarihî Metinler:** Tevrat/Talmud/Midraş, İncil/Apokrif, Süryani kronikleri, Bizans/Yunan tarihçileri, Habeşçe metinler, Avesta/Pehlevî kaynakları.
- *Olayda yoksa:* Dürüstçe `"Bu olay için çağdaş epigrafi/İslam dışı metin bulunmamaktadır"` yazılır.

### Modül IX — Sinoptik Karşılaştırma ve Görsel Veri Analizi
- **3 Sütunlu (veya N Sütunlu) Karşılaştırma Tablosu:** Aynı olayı farklı kaynak geleneklerinin nasıl anlattığı (Tarih, Fail, Ayrıntı, Sayılar, Teolojik Çerçeve, Sonuç) satır satır yan yana konulur.
- **Nicel/Görsel Kıyas:** Varsa kurban sayısı, asker sayısı, mesafe, yıl farkı gibi veriler görsel çubuk/zaman grafiğiyle gösterilir.

### Modül X — Kişi, Kabile & İttifak Ağı + Kıssa Evrimi Köprüsü
- **Kişi & Kabile Kartları:** Olaydaki kilit aktörlerin ve kabilelerin (ör. Himyer, Benî Hâris, Kureyş, Aksum, Lahmîler) rolleri, ittifak/çatışma ilişkileri ve geçtiği kaynaklar.
- **Kıssa Evrimi Köprüsü:** Olayla aynı surede veya bağlamda geçen geçmiş peygamber/toplum kıssalarının (ör. Firavun, Semûd, Musa, Yunus, Yusuf, İbrahim, Daniel 3) Peygamber'in diğer dönemlerinde hangi mesajla tekrarlandığı.

### Modül XI — Modern Uluslararası & Türk Akademisi + Açık Sorular
- **Uluslararası:** Brill, Oxford, Cambridge, CNRS, Corpus Coranicum, IQSA, EI²/EI³/EQ.
- **Türkçe:** TDV İslâm Ansiklopedisi (DİA — cilt/sayfa ile), DergiPark, İSAM/tezler.
- **Açık Sorular:** Akademinin hâlâ tartıştığı, kesinleşmemiş 2–4 bilimsel soru.

### Modül XII — Doğrulanmış Tanık Arşivi ve Araştırmacı Araçları
- Olayın `taniklar.jsonl` içindeki bütün kayıtları; katman filtresi (`kuran`, `hadis`, `siyer_tarih`, `tefsir`, `epigrafi`, `eski_metin`, `akademi`), **okuma durumu filtresi** (`birincil_okundu`, `ceviri_okundu`, `ozet_okundu`, `ikincil_aktarim`), anlık metin arama ve her kayıt için **tek tıkla İSNAD 2 / APA 7 Akademik Atıf Kopyala** düğmesi.

---

## 4. `atlas-yeni/veri/taniklar.jsonl` Zorunlu Kayıt Şeması

Her kayıt tek satır JSON olarak yazılır ve `python3 atlas-yeni/araclar/dogrula.py` tarafından denetlenir:

```json
{
  "id": "T-<yil>-<slug>-<NN>",
  "olay_id": "<olaylar.jsonl icindeki kimlik>",
  "katman": "kuran | hadis | siyer_tarih | tefsir | epigrafi | eski_metin | akademik",
  "kaynak_adi": "Eser, sure veya yazıt adı",
  "yazar_ravi": "Yazar, sahabî râvî veya yazıtı kazdıran",
  "yer_no": "Sure:ayet, hadis no, cilt/sayfa, yazıt kodu veya makale künyesi",
  "tarih_tabakasi": "Metnin yazıldığı dönem (ör. 523 MS, H. 3. yy, 2010)",
  "dil": "ar | tr | en | syr | grc | gez | xsa | he | fr | de",
  "ozet_ve_alinti": "Tanıklığın özeti ve varsa doğrulanmış kısa alıntı",
  "ihtilaf_notu": "Diğer kaynaklarla farkı veya tartışma noktası (yoksa boş string)",
  "okuma_durumu": "birincil_okundu | ceviri_okundu | ozet_okundu | ikincil_aktarim",
  "baglanti": "Doğrulanmış URL (yoksa boş string)"
}
```
*(Not: `katman` alanı için `sema.json`'daki geçerli değer: `akademi`.)*

---

## 5. Ekip İş Bölümü ve Kota Kesintisi Devir Protokolü

1. **Gemini ve Claude (Araştırma & Monografi Yazımı):**
   - [`atlas-yeni/DURUM.md`](../DURUM.md) içinde kendisine ayrılmış ilk olayı alır, `çalışılıyor (adı)` yazıp yazmadan önce gönderir.
   - Olayın `devam/isler/paket/` içindeki kaynak kayıtlarını başlangıç olarak okur, onlarla yetinmez.
   - Birincil kaynakları (Kur'an, hadis, siyer, tefsir, epigrafi, eski metinler, DİA/DergiPark, uluslararası akademi) doğrular.
   - `<NNN>-<olay_id>.md` + `taniklar.jsonl` kayıtlarını yazar.
   - `python3 atlas-yeni/araclar/dogrula.py`, `python3 atlas-yeni/araclar/birlesik_derle.py` ve `python3 sistem/araclar/sistem.py denetle` çalıştırır (hepsi 0 hata).
   - `DURUM.md` çizelgesinde denetimi `ChatGPT bekleniyor` yapar, onay yazmaz ve hemen `origin/main` dalına push eder.
2. **ChatGPT (Kaynak & Rivayet Denetimi):**
   - `DURUM.md`'de `ChatGPT bekleniyor` olan en küçük numaralı olayı alır.
   - Arapça harekeleri, hadis numaralarını, isnadları, cilt/sayfa künyelerini ve `okuma_durumu` dürüstlüğünü denetler; hata varsa düzeltir. Dosyanın sonuna birinci kuraldaki `DENETİM:` satırını yazar, çizelgeyi `onaylandı (ChatGPT)` yapar. Doğrulanamıyorsa `geri gönderildi: neden` yazar, yazan önce onu düzeltir.
3. **Claude (Canlı Site & Arayüz Uygulaması):**
   - ChatGPT'nin onayladığı ve `Arayüz: bekliyor` olan olayı alır; [`../onizleme/olay-001-necran.html`](../onizleme/olay-001-necran.html) Altın Standart tasarımını ve `site/harita/` haritasını kullanarak canlı Cloudflare Workers sitesine (`https://peygamber-atlasi.bunyaminatalay07.workers.dev`) entegre eder.
4. **Kota Kesintisi Kuralı:** Yarım kalan olay `çalışılıyor` diye, hangi bölümde kalındığı yazılarak gönderilir. Her tekil olay tamamlandığında beklenmeden `origin/main`'e gönderilir. Sıradaki asistan `git pull` sonrası `atlas-yeni/DURUM.md` tablosuna bakarak tam kaldığı olay numarasından devam eder.
