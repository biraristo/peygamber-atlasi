# İkinci kontrol, ikinci parti (IKINCI-02)

27 Aralık 2026, Claude. Kalan 374 bölümden 40'ı yeniden değerlendirildi. İkinci tur artık 105/439 bölümde, 334 bölüm bir kez yargılanmış durumda.

## Nasıl yapıldı?

- `python3 devam/sistem-betikler/ikinci_tur2.py sec` güveni en düşük ve en tartışmalı bölümleri seçti. Aynı yer iki kez alınmadı, ilk 65'in kayıtları değişmedi.
- `goster` ilk hükmü, güveni ve gerekçeyi göstermeden ayeti, tanıkları ve iddiayı verdi. Hükümler ilk turla karşılaştırılmadan önce donduruldu.
- `olc` uyuşmayı hesaplar. İki turun hükmü ve her farkın kararı `devam/ikinci-tur-kod.csv` içindedir.

40 bölümün 5'inde kayıt değişti. Kalan 35'inde ilk hüküm korundu.

## Değişen kayıtlar

| Yer | Ne değişti? | Neden? |
|---|---|---|
| Mâide 12-13 | Peygamber muhatap olarak eklendi (BG-musa-0252, yüksek) | 13. ayet ona "yine de affet" der |
| Mâide 41-43 | Peygamber (BG-musa-0253, yüksek) ve münafıklar (BG-musa-0254, orta) eklendi | 41. ayet "Ey Elçi" diye başlar, "ağızlarıyla inandık" diyenleri anlatır |
| Kehf 83-98 | Bizans zaferi iddiası: gösterilemedi → çürüdü (BG-zulkarneyn-0005) | Zafer 628-629, sure 610-622 |
| Hadîd 16 | Üç Medine iddiası: gösterilemedi → çürüdü (BG-musa-0190, 0191, 0192) | Müslim'deki İbn Mes'ûd sözüyle ayet 613-618'e kilitli |
| Leyl 3 | Bilâl'in azat edilmesi: ayakta (düşük) → gösterilemedi (BG-adem-0073) | Rivayetin sağlamlık hükmü bulunamadı, karşısında başka bir anlatı var |

Hadîd 16'nın Îsâ altındaki aynı iki iddiası da düzeltildi (BG-isa-0084, 0085). O bölüm 40'ın içinde değildir.

## Dokunulmayanlar

- **Necran heyeti, on iddia:** Kilitli tarihle kesişmiyor ama heyetin yılı tartışmalı. "Gösterilemedi" kaldı.
- **Bedir'e bağlanan Mekke ayetleri, altı iddia:** Önceden verilmiş işaret olarak okunabilir. "Gösterilemedi" kaldı.
- Tek müfessire dayanan düşük güvenli muhataplar silinmedi. İkinci tur onları görmese de sözün kaynağı kayıtlı.

## Sınırlar

- İki turu da aynı model yaptı. Bu, ikinci bir uzman görüşü yerine geçmez.
- Tefsir metinleri baştan okunmadı, kayıtlı tanıklar yeniden tartıldı.
- Tübba' ve çok soru soranlar gibi adsız elçiler içinde BG-adsiz-0012'nin ilk hükmü turdan önce görülmüştü. O satır kör sayılmaz.
- Örneklem en zayıflardan seçildi. Oranlar bütün tabloya genellenemez.

## Sesleniş kontrolü (SESLENIS-01): bütün 439 bölüm

Bu, yukarıdaki tam ikinci kontrolden ayrı ve dar bir iştir. Yalnız "ayet kime sesleniyor, bu yazılmış mı?" soruldu. Hükümler, güven notları ve olay iddiaları yeniden yargılanmadı.

| Kontrol | Bölüm |
|---|---|
| Tam ikinci kontrol + sesleniş kontrolü | 105 |
| Yalnız sesleniş kontrolü | 334 |

Hangi bölümün hangisinden geçtiği, eklenen bağlar ve eklenmeyenlerin nedeni [bölüm bölüm listede](seslenis-kontrolu.csv).

**Sonuç:** 439 bölümün 121'inde eksik olabilecek bir sesleniş bulundu ve okundu. 19'unda gerçekten eksikti; hepsinde muhatap Peygamber'di. Bağların 8'i yüksek, 11'i orta güvenli.

| Yer | Güven | Ayetteki söz | Kayıt |
|---|---|---|---|
| Âl-i İmrân 3-4 | orta | 3. ayet 'Kitabı sana indirdi' der. Amaç tartışanlara cevap olabilir, bu yüzden orta. | BG-isa-0108, BG-musa-0256 |
| Âl-i İmrân 35-41 | orta | 44. ayet az önce anlatılanlar için 'Bunlar sana vahyettiğimiz gayb haberlerindendir; sen yanlarında değildin' der. Söz bölümün dışında, birkaç ayet sonradır. | BG-zekeriyya-0013 |
| Âl-i İmrân 39 | orta | 44. ayet az önce anlatılanlar için 'Bunlar sana vahyettiğimiz gayb haberlerindendir; sen yanlarında değildin' der. Söz bölümün dışında, birkaç ayet sonradır. | BG-yahya-0014 |
| Âl-i İmrân 59 | orta | Hemen ardındaki ayet: 'Gerçek Rabbindendir, kuşkulananlardan olma' (60). | BG-adem-0076 |
| Mâide 46-47 | orta | Tevrat (44) ve İncil (46-47) dizisi hemen ardından ona varır: 'Kitabı sana da indirdik; aralarında onunla hükmet' (48). | BG-isa-0109 |
| En'âm 91-92 | yüksek | 'Allah de, sonra onları bırak' (91); 'kentlerin anasını uyarman için' (92). | BG-musa-0260 |
| En'âm 146 | orta | Hemen ardındaki ayet: 'Seni yalanlarlarsa de ki: Rabbinizin rahmeti geniştir' (147). | BG-musa-0261 |
| A'râf 175-177 | orta | 'Onlara … kişinin haberini oku' (175), 'Bu kıssayı anlat, belki düşünürler' (176). Asıl uyarılanlar dinleyenlerdir, bu yüzden orta. | BG-adsiz-0025 |
| Hûd 17 | yüksek | Ayet: 'Ondan kuşkun olmasın, o Rabbinden gelen gerçektir.' | BG-musa-0259 |
| Nahl 124 | orta | Önü ve ardı ona seslenir: 'Sana, İbrâhim'in dinine uy diye vahyettik' (123), 'Rabbinin yoluna hikmetle çağır' (125). | BG-musa-0262 |
| İsrâ 55 | orta | Hemen önündeki ayet ona seslenir: 'Seni onlara vekil göndermedik' (54); 55. ayet 'Rabbin' diye sürer. | BG-davud-0028 |
| Kehf 83-98 | orta | Ayet: 'Sana Zülkarneyn'i soruyorlar. De ki: Size ondan bir haber okuyacağım' (83). Cevap soranlara gider, bu yüzden orta. | BG-zulkarneyn-0006 |
| Şuarâ 192-197 | yüksek | 194. ayet: 'Uyaranlardan olman için onu senin kalbine indirdi.' | BG-musa-0258 |
| Kasas 47-51 | yüksek | 50. ayet: 'Sana cevap vermezlerse bil ki yalnız heveslerine uyuyorlar.' | BG-musa-0257 |
| Şûrâ 13 | yüksek | Ayet 'sana vahyettiğimiz' der ve 'onları çağırdığın şey' diye sürer (13); 15. ayet 'Buna çağır, buyrulduğun gibi dosdoğru ol' der. | BG-ibrahim-0121, BG-isa-0107, BG-musa-0255, BG-nuh-0095 |

**Sınırlar:** Arama Arapça sesleniş sözleriyle, bir önceki ve bir sonraki ayete kadar yapıldı. "Sana anlatıyoruz", "sabret", "üzülme" gibi sözler ayrıca dört ayet öteye kadar arandı; Âl-i İmrân 44 böyle bulundu. Seslenişi başka sözle kuran bir ayet gözden kaçmış olabilir. "Siz" diyen ama topluluğun adını vermeyen ayetler, yalnız hiçbir topluluk yazılmamışsa incelendi. Tefsirler yeniden okunmadı.

## Kalan 334 bölüm için öneri

Baştan yargılama önerilmiyor. Sıradaki en yararlı iş bir tefsir uzmanının görüşü: önce müminlere ilişkin bağlar ile dönem ve olay bağları.
