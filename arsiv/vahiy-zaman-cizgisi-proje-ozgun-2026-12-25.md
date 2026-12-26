# Vahiy zaman çizgisi: proje dosyası

## 1. Temel fikir

Kur'an'daki peygamber kıssaları yalnızca geçmişi anlatmak için değil, indiği gün Hz. Muhammed'e ve çevresindekilere bir şey söylemek için anlatılmış olabilir. Proje bunu ayet ayet inceler.

Her kıssa için sorulacak soru: **O gün ne yaşanıyordu ve neden özellikle bu peygamberin, özellikle bu sahnesi anlatıldı?**

Örnek: İniş listesinde ilk işaret edilen peygamber Yunus'tur (Kalem 48). Hz. Muhammed görevinin başındadır, "mecnun" denmektedir. Ona "balık sahibi gibi olma" denir. Yani: bırakıp gitme, sabret.

İkinci soru: **Aynı peygamber yıllar sonra yeniden anlatıldığında ne değişti?** 610'ların başındaki Musa ile 620 dolayındaki Musa arasındaki fark görülmeli.

## 2. Çalışma sırası

1. **Önce veri.** Tasarım ve site en sona bırakıldı.
2. Peygamberlerle ilgili tüm ayetler iniş sırasına dizilir (ilk sürümü hazır, bkz. 3).
3. Her bölüm için kitaplara bakılır: iniş sebebi, tarih, koşullar, kıssayla ilgisi.
4. Her bölüm 610-632 çizgisine oturtulur.
5. Her peygamber için katmanlar karşılaştırılır.
6. Veri tamamlanınca site tasarlanır.

## 3. Eldeki veri dosyaları

Bu dosyayla birlikte projeye yüklenmeli:

- **peygamber-kissalari.csv**: 54 sure, 324 kayıt. Sure, ayet aralığı, peygamber, konu, anılma sebebi, sebebin dayanağı, iki listeye göre sıra. 191 kaydın sebebi "işlenecek".
- **ad-gecisleri.csv**: 25 peygamberin adının geçtiği tüm ayetler, Arapça metinle. Arapça metin taranarak üretildi.

Bilinen sınırlar:

- Bölümlerin başlangıç ve bitişi ile adı geçmeyen peygamberler elle belirlendi, tefsirle kontrol edilmeli.
- "Âdem" sayısına "Âdemoğulları" ifadeleri de dahil.
- Meal konmadı. Kullanılacak meal seçilmeli, telif izni kontrol edilmeli.

## 4. Sıralama ilkesi

- **Omurga:** geleneksel iniş (nüzul) listesi. Mushaf sırası değildir.
- **Sağlama:** Nöldeke sıralaması.
- Sonuç iki listede de çıkıyorsa **güçlü**, yalnızca birinde çıkıyorsa **tartışmalı** denir.
- Parça parça indiği bilinen sureler bölünür (örnek: Alak 1-5 ve kalanı).
- Kesin yıl bilinmiyorsa yıl uydurulmaz, aralık yazılır.

Şimdiye kadarki sonuçlar:

| Bulgu | İniş listesi | Nöldeke | Güven |
|---|---|---|---|
| Adı ilk geçenler | İbrahim ve Musa (A'la 19) | İbrahim ve Musa (A'la 19) | Güçlü |
| Adı verilmeden ilk işaret edilen | Yunus (Kalem 48) | Salih (Şems 13) | Tartışmalı |
| Musa'nın hikâyesi sondan başa mı açılıyor? | Kısmen | Hayır, Taha A'raf'tan önce | Tartışmalı |

Not: Kalem 48-50'nin Medine'de indiğini söyleyen bir görüş de var.

## 5. Zaman çizgisinin sabit noktaları

Tarihler siyer geleneğine dayanır, çoğu yaklaşıktır. Projede kaynakla doğrulanacak.

| Yıl | Olay | Koşul |
|---|---|---|
| 610 | İlk vahiy | Korku, yalnızlık, görevin başlangıcı |
| 610-613 | Gizli davet | Küçük bir çevre |
| 613 | Açık davet | Alay, "mecnun", "şair", "büyücü" suçlamaları |
| 615 | Habeşistan'a hicret | İşkence, yurttan ayrılma |
| 616 | Hz. Hamza ve Hz. Ömer'in Müslüman oluşu | Güç dengesinde değişim |
| 616-619 | Boykot | Açlık, tecrit |
| 619 | Hz. Hatice ve Ebu Talib'in ölümü, Taif | Korumasız kalma, reddedilme |
| 620-622 | Akabe görüşmeleri, İsra | Yeni bir yurt umudu |
| 622 | Hicret | Suikast planı, Mekke'den ayrılış |
| 624 | Bedir, kıblenin değişmesi | İlk savaş, Yahudilerle tartışmalar |
| 625 | Uhud | Yenilgi, kayıplar |
| 627 | Hendek | Kuşatma, iç gerilim |
| 628 | Hudeybiye | Barış, akrabalık sorunları |
| 630 | Mekke'nin fethi | Eski düşmanlarla karşılaşma |
| 631 | Heyetler yılı, Tebük | Hristiyanlarla görüşmeler |
| 632 | Veda haccı ve vefat | Tamamlanma |

## 6. Her kayıt nasıl işlenecek?

Her bölüm için altı katman doldurulur:

1. **Metin:** Sure, ayetler, peygamber, sahne.
2. **Tarih:** Dönem veya yıl aralığı, hangi kaynağa göre.
3. **Koşul:** O sırada Hz. Muhammed'in, Müslümanların ve karşı tarafın durumu.
4. **İniş sebebi:** Rivayet varsa ne diyor, hangi kitapta. Yoksa açıkça "özel rivayet bulunamadı".
5. **Bağ:** Kıssa o koşula ne söylüyor? Kime söylüyor: Peygamber'e mi, inananlara mı, karşı çıkanlara mı?
6. **Yenilik:** Aynı peygamberin önceki anlatımına göre ne eklendi, ne çıkarıldı, vurgu nereye kaydı?

Her kayda dayanak etiketi konur:

- **Ayette açık:** Bağı ayetin kendisi veya aynı surenin başka bir ayeti kuruyor.
- **Rivayet:** Bir iniş sebebi ya da siyer rivayeti söylüyor.
- **Müfessir:** Bir tefsir açıkça söylüyor, adı ve yeri yazılır.
- **Yorum:** Bağı biz kuruyoruz.

### Doldurulmuş örnek

- **Metin:** Kalem 48-50, Yunus, balık sahibi (adı geçmiyor)
- **Tarih:** Mekke'nin ilk yılları. İniş listesi 2, Nöldeke 18
- **Koşul:** Hz. Muhammed'e "mecnun" deniyor (68:2, 51)
- **İniş sebebi:** Bu ayete özgü rivayet ayrıca aranacak
- **Bağ:** Peygamber'e: hükmü bekle, sabret, onun gibi yapma
- **Yenilik:** İlk işaret, hikâyenin tamamı anlatılmıyor
- **Dayanak:** Ayette açık. İbn Âşûr da 48. ayette sabra teşvik ve sebat vurgusu yapar

## 7. Katman karşılaştırması: Musa ile başla

Musa en uygun ilk örnek: adı 136 kez geçiyor ve hem erken hem geç dönemde anlatılıyor. Aşağıdaki son sütun bir **varsayımdır**, kitaplarla sınanacak.

| İniş | Nöldeke | Yer | Bu katmanda ne var? | Sınanacak mesaj |
|---|---|---|---|---|
| 3 | 23 | Müzzemmil 15-16 | Adsız elçi, Firavun'un sonu | Görevin yeni değil, karşı çıkanın sonu belli |
| 8 | 19 | A'la 18-19 | Adı ve sayfaları | Mesaj öncekilerle aynı |
| 23 | 28 | Necm 36-38 | Sayfaların içeriği | Herkes kendi yükünü taşır |
| 37 | 49 | Kamer 41-42 | Firavun'un yalanlaması | Mekkelilere uyarı |
| 39 | 87 | A'raf 103-171 | Büyücüler, baskı, deniz, buzağı | Baskı altında sabır |
| 45 | 55 | Taha 9-98 | Ateş, korku, dua, kardeş desteği | Ağır yük altındaki elçiye teselli |
| 47 | 56 | Şuara 10-68 | Tartışma ve kurtuluş | İnanmıyorlar diye kendini tüketme |
| 49 | 79 | Kasas 3-46 | Bebeklik, kaçış, Medyen, dönüş | Yurdundan ayrılan geri döner |
| 51 | 84 | Yunus 75-93 | Az sayıda inanan, Firavun'un bedeni | Az kişinin inanması yenilgi değil |
| 60 | 78 | Mü'min 23-54 | Öldürme planı, gizli inanan adam | Koruyan biri çıkabilir |
| 63 | 61 | Zuhruf 46-56 | Firavun'un servetle övünmesi | Zenginlik elçiliğin ölçüsü değil |
| 69 | 69 | Kehf 60-82 | Bilge kul ile yolculuk | Olayların görünmeyen yüzü |
| 87 | 91 | Bakara 49-74 | İsrailoğullarının geçmişi | Muhatap artık Medine'deki Yahudiler |
| 90 | 103 | Ahzab 69 | Musa'nın incitilmesi | Muhatap artık Müslümanların kendisi |
| 112 | 114 | Maide 20-26 | Savaştan kaçınan topluluk | Topluluk sorumluluğu |

İlk araştırma sorusu: Mekke'de Musa **Firavun'un karşısındaki elçi** iken, Medine'de **kendi topluluğuyla uğraşan önder** hâline mi geliyor?

Musa'dan sonra sıra: İbrahim, Nuh, Yusuf, İsa, diğerleri.

## 8. Kaynaklar

### Tam metni toplu taranabilen tefsirler

Adres kalıbı: `https://raw.githubusercontent.com/spa5k/tafsir_api/main/tafsir/KITAP/SURE_NO.json`

| Kitap | KITAP adı | Ne için |
|---|---|---|
| Vâhidî, Esbâbü'n-nüzûl (İngilizce) | en-asbab-al-nuzul-by-al-wahidi | İniş sebepleri |
| Süyûtî, ed-Dürrü'l-mensûr | al-durr-al-manthur | Rivayetler |
| Taberî | ar-tafsir-al-tabari | En eski büyük tefsirlerden |
| Zemahşerî, Keşşâf | al-kashshaf-al-zamakhshari | Dil ve bağlam |
| Râzî | tafsir-al-razi | Kıssanın amacı, sureler arası bağ |
| Kurtubî | ar-tafseer-al-qurtubi | Rivayet ve hüküm |
| İbn Atıyye | al-muharrar-al-wajiz-ibn-atiyyah | Kıssanın Peygamber'le ilgisi |
| Bikâî, Nazmü'd-dürer | nazam-al-durar-al-biqa-i | Ayetler arası bağ |
| Ebüssuûd | tafsir-abi-al-su-ood | Teselli vurgusu |
| Âlûsî | tafsir-al-alusi | Geniş derleme |
| Şevkânî | fath-al-qadir-al-shawkani | Derleme |
| İbn Âşûr, et-Tahrîr ve't-tenvîr | ar-tafseer-tahrir-al-tanwir | Surenin sırası ve ortamı |
| İbn Kesîr | en-tafisr-ibn-kathir | Rivayet |
| Maârifü'l-Kur'ân | en-tafsir-maarif-ul-quran | Modern özet |

Vâhidî her sureyi kapsamıyor: ilgili 54 surenin 41'inde kaydı bulundu.

### Akademik çalışmalar

- Nüzûl Ortamı-Sûre-Kıssa İlişkisi (Kalem Sûresi Örneği): https://dergipark.org.tr/en/download/article-file/737679. Projenin fikrine en yakın çalışma, Yunus'un ilk tanıtılan peygamber olduğunu da belirtiyor.
- Taha suresi ve nüzul süreci: https://dergipark.org.tr/tr/download/article-file/613867
- Nüzûl-Sîret İlişkisi Bağlamında Yûsuf Kıssası: https://dergipark.org.tr/tr/download/article-file/2821680
- Hz. Dâvûd kıssalarında kıssa-siret ilişkisi (tez): https://gcris.pau.edu.tr/handle/11499/56913
- Tâlût-Câlût kıssası ve siyer bilgisi: https://www.acarindex.com/siyer-arastirmalari-dergisi/t-l-t-c-l-t-kissasi-orneginde-kur-an-in-anlasilmasinda-siyer-bilgisinin-onemi-101814

Bu çalışmaların yalnızca arama özetleri görüldü, tam metinleri projede okunacak.

### Eklenecekler

- İbn İshak / İbn Hişam, es-Sîre
- İbn Sa'd, Tabakât
- TDV İslâm Ansiklopedisi sure maddeleri: https://islamansiklopedisi.org.tr
- Mevdûdî, Tefhîmü'l-Kur'ân sure girişleri
- Derveze, et-Tefsîrü'l-hadîs (iniş sırasına göre yazılmış tefsir)
- Nöldeke, Geschichte des Qorāns
- Neuwirth'in Mekke dönemi sureleri üzerine çalışmaları

## 9. İlk taramadan notlar

19 kitap bir kez, yalnızca anahtar kelimeyle tarandı. Ayrıntılı okuma yapılmadı.

- **Taha 9:** İbn Atıyye, surede Musa kıssasının bütünüyle Peygamber'e karşılaştığı zorluklar için teselli olduğunu söylüyor.
- **Mü'min 23:** İbn Atıyye aynı kıssanın üç tarafa ayrı şey söylediğini belirtiyor: Peygamber'e teselli, Kureyş'e tehdit, inananlara umut. 6. bölümdeki "kime söylüyor" katmanı için iyi bir model.
- **Zuhruf 46:** Taberî, Firavun halkının gülmesini Kureyş'in alayıyla doğrudan eşleştiriyor.
- **Yunus 83:** Râzî, az kişinin inanmasının anılmasını Peygamber'in üzüntüsüne bağlıyor.
- **A'raf 138:** Bazı müfessirler bölümü Medine'deki Yahudilerle ilişkilendiriyor. Sure ise Mekke'de inmiş sayılıyor. Bu tür tarih uyuşmazlıkları ayrıca işaretlenmeli.

Uyarı: "Teselli" kelimesi bazen Musa'nın kendi kavmini teselli etmesini anlatıyor. Anahtar kelime sonucu tek başına kanıt sayılmaz, bölüm okunmalı.

## 10. Doğruluk kuralları

- Bağ kurmak kolaydır, her benzerlik kanıt değildir. Uymayan örnekler de yazılır.
- Döngüsel akıl yürütme yapılmaz: bir ayet önce olaya göre tarihlenip sonra o olaya kanıt gösterilmez.
- Kaynaklar çelişiyorsa ikisi de yazılır.
- Bulunamayan bilgi boş bırakılır.
- İnanç ifadesi ile tarih bilgisi ayrı tutulur.
- Ayet numaraları ve alıntılar metinden kontrol edilir.

## 11. Site için şimdiden bilinenler (sonra yapılacak)

- 610-632 zaman çizgisi ana sahne olacak.
- Üstte ayet, ortada peygamber, altta yıl ve anılma sebebi.
- 50 ayetlik bölümler ekranı bozmamalı: tek öz ayet görünür, tamamı istenirse açılır.
- Denenen taslaklar kullanışı zor veya zayıf bulundu. Sadelik ilk ölçüt.

## 12. Proje talimatı (projenin talimat alanına yapıştır)

> Bu projede Kur'an'daki peygamber kıssalarını iniş sırasına göre inceliyoruz. Amaç, her kıssanın indiği dönemde Hz. Muhammed'in içinde bulunduğu koşullarla ilişkisini bulmak ve aynı peygamberin farklı yıllardaki anlatımlarını katman katman karşılaştırmak. Proje dosyasındaki 6. bölümdeki altı katmanı ve dayanak etiketlerini kullan. Omurga geleneksel iniş listesi, sağlama Nöldeke. Tarih ve rivayet uydurma, bulamadığını açıkça söyle. Yorumu kaynaktan ayır. Türkçe, sade ve kısa yaz. Ben istemeden tasarıma veya siteye geçme. Tek seferde bir peygamber veya bir dönem işle.

## 13. Projedeki ilk mesaj (kopyala)

> Proje dosyasını ve iki CSV'yi oku. Musa ile başla: 7. bölümdeki ilk beş durağı 8. bölümdeki kitaplardan incele, altı katmanı doldur ve sonunda katmanlar arasındaki farkı özetle.
