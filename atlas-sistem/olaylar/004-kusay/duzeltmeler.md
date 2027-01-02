# 004 Kusay ve Dârünnedve — Düzeltme Raporu

**Tarih:** 28 Aralık 2026  
**Yazan / Düzelten:** Kalfa Gemini  
**Temel:** `olaylar/004-kusay/hatalar.md` (5 ağır, 8 orta, 2 hafif = **15 bulgu**)  
**Yedek:** Değişiklik öncesinde `metin.md`, `taniklar.jsonl` ve `envanter.md` dosyaları `olaylar/004-kusay/yedek-ilk-teslim/` klasörüne kopyalandı.  
**Özet Sonuç:** **15 / 15 bulgu kapandı (0 açık, 0 itiraz).** Tanık sayısı 36'dan **42**'ye çıkarıldı (`T-440-kusay-01` .. `T-440-kusay-42`). `python3 -I olay_kontrol.py olaylar/004-kusay/metin.md olaylar/004-kusay/taniklar.jsonl` sonucu **`HATA=0 UYARI=1`** (yalnızca beklenen bağımsız onay satırı uyarısı; kendi metnime onay satırı konmadı).

---

## Ağır Bulgular (5 / 5 Kapandı)

### 1. Ağır • Taberî 9:19 Kurazî / Hasan / Şa'bî ayrımı ve Müslim 1879 teşhis sınırı
- **Hedef:** Eski `metin.md` 250–258; `T-440-kusay-04`, `T-440-kusay-19`.
- **Doğrulanan kaynak:** `ar-tafsir-al-tabari/9/19.json` (`16557–16566`) ve `ara-muslim/sections/33.json` (`1879.01–02`).
- **Yapılan değişiklik:**
  - `T-440-kusay-19` içindeki birleşik alıntı kaldırıldı; **el-Kurazî (`16563`)** övünme sahnesi, **Hasan-ı Basrî (`16561`, `16564`)** ayet sonrası Abbâs'ın sorusu + Hz. Peygamber'in cevabı (`«أقيموا على سقايتكم، فإن لكم فيها خيرًا»`) ve **eş-Şa'bî (`16562`)** (cevap bölümü bulunmadığı açıkça yazılarak) ayrı alıntı ve numaralarla ayrıldı.
  - `metin.md` **satır 248–259** (Modül VI §6.3) güncellendi: Müslim 1879'daki (`T-440-kusay-04`) adsız minber kişilerinin bu rivayetlerle teşhis edilmediği, Taberî'deki Bedir esareti (`16558` İbn Abbâs, `16566` ed-Dahhâk), Kurazî (`16563`), Süddî (`16565`), Hasan (`16561`, `16564`) ve Şa'bî (`16562`) rivayetlerinin **alternatif nüzul bağlamları** olduğu yazıldı; Şa'bî (`16562`) Hasan'dan ayrılarak 6. satıra alındı ve cevap içermediği belirtildi.
  - `T-440-kusay-04` `ihtilaf_notu` ve `envanter.md` sıra 19 aynı doğrultuda düzeltildi.
- **Durum:** **Kapandı.**

### 2. Ağır • Kâbe anahtarı iadesindeki "zalim" sözü ve teslim/nüzul farkları
- **Hedef:** Eski `metin.md` 134 (raporda 133), 182, 224, 338 (ve tekrarları: 140, 379); `T-440-kusay-08`, `T-440-kusay-13`, `T-440-kusay-14`, `T-440-kusay-20`, `T-440-kusay-21`.
- **Doğrulanan kaynak:** Belâzürî `1/60` (`shamela.ws/book/9773/78`), Taberî `4:58` (`9846–9847`), Ezrakî `1/111` (`shamela.ws/book/9621/106`), Kurtubî `4:58`.
- **Yapılan değişiklik:**
  - `metin.md` **satır 134, 140, 224, 341, 382** ile `T-440-kusay-08, T-440-kusay-13, T-440-kusay-14, T-440-kusay-20, T-440-kusay-21` kayıtlarında ortak konuşma ve ortak teslim anlatısı kaynaklara göre ayrıldı:
    - **Belâzürî (`1/60`)** ve **Taberî (`9846`, İbn Cüreyc):** `Nisâ 4:58` üzerine anahtarın **Osmân b. Talha**'ya verildiği kaydedilir (Belâzürî'de Şeybe görevi sonradan üstlenir); ikisinde de *"zalim"* sözü yoktur.
    - **Taberî (`9847`, ez-Zührî):** Nüzul gerekçesi belirtmez, yalnız anahtarın teslimini ve *"Ona yardım edin"* (`أعينوه`) çağrısını aktarır. `metin.md` **satır 182**'de nüzul gerekçesi yalnız `9846`'ya bağlandı.
    - **Ezrakî (`1/111`):** Anahtarın Osmân'a teslimi, aileye çoğul hitap (`«خُذُوهَا يَا بَنِي أَبِي طَلْحَةَ... لَا يَنْزِعُهَا مِنْ أَيْدِيكُمْ إِلَّا ظَالِمٌ»`) ve sonrasında Şeybe b. Osmân'ın Mekke'de kalarak hicâbeyi yürütmesi ayrı ayrı yazıldı.
    - **Kurtubî (`4:58`):** Osmân ile Şeybe'yi birlikte çağırıp ikisine tesniye kipinde (`«خُذَاهَا... لَا يَنْزِعُهَا مِنْكُمْ إِلَّا ظَالِمٌ»`) hitap ettiği belirtildi.
- **Durum:** **Kapandı.**

### 3. Ağır • İbn Kesîr'in Ebû Tâlib rivayetini münker sayması
- **Hedef:** Eski `metin.md` 180; `T-440-kusay-22`.
- **Doğrulanan kaynak:** `ar-tafsir-ibn-kathir/8/30.json`.
- **Yapılan değişiklik:**
  - `metin.md` **satır 180** ve `T-440-kusay-22` (`ozet_ve_alinti` ve `ihtilaf_notu`) güncellendi: İbn Kesîr'in Ubeyd b. Umeyr / Muttalib b. Ebî Vedâa rivayetindeki Ebû Tâlib sahnesini aktardıktan sonra açıkça **`«غَرِيبٌ جِدًّا، بَلْ مُنْكَرٌ»`** ("son derece garîb, hatta münker") saydığı ve iki gerekçesi —(1) ayetin **Medenî** olması, (2) Kureyş toplantısının **Ebû Tâlib'in ölümünden yaklaşık üç yıl sonra hicret gecesi** gerçekleşmesi— hem paragrafa hem tanığa eklendi.
- **Durum:** **Kapandı.**

### 4. Ağır • Enfâl 8:30 isim dağılımı, Kurtubî/Taberî ayrımı ve T21 birleşik alıntısının bölünmesi
- **Hedef:** Eski `metin.md` 180 (ve ilgili atıflar: 135, 140, 181, 310, 342, 382); `T-440-kusay-18`, `T-440-kusay-21`, yeni `T-440-kusay-37`, `T-440-kusay-38`.
- **Doğrulanan kaynak:** `ar-tafsir-ibn-kathir/8/30.json`, `ar-tafsir-al-tabari/8/30.json`, `ar-tafseer-al-qurtubi/8/30.json`, `ar-tafseer-al-qurtubi/9/19.json`, `ar-tafseer-al-qurtubi/4/58.json`.
- **Yapılan değişiklik:**
  - `metin.md` **satır 180**'de bağlama/hapsetme/ikisi şeklindeki toplu isim dağılımı **İbn Kesîr**'e (`T-440-kusay-22`), ayrı ayrı rivayet numaraları **Taberî**'ye (`15956` İbn Abbâs, `15957` Mücâhid, `15958–15959` Katâde/Miksem; `15960` es-Süddî; `15961` Atâ ve Abdullah b. Kesîr; `15962` İbn Zeyd; `15963` Ubeyd b. Umeyr; `15969` es-Süddî / Dârünnedve — `T-440-kusay-18`) bağlandı.
  - **Kurtubî** tek tanıkta birleştirilmeyip surelere göre üçe ayrıldı: `T-440-kusay-21` yalnız **Nisâ 4:58**, yeni `T-440-kusay-37` yalnız **Enfâl 8:30** (Dârünnedve + hapsetme anlamı + Katâde, Abdullah b. Kesîr, Ebân b. Tağlib ve Ebû Hâtim görüşleri; üçlü isim listesinin Kurtubî'de olmadığı belirtildi), yeni `T-440-kusay-38` yalnız **Tevbe 9:19** (kıraat farkları). Böylece iki ayrı surenin cümlelerinin tek Arapça alıntıda birleştirilmesi tamamen kaldırıldı.
- **Durum:** **Kapandı.**

### 5. Ağır • Belâzürî toplu haberi (`قالوا:`), Ezrakî–İbn İshâk ortak aktarımı ve 4 bağımsız kol uyarısı
- **Hedef:** Eski `metin.md` 274–284, 304–306 (ve tekrarları: 127, 131, 231–232, 241, 332, 339–340); `T-440-kusay-13`, `T-440-kusay-14`, `T-440-kusay-15`, `T-440-kusay-16`; `envanter.md` sıra 13, 21.
- **Doğrulanan kaynak:** Belâzürî `1/57` (`shamela.ws/book/9773/75`) ve `1/64` (`shamela.ws/book/9773/82`); Ezrakî `1/103` (`shamela.ws/book/9621/98`) ve `1/109` (`shamela.ws/book/9621/104`).
- **Yapılan değişiklik:**
  - `metin.md` **satır 127, 131, 231, 241, 265, 275, 307, 332, 339–340** ve `T-440-kusay-13` kaydında Belâzürî `1/64` kura ve Ebû Tâlib borç paragrafının İbnü'l-Kelbî veya Ebû Ubeyde isnadı taşımadığı, Belâzürî'nin toplu aktarım ifadesiyle (`«قالوا:»`) açıldığı ve `1/57`'deki ayrı Ebû Gubşân satış haberinin (`Ebû Ubeyde`) borca isnat edilemeyeceği açıkça ayrıldı.
  - `metin.md` **satır 232, 265, 283, 298, 306, 309** ve `T-440-kusay-14` kaydında Ezrakî'nin `1/103` (`يزيد أحدهما على صاحبه`) ve `1/109` (`ثم رجع إلى حديث ابن جريج ومحمد بن إسحاق`) pasajlarında İbn Cüreyc ile İbn İshâk'ı birleştirdiği gösterildi; Modül VII Mermaid diyagramına `K1 -. "ortak aktarım: İbn Cüreyc + İbn İshâk (1/103, 1/109)" .-> K4` bağlantısı eklendi.
  - Modül VII başlığı ve girişi dört grubun "bağımsız dört kanıt" olmadığını açıkça belirtecek şekilde yenilendi (`metin.md` **satır 263–310**).
- **Durum:** **Kapandı.**

---

## Orta Bulgular (8 / 8 Kapandı)

### 6. Orta • Tarihleme yöntemi, 5 baba-oğul aralığı hesabı ve 569–571 tanığı
- **Hedef:** Eski `metin.md` 22–32; `T-440-kusay-24`, `T-440-kusay-25`, `T-440-kusay-30`, yeni `T-440-kusay-39`; `envanter.md` sıra 3–4.
- **Doğrulanan kaynak:** KÜRE *Kusay b. Kilâb*, *Dârünnedve*, *Abdümenâf b. Kusay* ve *Fil Vak'ası* (`kureansiklopedi.com/tr/detay/fil-vakasi`).
- **Yapılan değişiklik:**
  - `T-440-kusay-24` ve `T-440-kusay-25`'in ~440 ve ~480 tarihlerini verdiği fakat 25–35 yıl yöntemini belirtmediği; `T-440-kusay-30`'un Abdümenâf için ~430 doğum tahmini verdiği fakat evlilik/yönetim yılı çıkarmadığı hem metinde (`metin.md` **satır 22–32**) hem tanık notlarında belirtildi.
  - 25–35 yıl hesabı açıkça **editörün şematik kuşak denemesi** olarak ayrıldı; 5 baba-oğul aralığı (`570 − 5×35 = 395`, `570 − 5×25 = 445` → Kusay doğumu) ve 4 aralık (`570 − 4×35 = 430`, `570 − 4×25 = 470` → Abdümenâf doğumu) düzeltildi; "420'lerde evlilik" çıkarımı kaldırıldı ve bunların **doğum varsayımları** olduğu vurgulandı.
  - 569–571 doğum aralığı için ayrı tanık **`T-440-kusay-39`** (KÜRE *Fil Vak'ası*, Mustafa Fayda) eklendi ve `metin.md` **satır 24, 30, 32, 400**'de bağlandı.
- **Durum:** **Kapandı.**

### 7. Orta • Bizans satırı: "çocuksuz" ifadesinin kaldırılması ve I. Leo / II. Leo / Zeno saltanatlarının geri alınması
- **Hedef:** Eski `metin.md` 70; `T-440-kusay-34`, yeni `T-440-kusay-40`, `T-440-kusay-41`; `envanter.md` sıra 7.
- **Doğrulanan kaynak:** CNG Licinia Eudoxia (`cngcoins.com/Article.aspx?ArticleID=391`), Catholic Encyclopedia *The Byzantine Empire* (Ernst Gerland, `newadvent.org/cathen/03096a.htm`), KÜRE *Bizans*.
- **Yapılan değişiklik:**
  - `metin.md` **satır 70** ve `T-440-kusay-34`'ten "çocuksuz" ifadesi kaldırıldı; II. Theodosius'un kızı **Licinia Eudoxia** (`T-440-kusay-40`) nedeniyle yalnız erkek vâris bırakmadan öldüğü yazıldı.
  - Eski metin satır 48'deki **I. Leo (457–474)** ve **Zeno (474–491)** (aradaki kısa **II. Leo [474]** ile birlikte) tek kesintisiz saltanat gibi birleştirilmeden ayrı saltanatlar hâlinde `T-440-kusay-41` ile kaynaklandırılarak geri alındı.
- **Durum:** **Kapandı.**

### 8. Orta • Sâsânî satırı: III. Hürmüz (457–459), I. Fîrûz (459–484) ve kaynak ihtilafı
- **Hedef:** Eski `metin.md` 72; `T-440-kusay-35`, yeni `T-440-kusay-42`; `envanter.md` sıra 8.
- **Doğrulanan kaynak:** *Encyclopaedia Iranica — Sasanian i. History* (A. Shapur Shahbazi, `iranicaonline.org/articles/sasanian/i-history/`) ve KÜRE *Sâsânîler*.
- **Yapılan değişiklik:**
  - `T-440-kusay-42` eklendi; `metin.md` **satır 72** ve `envanter.md` **sıra 8**'de eski metin satır 50'deki **459–484** Fîrûz aralığı ve aradaki **III. Hürmüz (457–459)** saltanatı *Encyclopaedia Iranica* dayanağıyla geri alındı; KÜRE *Sâsânîler*'in (`T-440-kusay-35`) III. Hürmüz'ü anmadan 457'de doğrudan Fîrûz'a geçmesiyle oluşan ihtilaf ve II. Yezdicerd'in 439–457 / 438–457 farkı açıkça gösterildi.
- **Durum:** **Kapandı.**

### 9. Orta • Buhârî 1635 ve Müslim 3179 Arapça alıntılarındaki sessiz düşmeler
- **Hedef:** Eski `metin.md` 219; `T-440-kusay-06`, `T-440-kusay-07`.
- **Doğrulanan kaynak:** `ara-bukhari/sections/25.json` (`1635`) ve `ara-muslim/sections/15.json` (`3179`).
- **Yapılan değişiklik:**
  - Buhârî 1635'te (`metin.md` **satır 219** ve `T-440-kusay-06`) iki söz arasındaki anlatıcı geçişi **`ـ ثُمَّ قَالَ ـ`** (ve `metin.md` satır 219'da tüm Arapça metin eksiksiz) geri alındı.
  - Müslim 3179'da (`T-440-kusay-07`) İbn Abbâs'tan sonra düşen hamd ve ihtiyaç/cimrilik reddi (**`الْحَمْدُ لِلَّهِ مَا بِنَا مِنْ حَاجَةٍ وَلاَ بُخْلٍ`**) ile sorunun devamı (`أَمِنْ حَاجَةٍ بِكُمْ أَمْ مِنْ بُخْلٍ`) tam olarak geri alındı.
- **Durum:** **Kapandı.**

### 10. Orta • Belâzürî (T13), Ezrakî (T14) ve Ezrakî zeyli (T15) Arapça alıntı hassasiyeti
- **Hedef:** Eski `metin.md` 242–244; `T-440-kusay-13`, `T-440-kusay-14`, `T-440-kusay-15`.
- **Doğrulanan kaynak:** Belâzürî `1/64` (`shamela.ws/book/9773/82`), Ezrakî `1/109` (`shamela.ws/book/9621/104`), Ezrakî zeyli `2/110` (`shamela.ws/book/9621/493`) ve `2/113` (`shamela.ws/book/9621/496`).
- **Yapılan değişiklik:**
  - `T-440-kusay-13` (ve `metin.md` **satır 241–242**) içinde Muttalib'in vasiyeti (`بوصية`) ve Abbâs'ın nesebi (`بن عبد المطلب`) ile `قالوا:` ibaresi eksiksiz korundu; eksiltme işaretleri tam kesinti yerlerine kondu.
  - `metin.md` **satır 244** ve `T-440-kusay-14`'te dijital metindeki `يَقْصِمَ` okuması korunup köşeli parantezle **`يَقْصِمَ [يَقْسِمَ]`** biçiminde gösterildi ve `ihtilaf_notu`'nda açıklandı.
  - `T-440-kusay-15`'te dijital metindeki `أَحَدٍ` okuması korunup köşeli parantezle **`أَحَدٍ [إِحْدَى]`** biçiminde gösterildi ve `ihtilaf_notu`'nda açıklandı.
- **Durum:** **Kapandı.**

### 11. Orta • Fâkihî (T16) haberlerinin ayrılması ve kayıp kısımdan derlenmiş ek künyesi
- **Hedef:** Eski `metin.md` 121–122, 233 (ve tekrarları: 285, 309, 330–331); `T-440-kusay-16`.
- **Doğrulanan kaynak:** Fâkihî `c. 5`, `el-Mülhaku'l-evvel` girişi (`shamela.ws/book/27/1689–1690`), `5/172` no. 96 (`27/1745`), `5/173–174` no. 97 (`27/1746–1747`), `5/176` no. 101 (`27/1749`).
- **Yapılan değişiklik:**
  - `T-440-kusay-16` künyesinde c. 5, s. 169–178'in Fâkihî'nin günümüze ulaşmayan birinci kısmından muhakkik İbn Dehîş'in sonraki kaynaklardan (özellikle *Şifâü'l-garâm*) derlediği **`el-Mülhaku'l-evvel: Nusûs mine'l-kısmi'l-mefkûd`** eki olduğu açıkça yazıldı.
  - Kureyş büyüklerinin haberi (`5/172`, no. 96), Ümmü Seleme aktarımı (`5/173–174`, no. 97 — `وعبد مناف، بمناف` adlandırması korunarak) ve İbn Şihâb ez-Zührî yolu (`5/176`, no. 101) hem `T-440-kusay-16`'da üç ayrı alıntıyla hem de `metin.md` **satır 121–122 ve 233**'te birbirinden ayrı sunuldu.
- **Durum:** **Kapandı.**

### 12. Orta • Rifâde 1/4 paydasının düzeltilmesi ve 100 miskal ölçülerinin ayrılması
- **Hedef:** Eski `metin.md` 337, 352; `T-440-kusay-11`, `T-440-kusay-28`.
- **Doğrulanan kaynak:** KÜRE *Rifâde* (`kureansiklopedi.com/tr/detay/rifade`) ve İbn Sa'd `1/64` (`shamela.ws/book/1686/62`).
- **Yapılan değişiklik:**
  - `metin.md` **satır 340** ve `T-440-kusay-28`'de Hâşim'in kendi malından karşıladığı dörtte birlik (`1/4`) payın yalnız rifâde değil **sikâye ve rifâde toplamı** için olduğu düzeltildi.
  - `metin.md` **satır 355–356**'da iki ölçü iki ayrı satır ve ayrı kaynağa bağlandı: **İbn Sa'd (`1/64`, `T-440-kusay-11`)** varlıklı bir Kureyş grubunun (`أهل يساره`) **kişi başı 100 Heraklius miskali** göndermesi; **KÜRE *Rifâde* (`T-440-kusay-28`)** rifâde bütçesine katılımda **100 miskal üst sınır** rivayeti (ve `1/4` toplam payı).
- **Durum:** **Kapandı.**

### 13. Orta • Dârünnedve adının ayet/hadisten ayrılması ve 7. yy → 5. yy kesintisiz devam uyarısı
- **Hedef:** Eski `metin.md` 307, 315, 339 (ve tekrarları: 17, 135, 140, 156, 265, 290–292, 335, 382); `T-440-kusay-01`, `T-440-kusay-02`, `T-440-kusay-05`, `T-440-kusay-08`.
- **Doğrulanan kaynak:** `Enfâl 8:30`, `Tevbe 9:19`, `Nisâ 4:58`, `Buhârî 4289` vd., Taberî `8:30` (`15969`), Kurtubî `8:30`.
- **Yapılan değişiklik:**
  - `metin.md` **satır 17, 135, 140, 156, 265, 290–292, 310, 318, 335, 342, 382**'de Dârünnedve adının `Enfâl 8:30`'da veya Kütüb-i Sitte anahtar/sikâye hadislerinde geçmediği, ayetin tuzağı bildirdiği ve bina adının **Taberî (`8:30`, `15969`), Kurtubî (`8:30`) ve siyer** rivayetlerinden geldiği açıkça ayrıldı.
  - Modül VII, VIII ve IX'da 7. yüzyıl başındaki uygulamaların tek başına 5. yüzyıldan kesintisiz devamı kanıtlamadığı açıkça belirtildi; §9.2 başlığındaki "Kesintisiz" ifadesi *"Klasik Kaynaklarda Görev Devir Zinciri"* olarak düzeltildi.
- **Durum:** **Kapandı.**

---

## Hafif Bulgular (2 / 2 Kapandı)

### 14. Hafif • İbn Hişâm alıntı başlığı (`1/124–125`)
- **Hedef:** Eski `metin.md` 237–240; `T-440-kusay-09`.
- **Doğrulanan kaynak:** İbn Hişâm `1/124` (`shamela.ws/book/23833/147`) ve `1/125` (`shamela.ws/book/23833/148`).
- **Yapılan değişiklik:** `metin.md` **satır 237 ve 239**'daki başlık `1/124–125` yapıldı; `T-440-kusay-09` `yer_no` alanında `s. 124–125` belirtildi.
- **Durum:** **Kapandı.**

### 15. Hafif • Tam tanık kimlikleri ve Modül XI tekil DİA/KÜRE künye satırları
- **Hedef:** Eski `metin.md` 271–290, 390–392 (ve satır 425; `envanter.md` 22–26, 34).
- **Doğrulanan kaynak:** `KURALLAR-v3.md` Kural 6 ve 12.
- **Yapılan değişiklik:**
  - `metin.md` Mermaid şemasındaki (`satır 271–292`) ve Modül XII'deki (`satır 433`) bütün çıplak tanık numaraları (`12`, `13`, `15`, `03`) tam kimliğe (`T-440-kusay-12`, `T-440-kusay-13`, `T-440-kusay-15`, `T-440-kusay-03`) çevrildi; `envanter.md`'deki çıplak numaralar da temizlendi.
  - Modül XI (`metin.md` **satır 392–400**) içinde *Sikâye* (`T-440-kusay-26`), *Hicâbe* (`T-440-kusay-27`), *Rifâde* (`T-440-kusay-28`), *Hilfü'l-Mutayyebîn* (`T-440-kusay-29`), *Abdümenâf b. Kusay* (`T-440-kusay-30`), *Mekke* (`T-440-kusay-33`) ve yeni eklenen *Fil Vak'ası* (`T-440-kusay-39`) için ayrı birer künye satırı açıldı.
- **Durum:** **Kapandı.**

---

## Yeni Eklenen / Ayrılan Tanıklar ve Açılamayan Kaynaklar

- **Yeni tanık kayıtları (`T-440-kusay-37` .. `T-440-kusay-42`):**
  - `T-440-kusay-37`: el-Kurtubî — Enfâl 8:30 (`ar-tafseer-al-qurtubi/8/30.json`)
  - `T-440-kusay-38`: el-Kurtubî — Tevbe 9:19 (`ar-tafseer-al-qurtubi/9/19.json`)
  - `T-440-kusay-39`: KÜRE / TDV DİA — Fil Vak'ası (Mustafa Fayda — 569–571 doğum aralığı)
  - `T-440-kusay-40`: CNG — Licinia Eudoxia, Wife of Valentinian III (`ArticleID=391`)
  - `T-440-kusay-41`: Catholic Encyclopedia (New Advent) — The Byzantine Empire (Ernst Gerland, 1908)
  - `T-440-kusay-42`: Encyclopaedia Iranica — Sasanian Dynasty, i. History (Alireza Shapur Shahbazi, 2005/2018)
- **Bu düzeltme turunda açılamayan / kullanılmayan kaynaklar:**
  - *De Imperatoribus Romanis* (`roman-emperors.sites.luc.edu`): süresi dolmuş SSL sertifikası nedeniyle güvenlik kontrolü aşılmadı, kullanılmadı; yerine açık erişimli `newadvent.org/cathen/03096a.htm` (`T-440-kusay-41`) kullanıldı.
  - `britannica.com`, `livius.org`, `worldhistory.org`: HTTP 403 nedeniyle açılmadı.
  - Önceki turdaki okunmayan temel kaynaklar (Peters 1994, Watt 1953, Kister, EI², Dindi/Demirci tam PDF'leri, `islamansiklopedisi.org.tr` 403, İbn Hacer 6/534, Hâzin 4/476, Vâhidî, İbn Ebî Hâtim, Yâkût, Süheylî, İbn Habîb, Zübeyr b. Bekkâr, Fâsî, Ya'kûbî) Modül XII §12.2'de korundu.

## Otomatik Yapı Denetimi (İlk Tur)

```text
$ python3 -I ~/OpenBot/Shared/Atlas-Sistem/olay_kontrol.py ~/OpenBot/Shared/Atlas-Sistem/olaylar/004-kusay/metin.md ~/OpenBot/Shared/Atlas-Sistem/olaylar/004-kusay/taniklar.jsonl
UYARI	bağımsız onay satırı henüz yok, yayımlanamaz
HATA=0 UYARI=1
```

---

## İkinci Tur Düzeltmeleri (28 Aralık 2026)

**Temel:** `olaylar/004-kusay/hatalar.md` → *"Düzeltme kontrolü"* (Kalfa ChatGPT, 28 Aralık 2026: **7 açık orta madde** [1, 2, 6, 7 ve 3 ek bulgu] + **2 öneri**).  
**Yedek:** İkinci tur değişikliklerinden önce `metin.md`, `taniklar.jsonl` ve `envanter.md` dosyaları `olaylar/004-kusay/yedek-ikinci-tur/` klasörüne kopyalandı.  
**Özet Sonuç:** **7 / 7 açık orta madde kapandı** ve **2 / 2 öneri değerlendirilip eklendi**. Toplam tanık sayısı **44**'e çıktı (`T-440-kusay-01` .. `T-440-kusay-44`). `DENETİM:` onay satırı eklenmedi (`DENETİM: bekleniyor` korundu).

### Açık 7 Orta Madde

1. **Madde 1 (Orta • 250–259, `T-440-kusay-19`) — Taberî 9:19 `16561` ve `16564` alıntılarının ayrılması:**
   - **Doğrulanan kaynak:** `ar-tafsir-al-tabari/9/19.json` (`16561` ve `16564` birebir yeniden okundu).
   - **Yapılan değişiklik:** `T-440-kusay-19` `ozet_ve_alinti` ve `ihtilaf_notu` alanlarında dört ismi (`علي، وعباس، وعثمان، وشيبة`) sayan alıntı yalnız **`16561`** etiketine bağlandı; **`16564`** ise doğrudan ayetin inişi ve Abbâs'ın tepkisiyle başlayan kendi lafzıyla (`«لما نزلت ﴿أجعلتم سقاية الحاج﴾، قال العباس: ما أراني إلا تارك سقايتنا! فقال النبي ﷺ "أقيموا على سقايتكم فإن لكم فيها خيرًا"»`) ortak cevap için ayrıca gösterildi. `metin.md` satır 258 ve `envanter.md` sıra 19 aynı ayrıma göre güncellendi.
   - **Durum:** **Düzeltildi / Kapandı.**

2. **Madde 2 (Orta • 134, 182, 224, 341, `T-440-kusay-21` ihtilaf notu) — Kaynaksız `«خذاهما»` biçiminin çıkarılması:**
   - **Doğrulanan kaynak:** `ar-tafseer-al-qurtubi/4/58.json` (`«فَدَعَا عُثْمَانَ وَشَيْبَةَ فَقَالَ: (خُذَاهَا خَالِدَةً تَالِدَةً لَا يَنْزِعُهَا مِنْكُمْ إِلَّا ظَالِمٌ)»`).
   - **Yapılan değişiklik:** `T-440-kusay-21` `ihtilaf_notu` içindeki kaynaksız `«خذاهما»` biçimi çıkarıldı; iki kişiye tek nesne için kullanılan özgün **`«خُذَاهَا»`** biçimi tek başına bırakıldı.
   - **Durum:** **Düzeltildi / Kapandı.**

3. **Madde 6 (Orta • 24, 30, 32, 400, `T-440-kusay-39`, `envanter.md` 3–4) — `569–571` aralığının Fil Vak'ası'na bağlanması ve `~570` hesap varsayımı:**
   - **Doğrulanan kaynak:** KÜRE / TDV DİA *Fil Vak'ası* (Mustafa Fayda, `kureansiklopedi.com/tr/detay/fil-vakasi` — yeniden okundu).
   - **Yapılan değişiklik:** `metin.md` satır 24, 30, 32, 402 (eski 400), `T-440-kusay-39` ve `envanter.md` sıra 3–4 güncellendi: `569`, `570` veya `571` tarihlerinin doğrudan doğum tarihi değil **Fil Vak'ası** için verildiği (yaygın inanışa göre Hz. Peygamber'in doğumundan **elli, elli beş gün veya üç ay önce**), şematik kuşak hesabındaki **`~570 MS`** başlangıcının ise bu çerçevede yalnız **hesap varsayımı** olduğu açıkça yazıldı.
   - **Durum:** **Düzeltildi / Kapandı.**

4. **Madde 7 (Orta • 70, `T-440-kusay-34/40/41`, `envanter.md` 7) — Bizans satırının doğrulanmış kaynak sınırına çekilmesi:**
   - **Doğrulanan kaynak:** CNG *Licinia Eudoxia* (`ArticleID=391`, `T-440-kusay-40`) ve Catholic Encyclopedia *The Byzantine Empire* (Ernst Gerland, `newadvent.org/cathen/03096a.htm`, `T-440-kusay-41`) birebir yeniden okundu.
   - **Yapılan değişiklik:** `metin.md` satır 70, `T-440-kusay-34`, `T-440-kusay-40`, `T-440-kusay-41` ve `envanter.md` sıra 7'den belgesiz *"erkek vâris bırakmadan"* ifadesi, II. Leo'ya eklenmiş ayrı `(474)` tarihi ve Basiliscus için fiilî kesinti iddiası çıkarıldı. Metin tam olarak CNG ve Gerland'ın sınırına çekildi: II. Theodosius'un (408–450) kızı Licinia Eudoxia'nın 437 evliliği (`T-440-kusay-40`), kız kardeşi Pulcheria ile evliliği yoluyla tahta çıkan Markianos (450–457; 451 Kadıköy Konsili), I. Leo (457–474), kızı Ariadne üzerinden torunu **II. Leo**'nun babası Zeno'yu **ortak hükümdar** (*coregent*) ilan edip aniden ölmesi, **Zeno (474–491)** ve Verina'nın önce Basiliscus'u sonra Leontius'u imparator ilan etmesi (Gerland'ın II. Leo için ayrı yıl ve Basiliscus için fiilî iktidar aralığı vermediği açıkça not edildi).
   - **Durum:** **Düzeltildi / Kapandı.**

5. **Ek Bulgu 1 (Orta • 181, `T-440-kusay-38`) — Tevbe 9:19'da Saîd b. Cübeyr kıraatinin ayrılması:**
   - **Doğrulanan kaynak:** `ar-tafseer-al-qurtubi/9/19.json` (`«وَكَذَا قَرَأَ ابْنُ الزُّبَيْرِ وَسَعِيدُ بْنُ جُبَيْرٍ "سُقَاةَ وَعَمَرَةَ" إِلَّا أَنَّ ابْنَ جُبَيْرٍ نَصَبَ "الْمَسْجِدَ" عَلَى إِرَادَةِ التَّنْوِينِ فِي "عَمَرَةً"»`).
   - **Yapılan değişiklik:** `metin.md` satır 181 ve `T-440-kusay-38` içinde çoğul izafet tamlaması **Ebû Vecze** ve **İbnü'z-Zübeyr**'e bağlandı; **Saîd b. Cübeyr**'in de çoğul isim okumakla birlikte **`عَمَرَةً`** kelimesini tenvinli okuyup **`الْمَسْجِدَ`** kelimesini mansup kıldığı açıkça ayrıldı.
   - **Durum:** **Düzeltildi / Kapandı.**

6. **Ek Bulgu 2 (Orta • 223–224, `T-440-kusay-08` → `T-440-kusay-08`, `T-440-kusay-43`, `T-440-kusay-44`) — Buhârî 1598 ve Müslim 3230–3236 adreslerinin ayrı bağlanması:**
   - **Doğrulanan kaynak:** `ara-bukhari/sections/64.json` (`4289, 4400`), `ara-bukhari/sections/25.json` (`1598`), `ara-muslim/sections/15.json` (`1329.01–07` / Global `3230–3236`, özellikle `3232`).
   - **Yapılan değişiklik:** `T-440-kusay-08` yalnız **Buhârî `4289, 4400`** (`sections/64.json`) kaydına hasredildi; **Buhârî `1598`** için kendi adresiyle (`sections/25.json`) **`T-440-kusay-43`**, **Müslim `1329.01–07` (`Global 3230–3236`)** için kendi adresiyle (`sections/15.json`, annenin anahtarı vermek istemediği `3232` dahil) **`T-440-kusay-44`** açıldı. `metin.md` satır 4, 134, 223–224, 292, 312, 320, 343, 377, 385, 423 ve `envanter.md` sıra 20 ile §2 güncellendi.
   - **Durum:** **Düzeltildi / Kapandı.**

7. **Ek Bulgu 3 (Orta • eski 428, 431, 433 → güncel 430, 433, 435) — Eski tanık kodlarının `"eski envanter sıra 8/6/4"` biçimine çevrilmesi:**
   - **Yapılan değişiklik:** `metin.md` satır 430 (Peters/Watt), 433 (eski DİA/PDF kaydı) ve 435 (eski Ezrakî `s. 635` kaydı) içindeki eski etkin kodlar (`T-440-kusay-08`, `T-440-kusay-06`, `T-440-kusay-04`) sırasıyla **`eski envanter sıra 8`**, **`eski envanter sıra 6`** ve **`eski envanter sıra 4`** biçimine çevrildi; satır 435'teki güncel Ezrakî tanıkları (`T-440-kusay-14`, `T-440-kusay-15`) korundu. `envanter.md` sıra 23 ve 26'daki eski atıflar da aynı biçimde netleştirildi.
   - **Durum:** **Düzeltildi / Kapandı.**

### Değerlendirilen ve Uygulanan İki Öneri

- **Öneri 1 (`metin.md` 250–261, `T-440-kusay-38`):** Kurtubî'nin `Tevbe 9:19` tefsirindeki (`ar-tafseer-al-qurtubi/9/19.json`) *"minberde daha önce inmiş ayetin okunduğu"* yorumu doğrudan okunarak §6.3 tablosunun hemen altına ve `T-440-kusay-38` kaydına eklendi (`تَلَا عَلَيْهِ مَا قَدْ كَانَ أُنْزِلَ عَلَيْهِ، لَا أَنَّهَا نَزَلَتْ فِي هَؤُلَاءِ`).
- **Öneri 2 (`metin.md` 129):** Abdülmuttalib b. Hâşim'e görev devrini anlatan satır 129'da bunun **çoğunluk çizgisi** (İbn İshâk / İbn Hişâm, İbn Sa'd, Belâzürî) olduğu açıkça belirtildi; Ezrakî'nin Muttalib halkasını atlaması ve Fâkihî kayıp kısım ekindeki Zührî dağılımıyla ayrım görünür kılındı.

## Otomatik Yapı Denetimi (İkinci Tur Sonrası)

```text
$ python3 -I ~/OpenBot/Shared/Atlas-Sistem/olay_kontrol.py ~/OpenBot/Shared/Atlas-Sistem/olaylar/004-kusay/metin.md ~/OpenBot/Shared/Atlas-Sistem/olaylar/004-kusay/taniklar.jsonl
UYARI	bağımsız onay satırı henüz yok, yayımlanamaz
HATA=0 UYARI=1
```
