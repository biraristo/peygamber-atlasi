p="/mnt/project-files/sistem/yontem/yontem.md"; a=open(p,encoding="utf-8").read()
def d(x,y):
    global a
    assert a.count(x)==1,(a.count(x),x[:60]); a=a.replace(x,y)
d('''| Bir olayda okunduğunu söyleyen rivayet | orta | Yalnız "bundan geç değil" der |''',
'''| Doğrudan zaman ya da yer söyleyen sağlam rivayet | yüksek | "Mekke'de, ben çocukken indi" (Hz. Âişe, Kamer 46) |
| Bir olayda okunduğunu söyleyen sağlam rivayet | yüksek | Yalnız "bundan geç değil" der; alt sınır hep 610 yazılır |''')
d('''"Bilinmiyor" geçerli bir nottur.''','''Güven, yazılan aralığa verilir. "610-622, yüksek" ile "616-618, düşük" aynı sure için birlikte doğru olabilir. Rivayetin sağlamlığı, bağlama uyumu ya da zaman tutarlılığı henüz bakılmadıysa güven "orta"yı aşamaz.

"Bilinmiyor" geçerli bir nottur.''')
d('''"Peygamber o gün bu ayeti okudu" rivayeti''','''Bazı rivayetler sebep anlatmaz, doğrudan zaman ya da yer söyler. Bunlar ayrı bir türdür (`tarih-bildirir`) ve tarih için sebep rivayetinden daha kullanışlıdır, çünkü çoğu zaman kıssanın konusuna dayanmaz. Yine de sorulur: söyleyen o yılları yaşamış mı, yoksa ayetin içeriğinden mi çıkarmış?

"Peygamber o gün bu ayeti okudu" rivayeti''')
d('''Tefsirlerin hepsi olaydan yüzyıllar sonradır.''','''Uzun bölümlerde tefsirin tamamı değil, ilgili cümleleri bütün hâlinde okunur. Bu kayıtlar `cumle-okundu` diye ayrılır. Kanıt sayılırlar, ama yüksek güven için en az bir tanığın bölümü baştan sona okunmuş olmalıdır.

Tefsirlerin hepsi olaydan yüzyıllar sonradır.''')
d('''Ayrım önemli. Kalem 48''','''Uzun kıssada muhatap bölümden bölüme değişir. A'râf 103-171'de önce Mekkeliler, sonra inananlar, sonunda Yahudiler vardır. Böyle yerlerde her bölüm için ayrı bağ yazılır.

Ayrım önemli. Kalem 48''')
d('''"Zayıfladı" notu, rakip açıklama aynı olguyu aynı ölçüde iyi açıkladığında verilir.''','''Sonuç notları:

| Not | Anlamı |
|---|---|
| ayakta | Sınandı, tuttu |
| zayıfladı | Rakip açıklama aynı olguyu aynı ölçüde iyi açıklıyor |
| gösterilemedi | Kanıt bu düzeyi taşımıyor, ama aksi de gösterilmedi |
| çürüdü | Aksini gösteren kanıt var |
| bağ bulunamadı | Arandı, hiçbir düzeyde bağ çıkmadı |''')
i=a.index("**Kör eşleştirme:**")
a=a[:i]+'''İlk ölçüm yapıldı, ama yalnız tek bir soyla (ortalama ayet uzunluğu). "İlişki" +1'e yaklaştıkça konunun payı geç surelerde artar, -1'e yaklaştıkça azalır.

| Konu | Mûsâ | Öteki peygamberler |
|---|---|---|
| Elçinin kendi topluluğu | +0,64 (rastlantı olasılığı 0,001'den az) | +0,61 (0,001'den az) |
| Elçinin hasımları | -0,35 (0,014) | -0,27 (0,067) |

Kendi topluluğuyla uğraşma payı geç surelerde gerçekten artıyor. Ama aynı artış öteki peygamberlerde de var. Yalnız Hz. Îsâ'dan kaynaklanmıyor, İbrâhim'de tek başına +0,63; Nûh'ta ise belirgin değil. Bu yüzden değişim şimdilik Mûsâ'ya özgü sayılamaz. Kesin karar için en az iki bağımsız sıralama soyu gerekir.

**Kodlama uyuşması:** Mûsâ'nın 624 ayeti iki ayrı turda, birbirini görmeden işaretlendi. Uyuşma, elçinin kendi topluluğu konusunda 0,94, hasımları konusunda 0,84, Allah ile elçisi arasındaki ilişkide 0,75, ailede 0,67. Hepsi 0,60 sınırının üstünde. Tek tek motiflerde üçünün tanımı gevşek çıktı (elçinin hatası, topluluğun ayrılığa düşmesi, ailede inanç ayrılığı); tanımları netleştirildi.

'''+a[i:]
i=a.index("## 9. Eleştirinin")
a=a[:i]+'''## 9. Beş Mûsâ durağında deneme

Yöntem, proje dosyasındaki ilk beş durakta baştan sona uygulandı. On iki bağ yazıldı.

| Durak | Kilitli tarih | Kime ne söylüyor? | Güven | Dönem ya da olay bağı |
|---|---|---|---|---|
| Müzzemmil 15-16 | 610-622, orta | Mekkelilere: elçiyi yalanlarsanız sonunuz Firavun gibi olur | yüksek | "Görevin ilk günlerine cevap" gösterilemedi |
| A'lâ 18-19 | 610-622, orta | Karşı çıkanlara: bu söz yeni değil, İbrâhim'in ve Mûsâ'nın sayfalarında da vardı | orta | Denenecek somut bir iddia çıkmadı |
| Necm 36-49 | 610-622, orta | Yüz çeviren kişiye: herkes kendi yükünü taşır | yüksek | "Velîd b. Mugīre olayı üzerine indi" gösterilemedi; beş ayrı ad var |
| Kamer 41-42 | 610-622, yüksek | Mekkelilere: siz onlardan iyi değilsiniz | yüksek | "Bedir günü indi" çürüdü |
| A'râf 103-137 | 610-622, orta | Karşı çıkanlara uyarı; inananlara üstü kapalı müjde | orta; düşük | Aranmadı, ayırt edici öge yok |
| A'râf 138-162 | 610-622, orta | (muhatap açık değil) | | "Medine'deki Yahudilere karşı teselli" çürüdü |
| A'râf 163-171 | 610-632, düşük | Yahudilere: atalarınızın cumartesi yasağını çiğnemesini hatırlayın | orta | "Medine'deki tartışmaya cevap" gösterilemedi |

**Sonuç: 6 muhatap bağının altısı da ayakta, 6 dönem ve olay bağının hiçbiri ayakta değil** (4'ü gösterilemedi, 2'si çürüdü).

Çıkan ders: bu beş durakta kıssanın kime ne söylediği iyi biliniyor, hangi yılın olayına cevap verdiği bilinmiyor. Erken surelerdeki kısa anılmalar bütün Mekke yıllarına uyuyor.

Denemenin yöntemde değiştirdikleri:

- Doğrudan zaman söyleyen rivayetler ayrı bir tür oldu.
- "Gösterilemedi" ile "çürüdü" ayrıldı.
- Uzun kıssalarda bağ, pasajın bir bölümüne yazılabiliyor.
- Aynı derlemedeki iki ayrı rivayet artık iki ayrı kök sayılıyor; önce yanlışlıkla birleşiyordu.
- Bir müfessir bağının "orta" alması için en az iki bağımsız küme şartı denetim aracına girdi.

'''+a[i:]
for x,y in(("## 12. Uzman","## 13. Uzman"),("## 11. Bilinen","## 12. Bilinen"),("## 10. Bizim","## 11. Bizim"),("## 9. Eleştirinin","## 10. Eleştirinin")): d(x,y)
d("Uyuşma oranı olduğundan yüksek çıkabilir.","Yukarıdaki 0,94 gibi oranlar bu yüzden iki ayrı insanın uyuşması gibi okunmamalıdır.")
open(p,"w",encoding="utf-8").write(a)

import csv
p="/mnt/project-files/sistem/veri/motifler.sistem.csv"; r=list(csv.DictReader(open(p)))
Y={"elcinin-hatasi":"Elçinin kendi yanlışı, pişmanlığı ya da bağışlanma dilemesi. Sınanma, sabırsızlık ya da soru sorma tek başına yetmez.",
"topluluk-ihtilafi":"Kitap ya da elçi geldikten sonra o topluluğun kendi içinde bölünmesi, kitabı gizlemesi ya da taşımaması. Elçinin yaşadığı günlerdeki itaatsizlik buraya değil 'topluluk-itaatsizligi'ne girer.",
"aile-ayriligi":"Elçinin baba, oğul ya da eşinin inanmaması. Elçi olmayan kişilerin ailesi (Firavun'un eşi gibi) buraya girmez."}
for x in r: x["tanim"]=Y.get(x["motif_id"],x["tanim"])
with open(p,"w",newline="",encoding="utf-8") as f:
    w=csv.DictWriter(f,r[0].keys(),lineterminator="\n"); w.writeheader(); w.writerows(r)
