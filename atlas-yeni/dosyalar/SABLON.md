# Olay Bazlı Derin Kaynak Dosyası Şablonu (`atlas-yeni/dosyalar/SABLON.md`)

Bu şablon, **Peygamber Atlası** projesindeki her bir tarihî olayın (`olaylar.jsonl`) yüzeysel özetlerle geçiştirilmemesi; bunun yerine **Kur'an, hadis, siyer, tefsir, çağdaş epigrafi, eski kutsal/tarihî metinler ve modern uluslararası akademi** katmanlarının tamamıyla tek bir derin dosyada toplanması için zorunlu standarttır.

> **Ortak Çalışma ve Devir Kuralı (Gemini ↔ ChatGPT ↔ Claude):**
> - Her olay için `atlas-yeni/dosyalar/<NNN>-<olay_id>.md` dosyası açılır (`001-O-523-necran.md`, `002-O-450-548-merib-arim.md` vb.).
> - Aynı olayın yapılandırılmış, makinece okunabilir tüm birincil tanıklıkları `atlas-yeni/veri/taniklar.jsonl` dosyasına eklenir (`dogrula.py` ve `birlesik_derle.py` tarafından doğrulanır ve `atlas.sqlite` FTS5 indeksine girer).
> - Her olay bitince `atlas-yeni/DURUM.md` içindeki **Olay Bazlı Derinleştirme Çizelgesi** güncellenir ve doğrudan `origin/main` dalına gönderilir. Kota kesintisinde sıradaki asistan `DURUM.md` satırından sıradaki olayı alır ve bu şablonla devam eder.

---

## Zorunlu 9 Bölüm Yapısı

Her `<NNN>-<olay_id>.md` dosyası şu 9 bölümü eksiksiz içerir:

### 1. Kimlik, Tarihleme ve Coğrafya
- Olay kimliği (`olay_id`), dönem (`donem_id`), coğrafi konum (modern ad + antik ad + yaklaşık koordinat).
- **Tarihleme Analizi:** Klasik İslam kaynaklarının verdiği tarih, modern epigrafi/kronoloji verisi ve varsa tarihleme çatışmaları (tek bir tarihe zorlamadan, delilleriyle).
- **Kısa Özet:** Olayı hiç bilmeyen birine 2-3 cümlede ne olduğunu anlatan net özet.

### 2. Kur'an-ı Kerim Bağlantısı
- İlgili ayetlerin **Arapça tam metni** ve **sade Türkçe anlamı** (uzun surelerde ilgili pasaj).
- İlgili surenin **nüzul sırası ve bağlamı** (Mekkî/Medenî tartışmaları, Peygamber'in hangi dönemindeki hangi psikolojik/sosyal kriz sırasında indiği).
- Ayetin bu olayla bağlantısının derecesi: `dogrudan` (açık atıf), `telmih` (güçlü işaret), `ihtilafli` (müfessirler arası görüş ayrılığı).

### 3. Klasik Hadis Kaynakları
- Kütüb-i Sitte ve erken hadis musannefatındaki rivayetler (Buhârî, Müslim, Tirmizî, Ahmed b. Hanbel, Nesâî, Beyhakî vb.).
- Her rivayet için: **Sahabî râvîsi, kitap/bâb ve hadis numarası, rivayetin tam özeti, tarik/lafız farkları ve sıhhat değerlendirmesi.**
- Hadis rivayetinin olayın tarihî akışıyla örtüştüğü ve ayrıldığı noktalar.

### 4. Klasik Siyer, Tarih ve Tabakât Karşılaştırması
- Erken siyer ve tarihçilerin rivayetlerinin yan yana karşılaştırması:
  - İbn İshâk / İbn Hişâm (*es-Sîre*),
  - Taberî (*Târîhu'r-Rusül ve'l-Mülûk*),
  - İbn Sa'd (*et-Tabakât*),
  - Belâzürî (*Ensâbü'l-Eşrâf* / *Fütûh*),
  - Ezrakî (*Ahbâru Mekke*), Vâkıdî (*el-Meğâzî*), Süheylî (*er-Ravdu'l-Ünüf*), İbn Kesîr (*el-Bidâye*).
- **Râvî ve İsnad Notu:** Haberi kimin aktardığı (ör. Vehb b. Münebbih, İbn İshâk'ın hocası Yezîd b. Ziyâd, İbn Kelbî, Urve b. Zübeyr, Zührî) ve rivayetler arasındaki temel farklar.

### 5. Klasik Tefsir İhtilafları ve Sebeb-i Nüzul Tartışmaları
- Erken ve klasik tefsirlerin ayeti nasıl yorumladığı: Mukâtil b. Süleyman, Taberî (*Câmiu'l-beyân*), Vâhidî (*Esbâbü'n-nüzûl*), Zemahşerî, Fahreddin er-Râzî, Kurtubî, İbn Kesîr.
- **Sahabe ve Tâbiîn Görüş Ayrılıkları:** Olayın kim/nerede/ne zaman olduğuna dair bütün farklı görüşler tek tek listelenir (çoğunluk görüşü + azınlık görüşleri).

### 6. Çağdaş Epigrafi ve Arkeoloji (Olay Anına En Yakın Tanıklar)
- Varsa olayla aynı yüzyıla/yıla ait taş yazıtlar (DASI, OCIANA, CIH, Ry, Ja, RIE, Murayghān, Nemâre vb.) ve arkeolojik bulgular.
- Her yazıt için: **Katalog kodu, buluntu yeri, kesin veya yaklaşık tarihi, dili/alfabesi, içeriğin özeti ve İslam kaynaklarıyla karşılaştırması.**

### 7. Birincil Eski Dinî ve Tarihî Metinler (İslam Dışı Çağdaş/Önceki Kaynaklar)
- Olayla veya ilişkili kıssayla ilgili eski metinler: Süryanice mektup ve kronikler, Yunanca/Bizans tarihçileri, Habeşçe (Ge'ez) metinler, Tevrat/Talmud/Midraş, Apokrif metinler, Avesta/Pehlevî metinleri.
- **Zorunlu Karşılaştırma Tablosu (`Ortak` vs. `Farklı` vs. `Akademik Not`):** Benzerlikleri "kopya/ödünç alma" diye kestirip atmadan; tarihsel, metinsel ve teolojik farkları soğukkanlı biçimde yan yana koyar.

### 8. Modern Uluslararası ve Türk Akademisi
- **Türkçe Akademi:** TDV İslâm Ansiklopedisi (DİA) ilgili maddeleri, DergiPark makaleleri, İSAM/doktora tezleri.
- **Uluslararası Akademi:** CNRS, Brill, Oxford, Cambridge, Corpus Coranicum, IQSA vb. güncel araştırmalar ve temel tezler.
- Kaynakların doğrulanmış künyeleri ve erişim bağlantıları.

### 9. Çapraz Bağlar, Açık Sorular ve Devir Notu
- **Siyer ve Vahiy Çapraz Bağları:** Bu olayın Peygamber'in sonraki hayatındaki hangi olaylara, hangi kıssalara ve hangi ayetlere bağlandığı (ör. 523 Necran → 614-615 Mekke işkenceleri / Burûc → 631 Necran Hristiyan Heyeti / Âl-i İmrân 61).
- **Şüpheli ve Açık Sorular:** Henüz kesinleşmemiş tarih, kimlik, metin veya tercüme soruları.
- **ChatGPT (Denetim) ve Claude (Arayüz) İçin Devir Notu:** Denetlenmesi gereken kritik iddialar ve arayüzde öne çıkarılacak görsel/karşılaştırmalı bileşenler.

---

## `atlas-yeni/veri/taniklar.jsonl` Kayıt Şeması

Her olay dosyasındaki birincil ve ikincil tanıklıklar aynı zamanda `atlas-yeni/veri/taniklar.jsonl` satırı olarak eklenir.

Zorunlu alanlar:
- `id`: Benzersiz tanık kimliği (`T-523-necran-01`, `T-523-necran-02` ...)
- `olay_id`: Bağlı olduğu olay (`olaylar.jsonl` içinde mevcut olmalı)
- `katman`: `kuran` | `hadis` | `siyer_tarih` | `tefsir` | `epigrafi` | `eski_metin` | `akademi`
- `kaynak_adi`: Eser veya yazıt adı (ör. `Sahîh-i Müslim`, `Ja 1028 (Bi'r Himâ Yazıtı)`, `Simeon of Beth Arsham — Himyer Şehitleri Mektubu`)
- `yazar_ravi`: Yazar, sahabî râvî veya yazıtı kazdıran kişi/komutan
- `yer_no`: Sure:ayet, hadis no, cilt/sayfa, yazıt kodu veya makale künyesi
- `tarih_tabakasi`: Metnin/kaynağın yazıldığı dönem (ör. `523-524 MS (çağdaş)`, `H. 3. yy / M. 9. yy`, `2010`)
- `dil`: `ar` | `tr` | `en` | `syr` | `grc` | `gez` | `xsa` | `he` | `fr` | `de`
- `ozet_ve_alinti`: Tanıklığın özeti ve varsa kısa birincil alıntı
- `ihtilaf_notu`: Diğer kaynaklarla farkı veya tartışma noktası (yoksa `""`)
- `okuma_durumu`: `birincil_okundu` | `ceviri_okundu` | `ozet_okundu` | `ikincil_aktarim`
- `baglanti`: Doğrulanmış URL (yoksa `""`)

## Doğruluk İlkeleri
1. **Uydurma yok:** Hadis numarası, cilt/sayfa numarası, Arapça metin veya URL kesin doğrulanmadıysa yazılmaz; açıkça belirtilir.
2. **Dürüst erişim etiketi:** Metnin tamamı değil özeti veya akademik aktarımı okunduysa `okuma_durumu` mutlaka `ozet_okundu` veya `ikincil_aktarim` olarak işaretlenir.
3. **Tarafsızlık:** Klasik İslam içi görüş ayrılıkları ve modern eleştirel tezler yargı dağıtmadan, delilleriyle sunulur.
