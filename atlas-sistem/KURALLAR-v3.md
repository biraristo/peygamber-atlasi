# Peygamber Atlası: Birleşik Kurallar (v3)

> **DURDURULDU (28 Aralık 2026, 21:54).** Patron bu düzendeki bütün işleri durdurdu, yeni düzene geçilecek. Yazım, denetim, düzeltme ve kaynak taramasına başlama. Sıradaki işler bölümleri yalnız kayıttır. Patronun yeni talimatını bekle.

**Durum:** Yerel çalışmada geçerli (27 Aralık 2026). `KURALLAR.md` ile çelişirse bu dosya önce gelir. Depoya konmadı, depodaki `SABLON.md` v2.1 silinmedi.
**Tasarım:** [TASARIM.md](TASARIM.md). **Kim ne yapıyor:** [DEFTER.md](DEFTER.md).
**Kaynağı:** v2.1 şablonu, çalışma düzeni ve Necran'ın iki metninde görülen gerçek hatalar.
**Modül ayrıntısı ve kayıt şeması:** v2.1 şablonunun 3. ve 4. bölümleri geçerlidir. Çelişirse bu dosya önce gelir.

## 1. Değişmeyen ilkeler

1. Aynı anda bir kalfa tek olay çalışır. Olay bitmeden sıradakine geçmez.
2. Okunmamış eserden Arapça metin, cilt, sayfa, numara ya da yazar adı yazılmaz.
3. Yazan kendi işini onaylamaz. Yazanın işçileri ve alt ajanları da yazan sayılır.
4. Bilinmeyen "bilinmiyor", açılamayan "açılamadı" diye yazılır. Boşluk tahminle doldurulmaz.
5. Yeni bilgi, kaynak, ayrılık ya da gerekçe eklemeyen cümle yazılmaz.
6. Siteye ve depoya yalnız patronun onayıyla çıkılır.
7. Amaç en fazla ve en ayrıntılı doğru bilgidir. Tasarıma sığmıyor diye metin kırpılmaz, tasarım metne uyar. Bu, 5. ilkeyi kaldırmaz: ayrıntı dolgu cümle değildir.

## 2. İş akışı

| Adım | Kim | Çıktı | Geçiş şartı |
|---|---|---|---|
| 1. Envanter | Kalfa | `envanter.md`: varsa eski metindeki özgün bilgiler, depo verileri, bilinen hatalar | Her satırda "al", "düzelt" ya da "at: neden" |
| 2. Kaynak taraması | İşçiler, kalfa | `isci-raporlari/` | `kontrol.py` çalıştı, kalfa bağlamı okudu |
| 3. Yazım | Kalfa | `metin.md`, `taniklar.jsonl` | `olay_kontrol.py` hatasız |
| 4. Hata avı | Yazmayan kalfa | `hatalar.md` | Ağır ve orta hatalar kaynağından denendi |
| 5. Düzeltme | Yazan kalfa | Aynı dosyalar | Her hataya "düzeltildi" ya da "itiraz: kaynak" |
| 6. Onay | Yazmayan denetçi | `DENETİM:` satırı | Açık ağır hata yok |
| 7. Sayfa | Atlas | Metinden üretilen HTML | Telefonda ve bilgisayarda denendi |
| 8. Yayın | Patron | Site | Açık onay |

**Eski metni olan olay:** Kalfa önce eski metne bakmadan kaynakları tarar, sonra envanteri çıkarır ve birleştirir. Baştan ikinci bir tam metin yazılmaz. Böylece taze göz korunur, kota boşa gitmez.
**Eski metni olmayan olay:** Tek taslak yazılır, ardından hata avı yapılır.
**Onay:** v2.1'deki gibi ChatGPT verir. ChatGPT yazdıysa Claude denetler. Denetçiyi yalnız patron değiştirir.

## 3. Necran'dan çıkan kurallar

1. **Sayı neyi sayıyor?** Her sayının yanında ne olduğu (ölü, esir, asker), yeri, süresi ve kaynağı yazılır. Aynı şeyi ölçmeyen sayılar için "örtüşür" denmez, aynı grafiğe konmaz.
   *Hata: 13 aylık seferin toplam ölüsü, Necran'da yakılanlarla bir tutuldu.*
2. **Çevriyazı ile çeviri karşılaştırılır.** Ayrılırlarsa ikisi de yazılır.
   *Örnek: `Ja 1028` satır 5'in çevriyazısı 12.500, yayımlanmış İngilizce çevirisi 12.000 der.*
3. **Tanık hangi olayı görmüş?** Tanığın adı, gördüğü şey ve tarihi ayrı ayrı yazılır. Tarih tartışmalıysa görüşler sahipleriyle verilir.
   *Hata: Kosmas yalnız 525 seferine bağlandı. Nebes (2010) onu 518/519'daki ilk seferin tanığı sayar.*
4. **Söz sahibine verilir.** Bir ayrıntı, onu gerçekten anlatan râvîye ya da esere bağlanır. Birkaç rivayet tek hikâyede eritilmez.
   *Hata: yanmış İncil ayrıntısı İbn İshâk'a yazıldı, oysa Taberî'de İbnü'l-Kelbî rivayetindedir.*
5. **Kol neye tanık?** Her kolun yanında olayın hangi parçasını desteklediği yazılır. Necran'ı anmayan Procopius, Necran katliamına kol sayılmaz.
6. **Künye tek tek açılır.** Yazar adı madde sayfasından ya da ikinci bir künyeden alınır. Birden çok madde tek satırda birleştirilmez. Açılamazsa "yazar doğrulanamadı" yazılır.
7. **Aynı bilgi her yerde aynıdır.** Bilgi önce `metin.md` ve `taniklar.jsonl` içinde düzeltilir, HTML bunlardan yeniden üretilir. HTML elle düzeltilmez.
   *Hata: eski metin düzeltildi, eski sayfa yanlış kaldı.*
8. **Takvim türü yazılır.** Hicretten önceki yıl farkı için güneş ve ay yılı ayrı verilir: 523 yaklaşık 99 güneş, 102 ay yılı öncedir.
9. **Kesin yıl ve süreklilik kanıt ister.** Bir sureye yıl verilmez. Aynı şehirde yüz yıl arayla yaşayanlar kanıtsız "aynı topluluk" sayılmaz.
10. **Her iddia bir tanığa bağlanır.** Yıl, kişi sayısı, mesafe ve "akademide şöyle denir" cümleleri tanık kimliği (`T-...`) taşır. Taşımıyorsa çıkar.
11. **Meal birebir alınır.** Âyet meali açılan sayfadaki gibi yazılır, kısaltılmaz. Birkaç âyetin toplu meali varsa öyle olduğu belirtilir.
   *Hata: Necran'da Diyanet mealinin metni değişmişti.*
12. **Tanık kimliği tek biçimdedir:** `[T-<olay>-NN]`, birden çoksa `[T-<olay>-01, T-<olay>-02]`.
13. **Açılmayan sayfa (403 gibi)** ikinci bir açık künyeyle doğrulanırsa "ikincil aktarım" diye yazılır ve iki bağlantı da verilir.
14. **`SİTE KİMLİĞİ:`** yalnız `depo-okuma/devam/isler/olaylar.md` açılıp bakılarak yazılır. Listede yoksa `yeni` denir.

## 4. Anlatım

Yeni metin daha doğru, eski metin daha rahat okunuyordu. İkisi birlikte istenir.

- **Ana anlatı** hikâye gibi akar: öncesi, olay, sonrası, siyer için anlamı. Bir cümlede tek düşünce olur.
- Künye, yazıt kodu ve teknik tartışma kenar notuna gider. Ana anlatıda bir cümlede en çok bir parantez olur.
- Yabancı terim ilk geçtiği yerde birkaç kelimeyle açıklanır.
- Kesinlik kelimeyle belli edilir: "yazıt şöyle der", "Taberî şöyle aktarır", "tarihçiler tartışır".
- Kısaltmak için ihtilaf silinmez. Uzun ayrıntı açılır kutuya konur.

## 5. Hata dereceleri

| Derece | Örnek | Sonuç |
|---|---|---|
| Ağır | Uydurma künye, yanlış kişiye verilen söz, haksız karşılaştırma, asıl metnin yanlış okunması | Onay durur |
| Orta | Takvim, numara, okuma durumu, eksik kol | Onaydan önce düzelir |
| Hafif | Yazım, biçim, eksik açıklama | Aynı turda düzelir |

Hata kaydı şunları taşır: yer, yazılan, doğrusu, kaynak bağlantısı, derece, `doğrulandı` ya da `doğrulanamadı`. Kaynağı açılmayan düzeltme `doğrulandı` sayılmaz. Hatayı bulan da yanılabilir.

## 6. İşçiler ve kota

- **Verilir:** açık sayfadan alıntı, bağlantı kontrolü, künye arama, sayım, liste karşılaştırma. **Verilmez:** yorum, tarihleme, hadis hükmü, son metin, onay, şifre.
- Bir iş emri en çok 10 öğedir ve tek başına anlaşılır. Rapor biçimi `KURALLAR.md`'deki tek satır JSON'dur.
- İşçi alıntının önündeki ve arkasındaki cümleleri de `baglam` alanında verir. Kalfa metne girecek yeri yine kendisi okur.
- Robot engelli siteler (DASI, OpenEdition, HAL sayfaları, DİA) işçiye verilmez. Engel aşılmaz, açık başka kaynak aranır.
- Emirler tek seferde dağıtılır. Kalfa her raporda baştan başlamaz, raporları topluca işler.
- `GECTI` yalnız alıntının sayfada olduğunu gösterir. `KALDI` kullanılmaz, `ELLE` satırını kalfa açar.
- Geç kalan işçi beklenmez. İş bir kez başkasına verilir, olmazsa kalfa yapar.
- Kota biterse olay "yarım, şu modülde kaldı" diye bırakılır. Kısaltılıp bitmiş sayılmaz.

### Sürekli işçi kuyruğu

- İşçiler `kuyruk/kuyruk.py` üzerinden kendileri iş alır. Sıra: başka işçinin raporunu denetleme, eski künyeleri bulma, sekiz alanda kaynak tarama. İlk tur bitince her olay başka arama açısıyla yeniden taranır.
- Rapor önce makineden geçer, sonra onu toplamamış bir işçi her kaydı kontrol eder. İki işçinin "doğru" demesi onay değildir.
- Sonuç her olayın klasöründe `isci-havuzu.md` dosyasında tasniflidir. Kalfa işe bu dosyayı okuyarak başlar, eksik kalan yeri tarar, metne girecek alıntının bağlamını kendisi okur.
- 90 yeni olay kalfalara 30'ar bölünmüştür. Liste ve ilerleme: `python3 -I kuyruk/kuyruk.py durum`.

## 7. Bitti sayılma listesi

- [ ] 12 modül var. Boş olan, nedeniyle kapatıldı.
- [ ] `CÜMLE:` en çok 20 kelime, `SİTE KİMLİĞİ:` yazılı.
- [ ] `python3 -I olay_kontrol.py metin.md taniklar.jsonl` hatasız.
- [ ] Envanterde kararsız satır kalmadı.
- [ ] Açık ağır ve orta hata yok.
- [ ] Okunmayan temel kaynaklar nedeniyle listelendi.
- [ ] Yazmayan biri `DENETİM:` satırını, baktığı kaynaklarla yazdı.
- [ ] HTML son metinden üretildi.
- [ ] Patron yayını onayladı.

## 8. Kuralların gelişmesi

Her olaydan sonra yalnız gerçekten görülmüş bir hata için kural eklenir ya da var olan kural keskinleştirilir. Makinenin yakalayabildiği hata `olay_kontrol.py`'ye taşınır. Değişikliği Atlas yazar, patron onaylar.
