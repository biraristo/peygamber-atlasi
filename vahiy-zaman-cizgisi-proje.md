# Vahiy zaman çizgisi: proje dosyası

Sürüm 3.2, 26 Aralık 2026. Bu güncellemede [iki yayın karşılaştırması ve Mûsâ için sekiz tanık eşleştirmesi](devam/karsilastirma-01.md) eklendi. 3.1 sürümünde şu aşamaya gelinmişti. 439 bölümün hepsi sınandı, yayınlardan gelen yeni kanıtlar eklendi ve 65 bölüm ikinci kez, ilk sonuca bakmadan yargılandı. Yan yana sonuç 7. bölümde "Hepsi yan yana" başlığında, önceki araştırmalarla karşılaştırma 8. bölümde. İlk sürüm `arsiv/vahiy-zaman-cizgisi-proje-ozgun-2026-12-25.md` dosyasında olduğu gibi duruyor. Neyin neden değiştiği 14. bölümde.

## 1. Temel fikir

Kur'an'daki peygamber kıssaları yalnızca geçmişi anlatmak için değil, indiği gün Hz. Muhammed'e ve çevresindekilere bir şey söylemek için anlatılmış olabilir. Proje bunu ayet ayet inceler.

Her kıssa için üç soru sırayla sorulur:

1. **Kime ne söylüyor?** Peygamber'e mi, inananlara mı, karşı çıkanlara mı, Ehl-i kitaba mı?
2. **Hangi dönemin durumuna cevap veriyor?** Ancak tarih kıssadan bağımsız biliniyorsa sorulur.
3. **Belli bir olay üzerine mi anlatıldı?** Ancak sağlam rivayet varsa ya da ayet olayı anıyorsa kabul edilir.

Birinci soruya çoğu zaman cevap bulunur. İkinci ve üçüncünün cevabı Mekke döneminde çoğu zaman "bilinmiyor"dur. Bu bir eksiklik değil, sonuçtur.

İkinci büyük soru: **Aynı peygamber yıllar sonra yeniden anlatıldığında konuların ağırlığı ne kadar kaydı?** Bu kayma yalnız o peygambere mi özgü, yoksa bütün kıssalarda mı var?

## 2. Çalışma sırası

Sıra değiştirilmez, çünkü döngüsel akıl yürütmeyi bu sıra önler.

1. **Listele:** Peygamberin geçtiği bütün bölümler alınır, seçme yapılmaz.
2. **Metni oku:** Sahne, muhatap, kıssanın önü ve ardı yazılır.
3. **Konuları işaretle:** Tarihe bakılmadan, iki ayrı turda.
4. **Tanıkları topla:** Tefsir, rivayet ve araştırmalar tek tek kaydedilir. Bakılıp bulunamayan da yazılır. Surenin başı ve sonu ile komşu ayetler de taranır, müfessirler bağı çoğu zaman orada kurar.
5. **Tarihi belirle ve kilitle:** Kıssanın konusu kullanılmaz.
6. **Bağı yaz:** Önce iddia ve "ne çıkarsa yanlış olur", sonra kanıt.
7. **Sına:** Tutmayan bağ silinmez, nedeniyle birlikte kalır.
8. **Katmanları karşılaştır.**
9. **Uzman kontrolü.**
10. Veri tamamlanınca site tasarlanır.

Ayrıntılı kurallar: `sistem/yontem/yontem.md`.

## 3. Veri

Veriler `sistem/veri/` klasöründe, birbirine bağlı 20 tabloda tutulur. Tabloların açıklaması `sistem/sema/sema.md` dosyasındadır.

| Tablo grubu | Ne tutar? |
|---|---|
| Pasajlar, ad geçişleri | Kıssaların tam listesi. Adı geçmeden anlatılanlar da var |
| Sıralamalar | Bulunan bütün iniş listeleri ve mushaf tertipleri |
| Rivayetler, tanıklar, aramalar | Kim ne demiş, kimden almış, nerede bakılıp bulunamamış |
| Siyer olayları, koşullar | 610-632 arası olaylar ve o günlerin durumu |
| Tarihler, bağlar | Kilitli tarihler ve sınanmış bağlar |
| Dönem resmi | Ayetler indiğinde neler yaşanıyordu, hangisi kıssayla ilgili, hangisi değil. Mûsâ, İbrâhim, Nûh ve Yûsuf için dolu |
| Motifler, ayet işaretleri | Hangi ayette ne anlatılıyor |
| Kaynaklar, kaynak bağları | Eserler, ne kadarının okunduğu, kimin kimden aktardığı |

Envanterde 69 surede 439 kayıt var. Mûsâ, kavmi ve Firavun 52 surede 93 bölümde geçiyor; adı 34 surede 136 kez anılıyor.

İki araç verileri denetler: `sistem.py` kurallara uymayan kaydı reddeder, `sina.py` sonuçların rastlantı olup olmadığını ölçer.

Bilinen sınırlar:

- İlk sürümde adı geçen `peygamber-kissalari.csv` ve `ad-gecisleri.csv` projeye yüklenmemişti. Liste Kur'an metninden baştan çıkarıldı. Elindeki dosyalar gelirse karşılaştırılacak.
- "Âdemoğulları" gibi kullanımlar ayrı işaretlendi, peygamber anlatımı sayılmıyor.
- Kullanılacak meal hâlâ seçilmedi, telif izni kontrol edilmeli.

## 4. Sıralama ilkesi

- **Bütün listeler kapsamda.** Tek bir liste seçilmez.
- **Her bağımsız soyun tek oyu vardır.** Aynı raviden gelen ya da birbirinden düzeltilen listeler tek soy sayılır.
- **Mushaf tertipleri tarih kanıtı değildir.** Kaydedilir, oy kullanmaz.
- **Tarihlerken kıssanın ya da surenin konusuna bakan listeler oy kullanmaz,** ayrıca gösterilir.
- **Nöldeke bağımsız bir sağlama değildir.** Kendi ölçütleri olan ayrı bir soydur.
- Sonuç sözleri **uyumlu, kısmen uyumlu, ayrışık**tır. "Güçlü" denmez, çünkü uyuşma doğruluk demek değildir.
- Sıra numarasından yıl çıkarılmaz. Yıl yalnız tarihi bilinen surelerden sınır olarak aktarılır.
- Ayrı indiği rivayetle bilinen bölümler ayrılır. Kıssanın konusuna bakarak bölme yapılmaz.
- Kesin yıl bilinmiyorsa aralık yazılır.

60 liste toplandı. Mushaf tertipleri ve konuya bakan listeler çıkınca beş soy kaldı: **rivayet listeleri** (geleneğe dayanır), **Nöldeke**, **Muir**, **ayet uzunluğu** (üçü metne dayanır) ve **Muhammad Ali** (siyer olaylarına dayanır, yalnız dönem verir). Metne dayanan üçü "kısa ayetli sure eskidir" varsayımını paylaştığı için sayıca çoğunluk tek başına kanıt sayılmaz.

Aşağıdaki tabloda Muhammad Ali yok, çünkü bu surelerin çoğunu aynı döneme koyup sıralarını ayırmıyor.

| Bulgu | Rivayet listeleri | Metne dayanan üç soy | Durum |
|---|---|---|---|
| Adı ilk geçenler İbrâhim ve Mûsâ'dır (A'lâ 19) | Evet | İkisinde evet; ayet uzunluğu Nâziât'taki Mûsâ'yı öne koyuyor | Büyük ölçüde uyumlu |
| Adı verilmeden ilk işaret edilen Yûnus'tur (Kalem 48) | Evet | Hiçbirinde; önce Şems (Sâlih), Tîn ya da Nâziât geliyor | Yalnız geleneğe dayanıyor |
| Tâhâ, A'râf'tan önce | Hayır | Üçünde de evet | Tartışmalı |
| Tâhâ, Kasas'tan önce | Evet | Üçünde de evet | Uyumlu |

114 surenin 25'inde soylar uyumlu, 58'inde kısmen uyumlu, 31'inde ayrışık.

"İlk işaret edilen peygamber Yûnus'tur" sonucu Kalem'in 2. sırada olmasına bağlıdır ve bu yer sağlam değildir. Câbirî sureyi 35. sıra dolayına taşır. Mâverdî ile Kurtubî, 48-50. ayetler için İbn Abbas ve Katâde'den Medine görüşünü aktarır. Kalem üzerine yapılan makale ise bu görüşü savunulamaz bulur.

## 5. Zaman çizgisinin sabit noktaları

Tarihler TDV İslâm Ansiklopedisi'nin maddeleriyle karşılaştırıldı. "Güven" sütunu yılın ne kadar kesin olduğunu söyler.

| Yıl | Olay | Koşul | Güven |
|---|---|---|---|
| 610 | İlk vahiy | Görevin başlangıcı, küçük bir çevre | orta |
| 613-614 | Açık davet | Alay, "mecnun", "şair", "büyücü" suçlamaları | düşük |
| 615 | Habeşistan'a birinci hicret | İşkence, yurttan ayrılma | orta |
| 612-616 | Hz. Hamza'nın Müslüman oluşu | Güç dengesinde değişim | düşük |
| 616 | Hz. Ömer'in Müslüman oluşu | Güç dengesinde değişim | düşük |
| 616-620 | Boykot | Açlık, tecrit | orta |
| 619-620 | Hz. Hatice ve Ebû Tâlib'in vefatı | Koruyucunun kaybı | orta |
| 619-620 | Tâif yolculuğu | Başka bir kentte reddedilme | orta |
| 619-621 | İsrâ ve Mi'râc |  | düşük |
| 620-622 | Akabe görüşmeleri ve biatları | Yeni bir yurt umudu | orta |
| 622 | Medine'ye hicret | Öldürme planı, Mekke'den ayrılış | yüksek |
| 623 sonu-624 başı | Kıblenin Kâbe'ye çevrilmesi | Yahudilerle tartışmalar | orta |
| 624 | Bedir | İlk büyük savaş | yüksek |
| 625 | Uhud | Yenilgi, kayıplar | yüksek |
| 627 | Hendek | Kuşatma, iç gerilim | yüksek |
| 628 | Hudeybiye | Barış, akrabalık sorunları | yüksek |
| 630 | Mekke'nin fethi | Eski düşmanlarla karşılaşma | yüksek |
| 630 | Tebük | Geri duranlar | yüksek |
| 631 | Necran heyeti | Hristiyanlarla görüşmeler | düşük |
| 632 | Vedâ haccı | Tamamlanma | yüksek |
| 632 | Hz. Muhammed'in vefatı |  | yüksek |

Mekke yıllarının çoğu "orta" ya da "düşük". 60 liste bir araya gelince bile Mekke surelerinden yalnız Rûm'un aralığı daralabildi (613-622), ötekiler 610-622 olarak kaldı. **Bir Mekke suresine tek bir yıl vermek bugünkü kanıtla mümkün değildir.** Söylenebilen, surelerin birbirine göre sırasıdır. Medine surelerinde aralık çoğunlukla birkaç yıla iniyor.

En çok kullanılan üç dayanak da kesin değil:

- **Tâhâ ve Hz. Ömer:** TDV, Ömer'in Hâkka suresini dinlediği öteki rivayeti daha tercihe değer bulur.
- **Meryem ve Necâşî:** Okumanın 615'te değil, yıllar sonra olduğunu savunan çalışma var.
- **Rûm ve Bizans yenilgisi:** Tarihi dışarıdan bilinir, ama sureye yalnız alt sınır verir.

## 6. Her kayıt nasıl işlenecek?

Altı katman korunuyor, her katmana denetlenebilir alanlar eklendi:

1. **Metin:** Sure, ayetler, peygamber, sahne, kıssanın önü ve ardı.
2. **Tarih:** Yıl aralığı, neye dayandığı, **kendi güven notu**, kilitlendiği gün. "Tarih kıssanın konusundan mı çıkarıldı?" sorusu zorunludur; evet ise dönem bağına dayanak olamaz.
3. **Koşul:** O sırada tarafların durumu. "Bunu yalnız Kur'an'dan mı biliyoruz?" sorusu zorunludur.
4. **İniş sebebi:** İlk söyleyen, zincir, sağlamlık hükmü, kalıp, bağlama uyum. Yoksa "özel rivayet bulunamadı".
5. **Bağ:** Düzeyi (muhatap, dönem, olay), kime ne söylediği, **ayrı bir güven notu**, "başka hangi döneme uyar?", "ne çıkarsa yanlış olur?" ve rakip açıklama.
6. **Yenilik:** Önceki anlatıma göre ne eklendi, ne çıkarıldı, ağırlık ne kadar kaydı.

### Dayanak etiketleri

- **Ayette açık:** Bağı ayetin kendisi ya da hemen yanındaki ayet kuruyor.
- **Rivayet:** Sağlam ve "şu oldu, bunun üzerine indi" diyen bir rivayet var.
- **Müfessir:** Tefsir açıkça söylüyor. Kaç eser ve kaç **bağımsız** küme olduğu birlikte yazılır.
- **Yorum:** Bağı biz kuruyoruz. Güveni en çok "düşük" olur.

### Güven notları

| Not | Bağ için koşul |
|---|---|
| Yüksek | Ayette açık ya da sağlam rivayet var |
| Orta | En az iki bağımsız müfessir söylüyor |
| Düşük | Tek kaynak, yalnız yorum ya da tutmamış bağ |
| Bilinmiyor | Karar verecek veri yok |

Dönem ve olay bağının güveni, tarihin güvenini aşamaz.

### Doldurulmuş örnek

- **Metin:** Kalem 48-50, Yûnus, "balık sahibi" (adı geçmiyor)
- **Tarih:** Mekke dönemi, yılı bilinmiyor. Mısır listesi 2, Nöldeke 18, Muir 52. Soylar ayrışık. Medine diyen görüş de var
- **Koşul:** Hz. Muhammed'e "mecnun" deniyor (68:2, 51). Bunu yine Kalem'den bildiğimiz için tarih kanıtı olmaz
- **İniş sebebi:** Bu ayete özgü rivayet aranıyor
- **Muhatap bağı:** Peygamber'e: Rabbinin hükmünü bekle, onun gibi yapma. Ayette açık, güven yüksek
- **Dönem bağı:** Gösterilemedi. "Sabret" öğüdü Mekke'nin bütün yıllarına uyar
- **Yenilik:** Sıralama kesinleşmeden "ilk işaret" denemez

## 7. Katman karşılaştırması: bütün kıssalar

**Sayıları okurken.** Aşağıdaki tek tek peygamber özetleri ilk turu belgeler. Güncel karşılaştırma “Hepsi yan yana” bölümünde. 3.2’de kaynağı çözülememiş aktarımları bağımsız sayımdan çıkardık. [Dokuz muhatap bağının](devam/guven-gecmisi.csv) güveni orta düzeyden düşüğe indi. En güçlü muhatap notu yalnız üç bölümde değişti. [Yöntem](sistem/yontem/inceleme.md) · [Güncel denetim](devam/arastirma-denetimi.md)

### Mûsâ: 93 bölümün sonucu

Mûsâ'nın, kavminin ve Firavun'un geçtiği bütün bölümler incelendi, 227 bağ yazıldı.

**Kime söylendiği biliniyor.** 93 bölümün hepsinde en az bir muhatap bulundu. 54'ünde muhatabı ayetin kendisi gösteriyor, 33'ünde en az iki bağımsız müfessir ya da güçlü bir işaret var, 6'sında güven düşük.

| | Mekke sureleri (57 bölüm) | Medine sureleri (35 bölüm) |
|---|---|---|
| En çok kime? | Karşı çıkanlara 48, Peygamber'e 30, inananlara 8 | Kitap ehline 25, inananlara 15, Peygamber'e 8 |
| Dönem ya da olay bağı | 27 iddiadan 2'si ayakta, ikisi de düşük güvenle | 47 iddiadan 32'si ayakta |

Bir bölüm birden çok tarafa seslenebilir. Yeri tartışmalı olan Hac suresindeki tek bölüm tabloda yok; onun bir iddiası da düşük güvenle ayakta.

**Hangi olay üzerine söylendiği Mekke'de bilinmiyor.** Bunun ilk nedeni tarihlerdir: Mekke surelerinin aralığı 610-622'den daralmadığı için hiçbir dönem bağı sınavı geçemiyor. Bu, bağ yok demek değildir.

**Medine'de tablo daha açık, ama abartılmamalı.** Ayakta kalan 35 bağın 19'u aynı şeyi söylüyor: kıssa, Medine'deki Yahudilerle tartışmanın parçası. Bunların altısı belli bir konuşmaya bağlanıyor, ama hepsi hükmü tartışmalı tek bir rivayet zincirine dayandığı için güvenleri düşük. Öteki on altı bağ şunlar:

- Bedir'de yenilen Kureyş, boğulan Firavun ailesine benzetiliyor (Enfâl 52-54, Âl-i İmrân 11).
- Peygamber'in Bedir'den sonra Kaynukā çarşısında Yahudileri uyarması (yine Âl-i İmrân 11). İlk taramada bu rivayet kaçmıştı, çünkü kıssanın bir sonraki ayetinde duruyor.
- Yahudilerin bir dava için Peygamber'i hakem yapması (Mâide 41-45, iki bölüm).
- Savaşa çağrı (Bakara 246-248 ve Saf 5; düşük güvenle Hac 44). Saf suresi ayrıca, inananların "en sevilen iş hangisi" sorusuna bağlanıyor; bu rivayet sahih.
- Peygamber'in Medine'de incitilmesi ve özellikle Zeyneb'le evliliği üzerine söylenenler (Ahzâb 69, iki bağ).
- Hudeybiye'de "Allah'ın elçisi" yazısına itiraz (Fetih 29; kıssa değil, Tevrat anılıyor).
- Peygamber'in eşleriyle yaşadığı kırgınlık (Tahrîm 11).
- Düşük güvenle: Tebük seferi (Tevbe 111; kıssa değil, Tevrat anılıyor), Nahle'de Kur'an okunması (Ahkāf 29-32) ve Abdullah b. Selâm'ın Müslüman olması (Ahkāf 10).

Çürüyen beş iddianın ikisi aşağıda. Öteki üçü: Bakara 135-141'in Necran heyetiyle birlikte indiği, Tevbe 111'in Akabe'de indiği ve İsrâ 8'in Medine'deki Yahudi kabilelerini anlattığı.

### İbrâhim: 44 bölümün sonucu

110 bağ yazıldı. 44 bölümün hepsinde kıssanın kime söylendiği bulundu: 27'sinde ayetin kendisi gösteriyor, 13'ünde güven orta, 4'ünde düşük.

| | Mekke sureleri (25 bölüm) | Medine sureleri (16 bölüm) |
|---|---|---|
| En çok kime? | Karşı çıkanlara 21, Peygamber'e 17, Kitap ehline 4 | Kitap ehline 9, karşı çıkanlara 6, Peygamber'e 4, inananlara 4 |
| Dönem ya da olay bağı | 6 iddianın hiçbiri gösterilemedi | 24 iddiadan 13'ü ayakta |

Yeri tartışmalı üç bölüm (Hac suresi) tabloda yok; oradaki iki iddiadan biri düşük güvenle ayakta.

**Mûsâ'dan farkı:** İbrâhim Medine'de de karşı çıkanlara anlatılıyor. Hem Mekkeliler hem Yahudilerle Hristiyanlar onu kendi ataları saydığı için aynı kıssa üç tarafa birden konuşuyor.

**Belli bir olaya bağlananlar (hepsi Medine'de, orta güvenle):**

- Kıblenin Kâbe'ye çevrilmesi ve Ömer'in Makām-ı İbrâhim'i namaz yeri yapma isteği (Bakara 124-134).
- Yahudi önderlerin Kureyş'e "siz daha doğru yoldasınız" demesi (Nisâ 54-55).
- Müşrik ana baba için bağışlanma dilenir mi sorusu (Tevbe 113-114).
- Hâtıb'ın Mekke'ye gizlice yazdığı mektup (Mümtehine 4-6).

İki iddia çürüdü: Bakara 135-141'in Necran heyeti geldiğinde ve Tevbe 113'ün Ebû Tâlib ölürken inmesi.

**Rol değişti mi?** Mûsâ'daki gibi, kendi topluluğuyla ilişkisinin payı geç surelerde artıyor. Bu da ona özgü değil, bütün kıssalarda görülen genel bir değişim.

### Nûh: 34 bölümün sonucu

85 bağ yazıldı. 34 bölümün hepsinde kıssanın kime söylendiği bulundu: 18'inde ayetin kendisi gösteriyor, 15'inde güven orta, 1'inde düşük.

| | Mekke sureleri (27 bölüm) | Medine sureleri (6 bölüm) |
|---|---|---|
| En çok kime? | Karşı çıkanlara 26, Peygamber'e 20, Kitap ehline 3 | Peygamber'e 2, Kitap ehline 2 |
| Dönem ya da olay bağı | 16 iddiadan 2'si ayakta | 6 iddiadan 3'ü ayakta |

Hac suresindeki tek bölüm tabloda yok; onun iddiası düşük güvenle ayakta.

**Kıssa o gün ne söylüyordu?** Nûh'un kavminin önderleri "Sana yalnız aşağı tabakamız uydu" der, Nûh "İnananları kovacak değilim" diye cevap verir (Hûd 27-31, Şuarâ 111-115). Mekke'de de Kureyş önderleri Peygamber'den yanındaki yoksul müminleri kovmasını istiyordu. İkisi birbirine karşılık geliyor (orta güven). Hangi yıl olduğu bilinmiyor.

**Rol değişti mi?** Hayır. Öteki kıssalarda kendi topluluğuyla ilişkinin payı geç surelerde artarken Nûh'ta artmıyor. Medine'deki Nûh bölümleri az olduğu için bu ölçülü okunmalı.

### Yûsuf: 3 bölümün sonucu

Yûsuf surenin kendisinde, En'âm 84-90'da ve Mü'min 34'te geçiyor. Üçü de Mekke'de indi, yılları bilinmiyor. 17 bağ yazıldı.

**Kime söylendi?**

- **Peygamber'e:** Kıssayı ona vahyeden Allah'tır, insanların çoğu inanmasa da yardım gelir (ayette açık). Kardeşlerinden kötülük gören Yûsuf'un sonunda yükselmesi, kendi kabilesinden düşmanlık gören Peygamber'e teselli sayılmış (orta).
- **Mekkelilere:** Peygamber bu kıssayı ancak vahiyle bilebilir, yalanlayanların sonu bellidir (ayette açık).
- **İnananlara:** Yardım gecikse de umut kesmeyin (orta).

**O sırada neler oluyordu?** Yıl bilinmediği için olaylar 610-622 arasından alındı. Her satır, o olayın Yûsuf suresini açıklayıp açıklamadığını da söylüyor.

| Neler oluyordu? | Sureyle ilgisi | Neden? |
|---|---|---|
| Müslümanlar Peygamber'den kıssa anlatmasını istedi | **Var, orta** | Sağlam sayılan rivayet surenin bunun üzerine indiğini söyler |
| Peygamber'e karşı çıkanların başında kendi akrabası vardı | **Var, düşük** | Yedi müfessir söyler, ama bütün Mekke yıllarına uyar |
| Nadr b. Hâris Mekkelilere İran öyküleri anlatıyordu | Gösterilemedi | Yalnız İbn Âşûr söyler |
| Mekkeliler Yahudilerden soru alıyordu | Gösterilemedi | Rivayetler zincirsiz ve çelişkili |
| Boykot | Gösterilemedi | Yıl, surenin içeriğinden çıkarılmış |
| Hatice ile Ebû Tâlib'in ölümü | Gösterilemedi | Yıl için bağımsız kanıt yok |
| Peygamber'i öldürme planı ve hicret | Gösterilemedi | Benzerlik güçlü, ama bağımsız kanıt yok |
| Yeni bir yurt arayışı | Gösterilemedi | Benzetme hicretten sonra kurulmuş |
| Mekke'de kıtlık; Peygamber "Yûsuf'un yedi yılı gibi" diye dua etti | Aynı yılların olayı olabilir | Rivayet sahih, ama Duhân 10 için ve yıl vermiyor |
| Sâsânîler Mısır'ı Bizans'tan aldı (619) | Yalnız aynı yılların olayı | Kıssaya bağlayan kaynak görülmedi |
| Mekke'nin fethi (630); "Bugün size kınama yok" ayetinin okunması | Sonraki kullanım | Sure yıllar önce inmişti |

**Dikkat:** Boykot, Hüzün Yılı ve öldürme planı aynı sure için önerilen üç ayrı yıl demek. Benzerlik bulmak kolay olduğu için her biri kendi içinde inandırıcı görünüyor.

### Îsâ: 38 bölümün sonucu

Îsâ'nın, Meryem'in ve Hristiyanların geçtiği bütün bölümler incelendi, 99 bağ yazıldı. 38 bölümün hepsinde kime söylendiği bulundu: 22'sinde ayetin kendisi gösteriyor, 14'ünde güven orta, 2'sinde düşük.

| | Mekke sureleri (11 bölüm) | Medine sureleri (27 bölüm) |
|---|---|---|
| En çok kime? | Karşı çıkanlara 9, Peygamber'e 4, Kitap ehline 2 | Kitap ehline 21, inananlara 12, Peygamber'e 7 |
| Dönem ya da olay bağı | 7 iddiadan 3'ü ayakta | 33 iddiadan 19'u ayakta |

**Kıssa kime ne söylüyordu?**

- **Mekke'de müşriklere:** Allah çocuk edinmez, Îsâ yalnız nimet verilmiş bir kuldur (Meryem 35, Zuhruf 59).
- **Medine'de Hristiyanlara:** Îsâ tanrı ya da Allah'ın oğlu değildir, "üç" demeyin (Âl-i İmrân 59-61, Nisâ 171, Mâide 72-77).
- **Medine'de Yahudilere:** Meryem'e iftira ettiniz, Îsâ'yı yalanladınız, şimdi Muhammed'e aynısını yapıyorsunuz (Bakara 87, Nisâ 156-159).
- **Medine'de inananlara:** Havariler gibi Allah'ın yardımcıları olun (Saf 14).

**O sırada ne oluyordu?** En açık karşılıklar:

| Neler oluyordu? | Hangi bölüm? | Bağ | Neden? |
|---|---|---|---|
| Kureyş "Hristiyanlar da Îsâ'ya tapıyor, bizim tanrılarımız mı iyi, o mu?" diye itiraz etti | Zuhruf 57-65 | **Var, orta** | İtirazı ayet kendisi anlatır, birden çok rivayet yolu destekler |
| Aynı itiraz | Enbiyâ 98-103 | Var, düşük | Rivayet hasen, ama ayet itirazı anmaz; İbn Âşûr ile Derveze karşı çıkar |
| Kureyş önderleri Peygamber'i hasta amcası Ebû Tâlib'e şikâyet etti | Sâd 7 | **Var, orta** | Rivayetteki söz ayettekinin aynısı. "Son din"in Hristiyanlık olup olmadığı tartışmalı |
| Medine'de Îsâ'nın kim olduğu Peygamber'le tartışılıyordu | Âl-i İmrân 42-63 | **Var, orta** | Tartışmayı 61. ayet kendisi anar |
| Necran'dan Hristiyan heyeti geldi | Âl-i İmrân 42-63 | Gösterilemedi | Müfessirlerin çoğu söyler, içerik uyar. Ama heyetin yılı (çoğunlukla 630-631) surenin yılıyla (624-629) tutmuyor |
| Müslümanlar Habeşistan'a göç etti | Meryem 16-40 | Gösterilemedi | Surenin orada okunduğu anlatılır; göç için indiği anlatılmaz |
| "Allah'ın en sevdiği iş hangisi?" sorusu ve savaşa çağrı | Saf 6 ve 14 | **Var, orta** | Sahih rivayet surenin bütünü için |
| Peygamber iki eşine kırıldı | Tahrîm 12 | **Var, orta** | Sure eşlerle açılır, dört kadın örneğiyle kapanır |

**Mekke'deki fark:** Mûsâ, İbrâhim, Nûh ve Yûsuf'ta Mekke dönemi için belli bir olay çok zor bulunuyordu. Zuhruf'ta bulundu, çünkü ayet tartışmayı kendisi aktarıyor. Yılı yine bilinmiyor.

**Çürüyenler:** Bakara 135-141'in Necran heyetiyle, Tevbe 111'in Akabe'de, Tevbe 30'un kıble değişince inmesi.

**Rol değişti mi?** Kendi topluluğunun ayrılığa düşmesi Medine'de çok artıyor (Mekke'de 58 ayetten 3'ü, Medine'de 82 ayetten 23'ü). Mûsâ ve İbrâhim'deki gibi bu da ona özgü değil. Meryem 29-33’te beşikte konuşma zaten anlatılır. Zuhruf 63-65’te sayılmayan kuş, şifa ve diriltme örnekleri Âl-i İmrân 49 ve Mâide 110’da yer alır. Zellentin de bu genişlemeyi anlatır ve beşikte konuşmayı mucize sayar (s. 23, 39-40). [Ayetler ve sayım](devam/karsilastirma-01.md).

### Âdem: 36 bölümün sonucu

Âdem'in, İblis'in, Âdem'in iki oğlunun ve ilk yaratılışın geçtiği bütün bölümler incelendi, 73 bağ yazıldı. 35 bölümde kime söylendiği bulundu: 5'inde ayetin kendisi gösteriyor, 22'sinde güven orta, 8'inde düşük. Leyl 3 için muhatap söyleyen bir tefsir görülmedi. Düşük kalanların çoğu, yaratılışı tek cümleyle anan ayetler.

| | Mekke sureleri (26 bölüm) | Medine sureleri (7 bölüm) |
|---|---|---|
| En çok kime? | Karşı çıkanlara 23, Peygamber'e 4, Kitap ehline 3 | Kitap ehline 4, inananlara 3 |
| Dönem ya da olay bağı | 10 iddiadan 4'ü ayakta | 9 iddiadan 4'ü ayakta |

Yeri tartışmalı üç bölüm (Hac, Rahmân, İnsân) tabloda yok; oradaki iki iddia gösterilemedi.

**Aynı kıssa her yerde başka bir şey söylüyor:**

| Bölüm | Kime? | Kıssanın öne çıkardığı yön | Güven |
|---|---|---|---|
| Sâd 71-85 | "Kitap aramızdan ona mı indirildi?" diyen Mekke önderlerine | İblis'in büyüklenmesi | Orta |
| A'râf 11-32 | Kâbe'yi çıplak tavaf eden müşriklere | Şeytanın Âdem'in giysisini soyması | Orta |
| Kehf 50 | Yoksul Müslümanlarla oturmak istemeyen önderlere | İblis'in soyuyla övünmesi | Orta |
| Tâhâ 115-123 | Vahyi okumada acele eden Peygamber'e | Âdem'in unutması | Orta |
| İsrâ 61-65 | Kıskanılan Peygamber'e | İblis'in kıskançlığı | Orta |
| Bakara 30-39 | Medine Yahudilerine ve müşriklere | Bile bile karşı gelme; halifelik ve isimler | Orta |
| Mâide 27-32 | Peygamber'e kötülük kuran Yahudilere | Kardeşin kardeşi kıskanması | Orta |

**O sırada ne oluyordu?**

| Neler oluyordu? | Hangi bölüm? | Bağ | Neden? |
|---|---|---|---|
| Kâbe çıplak tavaf ediliyordu | A'râf 26-27 ve 31-32 | **Var, orta** | Müslim'de İbn Abbas'tan gelen rivayet 31. ayeti buna bağlar. Âdet eskidir, yıl vermez |
| Önderler yoksul Müslümanların kovulmasını istiyordu | Kehf 50 | **Var, orta** | Râzî ile İbn Âşûr açıkça söyler; istek aynı surenin 28. ayetinde de var |
| Medine'de Îsâ'nın kim olduğu tartışılıyordu | Âl-i İmrân 59 | **Var, orta** | Tartışmayı 61. ayet anar |
| Medine'de Yahudilerle tartışılıyordu | Bakara 30-39, Mâide 27-32 | Var, düşük | Ayetler hemen ardından Yahudilere döner, ama klasik dayanak az kişi |
| Ebû Bekir, Bilâl'i satın alıp azat etti | Leyl 3 | Gösterilemedi | Rivayet surenin başı içindir; sağlamlık hükmü bulunamadı, ikinci bir anlatı başka olay gösterir |
| Miraç haberi | İsrâ 61-65 | Gösterilemedi | Yalnız bir modern yazar söyler |
| Bilâl'in fetihte okuduğu ezan | Hucurât 13 | Gösterilemedi | Rivayet kesik, ikinci bir anlatı başka olay gösterir |
| Bir Yahudi topluluğunun Peygamber'i öldürmeye kalkması | Mâide 27-32 | Gösterilemedi | Benzerlik güçlü, ama bu ayetler için rivayet yok |

**Çürüyen:** Necm 32'nin ölen Yahudi çocukları üzerine inmesi. Rivayet zayıf, sure Mekke'dedir.

### Lût: 24 bölümün sonucu

56 bağ yazıldı. 24 bölümün hepsinde kime söylendiği bulundu: 13'ünde ayetin kendisi gösteriyor, 10'unda güven orta, 1'inde düşük.

| | Mekke sureleri (21 bölüm) | Medine sureleri (2 bölüm) |
|---|---|---|
| En çok kime? | Karşı çıkanlara 19, Peygamber'e 18, inananlara 4 | İkiyüzlülere 1, inkârcılara 1 |
| Dönem ya da olay bağı | 7 iddiadan 1'i ayakta, düşük güvenle | 3 iddiadan 2'si ayakta |

Hac suresindeki tek bölüm tabloda yok; onun iddiası düşük güvenle ayakta.

**Kıssa o gün ne söylüyordu?** Kureyş kervanları Şam'a giderken Lût kavminin yıkıntılarından geçiyordu. Kur'an bunu onlara doğrudan söyler: "Sabah akşam onların yanından geçiyorsunuz, düşünmüyor musunuz?" (Sâffât 137-138; ayrıca Hicr 76, Furkān 40). Mekkelilere anlatılan öteki sonlardan farkı budur: kendi gözleriyle gördükleri bir yer.

**O sırada ne oluyordu?**

- **Göç:** İbrâhim'in "Rabbime göç ediyorum" sözü (Ankebût 26) Müslümanların baskıdan kaçtığı yıllara bağlanıyor (düşük). Habeşistan mı Medine mi olduğu ayırt edilemiyor.
- **Peygamber'in iki eşine kırılması:** Lût'un karısı onlara örnek gösteriliyor (Tahrîm 10, orta). İbn Atıyye karşı çıkar: örnek inkârcılar içindir.
- **Medine'nin son yıllarındaki ikiyüzlüler:** Alt üst olan kentler onlara uyarı (Tevbe 70, orta).
- **Kovma tehdidi gösterilemedi.** "Onları kentinizden çıkarın" sözü hicret öncesine çok benziyor. Ama aynı tehdit Kur'an'da bütün elçilere yöneltilir (İbrâhim 13), bu yüzden bir yıl göstermez.

**Rol değişti mi?** Lût'ta beş sıralama soyunun hiçbirinde belirgin bir değişim yok. Âdem'de ölçülemedi, çünkü bu ölçüm kavmine giden elçiler için kuruldu.

### Sâlih, Hûd ve Şuayb: 52 bölümün sonucu

Bu üçü Arap topraklarının elçileri. Hûd Âd'a, Sâlih Semûd'a, Şuayb Medyen'e ve Eyke halkına gönderildi. Toplam 117 bağ yazıldı ve 52 bölümün hepsinde kime söylendiği bulundu.

Zellentin’in Medine’de bu anlatıların azalması yönündeki gözlemi (s. 26, dn. 17) üç elçide karşılık buluyor. Örtüşmeler birleşince Mekke’de 191 yerin 33’ünde, Medine’de 74 yerin yalnız birinde bu elçiler veya kavimleri anılıyor. Tevbe 70’te kavimlerin adları topluca geçer. Hac 42-44’ü Medine’ye katsak da yön değişmiyor. [Sayım ve sınırlar](devam/karsilastirma-01.md).

| | Sâlih | Hûd | Şuayb |
|---|---|---|---|
| Bölüm ve bağ | 23 bölüm, 53 bağ | 20 bölüm, 40 bağ | 9 bölüm, 24 bağ |
| En güçlü muhatap | 10'unda ayette açık, 13'ünde orta | 10'unda ayette açık, 9'unda orta, 1'inde düşük | 5'inde ayette açık, 4'ünde orta |
| Mekke'de en çok kime? | Karşı çıkanlara 21, Peygamber'e 14, inananlara 4 | Karşı çıkanlara 18, Peygamber'e 12, inananlara 1 | Karşı çıkanlara 7, Peygamber'e 5, inananlara 2 |
| Dönem ya da olay bağı | 11 iddiadan 4'ü ayakta | 6 iddiadan 2'si ayakta | 7 iddiadan 4'ü ayakta |

**Kıssa o gün ne söylüyordu?** "Yüz çevirirlerse de ki: Sizi Âd ile Semûd'un yıldırımı gibi bir yıldırımla uyardım" (Fussılet 13). Muhatap ayette yazılı: Mekkeliler. Kervanlar Semûd'un oyulmuş evlerinin ve Medyen'in yanından geçiyordu; Ankebût 38 "yurtlarından size belli olmuştur" der. Semûd'un "Aramızdan ona mı verildi?" sözü (Kamer 25) ile Mekke önderlerinin sözü (Sâd 8) aynıdır.

**O sırada ne oluyordu?**

- **Safâ tepesini altın yap isteği (Sâlih, İsrâ 59, orta):** Mekkeliler bu mucizeyi istedi. İbn Abbas'ın anlattığına göre ayet bunun üzerine indi ve Semûd'a verilen deveyi hatırlattı. Mucizeyi görüp de inanmazlarsa sonları onlar gibi olacaktı. Hâkim ile Zehebî rivayeti sahih sayar, Derveze ayetin o istek üzerine indiğini düşünmez.
- **Yolların tutulması (Şuayb, A'râf 86, orta):** Medyenliler yol başlarında oturup Şuayb'a gelenleri korkutuyordu. İbn Atıyye ile Zemahşerî "Kureyş de Peygamber'e böyle yapardı" der. Bu öge başka hiçbir elçinin kıssasında yok.
- **Kabilesinin koruduğu elçi (Şuayb, Hûd 91, düşük):** "Kabilen olmasa seni taşlardık." Peygamber'i de Ebû Tâlib ile kabilesi koruyordu (Şinkītî, Sipahioğlu). Sure bu korumanın bittiği yıllardan sonra da inmiş olabilir.
- **Küçümsenen inananlar (Sâlih, A'râf 75-76, düşük):** İbn Âşûr bunu Kureyş önderlerinin yoksul müminlere bakışına benzetir.
- **Medine'nin son yıllarındaki ikiyüzlüler (Tevbe 70, orta)** ve **savaş izninin verildiği yıllar (Hac 42-44, düşük):** üç kavim de bu listelerde anılır.

**Gösterilemeyenler:**

- **Öldürme planı (Neml 48-51).** Dokuz kişi Sâlih'i gece öldürmeye yemin eder. İbn Âşûr "sanırım" diyerek bunu Peygamber'e kurulan tuzağa bağlar. Rivayet yok, sure de iniş listelerinde hicretten epey önce yer alıyor.
- **Utbe'nin elçiliği (Fussılet 13).** Peygamber bu ayeti Utbe'ye okudu, Utbe korkup susmasını istedi. Rivayet ayetin o gün indiğini değil, okunduğunu söyler. Yine de sözün Mekke'de nasıl duyulduğunu gösterir.
- **Tebük yolu (Tevbe 70).** Ordu Semûd'un yıkıntılarından geçti ve Peygamber onları uyardı. Ayeti bu geçişe bağlayan bir kaynak görülmedi.

**Rol değişti mi?** Üçünde de belirgin bir değişim yok. Beş sıralama soyunun hiçbiri üç konuda ortak bir kayma göstermiyor.

### İshak, Ya'kûb, Hârûn ve İsmâil: 52 bölümün sonucu

Bu dördü çoğu yerde başka bir elçinin kıssasında ya da bir listede anılır. Toplam 141 bağ yazıldı; aynı ayet İbrâhim, Mûsâ ya da Yûsuf'ta işlendiyse oradaki hüküm aynen kullanıldı.

| | İshak | Ya'kûb | Hârûn | İsmâil |
|---|---|---|---|---|
| Bölüm ve bağ | 14 bölüm, 34 bağ | 14 bölüm, 40 bağ | 14 bölüm, 38 bağ | 10 bölüm, 29 bağ |
| En güçlü muhatap | 9'unda ayette açık, 5'inde orta | 10'unda ayette açık, 4'ünde orta | 7'sinde ayette açık, 7'sinde orta | 6'sında ayette açık, 3'ünde orta, 1'inde düşük |
| Dönem ya da olay bağı | 7 iddiadan 4'ü ayakta | 14 iddiadan 7'si ayakta | 7 iddiadan 2'si ayakta | 10 iddiadan 6'sı ayakta |

**Aynı adlar iki şehirde iki ayrı iş görüyor.** Mekke'de Peygamber'e örnek ve teselli, Mekkelilere hatırlatmadır: Meryem 54'te Mekkelilere, soyundan gelmekle övündükleri İsmâil anlatılır. Medine'de Kitap ehline cevaptır: "Yoksa İbrâhim, İsmâil, İshak, Ya'kûb ve torunları Yahudi ya da Hristiyan mıydı diyorsunuz?" (Bakara 140).

**Tutmayan üç bağ öğreticidir.** "Ey Hârûn'un kız kardeşi" sözü (Meryem 28) Necranlıların sorusuna bağlanır, oysa soru ayet okunurken sorulmuştu. Peygamber'in Ali için Mûsâ'nın sözleriyle ettiği dua da ayetten sonradır. "Sen bana, Mûsâ'nın yanındaki Hârûn yerindesin" hadisi sahihtir, ama kıssanın sonradan bir olaya uygulanmasıdır. Ayet olaydan önceyse olay onun iniş sebebi olamaz.

### Dâvûd, Süleymân, Yûnus ve kalan on dört: 63 bölümün sonucu

Toplam 160 bağ yazıldı. 63 bölümün hepsinde kime söylendiği arandı; 25'inde ayette açık, 36'sında orta, 2'sinde düşük. 45 dönem ya da olay iddiasının 16'sı ayakta kaldı, 24'ü gösterilemedi, 5'i çürüdü.

| Kıssa | O gün kime ne söylüyordu? | O sırada ne oluyordu? |
|---|---|---|
| Dâvûd | "Söylediklerine sabret ve Dâvûd'u an" (Sâd 17): doğrudan Peygamber'e. Medine'de Câlût'u yenen Dâvûd, savaşa çağrılan Müslümanlara (Bakara 251) | Savaş yılları ayakta (orta). Ebû Tâlib'in yanındaki tartışma surenin başını açıklar, kıssanın o gün indiği gösterilemedi |
| Süleymân | Mekke'de gücüne aldanmayan hükümdar ve inanan Sebe kraliçesi, Mekkelilere örnek (Neml). Medine'de "Süleymân büyücü değildi" (Bakara 102): Yahudilere cevap | Yahudilerle tartışma ayakta (orta). Sebe halkının Yemenli Ferve'nin sorusu üzerine anlatıldığı görüşü çürüdü |
| Yûnus | "Balık sahibi gibi olma" (Kalem 48): Peygamber'e, kavmini bırakma. Yûnus 98: Mekkelilere, vakit geçmeden inanın | Uhud'da kaçanlara beddua rivayeti çürüdü. Tâif ve hicret gösterilemedi |
| Eyyûb | "Kulumuz Eyyûb'u da an" (Sâd 41): sabretmesi istenen Peygamber'e, onunla birlikte baskı gören Müslümanlara | Hüzün Yılı gösterilemedi |
| Zekeriyyâ ve Yahyâ | Mekke'de Peygamber'e anlatılan bir rahmet (Meryem 2). Medine'de Îsâ üzerine tartışmanın girişi (Âl-i İmrân 35-41) | Hristiyanlarla tartışma ayakta (orta), Necran heyeti gösterilemedi |
| Üzeyr | "Üzeyr Allah'ın oğludur" sözünün çürütülmesi (Tevbe 30) | Tebük çağrısı (düşük). Kıblenin değişmesi çürüdü |
| Zülkarneyn | "Sana soruyorlar" (Kehf 83): soru ayette açık, soran değil | Kureyş'in Yahudilerden soru alması en yakın adaydır, ama rivayetin zincirinde adı verilmeyen biri var: gösterilemedi |
| Lokmân | Büyüklenen Mekkelilere, tanıdıkları bir bilgenin öğüdü | Sa'd'ın annesinin açlık yemini (düşük; 29:8 için de söylenir) |
| Yâsîn elçileri | "Onlara o kent halkını örnek ver" (Yâsîn 13): Mekkelilere | Bir olay görülmedi |
| Hızır | Yoksullarla oturmak istemeyenlere (düşük) | Yahudilerin soruları gösterilemedi |
| Tâlût'un peygamberi | Savaşa çağrılan Müslümanlara (Bakara 246-248) | Savaş yılları ayakta (orta) |
| İlyâs, Elyesa, İdrîs, Zülkifl | Peygamber'e örnek ve teselli, Mekkelilere öğüt | Bir olaya bağlanamadı |
| Adsız elçiler | Tübba' kavmi: "Onlar mı üstün, bunlar mı?" (Duhân 37), Mekkelilere. Çok soru soranlar (Mâide 101): Müslümanlara | Minberde sorulara cevap ayakta (orta, Buhârî ile Müslim). Mekke'deki kıtlık (Nahl 112, düşük) |

### Hepsi yan yana: 439 bölümün sonucu

Bütün bölümler sınandı: 439 bölüm, 1.226 bağ. Bölümlerin 224'ünde en güçlü muhatap ayette açık ya da ona yakın (yüksek), 189'unda orta, 26'sında düşük.

Bir ayet birkaç peygamberin altında yer alabildiği için aşağıdaki oranlar bölümleri değil **ayrı yerleri** sayar. Örtüşen bölümler birleşince 272 ayrı yer kalıyor: 191'i Mekke, 74'ü Medine surelerinde, 7'si yeri tartışmalı surelerde.

| Kime söylendi? | Mekke'de 191 yer | en az orta güvenli | Medine'de 74 yer | en az orta güvenli |
|---|---|---|---|---|
| Karşı çıkanlar | 178 (%93) | 151 | 17 (%23) | 8 |
| Peygamber | 131 (%69) | 103 | 25 (%34) | 16 |
| Müminler | 62 (%32) | 15 | 35 (%47) | 24 |
| Kitap ehli | 21 (%11) | 7 | 51 (%69) | 44 |
| Münafıklar | 0 | 0 | 3 (%4) | 2 |

Bir yer birden çok kişiye dönebilir, bu yüzden oranların toplamı yüzü aşar.

| Hangi dönem ya da olay? | Mekke | Medine |
|---|---|---|
| Sınanan ayrı iddia | 116 | 103 |
| Ayakta | 19 (%16) | 62 (%60) |
| Gösterilemedi | 87 | 35 |
| Çürüdü | 10 | 6 |

**Buradan çıkanlar:**

1. **Kıssaların işi şehirle birlikte değişiyor.** Mekke'de kıssa neredeyse her yerde karşı çıkanlara uyarı, yarıdan çok yerde de Peygamber'e destek. Müminler Mekke'de üç yerden birinde görünüyor, ama bu yerlerin çoğunda tek müfessirin sözüyle. Medine'de önce Kitap ehline cevap, sonra Müslümanlara ders.
2. **Mekke için "kime" sorusunun cevabı var, "hangi gün" sorusunun çoğu zaman yok.** Beş iddiadan biri bile ayakta kalmadı. Hüzün Yılı 9, öldürme planı 9, hicret 8, Yahudilere sordurma 7, işkence yılları 7 ayrı yerde denendi ve tutmadı. Bunlar olmadı demek değildir; kıssayı onlara bağlayan kanıt yoktur.
3. **Mekke'de ayakta kalan güçlü bağlar bir yıla değil bir duruma bağlı.** Yoksul inananların küçümsenmesi dört ayrı yerde ayakta: Nûh (Hûd 27, Şuarâ 111), Âdem (Kehf 50) ve Sâlih (A'râf 75). Farklı surelerin aynı duruma dönmesi, bu gerilimin Mekke'de uzun sürdüğünü düşündürüyor.
4. **Medine'de en çok yinelenen bağ Yahudilerle tartışma** (21 ayrı yer), sonra savaş yılları ve Hristiyanlarla tartışma (beşer yer).
5. **Elçiden elçiye ağırlık değişiyor.** Sâlih, Hûd, Lût ve Şuayb'ın Mekke'deki 67 bölümünün 66'sı karşı çıkanlara, 51'i Peygamber'e dönüyor: önce uyarı. Yûnus, Eyyûb ve İdrîs'te ise Peygamber'e destek önde; Yûnus'un beş Mekke bölümünün beşi de ona söyleniyor. Mûsâ, İbrâhim ve Îsâ her topluluğa ayrı bir yüzüyle anlatılıyor.

**İkinci tur ne gösterdi?** 45'i rastgele seçilen, 20'si dönem ya da olay iddiası taşıyanlardan alınan 65 bölüm, ilk hüküm ve gerekçe görülmeden yeniden yargılandı.

| Soru | İki turun uyuşması | Rastlantı payı çıkınca (kappa) |
|---|---|---|
| Kitap ehline mi? | %100 | 1,00 |
| Karşı çıkanlara mı? | %96 | 0,91 |
| Peygamber'e mi? | %93 | 0,86 |
| Müminlere mi? | %87 | 0,64 |
| Dönem ya da olay bağı tutuyor mu? (55 iddia) | %76 | 0,57 |

- **İlk turda müminler eksik yazılmıştı.** Fark çoğunlukla tek yöndeydi: ikinci tur müminleri daha çok görüyordu. Bunun üzerine bütün tanıklar tarandı, eksik muhatap bağları eklendi. Müminlerin Mekke'deki payı %16'dan %32'ye çıktı. Yeni bağların çoğu düşük güvenlidir, çünkü sözü yalnız Derveze söyler.
- **Dönem ve olay hükümleri daha oynak.** 13 iddiada iki tur ayrıldı. Altısında neden aynıydı: rivayetin zinciri tartışmalı, ikinci turda bu görünmüyordu. Tek tek bakıldı, hiçbirinde ilk hüküm değişmedi.
- **En zayıf 40 bölüm ayrıca kontrol edildi (27 Aralık 2026).** Bunlar rastgele değil, güveni en düşük ve en tartışmalı olanlardan seçildi. Beş bölümde kayıt düzeltildi: iki bölüme eksik muhatap eklendi, üç bölümde dönem ya da olay hükmü aşağı çekildi. Zayıf bir hüküm yukarı çıkmadı. Ayrıntı `devam/ikinci-tur-02.md` içinde.
- **Bütün 439 bölümde yalnız "ayet kime sesleniyor?" sorusuna ayrıca bakıldı.** 19 bölümde Peygamber'e dönük açık söz yazılmamıştı, eklendi. Bu dar bir kontroldür, tam ikinci tur sayılmaz.
- **Bu tam bir bağımsızlık değildir.** Bütün turları Claude yaptı. İki ayrı insanın uyuşması gibi okunmamalı.

Bu oranlar bizim kayıtlarımızı sayar. Bir yerde bir muhatabın yazılmaması, tefsirlerde öyle bir sözün taramada görülmediği anlamına gelir.

**Peygamber peygamber sayılar.** Her hücrede önce bölüm sayısı, sonra o muhataba dönen bölüm sayısı yazılı. Yeri tartışmalı surelerdeki bölümler (Hac gibi) son iki sütuna girmedi.

| Peygamber | Bölüm | Mekke | Medine |
|---|---|---|---|
| Mûsâ | 93 | 57: karşı çıkanlar 50, Peygamber 39, müminler 19, Kitap ehli 7 | 35: karşı çıkanlar 3, Peygamber 13, müminler 15, Kitap ehli 26, münafıklar 2 |
| İbrâhim | 44 | 25: karşı çıkanlar 22, Peygamber 18, müminler 3, Kitap ehli 6 | 16: karşı çıkanlar 7, Peygamber 6, müminler 5, Kitap ehli 9, münafıklar 1 |
| Îsâ | 38 | 11: karşı çıkanlar 9, Peygamber 5, müminler 2, Kitap ehli 2 | 27: karşı çıkanlar 3, Peygamber 11, müminler 14, Kitap ehli 21 |
| Âdem | 36 | 26: karşı çıkanlar 23, Peygamber 4, müminler 4, Kitap ehli 3 | 7: karşı çıkanlar 2, Peygamber 3, müminler 3, Kitap ehli 4 |
| Nûh | 34 | 27: karşı çıkanlar 26, Peygamber 21, müminler 8, Kitap ehli 4 | 6: karşı çıkanlar 2, Peygamber 2, Kitap ehli 2, münafıklar 1 |
| Lût | 24 | 21: karşı çıkanlar 20, Peygamber 18, müminler 9 | 2: karşı çıkanlar 2, münafıklar 1 |
| Sâlih | 23 | 21: karşı çıkanlar 21, Peygamber 15, müminler 7 | 1: karşı çıkanlar 1, münafıklar 1 |
| Hûd | 20 | 18: karşı çıkanlar 18, Peygamber 12, müminler 2 | 1: karşı çıkanlar 1, münafıklar 1 |
| İshak | 14 | 10: karşı çıkanlar 10, Peygamber 10, müminler 2, Kitap ehli 2 | 4: karşı çıkanlar 2, Peygamber 2, Kitap ehli 4 |
| Ya'kûb | 14 | 9: karşı çıkanlar 8, Peygamber 8, müminler 2, Kitap ehli 2 | 5: Peygamber 2, Kitap ehli 5 |
| Hârûn | 14 | 12: karşı çıkanlar 12, Peygamber 11, müminler 8, Kitap ehli 1 | 2: Peygamber 1, müminler 1, Kitap ehli 1 |
| Dâvûd | 11 | 8: karşı çıkanlar 6, Peygamber 7, müminler 4 | 3: Peygamber 2, müminler 1, Kitap ehli 2 |
| İsmâil | 10 | 6: karşı çıkanlar 5, Peygamber 6, müminler 2, Kitap ehli 2 | 4: karşı çıkanlar 2, Peygamber 2, Kitap ehli 4 |
| Şuayb | 9 | 7: karşı çıkanlar 7, Peygamber 6, müminler 2 | 1: karşı çıkanlar 1, münafıklar 1 |
| Adsız elçiler | 9 | 6: karşı çıkanlar 6, Peygamber 4, müminler 2 | 2: müminler 2, Kitap ehli 1 |
| Süleymân | 8 | 6: karşı çıkanlar 6, Peygamber 5, müminler 2 | 2: Peygamber 1, Kitap ehli 2 |
| Yûnus | 6 | 5: karşı çıkanlar 3, Peygamber 5, müminler 2 | 1: Peygamber 1, Kitap ehli 1 |
| Üzeyr | 4 | 2: karşı çıkanlar 2 | 2: karşı çıkanlar 1, müminler 2, Kitap ehli 2 |
| Zekeriyyâ | 4 | 3: karşı çıkanlar 2, Peygamber 3, müminler 2, Kitap ehli 1 | 1: Peygamber 1, Kitap ehli 1 |
| Yahyâ | 4 | 3: karşı çıkanlar 2, Peygamber 3, müminler 2, Kitap ehli 1 | 1: Peygamber 1, müminler 1, Kitap ehli 1 |
| Eyyûb | 4 | 3: karşı çıkanlar 3, Peygamber 3, müminler 3 | 1: Peygamber 1, Kitap ehli 1 |
| Yûsuf | 3 | 3: karşı çıkanlar 3, Peygamber 2, müminler 3 | yok |
| İlyâs | 2 | 2: karşı çıkanlar 2, Peygamber 2, müminler 2 | yok |
| Elyesa | 2 | 2: karşı çıkanlar 2, Peygamber 2, müminler 1 | yok |
| İdrîs | 2 | 2: karşı çıkanlar 2, Peygamber 2, müminler 1, Kitap ehli 1 | yok |
| Zülkifl | 2 | 2: karşı çıkanlar 2, Peygamber 2, müminler 1 | yok |
| Hızır | 1 | 1: karşı çıkanlar 1, Peygamber 1, Kitap ehli 1 | yok |
| Zülkarneyn | 1 | 1: karşı çıkanlar 1, Peygamber 1, müminler 1 | yok |
| Lokmân | 1 | 1: karşı çıkanlar 1 | yok |
| Yâsîn elçileri | 1 | 1: karşı çıkanlar 1, Peygamber 1, müminler 1 | yok |
| İsrâil peygamberi | 1 | yok | 1: Peygamber 1, müminler 1 |

### Mûsâ'nın ilk beş durağında deneme sonucu

| Durak | Tarih | Kime ne söylüyor? | Bağın güveni |
|---|---|---|---|
| Müzzemmil 15-16 | Mekke, yıl bilinmiyor | Mekkelilere: elçiyi yalanlarsanız sonunuz Firavun gibi olur | Yüksek |
| A'lâ 18-19 | Hicretten önce | Karşı çıkanlara: bu söz İbrâhim'in ve Mûsâ'nın sayfalarında da vardı | Orta |
| Necm 36-49 | Mekke, yıl bilinmiyor | Yüz çeviren kişiye: herkes kendi yükünü taşır | Yüksek |
| Kamer 41-42 | Mekke, güveni yüksek; yaklaşık 617 diyen rivayet var, sağlamlığı bilinmiyor | Mekkelilere: siz onlardan iyi değilsiniz | Yüksek |
| A'râf 103-171 | 162'ye kadar Mekke; 163-171 tartışmalı | Önce karşı çıkanlara ve inananlara, sonunda Yahudilere | Orta; inananlar için düşük |

Yazılan 7 muhatap bağının hepsi ayakta kaldı. 5 dönem ve olay bağının hiçbiri tutmadı: 3'ü gösterilemedi, 2'si çürüdü. Çürüyenler:

- **"Kamer'deki uyarı Bedir günü indi."** Hz. Âişe'den gelen sahih rivayet ayetleri Mekke'ye koyuyor. Bedir'de olan, ayetin yeniden okunması.
- **"A'râf'ın buzağı bölümü Medine'deki Yahudilere karşı teselli."** Dört tefsirin sözü tek kaynağa, Zemahşerî'ye gidiyor ve surenin Mekke'de inmiş olmasıyla çelişiyor.

### Mûsâ Mekke'de elçi, Medine'de önder mi?

Eski soru "rol değişti mi?" idi. Yeni soru: **ağırlık ne kadar kaydı ve bu yalnız Mûsâ'ya mı özgü?**

| Mûsâ kıssalarında konunun payı | Mekke sureleri | Medine sureleri |
|---|---|---|
| Kendi topluluğuyla ilişkisi | %19 | %74 |
| Firavun'la ve inkârcılarla karşılaşma | %31 | %5 |

Ayetler iki ayrı turda işaretlendi, oranlar birbirinden en çok iki puan ayrıldı. Sonra beş sıralama soyuyla sınandı:

- **Topluluğuyla ilgili konunun artması gerçek.** Beş soyun beşinde de var, Nöldeke çıkarılınca da değişmiyor.
- **Firavun ve inkârcılarla karşılaşmanın azalması kesin değil.** Oran düşüyor, ama metne dayanan listelerde rastlantıdan ayrılamıyor.
- **Mûsâ'ya özgü değil.** Öteki peygamberlerin kıssalarına toplu bakınca da aynı güçte. Medine'de genel olarak elçiler daha çok kendi topluluklarıyla anlatılıyor.
- **Mekke içinde gösterilemedi.** "610'ların başındaki Mûsâ ile 620 dolayındaki Mûsâ farklı" demek için sıralamalar yeterince uyuşmuyor. Metne dayanan listeler değişim gösteriyor, rivayet listeleri göstermiyor.
- **Kendi topluluğuyla uğraşan Mûsâ Mekke'de de var** (A'râf ve Tâhâ'daki buzağı). Rol yeni doğmuyor, ağırlığı artıyor.

**Beklenmedik bir ipucu:** Allah'ın Mûsâ'yı çağırdığı, yatıştırdığı, ona mucize ve kitap verdiği sahnelerin payı Medine'de azalıyor. Öteki peygamberlerde azalmıyor. Örneğin çağrı ve görevlendirme Mekke'de 39 ayette geçiyor, Medine'de hiç geçmiyor. Bu, şu ana kadar Mûsâ'ya özgü görünen tek değişim. Aynı ölçüm İbrâhim'de yapıldı, onda da böyle bir azalma çıkmadı. Önceden sorulmuş bir soru olmadığı için ayrıca doğrulanacak.

### İlk seçki

Bu tablo ilk sürümdeki 15 duraktır, hepsi sınandı. "Durum" sütunu, ilk sürümdeki mesajın tutup tutmadığını söyler. Yanındaki not muhatap bağının güvenidir. "İniş" sütunu Mısır listesidir. Sıra numaraları 60 listeyle karşılaştırıldı, hepsi doğru çıktı. Son sütundaki "sıra", beş soyun surenin yerinde uyuşup uyuşmadığını söyler.

| İniş | Nöldeke | Yer | Bu katmanda ne var? | İlk sürümdeki mesaj | Durum | Sıra |
|---|---|---|---|---|---|---|
| 3 | 23 | Müzzemmil 15-16 | Adsız elçi, Firavun'un sonu | Karşı çıkanın sonu belli | Denendi, tuttu | ayrışık |
| 8 | 19 | A'lâ 18-19 | Adı ve sayfaları | Mesaj öncekilerle aynı | Denendi, tuttu | kısmen uyumlu |
| 23 | 28 | Necm 36-49 | Sayfaların içeriği | Herkes kendi yükünü taşır | Denendi, tuttu | kısmen uyumlu |
| 37 | 49 | Kamer 41-42 | Firavun'un yalanlaması | Mekkelilere uyarı | Denendi, tuttu | kısmen uyumlu |
| 39 | 87 | A'râf 103-171 | Büyücüler, baskı, deniz, buzağı | Baskı altında sabır | Kısmen; asıl mesaj uyarı | ayrışık |
| 45 | 55 | Tâhâ 9-98 | Ateş, korku, dua, kardeş desteği | Ağır yük altındaki elçiye teselli | Tuttu, orta. Peygamber'e anlatıldığı ayette açık, teselli beş müfessirin sözü | ayrışık |
| 47 | 56 | Şuarâ 10-68 | Tartışma ve kurtuluş | İnanmıyorlar diye kendini tüketme | Tuttu, orta. Mekkelilere uyarı yönü ayette açık | kısmen uyumlu |
| 49 | 79 | Kasas 3-46 | Bebeklik, kaçış, Medyen, dönüş | Yurdundan ayrılan geri döner | Tuttu, orta. Bağ surenin 85. ayetinde kuruluyor. Hangi yıl olduğu gösterilemedi | ayrışık |
| 51 | 84 | Yûnus 75-93 | Az sayıda inanan, Firavun'un bedeni | Az kişinin inanması yenilgi değil | Kısmen, orta. Asıl mesaj Mekkelilere uyarı | ayrışık |
| 60 | 78 | Mü'min 23-54 | Öldürme planı, gizli inanan adam | Koruyan biri çıkabilir | Kısmen, orta. İnananlara yardım sözü var, "koruyan biri" bizim yorumumuz | kısmen uyumlu |
| 63 | 61 | Zuhruf 46-56 | Firavun'un servetle övünmesi | Zenginlik elçiliğin ölçüsü değil | Tuttu, orta | uyumlu |
| 69 | 69 | Kehf 60-82 | Bilge kul ile yolculuk | Olayların görünmeyen yüzü | Kısmen, düşük. İki müfessire göre yoksullara tepeden bakanlara cevap | kısmen uyumlu |
| 87 | 91 | Bakara 49-74 | İsrâiloğullarının geçmişi | Muhatap artık Medine'deki Yahudiler | Tuttu, yüksek. Dönem bağı da ayakta (orta) | uyumlu |
| 90 | 103 | Ahzâb 69 | Mûsâ'nın incitilmesi | Muhatap artık Müslümanların kendisi | Tuttu, yüksek. Dönem ve olay bağı da ayakta (orta) | uyumlu |
| 112 | 114 | Mâide 20-26 | Savaştan kaçınan topluluk | Topluluk sorumluluğu | Kısmen, orta. Yahudilere atalarının Mûsâ'yı yalnız bıraktığı hatırlatılıyor; Müslümanlar Bedir'de bu kıssayı örnek almış | uyumlu |

Mûsâ bölümlerinin hepsi işlendi. İlk seçkide olmayan sureler: Âl-i İmrân, Nisâ, En'âm, Enfâl, Tevbe, Hûd, İbrâhim, Nahl, İsrâ, Meryem, Enbiyâ, Hac, Mü'minûn, Furkān, Neml, Ankebût, Secde, Sâffât, Sâd, Fussılet, Şûrâ, Duhân, Câsiye, Ahkāf, Fetih, Kāf, Zâriyât, Tûr, Hadîd, Saf, Cum'a, Tahrîm, Hâkka, Nâziât, Burûc, Fecr ve Tîn. Bazılarında yalnız Firavun, İsrâiloğulları ya da Tûr dağı anılır.

Öteki peygamberlerin bölümleri de işlendi.

## 8. Kaynaklar

Kaynak listesi artık bu dosyada değil, `kaynaklar` tablosunda tutuluyor: şu an 230'dan çok kaynak var. Her birinin yanında **ne kadarına ulaşıldığı** ve **ne kadarının okunduğu** ayrı ayrı yazılı. Yayın taraması sürüyor.

- **24 klasik ve modern eser** (tefsirler ve Vâhidî'nin iniş sebepleri kitabı) tam metin olarak elde ve taranıyor.
- **Tefsirlerin birbirinden aktarması ölçüldü.** Örneğin yedi surede Şevkânî'nin metninin %15,4'ü Süyûtî'de aynen var. Aynı köke giden sözler bir kez sayılır.
- **Siyer kaynakları** (İbn İshak, İbn Sa'd) ve özgün hadis kitapları baştan sona okunmadı, tefsirlerin aktardığı kadarıyla kullanıldı. Buhârî'den yalnız gereken birkaç hadise bakıldı.
- **Web'deki makalelerin notları** çoğunlukla otomatik özetle alındı. Alıntı yapmadan önce özgün sayfaya dönülecek.

### Bu alanda daha önce söylenenler

Fikir yeni değil. Klasik müfessirler kıssaların Peygamber'in durumuna ne söylediğini yazmış, modern araştırmacılar bunu tarihiyle birlikte tartışmış. Aşağıdaki tablo ikisini bizim sınamamızla yan yana koyuyor. Çalışmalar diline göre değil, akademik ağırlığına göre okunur ve aktarılır (yöntem kitabı, 6. bölüm).

(t) tezi, (ö) yalnız özeti görülen çalışmayı gösterir. Batılı ve İran yayınlarının çoğu araç özetiyle okundu, alıntıları henüz doğrulanmadı.

| Peygamber | Klasik ve modern tefsirler | Modern araştırmalar | Ayrıldıkları nokta | Bizim sınamamız |
|---|---|---|---|---|
| Mûsâ | Peygamber'e teselli, Mekkelilere uyarı; Medine'de Yahudilere hatırlatma (Taberî, İbn Atıyye, Râzî, Bikāî, İbn Âşûr, Derveze) | Medine'de yasa koyan ve topluluk yöneten önder olarak öne çıkar (Sinai; Kelbâsî, Ünsal, Rayhan (t, ö)). Mekke'de teselli eden örnek (Bâbâalî ve arkadaşları, Mürsel ve Topyay) | Bell uzun kıssaları Medine'ye koyar. Sâniî ve arkadaşları ile Ünsal Tâhâ'yı Habeşistan göçüne bağlar. Arafat (t) sahne seçimini surenin konusuyla açıklar | Muhataplar uyuşuyor. Topluluğun payı Medine'de artıyor, ama öteki peygamberlerde de artıyor. Habeşistan bağı gösterilemedi |
| İbrâhim | Mekke'de putlara tapanlara cevap; Medine'de onu sahiplenen Kitap ehline cevap (Taberî, Râzî, Ebû Hayyân, Ebüssuûd, İbn Âşûr). Kâbe bölümü kıblenin değişmesiyle ilgili (Ebû Hayyân, Bikāî, İbn Âşûr) | Kâbe bölümü kıbleyle ilgili (Neuwirth, Stefanidis'in aktarımıyla). Fark, dinleyenlerin değişmesinden gelir (Nîlsâz ve Celâlî; Soylu (t, ö), Gimaeva (t, ö)) | Kocaer (t, ö) sahneleri Mekke'nin beş aşamasına dağıtır | Muhataplar uyuşuyor. Kıble bağı ayakta (orta). Mekke içinde aşama gösterilemedi |
| Nûh | Karşı çıkanlara uyarı, Peygamber'e sabır (Taberî, İbn Atıyye, Râzî, Bikāî, İbn Âşûr, Derveze). 'İnananları kovacak değilim' sözü Kureyş'in isteğine benzer (Râzî, İbn Kesîr, Bikāî, Derveze) | Mekke'de Nûh da Muhammed gibi uyarıcıdır (Sinai). İnananlara sabır (Küçükvar (t, ö)) | Mevdûdî Nûh suresini ilk yıllara, Câbirî çok sonraya koyar. Erdoğan gemiyi hicrete hazırlık sayar ve bu bağı ilk kendisinin kurduğunu yazar | Uyarı ve sabır tutuyor. Yoksullarla ilgili bağ ayakta (orta). Hicret gösterilemedi |
| Yûsuf | Kendi akrabasından düşmanlık gören Peygamber'e teselli (İbn İshak, Taberî, İbn Atıyye, Râzî, İbn Kesîr, Bikāî, İbn Âşûr) | Yûsuf Muhammed'in örneğidir; baskı altındakileri yüreklendirir (Akbar, Cuciniello, Rizk (t), Dönmez) | Yıl: boykottan önce (Sipahioğlu (t)), boykot (Dönmez), Hüzün Yılı ya da öldürme planı (Döner ve Aldanma), geç Mekke (Mevdûdî, Akbar) | Teselli tutuyor (orta). Önerilen yılların hiçbiri gösterilemedi |
| Îsâ ve Meryem | Hristiyanlara ve Yahudilere cevap (Taberî, Râzî, Bikāî, İbn Âşûr, Derveze). Mekke'de Kureyş'in itirazına cevap (Taberî, Mâverdî, İbn Kesîr). Âl-i İmrân'ın başı Necran heyetiyle ilgili (müfessirlerin çoğu) | Zuhruf 57-65 Mekke müşriklerine cevap (Zellentin; Neuwirth ve ekibi). Meryem 34-40 Hristiyanlara değil, Allah'a çocuk yakıştıran müşriklere karşı (Neuwirth ve ekibi) | Meryem suresinin yılı: göçten önce (Mevdûdî), 615 (Çalışkan (t)), yaklaşık 618 (Abdel Haleem), Medine (Topal). Necran heyetinin yılı: hicretin 2., 9. ya da 10. yılı | Muhataplar uyuşuyor. Zuhruf bağı ayakta (orta). Necran ile Habeşistan gösterilemedi |
| Âdem ve İblis | Sâd'da Kureyş'in büyüklenmesine cevap (Taberî, Âlûsî, Derveze). Bakara'da Medine Yahudilerine dokundurma (Taberî) | Her sure kıssanın başka bir yönünü öne çıkarır (Kılınçlı). Tâhâ'da Âdem'e ve Peygamber'e aynı "sıkıntı çekme" sözü söylenir (Speyer). Hicr teselli eder, Sâd kibri kınar (Neuwirth ve ekibi) | Bakara 30-39 müşriklere mi Yahudilere mi (İbn Âşûr ile Taberî). Derveze özel bir iniş rivayeti görmez | Muhataplar uyuşuyor. Çıplak tavaf ve yoksullar bağı ayakta (orta). Miraç gösterilemedi |
| Lût | Mekkelilere uyarı, kovulmak istenen Peygamber'e teselli (Taberî, Bikāî, İbn Âşûr) | Hicr'de baskı altındaki topluluğun kurtuluş umudu (Neuwirth ve ekibi) | Kovma tehdidi bütün elçilerde ortak bir kalıptır (Speyer). İbn Âşûr'a göre Lût kavmi Kureyş'e tam benzemez | Uyarı ve teselli tutuyor. Kovma tehdidi bir yıla bağlanamadı |
| Sâlih | Mekkelilere uyarı, tuzakla karşılaşan Peygamber'e güç (Taberî, Bikāî, İbn Âşûr, Derveze) | Geçmişin, Peygamber'in kendi mücadelesine ayna yapıldığı ilk örnek Şems suresidir (Horovitz) | Neml'deki suikast: İbn Âşûr ile Halefullah Mekke'deki plana bağlar, Neuwirth ve ekibi gerçek bir plan gerekmediğini yazar | Uyarı tutuyor. Safâ isteği ayakta (orta). Öldürme planı gösterilemedi |
| Hûd | Kureyş'e, kendilerinden güçlü bir kavmin sonu; Peygamber'e teselli (Taberî, Râzî, Bikāî, İbn Âşûr) | Mekkeliler Âd ile Semûd'un başına gelenle açıkça korkutulur (Horovitz, Speyer) | Hirschfeld'e göre amaç, bu haberleri bilmenin mucize olduğunu göstermek | Uyarı ayette yazılı. Hiçbir Mekke olayı gösterilemedi |
| Şuayb | Baskı gören Müslümanlara umut, Kureyş'e uyarı (İbn Âşûr, Taberî, Derveze) | Korunan elçi Peygamber'in durumuna benzer (Sipahioğlu (t)) | Kovma tehdidi bütün elçilere yöneltilir (Speyer) | Yolların tutulması ayakta (orta), kabile koruması düşük |
| İshak ve Ya'kûb | Medine'de onları sahiplenen Kitap ehline cevap; Mekke'de Peygamber'e örnek (Taberî, İbn Âşûr, Derveze) | Ayrı bir çalışma görülmedi | Ya'kûb'un vasiyeti için zincirsiz bir iniş anlatısı var (Mukātil); İbn Âşûr senetsiz sayar | Muhataplar uyuşuyor. Kitap ehliyle tartışma ayakta (orta) |
| İsmâil | Mekkelilere atalarının örneği (Mukātil, Bikāî, İbn Âşûr) | Mekke'de İbrâhim, İsmâil ve İshak birlikte, Medine'nin Kâbe ayetlerinde yalnız İbrâhim ile İsmâil (Déroche) | Kurban edilecek oğul ilk kuşaklarda da tartışmalı | Kıble bağı ayakta (orta) |
| Hârûn | Peygamber'e destek örneği (Bikāî, İbn Âşûr, Derveze) | Yardımcı isteği Peygamber'in Ömer için duasına benzetilir (Ünsal) | Ünsal benzerliği tarihe çevirir | Destek tutuyor. Ömer ve Ali bağı tutmuyor |
| Dâvûd ve Süleymân | Sabır ve güç örneği (Taberî, Râzî, İbn Âşûr, Derveze) | Sıkışmış inananlara sabır ve tövbe örneği (Neuwirth ve ekibi). Sâd 17 Peygamber'e teselli (Kurt). Tâlût kıssası Bedir günleriyle örtüşür (Adıgüzel) | Sâd'ın yılı: peygamberliğin 5-6. ya da 10. yılı (Kurt'un aktarımı). İbn Âşûr Süleymân'ı Peygamber'e örnek saymaz | Sabır buyruğu ayette yazılı. Savaş yılları ayakta (orta), tek bir yıl gösterilemedi |
| Yûnus | Peygamber'e, kavmini bırakma (Râzî, İbn Kesîr, İbn Âşûr) | Surenin başındaki "deli" suçlamasıyla bağlı (Doğan, Kabakçılı). Odak kavmi değil elçinin tepkisidir (Sümer) | Söylemez kıssayı Mekke'den izinsiz ayrılma düşüncesine bağlar; Doğan kesin olay göstermez | Buyruk ayette yazılı. Uhud çürüdü, hicret gösterilemedi |
| Eyyûb | Sabır buyrulan Peygamber'e örnek (Râzî, İbn Âşûr), müminlere de (Kāsımî) | Eyyûb'un sabrı izlenir, Yûnus'un acelesinden kaçınılır (Cuciniello). Sâd'da tövbeyle dönen kuldur (Speyer) | Taramada karşı çıkan görülmedi | Sabır örneği ayakta (yüksek). Hüzün Yılı gösterilemedi |
| Zekeriyyâ ile Yahyâ | Mekke'de Îsâ'nın doğumuna hazırlık (Derveze), Medine'de Necran heyetiyle konuşmanın parçası (İbn Kesîr, Derveze) | Mekke'de tek tek anılanlar Medine'de tek aile olur (Grimme) | Derveze Enbiyâ'yı Hatice'nin öldüğü yıllara koyar; bu kendi tahminidir | Hristiyanlarla tartışma ayakta (orta). Necran heyeti gösterilemedi |
| İlyâs | Peygamber'e teselli, Kureyş'e öğüt (İbn Âşûr) | Çoğunun yalanladığı, azının inandığı elçi Peygamber'in Mekke'deki durumuna benzer (Grimme; Neuwirth ve ekibi) | "Yâsîn ailesi"ni Muhammed ailesi saymak (Âlûsî kabul etmez) | Teselli ve uyarı ayakta (orta). Olay önerisi görülmedi |
| İdrîs | Peygamber'e destek (Bikāî) | Kim olduğu çözülmemiş (Neuwirth ve ekibi). "Yüce yer" yüksek derece de olabilir (Grimme) | Adın kökeni | Belli bir olaya bağlanamadı |
| Lokmân | Büyüklenen inkârcılara karşı bilge örneği (İbn Âşûr, Derveze) | Kıssa kahramanı değil, öğüt veren kişidir; İslam öncesi şairler de onu tanır (Horovitz) | 31:14-15: Sa'd'ın annesi (Taberî) mi, yoksa o olay Ankebût 8'e mi ait (İbn Âşûr)? Nöldeke ile Schwally bu iki ayeti Medine'ye verir | Uyarı ayakta (orta). Sa'd'ın annesi düşük güvenle ayakta |

**Hepsinden çıkan sonuç:** Klasik müfessirlerle modern araştırmacılar kıssanın kime ve ne için anlatıldığında büyük ölçüde birleşiyor. Hangi yıl ya da olay üzerine anlatıldığında ayrılıyorlar. Yıl verenlerin çoğu tarihi kıssanın içeriğinden çıkarıyor. Aynı içerikten farklı yılların çıkması bu yolun güvenilmez olduğunu gösteriyor; Sipahioğlu ile Çonkor da Mevdûdî'nin tarihlerinde bu sorunu göstermiş.
- **Döngü sorunu literatürde de var.** Tâhâ, içindeki hicret temasına bakılarak Habeşistan göçüne tarihlenmiş, sonra bu göçü anlattığı söylenmiş.
- **En güçlü rakip açıklama:** Mûsâ sahnelerinin seçimi, tarihle değil surenin kendi konusuyla da açıklanabiliyor (Arafat).
- **Karşı görüş:** Bell (1939) uzun Mûsâ kıssalarının bugünkü biçimini Mekke'ye değil, Medine'nin ilk yıllarına koyuyor. Haklıysa kıssaların kime söylendiği değişmez, ama Mekke ile Medine karşılaştırması zayıflar. Tarihi büyük ölçüde kıssanın Yahudilere dönük dilinden çıkardığı için oy kullanmıyor.
- **Mekke ve Medine'deki iki Mûsâ:** Sinai, Medine'de Mûsâ'nın yasa koyan ve topluluk yöneten önder olarak öne çıktığını yazmış. Projenin sorusu bunu ilk kez söylemek değil, ölçmek.

## 9. Açık sorular

İlk sürümdeki tarama notları kayda dönüştü. İncelemeden üç yeni soru çıktı:

1. **Mâide'deki kıssa ne zaman biliniyordu?** Buhârî'ye göre Mikdâd, Bedir günü (624) "Mûsâ'nın kavmi gibi, sen ve Rabbin gidin savaşın demeyiz" dedi. Bu söz Kur'an'da yalnız Mâide 24'te var, Mâide ise geç sayılıyor. Ya bu bölüm daha eski, ya kıssa başka yoldan biliniyordu, ya da rivayet sonradan ayete göre biçimlendi.
2. **Mekke'nin sonunda Mûsâ, yurdundan çıkarılıp dönen biri olarak mı anlatılıyor?** "Yurttan sürüp çıkarmak" deyimi Kur'an'da yalnız İsrâ 76 ve 103'te, "geri döndüreceğiz" sözü yalnız Kasas 7 ve 85'te geçiyor. İkisinde de biri Mûsâ için, öteki Hz. Muhammed için söyleniyor. İki güçlü aday aynı yönü gösteriyor, ama tarihler daralmadan kanıt sayılmaz.
3. **Saf 5 hangi savaşa bakıyor?** Savaş yıllarına bağı ayakta, Uhud olduğu gösterilemedi.

"Mûsâ kıssaları Peygamber'i teselli etmek için anlatıldı" cümlesi topluca söylenemez. Peygamber'e dönük 40 bağın 18'i ayette açık, 22'si yalnız müfessirlerin yorumu.

"Teselli" kelimesi bazen Mûsâ'nın kendi kavmini teselli etmesini anlatır. Yalnız kelimeyle bulunan kayıt kanıt sayılmaz, bölüm okunur.

## 10. Doğruluk kuralları

- Bağ kurmak kolaydır, her benzerlik kanıt değildir. Tutmayan bağlar da gösterilir ve hep "kaç bağ sınandı, kaçı ayakta kaldı" yazılır.
- Döngüsel akıl yürütme yapılmaz: tarihi kıssanın konusundan çıkarılan sure, o kıssanın dönem bağına kanıt olamaz.
- Yanlış çıkma ihtimali yazılmayan dönem ve olay bağı kabul edilmez.
- On tefsirin aynı sözü on kanıt değildir, bağımsız küme sayılır.
- Peygamber'in bir ayeti bir olayda okuması, ayetin o gün indiğini göstermez.
- Kaynaklar çelişiyorsa ikisi de yazılır.
- Bulunamayan bilgi boş bırakılır, nerede arandığı yazılır.
- İnanç ifadesi ile tarih bilgisi ayrı tutulur.
- Ayet numaraları ve alıntılar metinden kontrol edilir.
- Okunmayan eser okunmuş gibi gösterilmez.
- Kodlamayı ve sınamayı Claude yapıyor. Bu yüzden önemli sonuçlar bir tefsir uzmanına gösterilmeden kesin sayılmaz.

## 11. Site için şimdiden bilinenler (sonra yapılacak)

- 610-632 zaman çizgisi ana sahne olacak.
- Üstte ayet, ortada peygamber, altta yıl ve anılma sebebi.
- Yıl çoğu zaman tek bir nokta değil, aralık. Tasarım belirsizliği gösterebilmeli.
- 50 ayetlik bölümler ekranı bozmamalı: tek öz ayet görünür, tamamı istenirse açılır.
- Denenen taslaklar kullanışı zor veya zayıf bulundu. Sadelik ilk ölçüt.

## 12. Proje talimatı (projenin talimat alanına yapıştır)

> Bu projede Kur'an'daki peygamber kıssalarını iniş sırasına göre inceliyoruz. Amaç, her kıssanın indiği dönemde kime ne söylediğini bulmak ve aynı peygamberin farklı yıllardaki anlatımlarını karşılaştırmak. Kayıtlar `sistem/sema/sema.md` biçiminde tutulur, kurallar `sistem/yontem/yontem.md` dosyasındadır. Önce tarih belirlenip kilitlenir, sonra bağ aranır. Tarih kıssanın konusundan çıkarılmaz. Tarih ve bağ için ayrı güven notu yazılır. Bütün iniş listeleri kapsamdadır, her bağımsız soyun tek oyu vardır. Tarih ve rivayet uydurma, bulamadığını ve okumadığını açıkça söyle. Yorumu kaynaktan ayır. Tutmayan bağları da göster. Türkçe, sade ve kısa yaz. Ben istemeden tasarıma veya siteye geçme.

## 13. Şu an neredeyiz?

| İş | Durum |
|---|---|
| Kıssaların tam listesi | Tamam |
| Yöntem, kayıt biçimi, denetim araçları | Tamam, Mûsâ'nın bütün bölümlerinde denendi |
| Mûsâ ayetlerinin konulara göre işaretlenmesi | İki tur tamam |
| Mûsâ'nın 93 bölümünde tanık ve bağ | İlk tur tamam: 913 tanık, 251 bağ. Uzman gözü gerekli |
| İbrâhim'in 44 bölümünde tanık ve bağ | İlk tur tamam: 390 tanık, 120 bağ. Uzman gözü gerekli |
| Nûh'un 34 bölümünde tanık ve bağ | İlk tur tamam: 313 tanık, 94 bağ. Uzman gözü gerekli |
| Yûsuf'un 3 bölümünde tanık ve bağ | İlk tur tamam: 76 tanık, 19 bağ. Uzman gözü gerekli |
| Îsâ'nın 38 bölümünde tanık ve bağ | İlk tur tamam: 338 tanık, 106 bağ. Uzman gözü gerekli |
| Âdem'in 36 bölümünde tanık ve bağ | İlk tur tamam: 244 tanık, 75 bağ. Uzman gözü gerekli |
| Lût'un 24 bölümünde tanık ve bağ | İlk tur tamam: 155 tanık, 64 bağ. Uzman gözü gerekli |
| Sâlih (23), Hûd (20) ve Şuayb'ın (9) bölümlerinde tanık ve bağ | İlk tur tamam: 156, 129 ve 69 tanık; 58, 42 ve 26 bağ. Uzman gözü gerekli |
| İshak (14), Ya'kûb (14), Hârûn (14) ve İsmâil'in (10) bölümlerinde tanık ve bağ | İlk tur tamam: 40, 44, 45 ve 34 bağ. Uzman gözü gerekli |
| Dâvûd, Süleymân, Yûnus ve kalan on dördün 63 bölümünde tanık ve bağ | İlk tur tamam: 186 bağ. Uzman gözü gerekli |
| Bütün peygamberlerin yan yana karşılaştırması | Tamam, 7. bölümde |
| Ayetler indiğinde neler yaşanıyordu? | Bütün peygamberler için yazıldı |
| Sıralama listeleri | 60 liste sistemde, tarihler ve kayma bunlarla ölçüldü |
| Kitap ve makale taraması | İlk tur tamam, tam metin okuması sürüyor |
| İkinci kodlama turu | 105 bölümde yapıldı, sonuç 7. bölümde. Kalan 334 bölüm bir kez yargılandı, yalnız sesleniş kontrolünden geçti |
| 114 surenin tarih aralığı | Tamam. Mekke sureleri için yıl verilemiyor |
| Uzman kontrolü | Başlamadı, bir tefsir uzmanı gerekli |

## 14. İlk sürüme göre neler değişti?

| Eski | Yeni | Neden |
|---|---|---|
| Tek bağ | Muhatap, dönem ve olay diye üç düzey | Kime söylendiği çoğu zaman kesin, yılı değil. Tek not ikisini karıştırıyordu |
| Omurga bir liste, sağlama Nöldeke | Bütün listeler, soy başına tek oy | Nöldeke geleneğe ve içeriğe de bakıyor, bağımsız değil |
| "Güçlü" ve "tartışmalı" | "Uyumlu", "kısmen uyumlu", "ayrışık" | Uyuşma doğruluk değildir |
| Tek güven etiketi | Tarih ve bağ için ayrı not | Zayıf tarih üstüne güçlü bağ kurulamasın |
| "Rol değişti mi?" | "Ağırlık ne kadar kaydı, başka peygamberlerde de var mı?" | İki rol de Mekke'de var |
| 15 Mûsâ durağı | 93 bölümün hepsi | Seçme, sonucu baştan belirliyordu |
| Boykot 616-619 | 616-620 | Kaynaklar bir yıl oynuyor |
| Hz. Hatice ve Ebû Tâlib 619 | 619-620 | TDV 620 der, başka hesap 619 verir |
| Tebük 631 | Ekim-Aralık 630 | TDV |
| Hz. Hamza 616 | 612-616 | İki ayrı rivayet var |
