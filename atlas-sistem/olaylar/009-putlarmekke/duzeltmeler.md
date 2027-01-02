# 009 · Düzeltme Raporu (`009-putlarmekke`)
28 Aralık 2026 · Kalfa Gemini · İlk Bağımsız Denetim (`hatalar.md`) Yanıtı

İlk teslim dosyaları (`metin.md`, `taniklar.jsonl`, `envanter.md`) `yedek-ilk-teslim/` klasörüne kopyalandı. `hatalar.md`'deki 14 bulgu (6 ağır, 8 orta), "Necran ölçüsünde tamamlama" bölümü ve "Denetim sınırı" notu tek tek açık kaynaklar doğrudan okunarak işlendi. Çıkarılan her cümlenin gerekçesi aşağıda kayıtlıdır. `DENETİM: bekleniyor` satırı korunmuştur.

## Ağır Bulgular (1–6)

1. **Bulgu 1 (Begavî / Sa‘dî) — düzeltildi.**
   - `http://api.quran-tafseer.com/tafseer/3/5/103` bağlantısının gerçekten **Tefsîru's-Sa‘dî**'yi döndürdüğü doğrulandı (Begavî o API'de ID 6'dır).
   - Gerçek Begavî metinleri doğrudan `https://quran.ksu.edu.sa/tafseer/baghawy/sura5-aya103.html` ve `sura71-aya23.html` adreslerinden okundu.
   - "Begavî Amr'ı anmaz" yanlış cümlesi çıkarıldı (gerekçe: yanlış API kimliği yüzünden Sa‘dî metni Begavî sanılmıştı).
   - `metin.md` (Modül VI 6.3, Modül VII), `taniklar.jsonl` (`T-250-putlarmekke-15`) ve `envanter.md` (kalem 12) güncellendi: Begavî'nin Mâide 5:103'te hem Buhârî yoluyla *Amr b. Âmir*'i hem de İbn İshâk (`Muhammed b. İbrâhim et-Teymî ← Ebû Sâlih ← Ebû Hüreyre`) yoluyla Eksem'e hitaben *Amr b. Luhay*'ı andığı; Nûh 71:23'te ise **Muhammed b. Kâ‘b** anlatısı ile Buhârî/İbn Abbâs kabile dağılımı, Muhammed b. Kays (`أنصاب`) ve İbn Abbâs tufan/şeytan haberlerini ayırdığı eklendi.

2. **Bulgu 2 (Dört bağımsız tanık iddiası, isnadlar, tırnaklar, Hâkim, Kelbî) — düzeltildi.**
   - "4 bağımsız olay tanığı" iddiası ve eski Modül VII başlığı çıkarıldı (gerekçe: klasik rivayetler ortak râvilerde kesişmekte, dış epigrafi/Herodot ise Amr b. Luhay'a tanıklık etmemektedir). Başlık **"Aktarım Yolları ve Dış Bağlam"** yapıldı; nesep, sâibe, Eksem/Ma‘bed/Katan, Hübel'in gelişi ve Cidde/beş put başlıklarında ortak râviler ayrı tablo ve şemada gösterildi, bağımsızlığı bilinmeyen yerde sayı verilmedi.
   - İsnadlar düzeltildi: *Buhârî* 3520 = `Ebû Hasîn ← Ebû Sâlih ← Ebû Hüreyre`; *Müslim* 7192 (`2856.01`) = `Süheyl ← Ebû Sâlih ← Ebû Hüreyre` (Zührî'ye bağlanmadı, *sâibe* eklenmedi); *Taberî* 12820'nin `İbn İshâk ← Muhammed b. İbrâhim ← Ebû Sâlih ← Ebû Hüreyre` yoluyla *Buhârî* 3520 ve *Müslim* 7192 ile kesişimi gösterildi.
   - Birleştirilmiş hadis tırnağı (ilk teslim satır 124) kaldırıldı (gerekçe: farklı sahâbî ve lafızları tek tırnakta eritiyordu). *Buhârî* 4624 (Hz. Âişe — yalnız `Amr`, tam nesep yok), *Müslim* 7192 (*sâibe* yok), *Hâkim* 8788 (Übey b. Ka‘b / *Ma‘bed b. Eksem* / "Arapları putlara tapmaya ilk yönelten"; Hâkim: *sahîhu'l-isnâd*, Zehebî: *sahih*), *Hâkim* 8789 (Ebû Hüreyre / *Eksem b. Ebi'l-Cevn* / yalnız *sâibe* ve *İbrâhim'in ahdi*, dört uygulama sıralanmaz; Hâkim & Zehebî: *Müslim şartına göre sahih*) ve *İbn İshâk* Eksem diyaloğu ayrı ayrı aktarıldı.
   - *Kitâbü'l-Esnâm*'ın tüm paragraflarına tek İbn Abbâs senedi verilmesi kaldırıldı; açılış (`حدثنا أبي وغيره`), İsâf–Nâile ve cehennem hadisi (`الكلبي عن أبي صالح عن ابن عباس`), Hübel (`فيما بلغني`) ve Cidde (`قال الكلبي`) senetleri ayrı ayrı yazıldı.

3. **Bulgu 3 (Tarihleme, Ertürk, 440–480 − 300, İsmâiloğulları) — düzeltildi.**
   - Olay tarihi **belirsiz** bırakıldı; Ertürk'ün (2022, s. 231, 234) Amr'ın doğum–ölüm tarihlerinin bilinmediği ve Hübel'in gelişi için net yıl bulunmadığı tespiti eklendi.
   - İlk teslimdeki tutarsız aralıklar (`~MS 2.–3. yüzyıl`, `140–200`, `200–350`, `~MS 100–350` başlığı) çıkarıldı (gerekçe: kesin yıl, 300'ün takvim türü ve Amr ile eşzamanlılık kanıtsızdır; ayrıca `440–480 − 300` sonucu `140–180`'dir).
   - 300 yıl (*İbn Hacer* 6/548) ve 500 yıl (*İbn Kesîr* 3/186, Ertürk s. 232 aktarımı) hesapları yalnızca **koşullu örnek** (`440–480 − 300 = ~140–180`) olarak verildi.
   - İsmâiloğulları'nın Cürhüm–Huzâa savaşındaki konumu için iki görüş birlikte verildi: *İbnü'l-Kelbî* (s. 8) Amr'ın yanında (`وقاتل جرهما ببني إسماعيل`), *Ertürk* (2022, s. 232) savaşta tarafsız ve sonrasında Huzâa ile anlaşmalı.

4. **Bulgu 4 (Hegra `CIS II 198 / IGN39` ve Hawting çekincesi) — düzeltildi.**
   - `hegraconservation.com/tombs/ign39/` metni yeniden okunarak **lânet hükmü** (*Dushara ve tahtı, Allat of ‘Amnad, Manotu ve Qaysha*) ile **para/tazminat cezası hükmü** (*Dushara, Hubalu, Manotu* — 5 *şamad* + 1.000 Hârisî *sela*) ayrıldı.
   - Doğrudan okunan **Hawting (1999, s. 112–113 / PDF s. 127–128, dn. 5)** üzerinden çevriyazı edisyonu (`CIS II 198`, satır 8; Healey 1993 `H 16`, s. 154) olarak `w-h-b-l-w` gösterildi; Julius Euting'in `l-` edatı eksikliği nedeniyle bunun ayrı tanrı yerine *Dûşerâ*'nın sıfatı olabileceği çekincesi ve Mekke'deki Hübel ile özdeşliğin belirsizliği metne ve `T16` ile `T20`'ye işlendi.
   - `"kesin"`, `"en eski"`, `"en az 200–300 yıl"`, `"epigrafik üst sınır"` ifadeleri çıkarıldı (gerekçe: Euting çekincesi ve Mekke özdeşliğinin belirsizliği karşısında aşırı kesinlik taşıyordu).
   - Modül II Mermaid şemasından Hegra → Mekke oku kaldırıldı; Hegra ayrı bir dış bağlam kutusuna alındı.
   - Modül XI 11.3 açık sorularına `w-h-b-l-w` okuma tartışması ve farklı bir tanrı olma olasılığı eklendi.

5. **Bulgu 5 (Hübel fal okları / Ezrakî ve Kelbî ayrımı) — düzeltildi.**
   - `khzanah.com/books/30062/text/ar/7` metni doğrudan okunarak Ezrakî ← İbn İshâk'taki **yedi yazı** eksiksiz sıralandı: `العقل` (diyet), `نعم` (evet), `لا` (hayır), `منكم` (sizden → öz mensup), `ملصق` (iliştirilmiş), `من غيركم` (başkalarından → **müttefik / `حليف`**), `المياه` (sular).
   - Sünnet, nikâh, ölüm/defin ve soy şüphesi ok yazısı olarak değil **kullanım bağlamı** olarak ayrıldı.
   - **100 dirhem ve bir deve**, fal oklarını çeken görevliye (`صاحب القداح`) verilen bedel olarak düzeltildi; ayrı İbn İshâk paragrafındaki **100 deve kurban** haberi bundan ayrı gösterildi.
   - **Kırmızı akik (`عقيق أحمر`)** ve **`صريح` (*sarîh*)** lafzı yalnızca İbnü'l-Kelbî (s. 28) pasajına özgü verildi (Ezrakî'de `خرز العقيق` geçer, kırmızı sıfatı yoktur).

6. **Bulgu 6 (Hoyland, Healey, Hawting) — düzeltildi.**
   - Crossref kayıtları kontrol edildi: `10.4324/9780203455685-5` (*Hoyland — EAST ARABIA*, s. 25–47) ve `10.1163/9789004301481_006` (*Healey — Other Deities*, s. 120–154) yalnızca bölüm künyesidir, özet veya metin içermez.
   - **Hawting (1999)** açık tam PDF'i (`almuslih.org/.../The-Idea-of-Idolatry-by-G.-R.-Hawting.pdf`) doğrudan okunarak `T-250-putlarmekke-20` `birincil_okundu` yapıldı; metindeki tüm Hawting atıfları yalnızca okunan sayfalara (s. 22, 45–47, 90–92, 103–108, 111–115, 129) bağlandı. İlk teslimdeki okunmamış *"evâil edebiyatı"* nitelemesi çıkarıldı (gerekçe: okunan Hawting sayfalarında bu tez yerine *Kitâbü'l-Esnâm*'ın katmanlı derleme yapısı, yabancı etki / şeytanî müdahale motifleri ve `müşrikûn` polemiği işlenmektedir).
   - **Healey (2001)** ve **Hoyland (2001)** tam metinleri okunmadığı için ilk teslimdeki `T-19` ve `T-21` tanık listesinden çıkarılıp Modül 12.2 ve `envanter.md`'de **`okunmadı`** olarak işaretlendi; bunlara dayandırılan ticaret yolu, dönemler arası süreklilik, Sâsânî–Roma/Himyer sentezi ve "akademik çoğunluk" cümleleri metinden çıkarıldı (gerekçe: okunmamış eserden görüş çıkarılamaz).

## Orta Bulgular (7–14)

7. **Bulgu 7 (İbn Hişâm, Ezrakî, Kelbî ayrımı ve Şâmile sayfa numaraları) — düzeltildi.**
   - İbn Hişâm açık Usul.ai nüshasından (`usul.ai/ar/t/al-sira-al-nabawiyya-1/67`..`70`, thk. Tâhâ Abdürraûf Sa‘d matbu 1/71–74) okundu; `في بعض أموره` **"bir işi için"** diye çevrildi ("ticaret" çıkarıldı).
   - Ezrakî açık Khzanah nüshasından (`khzanah.com/books/30062/text/ar/7`, thk. Ali Ömer, bölüm 7) tam isnadıyla (`Ezrakî ← dedesi Ahmed b. Muhammed ← Saîd b. Sâlim el-Kaddâh ← Osman b. Sâc ← Muhammed b. İshâk`) okundu.
   - İbnü'l-Kelbî açık Turath nüshasından (`app.turath.io/book/6513`, thk. Ahmed Zekî Paşa, s. 8, 28, 53–58) okundu.
   - İki Hübel menşei (İbn Hişâm: Belkā/Meâb; Ezrakî: Hît), ayrı genel put haberi (Kelbî s. 8: Belkā kaplıcası, isimsiz putlar) ve dikici ihtilafı (Kelbî s. 28: Hüzeyme b. Müdrike) net biçimde ayrıldı.
   - Tüm Şâmile 403 bağlantıları ve dijital sıra numaralarının matbu sayfa gibi yazılması düzeltildi.

8. **Bulgu 8 (Kelbî anne adları ve Ebû Sümâme muhatabı) — düzeltildi.**
   - Kelbî'nin iki pasajındaki anne adları ayrı ayrı yazıldı: s. 8'de *Füheyre bint Amr b. el-Hâris* veya *Kam‘a bint Mudâd*; s. 54'te *Füheyre bint el-Hâris* veya *el-Hâris b. Mudâd'ın kızı*.
   - `Ebû Sümâme` kesin biçimde cine verilmedi; Kelbî s. 54'teki zamir belirsizliği (`وكان له رئي من الجن وكان يكنى أبا ثمامة`), İbn Hacer'in s. 548'de Müslim Câbir hadisiyle Amr'a künye vermesi ile s. 549'da İbn Habîb aktarımında cin için anması ve Ertürk'ün s. 231 (Amr'ın künyesi) vs s. 237 (cin dostu) kullanımları birlikte açıklandı.

9. **Bulgu 9 (*Tefsîru Mücâhid* ve koyun/ikiz ayrıntısı) — düzeltildi.**
   - `khzanah.com/books/12810/text/ar/8` ve `/9` doğrudan okundu (`T-250-putlarmekke-27` eklendi, `envanter.md` kalem 3 güncellendi).
   - Mâide bölümündeki (`/8`) Amr b. Luhay hadisi (Ebû Ma‘şer yolu) ve 5:103'ü sayan **Ebû Meysere** haberi Mücâhid'e nispet edilmedi, derleme ravisi Âdem b. Ebî İyâs'ın ekleri olduğu belirtildi.
   - En‘âm 6:136, 138, 139, 143, 148 (`/9`, `Verkā ← İbn Ebî Necîh ← Mücâhid`) pasajının Amr'ı anmadığı belirtildi; **Taberî 12835** ve **derleme 24055** (`tafsir.app/mathoor/5/103`) karşılaştırılarak Mücâhid'in **koyun (*sâibe*) ve erkek–dişi ikiz (*vasîle*)** ayrıntısı Kenar Notu 3'e ve `T12`'ye eklendi. Paket 06'daki `1/208` eşleşmesinin açık kaldığı kaydedildi.

10. **Bulgu 10 (İbnü'l-Arabî, *Ahkâmü'l-Kur'ân*) — düzeltildi.**
    - `muhaddith.org/en/b/iaraq/p/982` doğrudan okundu (`T-250-putlarmekke-28` eklendi, `envanter.md` kalem 7 `at` yerine `düzelt` yapıldı).
    - Mâide 5:103, ikinci mesele (`وروي أن سبب نصب الأوثان`) pasajında Belkā, yağmur–yardım ve Hübel bulunduğu, ancak dijital nüshanın İbn Hişâm'daki `مآب` (Meâb) yerine **`مأرب` (Me'rib)** yazdığı fark korundu.
    - Bağımsız ilk kaynak sayılmadı; dijital `982` numarası matbu `2/218` yerine yazılmadı ve `2/218` eşleşmesinin açık kaldığı belirtildi.

11. **Bulgu 11 (TDV DİA künyeleri) — düzeltildi.**
    - F. Tekin (2024, `issue-full-file/85432#page=43`, s. 42) doğrudan okunarak **Ömer Faruk Harman**, *"Hübel"*, **18/444–445**, 1998 doğrulandı (`T24`; Ertürk'teki `27` hatası not edildi).
    - Bursa Uludağ İlahiyat yayın listesi (`akademisyen_yayinlari.pdf#page=130`, belge s. 129) doğrudan okunarak **Ahmet Güç**, *"Put"* **34/364–365** (`334` yanlış!) ve *"Putperestlik"* **34/365–368** (2007) doğrulandı; iki ayrı kayıt açıldı (`T25` ve `T26`).
    - Dört DİA kaydının (`T23`, `T24`, `T25`, `T26`) tamamında asıl DİA bağlantısı (403) ile ikincil açık doğrulama bağlantısı birlikte verildi ve asıl metinlerin okunmadığı (içerik özeti çıkarılmadığı) açıkça belirtildi.

12. **Bulgu 12 (Al-Jallad 2022) — düzeltildi.**
    - Al-Jallad (2022) Brill açık erişim bölümleri doğrudan okundu: Bölüm 2 §1.3 (`BP000002.xml`) **Tell al-Rāhib** doğu duvarında 53 yazıttan 23'ünün kurbanı (`ḏbḥ`) andığı; Bölüm 3 (`BP000003.xml`) **AWS 219**'un ayrı örnek olduğu, taş dikme fiilinin çeviride `(was erected)` diye tamamlandığı ve `Rḍw` duasının korunduğu işlendi.
    - Bu örneklerin Harem'den taş taşımayı veya tavafı doğrulamadığı açıkça eklendi; `T18`'de iki bölüm URL'si ayrı ayrı bağlandı.

13. **Bulgu 13 (Herodot III.8) — düzeltildi.**
    - `cts.perseids.org/read/greekLit/tlg0016/tlg001/perseus-eng2/3.8.1-3.8.3` (A. D. Godley çevirisi) doğrudan okundu.
    - Doğrulanamayan Rawlinson tırnağı çıkarılıp (gerekçe: Wikisource bağlantısı 403 vermişti) Perseus'taki Godley çevirisi (*Dionysus* / *Orotalt*, *Heavenly Aphrodite* / *Alilat*, kan sürülen yedi taş) birebir konuldu.
    - Yemin taşlarının tapınma kanıtı olmadığı ve Herodot'un yazıt değil Grekçe edebî metin olduğu açıkça yazıldı.

14. **Bulgu 14 (Takvim sütunu, koordinatlar, mesafeler, dayanaksız iddialar, En‘âm 6:138) — düzeltildi.**
    - Modül 1.3 tablosundaki Mekke'nin Fethi satırında güneş sütunundaki `HS 8 kamerî yıl` hatası **`HS ~7,3 güneş yılı`** (H. 8 kamerî) olarak düzeltildi.
    - Modül II mesafeleri verilen koordinatlarla `R = 6371 km` haversine hesabına göre **1.167 km** (Meâb/Belkā), **1.390 km** (Hît), **66 km** (Cidde), **626 km** (Hegra), **64 km** (Tâif) ve **117 km** (Kudeyd) olarak güncellendi; `T16`'daki `~700 km` değeri `~626 km` ile uyumlaştırıldı ve modern yerleşim merkezi koordinatı kaynağı not edildi.
    - Dayanaksız cümleler çıkarıldı veya kaynağa bağlandı: (a) MS 4.–6. yy Güney Arabistan epigrafisiyle Me'rib Seddi kırılmaları iddiası çıkarıldı (gerekçe: 009 tanıklarında doğrudan epigrafik dayanak yoktu); (b) "on binlerce deve" ifadesi çıkarılıp Ertürk (2022, s. 234 — İbn Kesîr 2/187 ve Süheylî 1/357–359 aktarımı) ile İbn Hişâm muhakkik dipnotu (1/72 dn. 1) gereği **10.000 deve / 10.000 elbise** (ve ~20.000 dişi deve servet rivayeti) biçiminde kaynağa bağlandı; (c) "modern arkeolojik kazı yapılmamıştır" cümlesi çıkarılıp (gerekçe: doğrudan arkeolojik rapor tanığı yoktu) Hawting (1999, s. 129) sınır notuna bağlandı.
    - **En‘âm 6:138** `api.alquran.cloud` üzerinden çekilerek tam Arapça metni ve birebir Diyanet + Sahih International mealleriyle Modül 5.2'ye ve `T03`'e eklendi.
    - Modül 5.1 tablosundaki Mâide 5:103 ve Nûh 71:23 satırlarına ilgili hadis, tefsir ve Kelbî tanık kimlikleri eklendi.

## Necran Ölçüsünde Tamamlama — düzeltildi
- **Ezrakî (`khzanah.com/books/30062/text/ar/7`):** Kusay'ın İsâf ve Nâile'yi taşımasındaki iki alternatif (biri Kâbe bitişiğine öteki Zemzem'e VEYA ikisi birden Zemzem'e), tavafta İsâf ile başlayıp Nâile ile biten temas sırası, Mekke'nin fethinde Zübeyr b. el-Avvâm ile Ebû Süfyân b. Harb konuşması ve Kudeyd'deki Menât yanında Ezd ile Gassân'ın tıraş âdeti (ve Safâ–Merve'de sa‘y etmemeleri) Modül IV, IX, X ve `T11`'e eklendi.
- **Ertürk (2022, s. 232) ve İbn Hacer (6/548):** Huleyl b. Hubşiyye, kızı Hubbâ ve Ebû Gubşân'ın Kâbe yönetimi devrindeki rolleri Modül IV 4.2 ve Modül X'a eklendi.
- **Nûh kavminin beş putu:** Tek satırda eritilmekten çıkarılarak *Buhârî* 4920 ile *İbnü'l-Kelbî* (*Kitâbü'l-Esnâm* s. 9–11 ve 51–58) **put, kabile/alan kişi, yer ve anlatılan dönem** bazında karşılaştırmalı tabloda (Modül 4.4) gösterildi.

## Denetim Sınırı — düzeltildi
- 403 veren tüm Şâmile ve Wikisource bağlantıları, açık ve HTTP 200 döndüren erişilebilir nüshalarla değiştirildi: *Müslim* (`cdn.jsdelivr.net/.../ara-muslim/7192.json`, `7193.json`), *Hâkim* (`app.turath.io/book/2266?page=9687`, `9688`), *Fethu'l-bârî* (`app.turath.io/book/1673?page=3741`), *İbn Hişâm* (`usul.ai/ar/t/al-sira-al-nabawiyya-1/68`), *İbnü'l-Kelbî* (`app.turath.io/book/6513?page=4`), *Ezrakî* (`khzanah.com/books/30062/text/ar/7`), *Tefsîru Mücâhid* (`khzanah.com/books/12810/text/ar/8`, `/9`), *İbnü'l-Arabî* (`muhaddith.org/en/b/iaraq/p/982`), *Begavî/Taberî/İbn Kesîr/Kurtubî* (`quran.ksu.edu.sa`), *Herodot III.8* (`cts.perseids.org`), *Hawting 1999* (açık tam PDF), *Al-Jallad 2022* (Brill OA `BP000002.xml` ve `BP000003.xml`).
- `envanter.md`'deki "tüm birincil ve akademik kaynaklar doğrudan açılarak doğrulanmıştır" genel beyanı kaldırıldı; okunanlar, ikincil künyeyle doğrulananlar ve **okunmayanlar** (`Healey 2001`, `Hoyland 2001`, DİA asıl metinleri, Diodorus, Epiphanius, Söylemez 2014, Sarıcık 2007) açıkça ayrıştırıldı.


## 28 Aralık 2026 · Düzeltme kontrolünden sonra (Atlas işledi)

Önceki hâl: `yedek-kontrol-1330/`.

- **10:** Modül VII'deki "İbnü'l-Arabî buradan beslenir" kaldırıldı; bağımlılığın belirlenemediği metne ve `T28`'e yazıldı.
- **14:** Kâbe, Hît, Cidde, Tâif ve Hegra'nın her birine okunan koordinat kaynağı (Vikipedi maddesi) bağlandı; mesafeler yeniden hesaplandı: 1.391, 69, 62, 627 km. Meâb ve Kudeyd için kaynak bulunamadı, koordinat ve mesafe çıkarıldı. `T16`'dan ve Hawting cümlesinden kilometre çıkarıldı. Yukarıdaki eski 14. madde kaydındaki sayılar geçersizdir.
- **Yeni bulgu (Hubbâ):** Turath nüshasında `وهو خال قصي ابن كلاب أخو أمه حبي` okundu (book 1673, pg 3742). Anne/eş farkı Modül IV, Modül X ve `T08`'e yazıldı, nüsha hatası kesinleştirilmedi.
