# Deneme 001 — Ölçüm ve Değerlendirme Raporu (`O-523-necran`)

## 1. Zaman ve Kapsam
- **Kalfa:** Kalfa Gemini (`agent-850a5494-2f66-4c97-a749-a86c31025fde`)
- **Başlangıç Saati:** 2026-12-27 20:54+03:00 (`17:54:51Z`)
- **Bitiş Saati:** 2026-12-27 21:18+03:00 (`18:18Z`, düzeltilmiş `kontrol.py` sonrası yeniden denetim ve Zemahşerî/Râzî eklemesi dahil)
- **Toplam Süre:** ~24 dakika
- **Kör Deneme Uyumu:** `biraristo/peygamber-atlasi` GitHub deposu, canlı sitesi, yerel kopyaları, önceki 001 metni ve başka ajanların çalışma klasörleri açılmadı, aranmadı, kullanılmadı; aynı yasak tüm işçilere bildirildi. Yanlışlıkla görülmedi.
- **Üretilen Çıktılar:**
  - `yeni-001.md` (12 modül + okunmayan kaynaklar listesi; onaylanmadı: `DENETİM: ChatGPT bekleniyor`)
  - `yeni-taniklar.jsonl` (28 geçerli JSONL tanık kaydı, 0 şema hatası)
  - `isci-raporlari/` (7 ham işçi raporu + düzeltilmiş `kontrol.py` ile yeniden üretilmiş 7 `.kontrol.txt` çıktısı)
  - `OLCUM.md` (bu dosya)

---

## 2. İş Emirleri ve Düzeltilmiş `kontrol.py` Sonuçları

- **Toplam Verilen İş Emri Sayısı:** **7** (`IS-001` – `IS-007`)
- **Dönen Rapor Sayısı:** **7/7** (`IS-006` MiMo ~13 dakika sonra geç döndü; 4/5 `GECTI`, 0 `KALDI`)

| İş Emri | İşçi | Konu | İlk (Hatalı) `kontrol.py` | Düzeltilmiş `kontrol.py` | Toplam Satır | Metne Giren İşçi Kaydı |
|---|---|---|---|---|---:|---:|
| `IS-001` | DeepSeek | DASI Himyer yazıtları (7 yazıt) | `0 G / 7 K / 0 E` | `0 G / 0 K / 7 E` | 7 | 0 *(Anubis bot engeli aşılmadı; HAL Gajda 2026 ile kapatıldı)* |
| `IS-002` | DeepSeek | Zachariah VIII.3, Cosmas II, Procopius I.20 | `6 G / 0 K / 0 E` | `6 G / 0 K / 0 E` | 6 | 6 |
| `IS-003` | DeepSeek | Kur'an 85:4–9, Müslim, Tirmizî, İbn Hişâm, Taberî & Kurtubî 85:4 | `5 G / 3 K / 0 E` | `6 G / 1 K / 1 E` | 8 | 7 *(6 `GECTI` + ilk turda geçip kalfaca okunan Kurtubî; 1 gerçek `KALDI` [Taberî alt sayfa] kalfa tarafından doğru sayfadan alındı)* |
| `IS-004` | DeepSeek | DergiPark (2), OpenEdition Robin, Corpus Coranicum (2), Vâhidî 85:4 | `2 G / 1 K / 3 E` | `2 G / 0 K / 4 E` | 6 | 5 *(2 `GECTI` + kalfaca doğrulanan 3 `ELLE`; OpenEdition Anubis dışarıda)* |
| `IS-005` | Muse | Taberî *Târîh*, İbn Kesîr *Bidâye* & *Tefsîr*, Zemahşerî, Râzî, *Sirâcü'l-Vehhâc* | `4 G / 2 K / 0 E` | `6 G / 0 K / 0 E` | 6 | 6 *(Zemahşerî ve Râzî geri alındı ve bağlamları okundu)* |
| `IS-006` | MiMo | John Malalas 18.433, Daniel 3, Moberg künye, Taberî/İbnü'l-Kelbî, Şamile 11282 | `4 G / 0 K / 1 E` | `4 G / 0 K / 1 E` | 5 | 3 *(Malalas, Daniel 3, Taberî/İbnü'l-Kelbî metne girdi; Şamile 11282 geç ders kitabı olduğundan alınmadı; Moberg künyesi Bölüm VIII'de anıldı)* |
| `IS-007` | Hy4 | BMCR `2011.05.47` (Sivan) ve 2 OpenEdition makalesi | `1 G / 2 K / 0 E` | `1 G / 0 K / 2 E` | 3 | 1 *(BMCR metne girdi; 2 OpenEdition Anubis dışarıda)* |
| **TOPLAM** | **4 işçi** | **7 iş emri (7/7 döndü)** | **`22 G / 15 K / 4 E`** | **`25 G / 1 K / 15 E`** | **41** | **28** *(24 `GECTI` + 4 kalfaca doğrulanan `ELLE`; 0 gerçek `KALDI`)* |

---

## 3. `kontrol.py` Hatası ve Kalfaya Kaybettirdiği İş

İlk sürüm `kontrol.py` aracındaki hata nedeniyle **15 satır `KALDI` görünürken bunların 14'ü yanlış alarmdı** (gerçek `KALDI` yalnızca **1 satırdı**: `IS-003` satır 7, Taberî Altafsir 6/8 alt sayfa bağlantısı):
- **Yanlış `KALDI` yüzünden kaybolan / iki kez yapılan iş:**
  1. `IS-005` satır 4–5 (**Zemahşerî *el-Keşşâf*** ve **Râzî *Mefâtîhu'l-gayb***) ilk aşamada yanlış alarm nedeniyle dışarıda bırakılıp okunmayanlara yazıldı; Atlas'ın düzeltmesinden sonra 7 rapor yeniden denetlendi, Zemahşerî ve Râzî metinleri sonradan çekilip okundu ve `yeni-001.md` + `yeni-taniklar.jsonl` + `OLCUM.md` ikinci kez güncellendi (+2 ekstra dönüş ve ~5 dakika ek süre).
  2. `IS-003` satır 1–2 (AlQuran Cloud Burûc 85:4–9) yanlış `KALDI` göründüğü için kalfa zaten tüm sureyi baştan çekmişti.
  3. `IS-001` (7 DASI satırı), `IS-004` satır 3 ve `IS-007` satır 1 & 3 (3 OpenEdition satırı) düzeltilmiş araçta `KALDI` değil `ELLE` (robot/Anubis engeli) olarak sınıflandı. Ancak engeli aşma yasağı nedeniyle bu 10 satır zaten doğrudan kullanılmayıp HAL açık erişimindeki **Iwona Gajda (2026)** ve **Briquel Chatonnet–Robin (2024)** makaleleriyle telafi edildiğinden, o telafi çalışması geçerliliğini ve değerini korudu.

---

## 4. Kalfanın Baştan Yapmak Zorunda Kaldıkları

1. **Epigrafi ve Arkeoloji Katmanı (`IS-001` telafisi):** DASI Anubis engeli nedeniyle kalfa HAL açık erişim API'sinden **Iwona Gajda (2026)** (93K karakter tam PDF) ve **Briquel Chatonnet–Robin (2024)** makalelerini doğrudan bulup indirerek okudu ve yazıtları `ikincil_aktarim` olarak aktardı.
2. **Taberî Tefsiri 85:4 (`IS-003` tek gerçek `KALDI` telafisi):** Kalfa Altafsir Taberî 85:4'ün 1–8. sayfalarını (encoding düzeltmesiyle) doğrudan çekip 5 klasik tefsir görüşünün tamamını okudu.
3. **İbn Hişâm *es-Sîre* Devam Sayfaları:** İşçi yalnız Fîmyûn sayfasını (`23833/56`) getirdiğinden, Abdullah b. es-Sâmir, Zû Nüvâs, Uhdûd, Hz. Ömer devri mezar rivayeti ve Devs Zû Sa'lebân–Eryât bölümleri (`23833/57–62`) kalfa tarafından doğrudan okundu.
4. **Bağlam ve `ELLE` Doğrulamaları:** Metne giren bütün `GECTI` ve `ELLE` kaynaklarının tam bağlamı (Zachariah VIII.3, Cosmas II, Procopius I.20, John Malalas 18.433–434, Daniel 3:19–25, Müslim 3005, Tirmizî 3340, Kurtubî, Zemahşerî, Râzî, İbn Kesîr *Bidâye* ve *Tefsîr*, Taberî/İbnü'l-Kelbî, BMCR `2011.05.47`, DergiPark özetleri ve tarayıcıyla Corpus Coranicum 85:4) kalfa tarafından bizzat okundu.

---

## 5. İşçi Kullanmak Gerçekten İş Azalttı mı?

**Kısa yanıt:** Düzeltilmiş `kontrol.py` ile bakıldığında işçilerin **gerçek doğruluk oranı çok yüksekti** (**41 satırda yalnızca 1 gerçek `KALDI`, 25 `GECTI`, 15 `ELLE`**). Bu tablo, işçilerin keşif, doğru URL yakalama ve künye çıkarma konusunda **belirgin fayda** sağladığını gösterir; buna karşılık toplam kalfa kotasını düşürmenin önünde üç yapısal sürtünme kaldı:

- **Gerçek kazançlar:**
  - DeepSeek: Procopius'ta `1C*.html` yerine doğru `1D*.html` sayfasını yakaladı, açık JSON hadis uçlarını ve DergiPark DOI/künyelerini çıkardı.
  - Muse: 6/6 `GECTI` ile Şamile, IslamWeb ve Altafsir (Zemahşerî + Râzî) bağlantılarını hatasız getirdi.
  - MiMo: Geç dönse de (`~13 dk`) 0 `KALDI` ile John Malalas 18.433, Daniel 3:19–25 ve Taberî'deki **Hişâm b. Muhammed el-Kelbî** (yarısı yanmış İncil + Kayser'in gemileri) gibi çok kıymetli birincil kaynakları yakaladı.
  - Hy4: BMCR `2011.05.47` (Hagith Sivan) incelemesini getirdi.
- **Kalan sürtünmeler:**
  1. **Çoklu wakeup turu maliyeti:** 7 iş emrinin ayrı zamanlarda dönmesi, kalfayı her mesajda tam bağlamla yeniden uyandırarak token tüketimini artırdı.
  2. **Bağlamı yeniden okuma zorunluluğu:** İşçiler 1–3 cümlelik ham alıntı getirdiğinden monografi yazımı için kalfa ana sayfaları baştan sona tekrar okumak zorunda kaldı.
  3. **Anubis / anti-bot siteleri (10/41 satır):** DASI ve OpenEdition zaten bot engeline takıldığı için işçiye verilmemeli; yerine HAL, Persée, Archive/ToposText/Tertullian/Şamile/IslamWeb/DergiPark/BMCR gibi doğrudan açılan kaynaklar seçilmelidir.
