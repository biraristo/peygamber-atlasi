# O-523-necran Birleşim Envanteri

**Temel:** `deneme-001/yeni-001.md` ve `deneme-001/yeni-taniklar.jsonl`  
**Eklenecek / Karşılaştırılacak:** `deneme-001/karsilastirma/eski-001.md`, `eski-taniklar.jsonl`, `RAPOR.md` ve depo verisi (`atlas-yeni/birlesik/sure_matrisi.json`).

---

## 1. Eski Metindeki Özgün Bilgiler ve Depo Verileri

| # | Modül | Özgün Bilgi / Unsur | Karar | Gerekçe ve Kaynak |
|---|---|---|---|---|
| 1 | I | `SİTE KİMLİĞİ` (`necranates`) | **al** | `depo-okuma/devam/isler/olaylar.md` 5. satırdan doğrudan doğrulandı (`necranates`). |
| 2 | I, VIII | Komutan **Şarah'îl Yaqbul Zû Yaz'an** (`S²rḥʾl Yqbl ḏ-Yzʾn`) | **al** | `Ja 1028` satır 6 (`T-523-necran-15`) ve Nebes 2010, s. 45–47 (`T-523-necran-29`) ile doğrudan doğrulandı. |
| 3 | I, VIII | Himyer ayları: `Ry 508` Haziran (*ḏ-qyẓn*), `Ry 507` ve `Ja 1028` Temmuz (*ḏ-mḏrʾn*) 633 | **al** | `Ja 1028` satır 10–11 (`T-523-necran-15`) ve Nebes 2010, s. 47 dn. 87 (`T-523-necran-29`) ile doğrudan doğrulandı. |
| 4 | I | Himyer takvimi başlangıç tartışması (MÖ 110 vs. MÖ 109 → MS 524) | **düzelt** | Nebes 2010, s. 47 dn. 86'da (`T-523-necran-29`) tartışma MÖ 110 (= 523) ile MÖ 115 (= 518) arasındadır; de Blois (1990) MÖ 109 değil MÖ 110 (= 523) tezini savunur. MÖ 109/524 atıldı. |
| 5 | I | Hicret öncesi yıl farkının güneş (~99) ve kamerî (~102) olarak ayrı verilmesi | **al** | `KURALLAR-v3.md` Kural 8 gereği her HÖ kaydında iki takvim birlikte yazıldı. |
| 6 | I, IV, X | Burûc'a `~614–615` / `~91–92 yıl önce` ve 523→631 `aynı topluluk (108 yıl)` ifadeleri | **at: kanıtsız** | `KURALLAR-v3.md` Kural 9 gereği sureye kesin yıl verilmez; yüz yıl arayla kişi/aile sürekliliği kanıtsız varsayılamaz. |
| 7 | II | Proje gerçek arazi haritası referansı (`site/harita/kare/arazi.json`) ve coğrafi düğümler | **al (düzeltilerek)** | HTML üretimi için harita referansı ve koordinat tablosu alındı; her düğümün rolü doğrulanmış `T-523-necran-NN` kayıtlarına bağlandı. |
| 8 | III, VIII | *Martyrium Sancti Arethae* §29 — 60 gemi bilgisi | **düzelt** | "İskenderiye üzerinden" yerine Nebes 2010, s. 32 dn. 24'e (`T-523-necran-29`) göre Kızıldeniz limanlarından Adulis'te toplanan 60 gemi yazıldı; Beaucamp (2010, BMCR `T-523-necran-32`) eleştirisi eklendi. |
| 9 | IV | Akıcı, sade anlatı üslubu ve kenar notu yerleşimi | **al** | `KURALLAR-v3.md` Bölüm 4 gereği ana anlatı sadeleştirildi, yazıt kodları ve teknik tartışmalar kenar notlarına taşındı. |
| 10 | V | `sure_matrisi.json` 60 nüzul sıralaması bandı (Sure 85: `mekki_soy: 4`, `medeni_soy: 0`, Mısır 27, medyan 26.5, 1–109, `erken_mekki`) | **al** | Depodaki `atlas-yeni/birlesik/sure_matrisi.json` doğrudan okundu; Kural 5 gereği yalnız soy sayıları kullanıldı. |
| 11 | V | Hasan-ı Basrî'nin 85:10 (*sümme lem yetûbû*) alıntısı | **at: doğrulanamadı** | Taberî 85:10 ve Kurtubî 85:10 metinleri açıldı, bu söz bulunamadı; doğrulanmadan taşınmadı. |
| 12 | VI | **Sahîh-i Buhârî 3612, 3852, 6943** (Habbâb b. Eret rivayeti) | **al** | `hadith-api` üzerinden doğrudan okundu (`T-523-necran-04`); Necran tanığı değil, Mekke işkence arka planı ve testere paraleli olarak işaretlendi. |
| 13 | VI | Taberî'deki **İbn Abbâs** Benî İsrâîl / Dânyâl rivayeti | **al** | Taberî 85:4 metninde (`T-523-necran-09`) doğrudan doğrulandı (`عن ابن عباس... وزعموا أنه دانيال وأصحابه`). |
| 14 | VIII | **`Ja 1028` doğrudan çevriyazı ve çeviri verisi** (`habeshahistory.com` ← DASI 2416 / CSAI) | **al (düzeltilerek)** | Açık portal `habeshahistory.com` üzerinden (`ikincil_aktarim`, dayandığı akademik kayıt: DASI 2416 / CSAI, CC BY 4.0; ilk neşir Jamme 1966) okundu [T-523-necran-15]; eski `w-hḥrq` hatası `k-dhr` olarak düzeltildi, 12.500 vs 12.000 farkı ve 13 ay kaydı işlendi. |
| 15 | VIII | **`RIE 191`** (Aksum Kralı Kâleb / Ella Aṣbəḥa) | **düzelt** | Nebes 2010, s. 28 dn. 9–10 (`T-523-necran-29`) üzerinden yalnız Kâleb'in tam adı (`klb 'l 'ṣbḥ`) ve ilk sefer komutanı Hayyān için `ikincil_aktarim` (`T-523-necran-18`) olarak alındı; belgesiz kilise inşası/müze envanteri atıldı. |
| 16 | VIII | **`RIE 195`** (Ge'ez zafer yazıtı) | **at: doğrulanamadı** | Ne Nebes 2010'da ne açılan kaynaklarda metni görüldü (`habeshahistory` 404); Modül XII okunmayanlar listesine alındı. |
| 17 | VIII | **Suruçlu Yakub** (ö. 521) — *Himyerlilere Mektup* (Mektup 18) ve "518–521 erken zulüm" iddiası | **at: aslı okunmadı** | Olinder (1937) / Schröter (1877) metni açılmadı; Nebes 2010 yalnız Johannes Psaltes ilahisini anar; 521 öncesi mektup 523 katliamına doğrudan tanık değildir. Modül XII okunmayanlar listesinde anıldı. |
| 18 | VIII | **Azqir Şehadeti** (472 MS) | **düzelt** | Nebes 2010, s. 40 dn. 59–60 (`T-523-necran-29`) üzerinden yalnız 472 tarihli erken Necran gerilimi (arka plan) olarak alındı; İbn İshâk'taki Abdullah b. Sâmir ile kanıtsız eşleştirme atıldı. |
| 19 | VIII | **Witakowski** (çev.) — Pseudo-Dionysius / Şem'ûn 1. Mektup kısa aktarımı | **al** | Eski §12.3'te doğrudan kontrol edilmiş açık PDF (`T-523-necran-22`) olarak eklendi. |
| 20 | VIII | Şem'ûn 2. Mektup'ta "4.000+ kurban" ve "1. Yuhanna 2:4 / 2. Korintliler 3:8" atıfları; *Martyrium* "~4.252" | **at: doğrulanamadı** | Asıl metinler açılmadı; Nebes 2010, s. 48 dn. 91 (`T-523-necran-29`) Şem'ûn 2. Mektup için **2.000 şehit** sayısını verir (`T-523-necran-23`). |
| 21 | VIII | Arkeoloji tablosundaki belgesiz ayrıntılar (el-Uhdûd yanık tabakaları, UNESCO 2021, Aksum Müzesi) | **at: kaynağı açılmadı** | Yalnız açılan kaynaklardaki arkeolojik bulgular korundu: Zafâr'daki Paul Yule kazıları (`T-523-necran-29`), Schiettecatte'nin buluntu kıtlığı notu (`T-523-necran-32`) ve 2024 Necran Hristiyan kalıntıları (`T-523-necran-20`). |
| 22 | XI | **Norbert Nebes (2010)** — *The Martyrs of Najrān and the End of the Ḥimyar* | **al** | Açık PDF doğrudan okundu (`T-523-necran-29`). |
| 23 | XI | **TDV DİA** maddeleri: *Ashâbü'l-uhdûd* (M. Eroğlu), *Necrân* (M. L. Bilge), *Zûnüvâs* (N. Arslantaş) | **düzelt** | Eski metindeki yanlış yazar adları düzeltildi ve üç madde tek tek ayrıldı (`T-523-necran-37`, `38`, `39`). DİA HTTP 403 verdiği için madde metinleri okunmadı (Modül XII'de listelendi); yazar/cilt/sayfa künyeleri açık DergiPark kaynakçalarından doğrulandı. |
| 24 | XI | **Zekiye Sönmez (2017)** ve **DergiPark 769616 (A. Treiger, çev. R. Aydoğmuş, 2020)** | **al (düzeltilerek)** | İki DergiPark sayfası doğrudan açıldı; eksik yazar/çevirmen ve tam künyeler işlendi (`T-523-necran-35`, `36`). |
| 25 | XI | **Bowersock (2013)**, **Gajda (2009)**, **Kjær (2019)**, **van der Horst (2015)**, **Stein (2010)**, **M. Hamîdullah** | **at: aslı okunmadı** | Ayrı erişim ve sayfa doğrulaması yoktur (`KURALLAR-v3.md` İlke 2 ve Kural 6). |

---

## 2. `RAPOR.md`'deki Her Hata İçin Karar

| Hata # | Kaynak Metin | Kısa Tanım | Önem | Karar |
|---|---|---|---|---|
| H-01 | Eski (`md`) | DİA Necrân/Zûnüvâs yazarları yanlış; DergiPark 769616 yazarı eksik | ağır | **düzelt** |
| H-02 | Eski (`md`) | `Ja 1028` satır 3 fiili `w-hḥrq` yazılmış (`k-dhr` olmalı); Mendeb zinciri yalnız `Ry 508`'e bağlanmış | ağır | **düzelt** |
| H-03 | Eski (`md`) | Yanmış İncil motifi İbn İshâk'a yazılmış (Taberî'deki İbnü'l-Kelbî'dedir) | ağır | **düzelt** |
| H-04 | Eski (`html`) | HTML denetim düzeltmelerini almamış (HÖ 101, 25/0 oy, 4 kol Hadis, 12.500–13.000, Ağustos) | ağır | **düzelt** (yalnız `metin.md` ve `taniklar.jsonl` düzeltildi; HTML bunlardan yeniden üretilecek) |
| H-05 | Eski (`md`) | de Blois MÖ 109 / MS 524 hatası ve Ekim–Kasım kaynağı | orta | **düzelt** |
| H-06 | Eski (`md`) | Burûc `~614–615` ve 523→631 `aynı topluluk` sürekliliği | orta | **at: kanıtsız** |
| H-07 | Eski (`md`) | "İskenderiye'den 60 gemi", "4.000+ kurban", "1. Yuhanna 2:4 / 2. Korintliler 3:8" | orta | **düzelt / at** |
| H-08 | Yeni (`md/html`) | Cosmas II yalnız 525 seferine bağlanmış (Nebes 2010: 518/519 ilk sefer; `tertullian.org` notu: ~525) | ağır | **düzelt** |
| H-09 | Yeni (`md/jsonl/html`) | `Ja 1028` 12.500/12.000 farkı atlanmış; Zemahşerî'yle "örtüşür" denmiş; grafikte farklı birimler karıştırılmış | ağır | **düzelt** |
| H-10 | Yeni (`md/html`) | Modül VII'de Procopius Necran kolu sayılmış; İbnü'l-Kelbî ve Malalas şemadan düşmüş | orta | **düzelt** |
| H-11 | Yeni (`md/jsonl`) | `HÖ yak. 99` takvim türü eksik; `~90 yıl` kanıtsız | orta | **düzelt** |
| H-12 | Yeni (`md/jsonl`) | Müslim `Bâb 17, Hadis 73` hatası; `hal-04880574` okuma durumu çelişkisi; `مذارع اليمن` çevirisi | orta | **düzelt** |
| H-13 | Yeni (`md`) | Pseudo-Zachariah VIII.3'te 280 rahip sahnesine Zafâr adı taşınmış | hafif | **düzelt** |
| H-14 | Yeni (`md/jsonl`) | Kaynaksız `~575 Seyf b. Zî Yezen`, `Robin & Prioletta 2024`, `60–70 kişi`, `630'lar/630 öncesi` çelişkisi ve metinde geçmeyen `es-Sirâcü'l-Vehhâc` (`hadis` katmanı) | hafif | **düzelt / at** |
