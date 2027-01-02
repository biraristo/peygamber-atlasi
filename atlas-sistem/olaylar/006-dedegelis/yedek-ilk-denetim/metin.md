# O-495-505-dedegelis — Dedesinin Mekke'ye Getirilmesi

> **Durum:** Yazım bitti, bağımsız denetim bekliyor
> **Not:** Bu metin `KURALLAR-v3.md` ve `SABLON.md` v2.1 ilkeleriyle hazırlanmıştır. Olgusal iddialar `taniklar.jsonl` içindeki tanık kimliklerine (`T-500-dedegelis-NN`) bağlanmıştır. "Atlasın notu" ve "atlasın çıkarımı" diye işaretlenen cümleler kaynak sözü değildir. Cilt ve sayfa numaraları okunan açık metnin dayandığı baskınındır.

---

## Modül I — Kimlik, Tarihleme Analizi ve Takvim Çevirisi

- **CÜMLE:** Yesrib'de dayılarının yanında büyüyen küçük Şeybe'yi amcası Muttalib Mekke'ye getirdi.
- **SİTE KİMLİĞİ:** `dedegelis`
- **olay_id:** `O-495-505-dedegelis`
- **donem_id:** `D0-eski-arka-plan`
- **Başlık:** Dedesinin Mekke'ye getirilmesi
- **Tarih:** Kesin yıl bilinmiyor. Atlasın çıkarımıyla yaklaşık **495–505**.
- **Güven:** tarih `dusuk`; akrabalık bağı `yuksek`; getirilme olayı `orta`; ayrıntılar `dusuk`.
- **Yer:** Yesrib (Medine) ve Mekke.
- **Kişiler:** Şeybe (sonraki adıyla Abdülmuttalib), Selmâ bint Amr, Hâşim, Muttalib, Nevfel, Benî Neccâr [`T-500-dedegelis-02`, `T-500-dedegelis-14`].

Güven ayrımının nedeni şudur. Abdülmuttalib'in annesinin Yesribli Neccâr kolundan olduğu siyer kitaplarında ve sahih hadislerde geçer [`T-500-dedegelis-05`, `T-500-dedegelis-29`]. Getirilişin sahneleri ise yalnız sonradan yazıya geçen tarih kitaplarındadır ve birbirini tutmaz.

### Tarihleme Hesabı

Okunan kaynaklar takvim yılı vermez. Hesap, Abdülmuttalib'in ölüm yaşı rivayetlerine dayanır. Atlas, ölümü Hz. Peygamber sekiz yaşındayken, yaklaşık 578 sayar. Bu bir varsayımdır.

| Ölüm yaşı | Doğum (yaklaşık) | 7–8 yaşında Mekke'ye gelişi | Tanık |
|---|---|---|---|
| 82 | 496 | 503–504 | `T-500-dedegelis-32` |
| 88 | 490 | 497–498 | `T-500-dedegelis-32` |
| 110 (sağlam bulunmaz) | 468 | 475–476 | `T-500-dedegelis-32` |
| 120 (ya da 140) | 458 (438) | 465–466 (445–446) | `T-500-dedegelis-31` |

Aralık yalnız 82 ve 88 yaş rivayetlerine göre kuruldu. Büyük yaşlar doğruysa olay onlarca yıl öne kayar. Getirildiği yaş da her yerde sayı olarak verilmez: İbn İshâk "hizmet edecek yaşta ya da büyük" der [`T-500-dedegelis-02`].

---

## Modül II — Gerçek Coğrafya ve Harita Katmanı

Harita zemini projenin arazi karolarıdır (`site/harita/kare/arazi.json`). Koordinatlar bugünkü yerleşimlerin referans noktalarıdır.

| Yer | Koordinat | Kesinlik | Olaydaki rolü | Tanık |
|---|---|---|---|---|
| **Yesrib (Medine)** | `24.47° K, 39.61° D` | Kent noktası | Şeybe'nin doğduğu ve büyüdüğü yer | `T-500-dedegelis-34`, `T-500-dedegelis-12` |
| **Mekke** | `21.4225° K, 39.826111° D` | Kent noktası | Getirildiği yer | `T-500-dedegelis-35` |
| **Gazze** | `31.5075° K, 34.459722° D` | Kent noktası | Hâşim'in öldüğü ve gömüldüğü yer | `T-500-dedegelis-33`, `T-500-dedegelis-07` |
| **Redmân** | Bilinmiyor | İğne konmaz; yalnız "Yemen'de" | Muttalib'in öldüğü yer | `T-500-dedegelis-10` |
| **Selmân** | Bilinmiyor | İğne konmaz; "Irak yolunda" | Nevfel'in öldüğü yer | `T-500-dedegelis-17` |

```mermaid
flowchart LR
    Mekke1["Mekke"] -->|"Hâşim'in ticaret yolu"| Yesrib1["Yesrib<br/>evlilik"]
    Yesrib1 --> Gazze["Gazze<br/>Hâşim ölür"]
    Yesrib2["Yesrib<br/>Şeybe büyür"] -->|"Muttalib çocuğu getirir"| Mekke2["Mekke"]
    Mekke2 -->|"yıllar sonra"| Redman["Yemen, Redmân<br/>Muttalib ölür"]
```

Rotalar şematiktir. Kaynaklar izlenen yolun duraklarını vermez.

### Yesrib'de yurt ve çarşı

- **Neccâr'ın Adî kolu:** Semhûdî, Matarî'den bu kolun yurdunun Mescid-i Nebevî'nin batısında olduğunu aktarır. Bunu destekleyen ya da çürüten başka söz görmediğini de yazar [`T-500-dedegelis-52`].
- **Selmâ'nın evi:** Okunan yerlerde evin noktası verilmez; haritaya iğne konmaz.
- **Çarşı:** Semhûdî cahiliye döneminde dört pazar sayar: Zübâle, el-Cisr, es-Safâsif ve Müzâhim denen yerdeki pazar. Açık metinde "Nabat çarşısı" adı aranıp bulunamadı [`T-500-dedegelis-53`]. Bu, Vâkıdî'deki çarşıyı çürütmez, ama yerini de göstermez.

---

## Modül III — Eşzamanlı Dünya Tarihi Bandı (yak. 490–525 MS)

| Eksen | O yıllarda | Bu olayla ilgisi | Tanık |
|---|---|---|---|
| **Bizans** | I. Anastasius (491–518) | Yalnız zaman çerçevesi | `T-500-dedegelis-36` |
| **Sâsânî** | I. Kubâd (488–496 ve 498–531) | Yalnız zaman çerçevesi | `T-500-dedegelis-37` |
| **Yemen** | Himyer 525'e kadar baskın güçtü | Muttalib'in ticaret ve ölüm yeri Yemen'dedir | `T-500-dedegelis-38`, `T-500-dedegelis-10` |
| **Gassân** | Sonraki habere göre Hâşim, Şam, Rum ve Gassân meliklerinden güvence alır | Ticaret yolunun arka planı; ayrıntısı `hasimticaret` olayındadır | `T-500-dedegelis-61` |
| **Hîre** | Bu dosyada tanık toplanmadı | — | — |
| **Mekke ve Yesrib** | Hacı hizmetleri Abdümenâf oğullarında; Yesrib'de Neccâr ailesi | Olayın asıl sahnesi | `T-500-dedegelis-04`, `T-500-dedegelis-12` |

---

## Modül IV — Uzun Editoryal Monografi ve Kenar Notları

### Bir kervan, bir evlilik

Hâşim, Kureyş'in hacılara yemek ve su verme görevini yürüten, Şam yoluna kervan çıkaran adamıdır [`T-500-dedegelis-01`]. Yolu Yesrib'den geçer. Vâkıdî'ye dayanan anlatıya göre kervan orada Nabat çarşısında konaklar. Hâşim, alışverişini adamlarına yaptıran, güçlü ve güzel bir kadın görür: Neccâr kolundan Selmâ bint Amr [`T-500-dedegelis-06`]. Selmâ daha önce Evs'ten Uhayha b. el-Cülâh ile evlenmiştir [`T-500-dedegelis-01`].

Selmâ yalnız bu anlatıda güçlü görünmez. İbn Habîb onu, kocasının yanında kalmak da ayrılmak da kendi elinde olan kadınların başında sayar [`T-500-dedegelis-44`]. el-Egānî de aynı şeyi söyler ve bir aile haberi ekler [`T-500-dedegelis-50`]. Uhayha, Selmâ'nın kavmine baskın hazırlar. Selmâ o gece kocasını uyutmaz, sonunda uyuyunca kaleden iple iner ve kavmini uyarır. Adı bu yüzden "sarkan" anlamında "el-Mütedelliye" kalır. Bu haber tek bir aile yolundan gelir; Hâşim'le evlilikten önceki döneme aittir.

Hâşim'in Hazrec'ten tek eşi de Selmâ değildir. Mus'ab ez-Zübeyrî, Hind bint Amr'dan Ebû Sayfî ve Sayfî adlı oğullarını sayar. Selmâ'dan ise Abdülmuttalib ile Şifâ doğar; Selmâ'nın annesi Umeyre bint Sahr'dır [`T-500-dedegelis-47`].

Kaynaklar bu evliliğin şartında anlaşır gibi görünür, ama şart aynı şart değildir.¹ İbn İshâk'ta Selmâ, ayrılma hakkı kendisinde olmadan evlenmeyen bir kadındır [`T-500-dedegelis-01`]. Taberî'nin birleştirdiği anlatıda babası Amr onu, çocuğunu kendi ailesinde doğurması şartıyla verir [`T-500-dedegelis-12`]. Ensar yaşlılarından gelen haberde ise şart, kendi kavminin yurdunda kalmaktır [`T-500-dedegelis-13`].

### Gazze

Evliliğin ardından Hâşim yola devam eder. Gazze'de hastalanır, orada ölür ve gömülür [`T-500-dedegelis-07`]. Belâzürî, öldüğünde yirmi beş yaşında olduğunu sağlam görüş sayar, yirmi diyen de vardır [`T-500-dedegelis-18`].² Malını Mekkeli genç Ebû Rühm'ün getirdiği söylenir [`T-500-dedegelis-07`, `T-500-dedegelis-18`]. Hâşim'in vasiyeti kardeşi Muttalib'edir [`T-500-dedegelis-08`]. İbn Habîb de Gazze'yi anar ve Matrûd el-Huzâî'nin ağıtını verir: «اودى بغزة هاشم لا يبعد», yani "Hâşim Gazze'de göçüp gitti, adı uzak düşmesin" [`T-500-dedegelis-45`].

Geride Yesrib'de bir çocuk kalır. Başındaki ak saç yüzünden adı Şeybe konur [`T-500-dedegelis-07`]. Çocuğun ne zaman doğduğu bile tek değildir. Çoğu anlatıda Selmâ, Hâşim ayrılırken hamiledir [`T-500-dedegelis-12`]. Ya'kūbî'de ise Hâşim, karısını oğlu yanındayken Medine'ye bırakır [`T-500-dedegelis-23`].

### Haber Mekke'ye ulaşır

Şeybe yedi-sekiz yaşına gelir [`T-500-dedegelis-12`]. Amcasına ondan söz eden kişi anlatıdan anlatıya değişir. Vâkıdî'de bu kişi, sonraki şair Hassân'ın babası Sâbit b. el-Münzir'dir. Sâbit, çocuğun dayı oğullarıyla ok atışırken gördüğü hâlini anlatır ve annesinin onu vermeyeceğini söyler [`T-500-dedegelis-09`]. Taberî'de Hâris b. Abdümenât oğullarından bir adam, ok atan bir çocuğun "Ben Hâşim'in oğluyum" diye övündüğünü duyar [`T-500-dedegelis-12`]. Ya'kūbî'de adam yalnız "Tihâmeli"dir [`T-500-dedegelis-24`]. Semhûdî'nin özetinde haberi getiren tek kişi değil, Kureyş'ten bir topluluktur; çocuk "Ben Kureyşliyim" der [`T-500-dedegelis-51`].

### Anne izin verdi mi?

Bu olayın en keskin ayrılığı buradadır. Üç ayrı tablo vardır.

**Uzun direniş, sonra izin.** İbn İshâk'ta Selmâ çocuğu göndermeyeceğini söyler. Muttalib, yeğeninin büyüdüğünü, yabancılar arasında kaldığını ve almadan dönmeyeceğini anlatır. Şeybe, annesi izin vermedikçe ayrılmayacağını söyler; annesi izin verir [`T-500-dedegelis-02`]. Ensar haberinde de karar anneye bırakılır ve izin alınır [`T-500-dedegelis-13`].

**Üç günlük mühlet.** Vâkıdî'de Selmâ sert karşı çıkar. Muttalib'in vazgeçmeyeceğini görünce üç gün süre ister. Muttalib üç gün kalır, sonra çocukla yola çıkar [`T-500-dedegelis-09`]. Metin açıkça "izin verdi" demez.

**Habersiz götürme.** Taberî'nin birleşik anlatısında Neccârlılar, anne duyarsa engel olacaklarını, hemen götürmesini söyler. Selmâ gece olunca öğrenir [`T-500-dedegelis-12`]. Belâzürî ve Ya'kūbî de habersiz götürür [`T-500-dedegelis-19`, `T-500-dedegelis-24`]. Belâzürî, Selmâ'ya bir sitem şiiri yakıştırır: oğlunu gizlice annesinden aldıklarını söyler [`T-500-dedegelis-19`]. İbn Kesîr de "annesinden gizli" der [`T-500-dedegelis-27`].

Sitem şiiri şöyledir [`T-500-dedegelis-19`]:

> كنا ولاة حمه ورمه * حتى إذا قام على أتمه
> انتزعوه غيلة من أمه * وغلب الأخوال حق عمه

"Onun her işine biz bakardık. Tam boy atınca annesinden gizlice kopardılar; dayıların hakkını amcanınki bastırdı."

Belâzürî, Muttalib'in karşılığını da verir [`T-500-dedegelis-19`]:

> يا سلم يا أخت بني النجار * ما ابن أخي بالهين المعار
> فاقني حياء ودعي التماري

"Ey Selmâ, ey Neccâr'ın kızı! Yeğenim ödünç verilecek önemsiz biri değil. Utan da çekişmeyi bırak." Bu şiirlerin o gün söylendiği doğrulanamaz. Çeviriler atlasındır.

### "Abdülmuttalib"

Muttalib Mekke'ye terkisinde bir çocukla girer. Adın kaynağı bu andır, ama sözü kimin söylediği değişir.

- İbn İshâk'ta Kureyş "Muttalib onu satın aldı" diye yakıştırır; Muttalib "O, kardeşim Hâşim'in oğlu" diye karşı çıkar [`T-500-dedegelis-02`].
- Taberî, Belâzürî ve Ya'kūbî'de soranlara "kölem" diyen Muttalib'in kendisidir [`T-500-dedegelis-12`, `T-500-dedegelis-19`, `T-500-dedegelis-24`].
- Vâkıdî'de öğle vakti giren Muttalib'i görenler "Bu, Muttalib'in kölesi" anlamında "Abdülmuttalib" der; Muttalib düzeltir [`T-500-dedegelis-09`].

"Abd" Arapçada köle ya da kul demektir. Olayı anlatan okunmuş metinler adı bu yanlış ya da şakalı tanıtmaya bağlar. Muttalib'in itirazı ada değil, çocuğun köle sanılmasınadır.

Ad uzmanı Hekmat Dirbas, bunun yanında ikinci bir açıklama aktarır: yetim çocuğa bakan kişinin adıyla "Abdü-" denmesi. Dirbas'ın bunun için gösterdiği kaynak, geç dönem yazarı el-Halebî'dir [`T-500-dedegelis-60`]. Ona göre ad bir hükümdara ya da ata kültüne bağlı görünmez; iki açıklama da bir himaye ilişkisi anlatır. Rivayetlerin tarih değeri hakkında ise hüküm vermez.

### Avlular ve dayılar

Muttalib, yeğenini babasının malına yerleştirir [`T-500-dedegelis-13`, `T-500-dedegelis-14`]. Sonra diğer amca Nevfel, Abdülmuttalib'in avlularını (kaynakta "rukh" ya da çoğulu "erkâh") alır [`T-500-dedegelis-14`, `T-500-dedegelis-20`].³ Kureyş ileri gelenleri amca ile yeğen arasına girmez. Genç adam Yesrib'deki dayılarına şiirle yazar. Taberî'de Ebû Es'ad b. Udes seksen atlıyla gelir, Nevfel'in başında kılıcını sıyırır ve avlu geri verilir [`T-500-dedegelis-14`]. Belâzürî sayı vermez, kalabalık bir silahlı topluluktan söz eder [`T-500-dedegelis-20`].

Belâzürî'nin yardım şiiri Abdülmuttalib'in ağzından şöyle başlar [`T-500-dedegelis-62`]:

> يا طول ليلي لأحزاني وأشغالي * هل من رسول إلى النجار أخوالي

"Kederden ve dertten gecem ne uzun! Dayılarım Neccâr'a haber götürecek kimse yok mu?" Şiir, Muttalib toprağa girince Nevfel'in mala saldırdığını söyler ve şöyle biter:

> فاستنفروا وامنعوا ضيم ابن أختكم * لا تخذلوه فما أنتم بخذال

"Harekete geçin, kız kardeşinizin oğlunu haksızlıktan koruyun. Onu yalnız bırakmayın; siz yalnız bırakan insanlar değilsiniz." Taberî aynı şiiri farklı okuyuşlarla verir [`T-500-dedegelis-62`].

Mekke'deki yerler için Ezrakî ayrı bir kayıt tutar. Hâşim'e ait Şi'b İbn Yûsuf'u Abdülmuttalib oğulları arasında bölüştürür; Muttalib oğullarının yurdu da ayrıca anılır [`T-500-dedegelis-40`]. Ezrakî bu yerleri Nevfel'in aldığı avlularla eşleştirmez.

Taberî burada dikkat çekici bir itirazı da saklar. Mûsâ b. Îsâ adlı bir yönetici, haberi Ensar'ın iktidardakilere yaranmak için anlattığını söyler. Ona göre Abdülmuttalib dışarıdan yardım istemeyecek kadar güçlüydü. Râvi, ondan üstün olanın da Ensar'ın yardımına ihtiyaç duyduğunu, yani Hz. Peygamber'i hatırlatır [`T-500-dedegelis-15`].

### Huzâa ile sözleşme

Neccâr'ın gelişi Huzâa'nın dikkatini çeker. Huzâa, Mekke'de Abdülmuttalib'in komşusudur ve kendisini de onun akrabası sayar. Dârü'n-Nedve'de bir ittifak belgesi yazılır ve Kâbe'ye asılır. Abdüşşems ve Nevfel oğulları katılmaz [`T-500-dedegelis-11`, `T-500-dedegelis-21`].⁴ Belgeyi koruma görevi vasiyetle Zübeyr'e, ondan Ebû Tâlib'e, ondan Abbas'a geçer [`T-500-dedegelis-11`].

Belâzürî ve Münammak'taki metin, Abdülmuttalib ile Huzâa'nın Amr kolu ve yanındakiler arasında bir karşılıklı yardım sözüdür [`T-500-dedegelis-21`, `T-500-dedegelis-22`]:

- **Süre:** «ما بل بحر صوفة», yani deniz bir yün tutamını ıslattıkça; güneş Sebîr dağına doğdukça.
- **Kapsam:** yaşlı yaşlıya, küçük küçüğe, hazır olan olmayana karşı sorumludur.
- **Onların payı:** Abdülmuttalib, karada ve denizde hak arayan herkese karşı onlara yardım eder.
- **Onun payı:** Huzâa da onu ve çocuklarını doğudaki ve batıdaki bütün Araplara karşı destekler.
- **Kefil ve yazan:** Allah kefil gösterilir; metni Ebû Kays b. Abdümenâf b. Zühre yazar.

Belgenin aslı elimizde yoktur; bu, sonraki kitaplarda aktarılan metindir.

Münammak bu ittifakın öncesine bir rüya koyar [`T-500-dedegelis-22`]. Huzâa'dan Hâcir adlı biri, Yesrib'de gördüğü rüyayı anlatır:

> رأيت كأن بني عبد المطلب يمشون فوق رؤس نخل يثرب ويطرحون التمر إلى الناس

"Abdülmuttalib'in oğullarını Yesrib'in hurma ağaçlarının tepesinde yürür ve insanlara hurma atar gördüm." Hâcir bunu, bu soydan büyük bir iş çıkacağına ve işin Yesrib'den doğacağına yorar. Anlatıcı, o sırada Abdülmuttalib'in yalnız bir oğlu olduğunu söyler. Rüyanın hicret bilindikten sonra kurulmuş olması mümkündür; bu atlasın notudur.

### Redmân ve sonrası

Muttalib ticaret için gittiği Yemen'de, Redmân'da ölür [`T-500-dedegelis-03`, `T-500-dedegelis-10`]. Sikâye ve rifâde, yani hacılara su ve yemek verme işi, Abdülmuttalib'e geçer [`T-500-dedegelis-04`]. Ya'kūbî'de bu devir daha Muttalib yola çıkarken sözle yapılır [`T-500-dedegelis-24`]. Ölüm sırası ise sorunludur.⁵

Görevin devri de tek biçimde anlatılmaz. Fâkihî'nin İbn İshâk'tan aktardığı haberde sikâye ve rifâde Muttalib'den sonra Abdülmuttalib'e geçer; Benî Esed ise rifâdeyi bir ara kendilerinden birinin yürüttüğünü söyler [`T-500-dedegelis-42`]. Ezrakî ise Hâşim'den sonra doğrudan Abdülmuttalib'i anar ve Muttalib'i atlar [`T-500-dedegelis-39`]. Fâkihî'deki Zührî'ye bağlanan başka bir söz, su görevini Muttalib oğullarına, yemek görevini Esed oğullarına verir [`T-500-dedegelis-43`].

### Uzun gölge

Yesrib bağı unutulmaz. Belâzürî'ye göre Abdülmuttalib dayılarını sık sık ziyaret eder [`T-500-dedegelis-19`]. Ezrakî'de Yemen kralı Seyf b. Zî Yezen ona "kız kardeşimizin oğlu mu?" diye sorar, o da evet der [`T-500-dedegelis-41`]. Zübeyr b. Bekkâr, şair Süveyd'in annesi Leylâ'yı "Abdülmuttalib'in teyzesi" diye tanıtır; akrabalık soy kitaplarında da izlenir [`T-500-dedegelis-48`]. Yıllar sonra Âmine, altı yaşındaki oğlunu Yesrib'e, "dayıları" Neccâr'a götürür ve dönüşte Ebvâ'da ölür [`T-500-dedegelis-05`, `T-500-dedegelis-30`]. Hicrette Hz. Peygamber, Neccâr'ı "Abdülmuttalib'in dayıları" diye anar ve onlara inerek onurlandırmak istediğini söyler [`T-500-dedegelis-29`]. Berâ'nın haberinde de ilk indiği ev "dedelerinin ya da dayılarının" yanıdır [`T-500-dedegelis-28`].

Bu, hicretin nedeninin bu akrabalık olduğunu göstermez. Kaynaklar akrabalığı anar; Yesriblilerle anlaşmanın siyasi gerekçesi ayrı olayların konusudur. Bu cümle atlasın notudur.

---

**Kenar notu 1.** Şartın üç biçimi birbirini dışlamaz; üçü de Selmâ'nın ailesinin güçlü konumunu söyler. Hangisinin asıl olduğu bilinmiyor. İbn Kesîr ikisini yan yana verir [`T-500-dedegelis-27`].

**Kenar notu 2.** Yirmi ya da yirmi beş yaş, Hâşim'e birkaç eşten çok çocuk yazan soy listeleriyle zor bağdaşır [`T-500-dedegelis-08`, `T-500-dedegelis-18`]. Bu, atlasın gözlemidir; kaynaklar bunu tartışmaz. İbn Hazm, Hâşim'in soyunun yalnız Abdülmuttalib'den sürdüğünü yazar [`T-500-dedegelis-49`].

**Kenar notu 3.** Münammak'ta avlular "Hâşim'e aitti" diye geçer [`T-500-dedegelis-22`]. Cümlenin devamı okunan metinde karışıktır.

**Kenar notu 4.** Huzâa ile sözleşmenin belge metni Belâzürî ve Münammak'ta verilir [`T-500-dedegelis-21`, `T-500-dedegelis-22`]. İbn Sa'd'ın anlatısı Nevfel olayını hiç anmaz [`T-500-dedegelis-11`].

**Kenar notu 5.** İbn İshâk'ta son ölen kardeş Nevfel'dir [`T-500-dedegelis-03`]. Taberî bir yerde Nevfel'i Muttalib'den önce öldürür [`T-500-dedegelis-17`]. Aynı Taberî, birkaç sayfa önce Ziyâd'ın "Nevfel sağ kalan son kişiydi" sözünü aktarır [`T-500-dedegelis-16`]. Nevfel önce öldüyse, Muttalib'den sonraki avlu kavgası olamaz.

---

## Modül V — Kur'an Bağlantısı ve 60 Nüzul Sıralaması Bandı

**Yok.** Kur'an'da Şeybe'nin Mekke'ye getirilişini, Selmâ'yı ya da Neccâr ile bu akrabalığı anan bir ayet bilinmiyor. Kureyş suresi altında okunan tefsirlerde de olayla ilişkilendirilen bir nüzul sebebi görülmedi [`T-500-dedegelis-54`, `T-500-dedegelis-55`, `T-500-dedegelis-56`].

- **Bağlantı derecesi:** `bag_yok`
- **Nüzul bandı:** İlgili sure olmadığı için çizilmez.

Hâşim'in kervanları Kureyş suresi çevresinde anlatılır; bu, `hasimticaret` olayının konusudur.

---

## Modül VI — Klasik Hadis, Siyer, Tarih ve Tabakât

### 6.1. Hadis

Getirilişi anlatan hadis bu dosyada bulunmadı. İki hadis yalnız akrabalığı anar.

| Kaynak | Cümle | Türkçesi | Tanık |
|---|---|---|---|
| Buhârî no 40, Berâ b. Âzib | نزل على أجداده، أو قال أخواله من الأنصار | Ensar'dan dedelerinin, ya da dayılarının yanına indi | `T-500-dedegelis-28` |
| Müslim 4/2310, hicret hadisi | أنزل على بني النجار، أخوال عبد المطلب، أكرمهم بذلك | Abdülmuttalib'in dayıları Benî Neccâr'a ineceğim, onları bununla onurlandırayım | `T-500-dedegelis-29` |

### 6.2. Siyer ve Tarih: temel cümleler

| Konu | Arapça | Kaynak | Tanık |
|---|---|---|---|
| Selmâ'nın şartı | حتى يشترطوا لها أن أمرها بيدها | İbn Hişâm 1/137 | `T-500-dedegelis-01` |
| Babanın şartı | ألا تلد ولدا إلا في أهلها | Taberî 2/247 | `T-500-dedegelis-12` |
| Annenin izni | لست بمفارقها إلا أن تأذن لي | İbn Hişâm 1/138 | `T-500-dedegelis-02` |
| Habersiz alma şiiri | انتزعوه غيلة من أمه | Belâzürî 1/65 | `T-500-dedegelis-19` |
| Adın doğuşu | عبد المطلب ابتاعه | İbn Hişâm 1/138 | `T-500-dedegelis-02` |
| Mûsâ b. Îsâ'nın itirazı | هذا شيء ترويه الأنصار تقربا إلينا | Taberî 2/249 | `T-500-dedegelis-15` |
| Gazze ağıtı | اودى بغزة هاشم لا يبعد | el-Muhabber 1/163 | `T-500-dedegelis-45` |
| Selmâ'nın bağımsızlığı | وأمرها بيدها إذا كرهت من رجل شيئا تركته | el-Egānî 15/47 | `T-500-dedegelis-50` |
| Yardım şiiri | هل من رسول إلى النجار أخوالي | Belâzürî 1/69 | `T-500-dedegelis-62` |
| Rüya | ليكونن لولده شأن | Münammak 1/87 | `T-500-dedegelis-22` |
| Görevin devri | ولي السقاية والرفادة بعد المطلب بن عبد مناف عبد المطلب بن هاشم | Fâkihî 5/182 | `T-500-dedegelis-42` |
| Atlayan anlatım | فقام بأمر السقاية بعده عبد المطلب بن هاشم | Ezrakî 1/109 | `T-500-dedegelis-39` |
| Geç özet | فقالت قريش: هذا عبد المطلب | Semhûdî 1/198 | `T-500-dedegelis-51` |

### 6.3. Tefsir

Kureyş suresi altında beş tefsir tarandı.

| Tefsir | Surede ne var? | Olaya bağ | Tanık |
|---|---|---|---|
| Mukātil, Taberî, Zemahşerî | Hâşim ve Gazze anılmaz | Yok | `T-500-dedegelis-56` |
| Begavî | Hâşim iki yolculuğu düzene koyar | Yalnız ticaret arka planı | `T-500-dedegelis-54` |
| Kurtubî | Dört kardeş ve ticaret güvenceleri; Hâşim'in kazancı paylaştırması | Yalnız ticaret arka planı | `T-500-dedegelis-55` |

Beşinde de Hâşim'in ölümü, Selmâ ya da Şeybe'nin getirilişi görülmedi. Râzî ve İbn Kesîr tefsirleri okunmadı.

---

## Modül VII — Aktarım Grupları ve Kanıt Sınırları

Aşağıdaki gruplar senet ya da derleme çizgisine göre ayrılmıştır. Birbirinden bağımsız oldukları gösterilmiş değildir; "bağımsız kol" sayısı verilmez.

```mermaid
flowchart TD
    E["Şeybe'nin Mekke'ye getirilişi"]
    E --> K1["Grup 1: İbn İshâk<br/>(T-500-dedegelis-02)"]
    E --> K2["Grup 2: Vâkıdî, İbn Sa'd<br/>(T-500-dedegelis-09)"]
    E --> K3["Grup 3: Hişâm b. el-Kelbî<br/>(T-500-dedegelis-11, T-500-dedegelis-16)"]
    E --> K4["Grup 4: Ensar yaşlıları<br/>(T-500-dedegelis-13)"]
    K1 --> D["Derlemeler: Taberî, Belâzürî,<br/>Ya'kūbî, İbn Kesîr"]
    K2 --> D
    K3 --> D
```

| Grup | Neyi destekler? | Sınırı | Tanık |
|---|---|---|---|
| **İbn İshâk** | Evlilik, izinle geliş, adın açıklaması, Redmân | Bu pasajda senet yok; avlu kavgası okunan sayfalarda yok | `T-500-dedegelis-02` |
| **Vâkıdî** | Sâbit'in haberi, üç gün, adın doğuşu | Olaydan yaklaşık üç yüzyıl sonra ölen bir derleyici yolu | `T-500-dedegelis-09` |
| **Kelbî** | Vasiyet, Huzâa ittifakı, avlu kavgası | Ayrıntıların bir bölümü şiirle taşınır | `T-500-dedegelis-16`, `T-500-dedegelis-21` |
| **Ensar** | İzin, nöbetleşe tanıma, dayıların yardımı | Ailenin kendi övüncü; Mûsâ b. Îsâ bu yüzden kuşku duyar | `T-500-dedegelis-13`, `T-500-dedegelis-15` |

Hadisler bu gruplara eklenmedi. Onlar olayı değil, sonradan bilinen akrabalığı anar [`T-500-dedegelis-28`, `T-500-dedegelis-29`].

### Yan aktarım yolları

Bunlar getirilişin yeni kolları değildir; tek tek ayrıntılara tanıklık eder.

| Yol | Ne taşır? | Tanık |
|---|---|---|
| Abdülmelik b. Muhammed ← Ziyâd ← İbn İshâk | Görevin Muttalib'den Abdülmuttalib'e geçişi; Grup 1'e bağlıdır | `T-500-dedegelis-42` |
| Zübeyr b. Ebû Bekr ← Muhammed b. Fadâle ← İbn Sem'ân ← İbn Şihâb | Görevlerin kollar arasında dağılımı | `T-500-dedegelis-43` |
| İbn İshâk ← Eyyûb b. Abdurrahman ← kavminden bir yaşlı | Selmâ'nın kavmini uyarması | `T-500-dedegelis-50` |
| İbn Şebbe ← Ebû Gassân | Cahiliye pazarları | `T-500-dedegelis-53` |

---

## Modül VIII — Çağdaş Epigrafi, Arkeoloji ve Birincil Eski Metinler Vitrini

- **Epigrafi:** Bu olayı, Hâşim'i ya da Abdülmuttalib'i tanıtan çağdaş bir yazıt bulunmadı. İki yazıt veri tabanında yalnız aşağıdaki biçimler arandı.

| Aranan | DASI (Güney Arabistan yazıtları ağırlıklı) | OCIANA (Kuzey Arabistan yazıtları) | Olayla bağ |
|---|---|---|---|
| mṭlb, ʿbdmṭlb | Bulunmadı | Bulunmadı | Yok |
| hs²m (Hâşim) | 1 Hadramevtçe soy adı | 2 Safaitik yazıt, başka kimseler | Kurulamaz |
| s²ybt (Şeybe) | 1 Katabanca baba adı | Bulunmadı | Kurulamaz |
| ḫzrg (Hazrec) | 1 Sebece erkek adı | Bulunmadı | Kurulamaz |

Tanıklar: `T-500-dedegelis-57`, `T-500-dedegelis-58`. Yalnız bu yazımlar tarandı; "yazıt yoktur" denemez. Arkeoloji yayını taranmadı.
- **İslam dışı metin:** Olayı anan bir Bizans, Süryani, Habeş ya da Fars metni bu dosyada okunmadı.
- **Sonuç:** Olayın anlatı tanıkları yalnız İslam dönemi Arapça metinleridir.

---

## Modül IX — Sinoptik Karşılaştırma ve Nicel Veri Analizi

"—" o anlatımda bu unsurun geçmediğini ya da okunan parçada görülmediğini gösterir.

| Boyut | İbn İshâk | Vâkıdî (İbn Sa'd) | Taberî birleşik | Ensar haberi | Belâzürî | Ya'kūbî |
|---|---|---|---|---|---|---|
| **Kim evlendirdi?** | Şart koşan kadın | Selmâ kendisi | Babası | — | Babası | — |
| **Muttalib, Hâşim'den** | küçük | büyük | — | — | — | — |
| **Haberi getiren** | — | Sâbit b. el-Münzir | Hâris oğullarından biri | Yoldan geçen | Adı yok | Tihâmeli |
| **Anne** | izin verdi | üç gün istedi | habersiz | izin verdi | habersiz | habersiz |
| **"Köle" sözü** | Kureyş | Kureyş | Muttalib | Muttalib | Muttalib ve halk | Muttalib |
| **Nevfel kavgası** | — | — | Var | Var | Var | — |
| **Tanık** | `T-500-dedegelis-02` | `T-500-dedegelis-09` | `T-500-dedegelis-12` | `T-500-dedegelis-13` | `T-500-dedegelis-19` | `T-500-dedegelis-24` |

Münammak da Nevfel kavgasını anlatır [`T-500-dedegelis-22`].

| Ayrıntı | Bir anlatım | Öteki anlatım | Tanık |
|---|---|---|---|
| Muttalib'den sonra görev | Muttalib, sonra Abdülmuttalib | Ezrakî Hâşim'den doğrudan Abdülmuttalib'e geçer | `T-500-dedegelis-42`, `T-500-dedegelis-39` |
| Amr'ın doğumu | el-Egānî: Hâşim evliliğinden önce | Süheylî: Hâşim'den sonra | `T-500-dedegelis-50`, `T-500-dedegelis-25` |
| Haberci | Tek kişi | Semhûdî: bir topluluk | `T-500-dedegelis-09`, `T-500-dedegelis-51` |

| Sayılan | Değer | Kaynak | Tanık |
|---|---|---|---|
| Kervandaki Kureyşli | 40 | Vâkıdî yolu | `T-500-dedegelis-06` |
| Hâşim'in ölüm yaşı | 25 ya da 20 | Belâzürî | `T-500-dedegelis-18` |
| Şeybe'nin yaşı | 7–8 | Taberî, Belâzürî | `T-500-dedegelis-12`, `T-500-dedegelis-19` |
| Mühlet | 3 gün | Vâkıdî | `T-500-dedegelis-09` |
| Yardıma gelen atlı | 80 | Taberî | `T-500-dedegelis-14` |

---

## Modül X — Kişi ve Kabile Ağı, Kıssa Köprüsü

```mermaid
flowchart TD
    Menaf["Abdümenâf"] --> Hasim["Hâşim"]
    Menaf --> Muttalib["Muttalib"]
    Menaf --> Nevfel["Nevfel"]
    Menaf --> Sems["Abdüşşems"]
    Umeyre["Umeyre bint Sahr"] --> Selma
    Uhayha["Uhayha"] --- Selma
    Selma --> Amr2["Amr, Ma'bed, Üneyse"]
    Selma --> Sifa["Şifâ"]
    Hasim --- Hind["Hind bint Amr<br/>Hazrec"]
    Hind --> Sayf["Sayfî, Ebû Sayfî"]
    Amr["Amr b. Zeyd<br/>Neccâr"] --> Selma["Selmâ"]
    Hasim --- Selma
    Selma --> AM["Şeybe / Abdülmuttalib"]
    Muttalib -.->|"getirir ve korur"| AM
    Nevfel -.->|"avlu kavgası"| AM
```

| Taraf | Rolü | Tanık |
|---|---|---|
| **Selmâ bint Amr** | Anne; evliliğinde söz sahibi | `T-500-dedegelis-01` |
| **Uhayha b. el-Cülâh** | Selmâ'nın öteki eşi; Amr ve Ma'bed'in babası | `T-500-dedegelis-06`, `T-500-dedegelis-25` |
| **Muttalib** | Amca, koruyucu; kaynaklarda "el-Feyz" diye de anılır | `T-500-dedegelis-09` |
| **Nevfel** | Avluları alan amca | `T-500-dedegelis-14` |
| **Benî Neccâr** | Dayılar | `T-500-dedegelis-20`, `T-500-dedegelis-29` |
| **Huzâa** | Sözleşmeli müttefik | `T-500-dedegelis-21` |
| **Abdüşşems oğulları** | Huzâa sözleşmesine katılmaz; Taberî'de Nevfel'in müttefiki olur | `T-500-dedegelis-11`, `T-500-dedegelis-14` |

Selmâ'nın Uhayha ile evliliğinin zamanı da tartışmalıdır. İbn İshâk ve el-Egānî bunu Hâşim'den önceye koyar [`T-500-dedegelis-01`, `T-500-dedegelis-50`]; Süheylî, Amr ve Ma'bed'in Hâşim'den sonra doğduğunu söyler [`T-500-dedegelis-25`]. İbn Habîb ve İbn Hazm çocukları sayar, sıra tartışmasına girmez [`T-500-dedegelis-46`, `T-500-dedegelis-49`]. Üneyse'yi Mus'ab ekler [`T-500-dedegelis-47`].

Süheylî ayrıca Yemen kralının Abdülmuttalib'i "kız kardeşimizin oğlu" diye karşıladığını anlatır. Gerekçesi, Hazrec'in Yemen kökenli sayılmasıdır [`T-500-dedegelis-26`].

Modern araştırmacı Michael Lecker, ailenin Hazrec bağlarını üç kadın üzerinden inceler: Sayfîlerin annesi, Selmâ ve Sevde. Sevde'nin annesi Selmâ'nın yeğenidir. Lecker, Sevde ile hicretten kısa süre önceki evliliğin bu bağı güçlendirdiğini savunur; Sayfîlerin annesinin de büyük ihtimalle cariye olduğunu söyler. Bunlar yalnız makale özetinden bilinir; gerekçeleri okunmadı [`T-500-dedegelis-59`].

**Kıssa köprüsü:** Yok. Olay bir sure ya da peygamber kıssasıyla birlikte geçmez.

---

## Modül XI — Modern Akademik Araştırmalar ve Açık Sorular

| Çalışma | Okunan | Ne katıyor? | Sınırı | Tanık |
|---|---|---|---|---|
| Lecker, "Genealogy and Politics" (2015) | Yalnız özet | Hazrec bağının siyasi kullanımı | Getirilişin tarihselliğini ele aldığı özetten anlaşılmaz | `T-500-dedegelis-59` |
| Dirbas, "ʿAbd al-Asad" (2016) | İlgili bölüm | "Abdülmuttalib" adının iki açıklaması | Asıl konusu başka bir addır | `T-500-dedegelis-60` |

Getirilişin tarihselliğini baştan sona inceleyen bir çalışma **okunmadı**. Bu, böyle bir çalışmanın olmadığı anlamına gelmez.

### Açık Sorular

1. Muttalib mi Hâşim'den büyüktü, Hâşim mi Muttalib'den?
2. Nevfel kavgası, Muttalib sağken mi, öldükten sonra mı oldu?
3. Dayıların yardımı anlatısı, Ensar'ın sonraki dönemde kendi payını öne çıkarmasından ne kadar etkilendi? Bu soruyu Taberî'deki Mûsâ b. Îsâ da sorar [`T-500-dedegelis-15`].
4. "Abdülmuttalib" adının anlatılan hikâyesi, addan sonra mı kuruldu?
5. Sikâye ve rifâde Muttalib'den mi geçti, yoksa bazı anlatımlar Muttalib'i yalnız kısalık için mi atlıyor?
6. Selmâ'nın Uhayha'dan çocukları Hâşim'den önce mi, sonra mı doğdu?
7. Hâcir'in rüyası ne zaman anlatılmaya başladı?

---

## Modül XII — Doğrulanmış Tanık Arşivi ve Okunmayanlar

Bu olay için `taniklar.jsonl` dosyasında 62 kayıt vardır: hadis 2, siyer ve tarih 47, tefsir 3, epigrafi 2, akademi ve veri 8. Kur'an ve eski metin kaydı yoktur.

| Aralık | İçerik |
|---|---|
| `01–05` | İbn Hişâm: evlilik, geliş, ölüm sırası, görevler, sonraki ziyaret |
| `06–11` | İbn Sa'd: çarşı, doğum, vasiyet, geliş, Redmân, Huzâa |
| `12–17` | Taberî: birleşik anlatı, Ensar haberi, Nevfel, itiraz, ittifak, ölüm sırası |
| `18–22` | Belâzürî ve Münammak |
| `23–27` | Ya'kūbî, Süheylî, İbn Kesîr |
| `28–30` | Buhârî, Müslim, Yûnus yolu |
| `31–32` | Yaş rivayetleri |
| `33–38` | Koordinat, hükümdar ve iklim verisi |
| `39–43` | Ezrakî ve Fâkihî |
| `44–50` | İbn Habîb, Mus'ab, Zübeyr, İbn Hazm, el-Egānî |
| `51–53` | Semhûdî |
| `54–56` | Kureyş suresi tefsirleri |
| `57–58` | DASI ve OCIANA aramaları |
| `59–60` | Lecker ve Dirbas |
| `61–62` | Taberî'de Gassân güvencesi; yardım şiiri |

### Okunmayan Kaynaklar

| Kaynak | Durum | Ne için gerekli? |
|---|---|---|
| TDV İslâm Ansiklopedisi, "Abdülmuttalib" ve ilgili maddeler | Okunmadı: robot engeli; aşılmadı | Türkçe akademik özet |
| Lecker, "Genealogy and Politics" tam metni | Okunmadı: yayıncıda kapalı; açık kopya görülmedi. Kurum sayfası robot denetimi istedi; aşılmadı | Özetteki savların gerekçesi |
| Lecker'in ilgili kitabı | Okunmadı: aramada çıkan kopyanın yayın izni belirsizdi; açılmadı | Aynı konu |
| Râzî ve İbn Kesîr, Kureyş suresi tefsiri | Okunmadı | Tefsirde olaya bağ olup olmadığı |
| Zübeyr b. Bekkâr'ın kitabının kayıp bölümleri | Okunmadı: yalnız korunan metin tarandı | Hâşim ve Selmâ anlatısı |
| Halebî, *es-Sîretü'l-Halebiyye* | Okunmadı: yalnız Dirbas'ın aktarımı görüldü | Adın ikinci açıklaması |
