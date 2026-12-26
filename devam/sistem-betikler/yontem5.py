P="/mnt/project-files/sistem/yontem/yontem.md"
m=open(P,encoding="utf-8").read()
def d(a,b):
    global m
    assert m.count(a)==1,(m.count(a),a[:70]); m=m.replace(a,b)
d("ve kıssadan hemen sonraki \"sabret\", \"sana anlatıyoruz\" türü ayetler de taranır. Müfessirler bağı çoğu zaman orada kurar.",
  "ve kıssadan hemen sonraki \"sabret\", \"sana anlatıyoruz\" türü ayetler de taranır. Kıssanın önündeki iki, ardındaki üç ayetin iniş rivayetlerine ayrıca bakılır. Müfessirler bağı çoğu zaman orada kurar.")
d("### Ölçüm: 56 liste, dört soy\n\nMushaf tertipleri ve konuya bakan listeler çıkınca oy kullanan dört soy kaldı.","### Ölçüm: 60 liste, beş soy\n\nMushaf tertipleri ve konuya bakan listeler çıkınca oy kullanan beş soy kaldı.")
d("| ayet-uzunlugu | metin | Bâzergân, Sadeghi, bizim ölçümümüz |","| ayet-uzunlugu | metin | Bâzergân, Sadeghi, bizim ölçümümüz |\n| muhammed-ali | siyer olayları ve ortak harfler | Muhammad Ali (1917), Ömer Rıza Doğrul (1934) |")
d("ortanca olarak 0,96, ayrı soylar arasında 0,50.\n\n**Dört soy, dört ayrı kanıt değildir.** Metne bakan üç soy ortak","ortanca olarak 0,97, ayrı soylar arasında 0,50.\n\n**Beş soy, beş ayrı kanıt değildir.** Metne bakan üç soy ortak")
d("Bu yüzden \"üçe bir\" bir çoğunluk sayılmaz.","Bu yüzden sayıca çoğunluk tek başına yetmez.")
d("**Sonuç:** 114 surenin 40'ında soylar uyumlu, 46'sında kısmen uyumlu, 28'inde ayrışık. Ayrışık olanlar arasında Kalem, Müzzemmil, Nâziât, A'râf, Kasas, Yûnus ve İsrâ var. Mûsâ'nın pasaj çiftlerinin %67'sinde bütün soylar aynı sırayı veriyor.",
"""**Bell ve Hirschfeld kayıtlı, ama oy kullanmıyor.** Bell yalnız Mûsâ pasajlarında okundu ve tarihi büyük ölçüde kıssanın kime seslendiğinden çıkarıyor. Hirschfeld de surelerin içeriğine bakıyor. İkisi de döngü yaratır.

**Sonuç:** 114 surenin 25'inde soylar uyumlu, 58'inde kısmen uyumlu, 31'inde ayrışık. Ayrışık olanlar arasında Kalem, Müzzemmil, Nâziât, A'râf, Kasas, Yûnus, İsrâ, Tâhâ ve En'âm var. Beşinci soy eklenince uyuşma azaldı; bu, önceki sayıların biraz iyimser olduğunu gösterir. Mûsâ'nın pasaj çiftlerinin %65'inde, İbrâhim'inkilerin %68'inde bütün soylar aynı sırayı veriyor.""")
d("bütün soylar bir sureyi A'dan önce koyuyorsa o sure A'nın en geç tarihinden sonra inmemiştir (`sina.py aralik`).",
"""bütün soylar bir sureyi A'dan önce koyuyorsa o sure A'nın en geç tarihinden sonra inmemiştir (`sina.py aralik`).

Bu aktarımın iki sınırı vardır:

- **Yalnız bütün surenin tarihi aktarılır.** Birkaç ayetin tarihi (örneğin Hadîd 16) öteki surelere sınır olamaz.
- **İki sureye aynı sırayı veren soy çekimser sayılır.** Dönem veren listeler aynı dönemdeki sureleri ayırmaz. Bu, karşı oy değildir. Sonuç için en az iki soyun sıra belirtmesi gerekir.""")
d("- Mekke surelerinde kıssadan bağımsız tek çıpa Rûm'dur. Onunla yalnız Ankebût'un alt sınırı 613'e çekilebildi.\n\nYani 56 liste",
"""- Mekke surelerinde kıssadan bağımsız tek çıpa Rûm'dur. Ondan başka hiçbir Mekke suresinin aralığı 610-622'den daralmadı. Önceki ölçümde Ankebût 613'ten başlıyordu; beşinci soy bunu kaldırdı.
- Âl-i İmrân 624-629'a daraldı, Ahzâb 622-632'ye genişledi.

Yani 60 liste""")
d("Kişi adı veren rivayetler (örneğin \"Velîd b. Mugīre hakkında indi\") bağı o kişiye değil, o tavra kurar.",
"""Kişi adı veren rivayetler (örneğin "Velîd b. Mugīre hakkında indi") bağı o kişiye değil, o tavra kurar.

### Hükmü tartışmalı bir zincir

Medine Yahudileriyle ilgili olay rivayetlerinin büyük bölümü tek yoldan gelir: İbn İshak, Muhammed b. Ebû Muhammed, Saîd b. Cübeyr ya da İkrime, İbn Abbas. Bu yol onlarca ayeti adı verilen kişilere bağlar.

- **Kabul edenler:** İbn Hacer "iyi" der (el-Ucâb 1/351), Süyûtî de öyle (el-İtkān 6/2336).
- **Zayıf sayanlar:** Elbânî. Muhammed b. Ebû Muhammed'in kim olduğu bilinmiyor.

Projede bu yol `ihtilafli` yazılır. Yalnız ona dayanan olay bağı ayakta kalabilir, ama güveni "düşük"ü aşamaz. Zincirin güvenilmez olduğu gösterilirse bu bağların hepsi birlikte düşer. Şu an sekiz bağ böyledir (Mûsâ'da altı, İbrâhim'de iki).

"Hüküm bulunamadı" demeden önce hadis derlemesinin dipnotuna bakılır. İlk taramada bu yapılmadığı için on dört rivayetin hükmü eksik kalmıştı.""")
d("Dört soyun en düşük ve en yüksek değerleri:","Beş soyun en düşük ve en yüksek değerleri:")
d("| Kendi topluluğu | +0,44 ile +0,67 | +0,58 ile +0,67 |","| Kendi topluluğu | +0,44 ile +0,67 | +0,57 ile +0,67 |")
d("| Hasımları | -0,21 ile -0,38 | -0,25 ile -0,28 | +0,03 ile -0,27 | Kayma ayakta, Mûsâ'ya özgü değil. Mekke içinde yok |","| Hasımları | -0,20 ile -0,38 | -0,22 ile -0,28 | +0,03 ile -0,27 | Tartışmalı: metne bakan soylarda belirgin değil. Mekke içinde yok |")
d("| Allah ile elçisi arasındaki ilişki | -0,28 ile -0,42 | +0,11 ile +0,23 | +0,03 ile -0,11 |","| Allah ile elçisi arasındaki ilişki | -0,28 ile -0,41 | +0,10 ile +0,24 | +0,03 ile -0,11 |")
d("Nöldeke soyu çıkarılınca birinci ve üçüncü sıra değişmiyor. İkinci sıra zayıflıyor: metin tarafında belirgin olmaktan çıkıyor, \"tartışmalı\"ya düşüyor.",
"""Nöldeke soyu çıkarılınca birinci ve üçüncü sıra değişmiyor. İkinci sıra ise listelere bağlı: dört soyla "ayakta" görünüyordu, beşinci soy eklenince "tartışmalı"ya, Nöldeke çıkınca "gösterilemedi"ye düşüyor. Bu yüzden bulgu sayılmıyor.

**Aynı ölçüm İbrâhim'de:** Kendi topluluğunun payı onda da artıyor (+0,56 ile +0,68, beş soyun beşinde) ve bu da ona özgü değil. Hasımlarının payında ve Allah ile elçisi arasındaki ilişkide değişim gösterilemedi. Yani son satırdaki azalma İbrâhim'de yok; Mûsâ'ya özgü görünmesini bu da destekliyor.""")
# 9
d("### Bütün Mûsâ bölümlerinde sonuç\n\nBeş duraktan sonra yöntem, Mûsâ'nın, kavminin ve Firavun'un geçtiği 93 bölümün hepsine uygulandı. 216 bağ yazıldı","### Bütün Mûsâ bölümlerinde sonuç\n\nBeş duraktan sonra yöntem, Mûsâ'nın, kavminin ve Firavun'un geçtiği 93 bölümün hepsine uygulandı. 227 bağ yazıldı")
d("| Ayette açık, yüksek | 29 | 25 | 1 | 55 |\n| Orta | 22 | 9 | 0 | 31 |\n| Düşük | 6 | 1 | 0 | 7 |","| Ayette açık, yüksek | 29 | 24 | 1 | 54 |\n| Orta | 22 | 11 | 0 | 33 |\n| Düşük | 6 | 0 | 0 | 6 |")
d("Mekke'de 47 bölüm karşı çıkanlara, 30 bölüm Peygamber'e, 8 bölüm inananlara dönük. Medine'de 24 bölüm Kitap ehline,","Mekke'de 48 bölüm karşı çıkanlara, 30 bölüm Peygamber'e, 8 bölüm inananlara dönük. Medine'de 25 bölüm Kitap ehline,")
d("**Dönem ve olay:** 66 iddia sınandı.","**Dönem ve olay:** 75 iddia sınandı.")
d("| Mekke sureleri | 25 | 1 | 21 | 3 |\n| Medine sureleri | 40 | 24 | 14 | 2 |","| Mekke sureleri | 27 | 2 | 22 | 3 |\n| Medine sureleri | 47 | 32 | 13 | 2 |")
d("Bu tablo dört uyarıyla okunmalı:\n\n1. **Ayakta kalan 26 bağın 13'ü aynı sözü söylüyor:** \"Medine'de Yahudilerle tartışma\". Bunlar on üç ayrı buluş değil, on üç bölümde görülen tek bir buluştur.",
"Bu tablo beş uyarıyla okunmalı:\n\n1. **Ayakta kalan 35 bağın 19'u aynı sözü söylüyor:** \"Medine'de Yahudilerle tartışma\". Bunlar on dokuz ayrı buluş değil, tek bir buluştur. Altısı yalnız yukarıdaki tartışmalı zincire dayanıyor ve güveni düşük.")
d("4. **Bağları yazan ve sınayan tek kişidir** (Claude). İkinci bir kodlama turu ve uzman gözü henüz yok.",
"""4. **Bağları yazan ve sınayan tek kişidir** (Claude). İkinci bir kodlama turu ve uzman gözü henüz yok.
5. **Mekke'de ayakta kalan iki bağ da Ahkāf suresindedir** (10. ayette Abdullah b. Selâm, 29-32'de cinlerin Kur'an dinlemesi). İkisi de düşük güvenlidir. Birincisi, ayetin Medine'de inip Mekke suresine konduğunu kabul eder.""")
d("### Açık kalan üç soru",
"""### İkinci boşluk: komşu ayetler ve dipnotlar

İbrâhim çalışılırken ilk taramanın iki yeri atladığı görüldü, Mûsâ'ya geri dönüldü.

- **Komşu ayet:** Âl-i İmrân 11 (Firavun ailesi) 12. ayete bakılmadan okunmuştu. 12. ayet için Ebû Dâvûd'un aktardığı rivayet, Peygamber'in Bedir'den sonra Kaynukā çarşısında Yahudileri uyardığını söyler. Müfessirlerin çoğu bunu benimser. Kıssa artık iki muhataba birden bağlı: Yahudiler ve Bedir'de yenilen Kureyş. İkisinin güveni de "orta"; Kureyş bağı önce "yüksek"ti. Sonra Mûsâ ve İbrâhim'in 196 komşu yeri tek tek tarandı.
- **Dipnot:** On dört rivayetin hükmü, hadis derlemesinin dipnotunda duruyordu. Saf suresinin inişini anlatan Abdullah b. Selâm rivayeti sahih çıktı; bu, Saf 5'e yeni bir olay bağı verdi (inananlar "en sevilen iş hangisi" diye sorar, orta güven).

### Bell'in karşı görüşü

Richard Bell (1939) uzun Mûsâ kıssalarının bugünkü biçimini Medine'nin ilk yıllarına koyar (A'râf, Yûnus, Hûd, İbrâhim, Meryem, Tâhâ, Enbiyâ, Mü'minûn, Şuarâ, Kasas, Secde, Mü'min, Fussilet, Zâriyât). Açıkça Mekke dediği üç yer Neml, Duhân ve Nâziât'tır; İsrâ 101-104 ile Necm 36-49 için "geç Mekke olabilir" der. Birçoğunun altında daha eski bir Mekke anlatımı bulunduğunu da kabul eder.

- **Dayanağı:** Kafiye kırılmaları, anlatım değişiklikleri ve kıssanın Yahudilere dönük dili. Sonuncusu döngüdür: Yahudilere sesleniyorsa Medine'dir, Medine'dir çünkü Yahudilere sesleniyor.
- **Haklıysa ne değişir?** Muhatap bağları değişmez, çünkü tarihe dayanmazlar. Mekke ile Medine karşılaştırması ise zayıflar, çünkü "Mekke" sütunundaki uzun kıssaların bir bölümü öbür sütuna geçer.
- **Bizim tutumumuz:** Beş soyun beşi de bu surelerin hepsini Mekke'ye koyuyor. Bell'in görüşü oy kullanmıyor, karşı görüş olarak kayıtlı duruyor.

### İbrâhim'in 44 bölümünde sonuç

110 bağ yazıldı. 44 bölümün hepsinde en az bir muhatap bağı ayakta.

| Bölümün en güçlü muhatap bağı | Mekke sureleri | Medine sureleri | Yeri tartışmalı | Toplam |
|---|---|---|---|---|
| Ayette açık, yüksek | 15 | 10 | 2 | 27 |
| Orta | 8 | 4 | 1 | 13 |
| Düşük | 2 | 2 | 0 | 4 |

Mekke'de 21 bölüm karşı çıkanlara, 17 bölüm Peygamber'e, 4 bölüm Kitap ehline dönük. Medine'de 9 bölüm Kitap ehline, 6 bölüm karşı çıkanlara, dörder bölüm Peygamber'e ve inananlara dönük. Mûsâ'dan farkı şu: Medine'de de karşı çıkanlara sesleniyor, çünkü İbrâhim hem Mekkelilerin hem Kitap ehlinin sahiplendiği ata.

| | Sınanan | Ayakta | Gösterilemedi | Çürüdü |
|---|---|---|---|---|
| Mekke sureleri | 6 | 0 | 6 | 0 |
| Medine sureleri | 24 | 13 | 9 | 2 |
| Yeri tartışmalı | 2 | 1 | 1 | 0 |

Ayakta kalan olay bağları: kıblenin değişmesi ve Ömer'in Makām-ı İbrâhim'i namaz yeri yapma isteği (Bakara 124-134), Yahudi önderlerin Kureyş'e "siz daha doğru yoldasınız" demesi (Nisâ 54-55), müşrik ana baba için bağışlanma sorusu (Tevbe 113-114), Hâtıb'ın mektubu (Mümtehine 4-6). İki bağ da yalnız tartışmalı zincire dayanıyor (Bakara 135-141, Nisâ 163-165). Çürüyenler: Bakara 135-141'in Necran heyetiyle birlikte inmesi ve Tevbe 113'ün Ebû Tâlib ölürken inmesi.

### Açık kalan üç soru""")
d("Uhud olduğu ise gösterilemedi. Uhud'u anan anlatı geç ve zincirsizdir.","Sahih rivayet sureyi \"en sevilen iş hangisi\" sorusuna bağlar, yıl vermez. Uhud olduğu ise gösterilemedi. Uhud'u anan anlatı geç ve zincirsizdir.")
d("Mûsâ'nın 216 bağı bir kez yazıldı ve bir kez denetlendi.","Mûsâ'nın 227, İbrâhim'in 110 bağı bir kez yazıldı ve bir kez denetlendi.")
d("sonucunu yalnız gelenek soyu veriyor, öteki üç soyda önce başka sureler geliyor. \"Adı ilk geçenler İbrâhim ve Mûsâ'dır\" sonucu dört soyun üçünde tutuyor; ayet uzunluğu soyu Nâziât'ı öne koyuyor","sonucunu yalnız gelenek soyu veriyor, ötekilerde önce başka sureler geliyor. \"Adı ilk geçenler İbrâhim ve Mûsâ'dır\" sonucu üç soyda tutuyor; ayet uzunluğu soyu Nâziât'ı öne koyuyor, Muhammed Ali soyu ikisini ayırmıyor")
d("- **Batılı listelerin çoğu ikinci elden alındı.**","- **Teselli dili tarih vermez.** Aynı yatıştırıcı söz Duhâ, İnşirâh, A'râf 2, Neml 70 ve Hicr 94-99'da da var. Mekke içinde \"teselli ediyor, öyleyse şu yıl\" denemez [conkor-rivayet].\n- **Batılı listelerin çoğu ikinci elden alındı.**")
import sys
open(sys.argv[1] if len(sys.argv)>1 else "/tmp/yontem_yeni.md","w",encoding="utf-8").write(m)
