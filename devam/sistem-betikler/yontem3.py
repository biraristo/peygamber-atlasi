p="/mnt/project-files/sistem/yontem/yontem.md"; a=open(p,encoding="utf-8").read()
def d(x,y):
    global a
    assert a.count(x)==1,(a.count(x),x[:70]); a=a.replace(x,y)
def kes(b,s,y):
    global a
    i=a.index(b); j=a.index(s,i); a=a[:i]+y+a[j:]
kes("Nöldeke bu yüzden \"sağlama\" değil","Sonuç sözleri:\n\n| Söz | Ne zaman |",'''### Ölçüm: 56 liste, dört soy

Mushaf tertipleri ve konuya bakan listeler çıkınca oy kullanan dört soy kaldı.

| Soy | Neye dayanıyor? | Örnek listeler |
|---|---|---|
| rivayet-iskeleti | gelenek | İbn Abbas, Câbir b. Zeyd, Zührî, Kelbî, Mukātil, Mısır listesi, İbn Âşûr, Derveze |
| noldeke | metin | Weil, Nöldeke, Rodwell, Blachère, Grimme |
| muir | metin | Muir |
| ayet-uzunlugu | metin | Bâzergân, Sadeghi, bizim ölçümümüz |

Bütün rivayet listeleri aynı iskeleti taşıdığı için tek oydur. Aynı soydaki iki liste arasındaki benzerlik (Kendall tau, 1 aynı demek) ortanca olarak 0,96, ayrı soylar arasında 0,50.

**Dört soy, dört ayrı kanıt değildir.** Metne bakan üç soy ortak bir varsayım taşır: kısa ayetli sure eskidir. Nöldeke ile ayet uzunluğu arasındaki benzerlik 0,79. Bu yüzden "üçe bir" bir çoğunluk sayılmaz. Bir sonucun ayakta sayılması için hem gelenek hem metin tarafında belirgin olması istenir.

Nöldeke orta Mekke dönemini kısmen uzun peygamber kıssalarına bakarak ayırır. Kıssayla ilgili her ölçüm bu yüzden bir kez de o soy çıkarılarak yapılır (`--haric=noldeke`).

**Kısmi listeler:** Yalnız erken Mekke'yi dizen bir listenin son suresi "en geç sure" değildir. Kısmi ve parçalı listeler, sureleri tam listelerde kapladıkları yere oturtularak ortak ölçeğe çevrilir.

**Sonuç:** 114 surenin 40'ında soylar uyumlu, 46'sında kısmen uyumlu, 28'inde ayrışık. Ayrışık olanlar arasında Kalem, Müzzemmil, Nâziât, A'râf, Kasas, Yûnus ve İsrâ var. Mûsâ'nın pasaj çiftlerinin %67'sinde bütün soylar aynı sırayı veriyor.

''')
d('''(`sina.py aralik`).''','''(`sina.py aralik`).

### Tarihlere etkisi

`sina.py tarih-yaz` her sureye bir aralık hesaplar. Sonuç açık:

- 86 sure bütün soylarda Mekkî, 22 sure bütün soylarda Medenî, 6 sure tartışmalı (Ra'd, Hac, Rahmân, İnsân, Beyyine, Zilzâl).
- Medine surelerinin çoğunda Enfâl (Bedir) ve Fetih (Hudeybiye) sayesinde aralık birkaç yıl daraldı.
- Mekke surelerinde kıssadan bağımsız tek çıpa Rûm'dur. Onunla yalnız Ankebût'un alt sınırı 613'e çekilebildi.

Yani 56 liste bir araya gelince bile **bir Mekke suresine yıl vermek mümkün değildir.** Mekke için söylenebilen, surelerin birbirine göre sırasıdır; o da yalnız soyların uyuştuğu yerlerde.''')
kes("**Ağırlık kayması:** \"Rol değişti mi?\"","**Kodlama uyuşması:** Mûsâ'nın 624",'''**Ağırlık kayması:** "Rol değişti mi?" yerine "bir konunun payı ne kadar arttı?" diye sorulur. Pay, o konuya giren ayetlerin pasajdaki oranıdır. Üç soru ayrı ayrı sorulur:

1. **Kayma rastlantı mı?** Sureler 5000 kez karıştırılır, aynı kaymanın kendiliğinden çıkma olasılığı bulunur. Bütün soylarda aynı yönde, hem gelenek hem metin tarafında belirgin olmalıdır.
2. **Bu peygambere özgü mü?** Öteki peygamberlerle arasındaki **fark** doğrudan ölçülür. "Mûsâ'da belirgin, ötekilerde değil" demek yetmez; bu, ikisinin farklı olduğunu göstermez. Sureler yeniden çekilerek farkın %95 aralığı bulunur, aralık sıfırı içeriyorsa özgü denmez.
3. **Mekke'nin içinde de var mı?** Ölçüm yalnız tartışmasız Mekkî surelerle yinelenir (`--mekki`).

"İlişki" +1'e yaklaştıkça konunun payı geç surelerde artar, -1'e yaklaştıkça azalır. Dört soyun en düşük ve en yüksek değerleri:

| Konu | Mûsâ | Öteki peygamberler | Mekke içinde (Mûsâ) | Sonuç |
|---|---|---|---|---|
| Kendi topluluğu | +0,44 ile +0,67 | +0,58 ile +0,67 | +0,17 ile +0,65 | Kayma ayakta, Mûsâ'ya özgü değil. Mekke içinde tartışmalı |
| Hasımları | -0,21 ile -0,38 | -0,25 ile -0,28 | +0,03 ile -0,27 | Kayma ayakta, Mûsâ'ya özgü değil. Mekke içinde yok |
| Allah ile elçisi arasındaki ilişki | -0,28 ile -0,42 | +0,11 ile +0,23 | +0,03 ile -0,11 | Kayma ayakta ve **Mûsâ'ya özgü görünüyor**. Mekke içinde yok |

Nöldeke soyu çıkarılınca sonuçların hiçbiri değişmiyor.

- **Birinci sıra**, ilk varsayımın yarısını doğruluyor: kendi topluluğuyla uğraşan elçi Medine'de öne çıkıyor. Ama bu bütün peygamberlerde böyle.
- **Üçüncü sıra** beklenmedik bir bulgu. Allah'ın Mûsâ'yı çağırdığı, yatıştırdığı, ona mucize ve kitap verdiği sahneler Medine'de azalıyor, öteki peygamberlerde azalmıyor. Bu soru önceden sorulmamıştı, birkaç konu birden denenirken çıktı. O yüzden **keşif** sayılır, kesin bulgu değil; ayrı bir sınamayla doğrulanmalı.
- **Mekke içinde** gelenek listeleri belirgin bir değişim göstermiyor (+0,17), metne bakan listeler gösteriyor. Aradaki fark, uzun ayetli surelerin hem geç sayılmasından hem topluluk konularını daha çok işlemesinden gelebilir. Şimdilik "Mekke yılları boyunca Mûsâ değişti" denemez.

''')
d('''| Tek bir iniş listesi seçilmeli |''','''| İki listenin uyuşması güven verir (proje dosyasının ilk hâli) | Örnekle sınandı. "İlk işaret edilen peygamber Yûnus'tur" sonucunu yalnız gelenek soyu veriyor, öteki üç soyda önce başka sureler geliyor. "Adı ilk geçenler İbrâhim ve Mûsâ'dır" sonucu dört soyun üçünde tutuyor; ayet uzunluğu soyu Nâziât'ı öne koyuyor |
| Tek bir iniş listesi seçilmeli |''')
d('''- Kayma hesabı için en az 6 sure.''','''- Kayma hesabı için en az 6 sure, farkın aralığı için 1000 yeniden çekim.''')
d('''- **Sureler tek parça sayılıyor.** Parça parça inenlerde sonuç bulanıklaşır.''','''- **Sureler çoğunlukla tek parça sayılıyor.** Yalnız Bâzergân ve Sadeghi sureleri böler. Parça parça inenlerde sonuç bulanıklaşır; Ahzâb'da Hendek'i anan bölüm ile Mûsâ'yı anan bölüm aynı tarihte sayılıyor.
- **"Mekkî" etiketi kıssadan bütünüyle bağımsız değil.** Klasik işaretlerden biri geçmiş kavimlerin anlatılmasıdır. Bu yüzden listelerden gelen tarihler "orta" güveni aşamaz.
- **Batılı listelerin çoğu ikinci elden alındı.** Weil'in Şuarâ ve Hicr için verdiği yer şüpheli.''')
open(p,"w",encoding="utf-8").write(a)

p="/root/is/proje_sablon.md"; a=open(p,encoding="utf-8").read()
d('''| Bulgu | İniş listesi | Nöldeke | Durum |
|---|---|---|---|
| Adı ilk geçenler | İbrâhim ve Mûsâ (A'lâ 19) | İbrâhim ve Mûsâ (A'lâ 19) | İki liste uyumlu, öteki soylar bekleniyor |
| Adı verilmeden ilk işaret edilen | Yûnus (Kalem 48) | Sâlih (Şems 13) | Tartışmalı |
| Mûsâ'nın hikâyesi sondan başa mı açılıyor? | Kısmen | Hayır, Tâhâ A'râf'tan önce | Tartışmalı |

"İlk işaret edilen peygamber Yûnus'tur" sonucu Kalem'in 2. sırada olmasına bağlıdır ve bu yer sağlam değildir. Câbirî sureyi 35. sıraya taşır.''','''56 liste toplandı. Mushaf tertipleri ve konuya bakan listeler çıkınca dört soy kaldı: **rivayet listeleri** (geleneğe dayanır), **Nöldeke**, **Muir** ve **ayet uzunluğu** (metne dayanır). Metne dayanan üçü "kısa ayetli sure eskidir" varsayımını paylaştığı için üçe bir çoğunluk kanıt sayılmaz.

| Bulgu | Rivayet listeleri | Metne dayanan üç soy | Durum |
|---|---|---|---|
| Adı ilk geçenler İbrâhim ve Mûsâ'dır (A'lâ 19) | Evet | İkisinde evet; ayet uzunluğu Nâziât'taki Mûsâ'yı öne koyuyor | Büyük ölçüde uyumlu. Mûsâ dört soyda da en başta |
| Adı verilmeden ilk işaret edilen Yûnus'tur (Kalem 48) | Evet | Hiçbirinde; önce Şems (Sâlih), Tîn ya da Nâziât geliyor | Yalnız geleneğe dayanıyor |
| Tâhâ, A'râf'tan önce | Hayır | Üçünde de evet | Tartışmalı |
| Tâhâ, Kasas'tan önce | Evet | Üçünde de evet | Uyumlu |

114 surenin 40'ında soylar uyumlu, 46'sında kısmen uyumlu, 28'inde ayrışık.

"İlk işaret edilen peygamber Yûnus'tur" sonucu Kalem'in 2. sırada olmasına bağlıdır ve bu yer sağlam değildir. Câbirî sureyi 35. sıra dolayına taşır.''')
d('''Mekke yıllarının çoğu "orta" ya da "düşük". Bu yüzden bir kıssayı Mekke'nin tek bir yılına bağlamak çoğu zaman mümkün değildir. En çok''','''Mekke yıllarının çoğu "orta" ya da "düşük". 56 liste bir araya gelince bile Mekke surelerinden yalnız Ankebût'un aralığı daralabildi (613-622), ötekiler 610-622 olarak kaldı. **Bir Mekke suresine tek bir yıl vermek bugünkü kanıtla mümkün değildir.** Söylenebilen, surelerin birbirine göre sırasıdır. Medine surelerinde aralık çoğunlukla birkaç yıla iniyor.

En çok''')
d('''- **Tarih:** Mekke dönemi, yılı bilinmiyor. İniş listesi 2, Nöldeke 18, Câbirî 35. Medine diyen görüş de var''','''- **Tarih:** Mekke dönemi, yılı bilinmiyor. Mısır listesi 2, Nöldeke 18, Muir 52. Soylar ayrışık. Medine diyen görüş de var''')
i=a.index("Kayma büyük ve gerçek. Yine de iki uyarı var:"); i=a.rindex("\n",0,i)+1; j=a.index("### İlk seçki")
a=a[:i]+'''Ayetler iki ayrı turda işaretlendi, oranlar birbirinden en çok iki puan ayrıldı. Sonra dört bağımsız sıralama soyuyla sınandı:

- **Kayma gerçek.** Dört soyun dördünde de var, Nöldeke çıkarılınca da değişmiyor.
- **Mûsâ'ya özgü değil.** Öteki peygamberlerin kıssalarında da aynı güçte. Medine'de bütün elçiler daha çok kendi topluluklarıyla anlatılıyor.
- **Mekke içinde gösterilemedi.** "610'ların başındaki Mûsâ ile 620 dolayındaki Mûsâ farklı" demek için sıralamalar yeterince uyuşmuyor. Metne dayanan listeler değişim gösteriyor, rivayet listeleri göstermiyor.
- **Kendi topluluğuyla uğraşan Mûsâ Mekke'de de var** (A'râf ve Tâhâ'daki buzağı). Rol yeni doğmuyor, ağırlığı artıyor.

**Beklenmedik bir ipucu:** Allah'ın Mûsâ'yı çağırdığı, yatıştırdığı, ona mucize ve kitap verdiği sahnelerin payı Medine'de azalıyor. Öteki peygamberlerde azalmıyor. Bu, şu ana kadar Mûsâ'ya özgü görünen tek değişim. Önceden sorulmuş bir soru olmadığı için ayrıca doğrulanacak.

'''+a[j:]
d('''Sıra numaraları sıralama tabloları gelince doğrulanacak.

| İniş | Nöldeke |''','''"İniş" sütunu Mısır listesidir. Sıra numaraları 56 listeyle karşılaştırıldı, hepsi doğru çıktı. Son sütundaki "sıra", dört soyun surenin yerinde uyuşup uyuşmadığını söyler.

| İniş | Nöldeke |''')
sinif={"Müzzemmil 15":"ayrışık","A'lâ 18":"uyumlu","Necm 36":"kısmen uyumlu","Kamer 41":"uyumlu","A'râf 103":"ayrışık","Tâhâ 9":"kısmen uyumlu","Şuarâ 10":"uyumlu","Kasas 3":"ayrışık","Yûnus 75":"ayrışık","Mü'min 23":"kısmen uyumlu","Zuhruf 46":"uyumlu","Kehf 60":"uyumlu","Bakara 49":"uyumlu","Ahzâb 69":"uyumlu","Mâide 20":"uyumlu"}
L=a.split("\n"); n=0
b=next(i for i,x in enumerate(L) if x.startswith("| İniş | Nöldeke | Yer"))
L[b]+=" Sıra |"; L[b+1]+="---|"
for k in range(b+2,b+17):
    s=next(v for x,v in sinif.items() if f"| {x}-" in L[k] or f"| {x} |" in L[k]); L[k]+=f" {s} |"; n+=1
assert n==15; a="\n".join(L)
d('''| Sıralama listeleri | Sürüyor. Gelince tarihler daraltılacak, kayma yeniden ölçülecek |''','''| Sıralama listeleri | 56 liste sistemde, tarihler ve kayma bunlarla ölçüldü. Bell ve Hirschfeld aranıyor |''')
d("şu an 179 kaynak var","şu an 230'dan çok kaynak var")
d('''| Uzman kontrolü | Başlamadı''','''| 114 surenin tarih aralığı | Tamam. Mekke sureleri için yıl verilemiyor |
| Uzman kontrolü | Başlamadı''')
open(p,"w",encoding="utf-8").write(a)
