# Olay 001 (Necran) Karşılaştırma Raporu: Eski Sürüm vs. Yeni Sürüm

**Hüküm:** **Birleşim** yapılmalı ve **yeni sürüm (`yeni-001.md`) temel alınmalıdır**; çünkü yeni sürüm birincil kaynakları doğrudan açıp v2.1 kurallarına sıkı uyarken eski sürümde ağır uydurma ve kaynak çarpıtma hataları vardır, ancak yeninin Cosmas ve `Ja 1028`/Zemahşerî hataları düzeltilip eskinin depo ve Nebes (2010) verileri eklenmelidir.

---

## 1. Hata Tablosu

| Metin | Modül | Yazılan (kısa alıntı) | Doğrusu | Kaynak bağlantısı | Önem | Durum |
|---|---|---|---|---|---|---|
| Eski (`md`) | XI | "Mustafa Fayda / Ahmet Önkal — 'Necran' ve 'Zûnüvâs' maddeleri" | **Necrân** yazarı **Mustafa L. Bilge** (c. 32, s. 507-508), **Zûnüvâs** yazarı **Nuh Arslantaş**'tır (c. 44, s. 511-513). DergiPark 769616 yazarı (A. Treiger, çev. R. Aydoğmuş) eksiktir. | [DİA Zûnüvâs](https://islamansiklopedisi.org.tr/zunuvas) *(403; §12.3 + künye teyidi)* | ağır | doğrulandı |
| Eski (`md`) | VIII | "`qls¹n` (*w-hḥrq qls¹n b-Ẓfr*)" | `Ja 1028` satır 3 fiili `w-hḥrq` değil **`k-dhr`**'dir. Mendeb zinciri (`s¹s¹lt Mdbn`) yalnız `Ry 508`'de değil `Ja 1028` satır 4 ve 8'de de geçer. | [Ja 1028](https://www.habeshahistory.com/inscriptions/ja-1028) | ağır | doğrulandı |
| Eski (`md`) | VI | "İbn İshâk... Devsu Zû Sa'lebân'ın yanmış bir İncil ile" | İbn Hişâm'da (c. 1, s. 37) yanmış İncil yoktur; bu motif Taberî'deki **İbnü'l-Kelbî** rivayetinde ve Necâşî'ye giden Necranlı anlatısındadır. | [İbn Hişâm s. 37](https://shamela.ws/book/23833/60) | ağır | doğrulandı |
| Eski (`html`) | I, V, VII, IX | "HÖ 101", "25 Mekkî / 0 Medenî", "4 Bağımsız Kol: ... Hadis", "12.500–13.000 ölü", "Ry 507/508 Ağustos" | HTML, `eski-001.md`'deki denetim düzeltmelerini almamış: Kural 4 ve 5'i bozar, yasaklanan sayıyı grafiğe koyar, `Ry 507/508` aylarını (Haziran/Temmuz) yanlış verir. | [Nebes 2010, s. 47 dn. 87](https://www.gw.uni-jena.de/phifakmedia/19325/54-the-martyrs-of-najran-and-the-end-of-the-himyar-in-a-neuwirth-et-al-ed-the-qurdan-in-context-leiden-2010-s-27-59.pdf?nonactive=1&suffix=pdf) | ağır | doğrulandı |
| Eski (`md`) | I | "de Blois'in önerdiği MÖ 109 başlangıcı... MS 524" | de Blois (1990) MÖ 115'e karşı **MÖ 110 (= 523)** tezini savunur. Ekim-Kasım ayları salt Selevkos 835'ten değil, *Martyrium* (Ekim) ve Şem'ûn II'den (Kasım) gelir. | [Nebes 2010, s. 47 dn. 86](https://www.gw.uni-jena.de/phifakmedia/19325/54-the-martyrs-of-najran-and-the-end-of-the-himyar-in-a-neuwirth-et-al-ed-the-qurdan-in-context-leiden-2010-s-27-59.pdf?nonactive=1&suffix=pdf) | orta | doğrulandı |
| Eski (`md`) | I, IV, X | "Burûc nüzulünden ~91–92 yıl önce", "~614–615", "108 yıl sonra... aynı topluluk" | Sure 85 için 614-615 yılı ve 523→631 topluluk sürekliliği kanıtsızdır (`eski-taniklar` T-01 de yıl verilemediğini yazar). | [eski-taniklar.jsonl](file://~/OpenBot/Shared/Atlas-Sistem/deneme-001/karsilastirma/eski-taniklar.jsonl) | orta | doğrulandı |
| Eski (`md`) | III, VIII | "İskenderiye üzerinden... 60 gemi", "4.000+... 1. Yuhanna 2:4 ile 2. Korintliler 3:8" | *Martyrium* §29 Kızıldeniz limanlarından Adulis'te toplanan 60 gemiyi anar; Beaucamp (2010) 531 öncesi Bizans müdahalesini abartı görür. 4.000+ ve İncil atıfları okunmamış, Şem'ûn I'de yoktur. | [Nebes 2010, s. 32 dn. 24](https://www.gw.uni-jena.de/phifakmedia/19325/54-the-martyrs-of-najran-and-the-end-of-the-himyar-in-a-neuwirth-et-al-ed-the-qurdan-in-context-leiden-2010-s-27-59.pdf?nonactive=1&suffix=pdf); [BMCR 2011.05.47](https://bmcr.brynmawr.edu/2011/2011.05.47/) | orta | doğrulandı *(Şem'ûn II açılmadı)* |
| Yeni (`md/html`) | I, IV, VIII | "Cosmas... tanık olduğu sefer hazırlıkları... 525 MS civarına yerleştirilir (Briquel Chatonnet–Robin 2024)" | Cosmas alıntısı birebir doğrudur; ama *"I. Justin'in başları"* (518) kaydı nedeniyle Nebes ve Beaucamp-Briquel-Chatonnet-Robin onu **525 değil, 518/519 ilk Aksum seferinin** tanığı sayar. | [Cosmas II](https://www.tertullian.org/fathers/cosmas_02_book2.htm); [Nebes 2010, s. 27-28 dn. 1, 9](https://www.gw.uni-jena.de/phifakmedia/19325/54-the-martyrs-of-najran-and-the-end-of-the-himyar-in-a-neuwirth-et-al-ed-the-qurdan-in-context-leiden-2010-s-27-59.pdf?nonactive=1&suffix=pdf) | ağır | doğrulandı |
| Yeni (`md/jsonl/html`) | IV, VI, VIII, IX | "12.000'e varan ölü ve 11.000 esir", "Himyer yazıtlarındaki 12.000 ölü rakamıyla... örtüşür" + grafik | **Üçlü hata:** (1) `Ja 1028` satır 5 çevriyazısı `ḫms¹ mʾtm w-ṯny ʿs²r ʾʾlfm` (**12.500** ölü) verir. (2) `Ja 1028` 13 aylık tüm sefer kayıplarını (Zafâr, sahil, Necran), Zemahşerî (85:4) ise yalnız Necran hendeklerinde yakılanları sayar; iki sayı aynı şeyi ölçmez, "örtüşme" çıkarımı haksızdır. (3) Grafikte ordu boyutu (70.000/120.000), sefer toplamı ve şehir kurbanları aynı çubukta karıştırılmıştır. | [Ja 1028](https://www.habeshahistory.com/inscriptions/ja-1028); [Zemahşerî 85:4](https://www.altafsir.com/Tafasir.asp?tMadhNo=0&tTafsirNo=2&tSoraNo=85&tAyahNo=4&tDisplay=yes&UserProfile=0&LanguageId=1) | ağır | doğrulandı *(Gajda 2026: doğrulanamadı)* |
| Yeni (`md/html`) | VII | "4 bağımsız eski koldan (... 3: Procopius... 4: İbn İshâk)" | Procopius I.20 Necran'ı ve Yûsuf'u anmaz (525 seferi koludur). Modül VI/T-26'daki ayrı kol **İbnü'l-Kelbî** ile Modül VIII'deki **Malalas** şemadan düşürülmüştür. | [Procopius I.20](https://penelope.uchicago.edu/Thayer/E/Roman/Texts/Procopius/Wars/1D*.html); [Malalas 18](https://topostext.org/work/793) | orta | doğrulandı |
| Yeni (`md/jsonl`) | I, III, XI | "HÖ yak. 99 / 523 MS", "~90 yıl önceki 523 Necran" | 622-523 = **99 güneş yılıdır**, Hicrî (kamerî) hesapla **~HÖ 102** eder. "~90 yıl" erken Mekkî (610-615) için yaklaşık tutsa da sureye yıl verilmeden kullanılmıştır. | Takvim hesabı | orta | doğrulandı |
| Yeni (`md/jsonl`) | VI, VIII | "Bâb 17, Hadis 73", "`birincil_okundu` (giriş/özet... hal-04880574)", "Yemen'in verimli bölgeleri (Mezâri'u'l-Yemen)" | Açılan API JSON'ı `book 55, hadith 93` verir (`Bâb 17, Hadis 73` kaynakta yok). `hal-04880574` Modül VIII'de `birincil_okundu`, T-18'de `ozet_okundu` yazılarak çelişmiş. Taberî'deki `مَذَارِع اليمن` "tarlalar" değil "Yemen'in uç/çevre bölgeleri"dir. | [Müslim 7511](https://cdn.jsdelivr.net/gh/fawazahmed0/hadith-api@1/editions/ara-muslim/7511.json); [Taberî 85:4](https://quran.ksu.edu.sa/tafseer/tabary/sura85-aya4.html) | orta | doğrulandı |
| Yeni (`md`) | II, IV, VIII, IX | "Pseudo-Zachariah VIII.3... başkent Ẓafār'da... 280 rahip" | Zachariah VIII.3 alıntıları birebir doğrudur; ancak 280 rahip sahnesinde **Zafâr** adı geçmez (başka kaynaktan taşınmıştır). | [Zachariah VIII.3](https://www.tertullian.org/fathers/zachariah08.htm) | hafif | doğrulandı |
| Yeni (`md/jsonl`) | IV, X, XII | "~575'te Seyf b. Zî Yezen", "Robin & Prioletta 2024", "60–70 kişi" / "630'lar" (T-18: "630 öncesi") | Kaynak/künye verilmemiş iddialardır; Necran Heyeti tarihi metinle T-18 arasında çelişir; T-04 (*es-Sirâcü'l-Vehhâc*) metinde geçmeden `hadis` katmanına konmuştur. | [yeni-taniklar.jsonl](file://~/OpenBot/Shared/Atlas-Sistem/deneme-001/yeni-taniklar.jsonl) | hafif | doğrulandı |

*Eski §12.3 notlarının değerlendirmesi:* ChatGPT'nin tüm ana tespitleri (`k-dhr`, `Nuh Arslantaş`, `Ja 1028` 500 farkı, `614-615` ve `523→631` uyarısı, HTML uyumsuzluğu) doğrulandı; ek olarak Necrân DİA yazarı, yanmış İncil ve de Blois hataları saptandı.

---

## 2. Başlık Başlık Karşılaştırma

- **Doğruluk — Yeni:** Eskide uydurma yazar adları, yanlış Sabîce fiil ve kaynağa mal edilen motifler varken, yeninin doğrudan alıntıları sağlamdır ve hataları daha çok yorum/çerçeve düzeyindedir.
- **Kaynak gücü — Yeni:** Yeni sürüm 28 bağlantılı tanıkla Tirmizî 3340, İbnü'l-Kelbî, Zemahşerî, Râzî, Kurtubî, Vâhidî, Zachariah VIII.3, Procopius, Malalas, Corpus Coranicum ve BMCR'yi doğrudan açar; eski sürüm birleşik ve okunmamış fişlere yaslanır.
- **Anlatım ve okunurluk — Eski:** Eskinin editoryal akışı ve kenar notları daha yalın ve rahattır; yeni sürüm yer yer yoğun akademik parantezlerle ağırlaşır.
- **Eksikler — Yeni:** Yeni, kör deneme gereği depo verilerini (`sure_matrisi.json`, harita) ve Şarah'îl, Himyer ayları, `RIE 191/195`, Suruçlu Yakub, İbn Abbâs Daniel rivayetini eksik bırakır; eski ise Tirmizî, Procopius, Malalas, İbnü'l-Kelbî, eskatolojik tartışma ve okunmayanlar listesini tamamen atlar.
- **Kural uyumu (`SABLON.md` v2.1) — Yeni:** Yeni sürüm `CÜMLE`/`SİTE KİMLİĞİ`, tekil `ihtilafli` etiketi, Kural 2 "Okunmayanlar" listesi ve Kural 4 arka plan ayrımına uyar; eski sürüm v2.0 kalıntıları ve kurallara aykırı HTML taşır.

---

## 3. İki Sürümde Özgün Olan Değerli Unsurlar

- **Eskide olup yenide olmayanlar:** `sure_matrisi.json` soy bazlı 60 nüzul bandı; proje arazi haritası; Nebes (2010) kaynaklı **Şarah'îl Yaqbul Zû Yaz'an** ve Himyer ayları (`ḏ-qyẓn` Haziran, `ḏ-mḏrʾn` Temmuz); `RIE 191/195`; **Suruçlu Yakub** (≤521 erken baskı); **Buhârî 3612/3852/6943** Habbâb paraleli; Taberî'deki **İbn Abbâs** Daniel rivayeti; HÖ güneş/kamerî ayrımı.
- **Yenide olup eskide olmayanlar:** **Pseudo-Zachariah VIII.3**, **Procopius I.20** ve **Malalas 18** doğrudan çeviri okumaları; **Tirmizî 3340**; **İbnü'l-Kelbî** (yanmış İncil ve Bizans gemileri); **Zemahşerî**, **Râzî**, **Kurtubî**, **Vâhidî** negatif kanıtı; **Corpus Coranicum** (Sinai'nin eskatolojik tezi); **BMCR 2011.05.47** (Beaucamp eleştirisi); **2014 Himâ** yazıtları, `Ist 7608 bis`, `CIH 541` ve dürüst "Okunmayanlar" listesi.

---

## 4. Birleşim Önerisi

1. **Temel:** `yeni-001.md` ve `yeni-taniklar.jsonl`.
2. **Eskiden taşınacaklar:** `sure_matrisi.json` soy bandı, proje haritası, Nebes (2010) üzerinden Şarah'îl ve Himyer ayları, `RIE 191/195` ile Suruçlu Yakub (`ikincil_aktarim`), İbn Abbâs Daniel rivayeti, Habbâb arka plan notu ve HÖ güneş/kamerî ayrımı.
3. **Yenide düzeltilecekler:** Cosmas II'yi 518/519 ilk sefer tartışmasıyla düzelt; `Ja 1028`'deki **12.500** çevriyazı farkını yaz, Zemahşerî örtüşme iddiasını sil ve grafikten ordu boyutu ile kesinleşmeyen yazıt sayısını ayır; Modül VII'de Procopius'un kapsamını (525 seferi) belirtip İbnü'l-Kelbî ile Malalas'ı ekle; `HÖ 99`→`~99 güneş / ~102 kamerî`, `مذارع اليمن`→"çevre/uç bölgeleri", Müslim numarası→`Zühd 93 / 3005 / 7511`, `hal-04880574`→`ozet_okundu` yap; Zachariah VIII.3'te Zafâr adının geçmediğini not et; kaynaksız (`~575`, `Robin & Prioletta 2024`, `60-70 kişi`, `~90 yıl`) ifadeleri ya kaynaklandır ya çıkar.

---

## 5. Bakılamayan / Doğrulanamayan Noktalar

- **HAL (`halshs-05543263v1` Gajda 2026, `hal-04880574v1`):** Anubis bot kapısına takıldı, aşılmadı; Gajda'nın `Ja 1028` sayısı ve Tevrat dolabı ifadesi doğrudan doğrulanamadı.
- **TDV DİA (`islamansiklopedisi.org.tr`):** HTTP 403 döndürdü; yazar adları §12.3 ve akademik künyelerle doğrulandı, madde metinleri açılmadı.
- **Açık erişimsiz asıl metinler:** Şem'ûn 2. Mektup (Shahîd 1971), *Book of the Himyarites*, *Martyrium Sancti Arethae*, Suruçlu Yakub 18 ve `RIE 191/195` asılları açılmadı (Nebes 2010 ve BMCR 2011.05.47 ile çapraz kontrol edildi).
