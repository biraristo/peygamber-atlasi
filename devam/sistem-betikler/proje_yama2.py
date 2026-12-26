# Proje dosyasının şablonunu Mûsâ düzeltmeleri ve İbrâhim sonucuyla günceller (bir kez çalışır).
P="/root/is/proje_sablon.md"
m=open(P,encoding="utf-8").read()
def d(a,b):
    global m
    assert m.count(a)==1,(m.count(a),a[:70]); m=m.replace(a,b)
d("Sürüm 2.1, 26 Aralık 2026. Bu sürümde Mûsâ'nın 93 bölümünün hepsinin sonucu eklendi (7. bölüm).","Sürüm 2.2, 26 Aralık 2026. Bu sürümde İbrâhim'in 44 bölümünün sonucu eklendi, Mûsâ'nın sayıları düzeltildi (7. bölüm).")
d("Surenin başı ve sonu da taranır, müfessirler bağı çoğu zaman orada kurar.","Surenin başı ve sonu ile komşu ayetler de taranır, müfessirler bağı çoğu zaman orada kurar.")
d("56 liste toplandı. Mushaf tertipleri ve konuya bakan listeler çıkınca dört soy kaldı: **rivayet listeleri** (geleneğe dayanır), **Nöldeke**, **Muir** ve **ayet uzunluğu** (metne dayanır).","60 liste toplandı. Mushaf tertipleri ve konuya bakan listeler çıkınca beş soy kaldı: **rivayet listeleri** (geleneğe dayanır), **Nöldeke**, **Muir**, **ayet uzunluğu** (üçü metne dayanır) ve **Muhammad Ali** (siyer olaylarına dayanır, yalnız dönem verir).")
d("için üçe bir çoğunluk kanıt sayılmaz.","için sayıca çoğunluk tek başına kanıt sayılmaz.")
d("Büyük ölçüde uyumlu. Mûsâ dört soyda da en başta |","Büyük ölçüde uyumlu |")
d("| Bulgu | Rivayet listeleri | Metne dayanan üç soy | Durum |","Aşağıdaki tabloda Muhammad Ali yok, çünkü bu surelerin çoğunu aynı döneme koyup sıralarını ayırmıyor.\n\n| Bulgu | Rivayet listeleri | Metne dayanan üç soy | Durum |")
d("114 surenin 40'ında soylar uyumlu, 46'sında kısmen uyumlu, 28'inde ayrışık.","114 surenin 25'inde soylar uyumlu, 58'inde kısmen uyumlu, 31'inde ayrışık.")
d("56 liste bir araya gelince bile Mekke surelerinden yalnız Rûm ile Ankebût'un aralığı daralabildi (613-622), ötekiler 610-622 olarak kaldı.","60 liste bir araya gelince bile Mekke surelerinden yalnız Rûm'un aralığı daralabildi (613-622), ötekiler 610-622 olarak kaldı.")
d("## 7. Katman karşılaştırması: Mûsâ ile başla\n\n### 93 bölümün sonucu\n\nMûsâ'nın, kavminin ve Firavun'un geçtiği bütün bölümler incelendi, 216 bağ yazıldı.\n\n**Kime söylendiği biliniyor.** 93 bölümün hepsinde en az bir muhatap bulundu. 55'inde muhatabı ayetin kendisi gösteriyor, 31'inde en az iki bağımsız müfessir ya da güçlü bir işaret var, 7'sinde güven düşük.",
"## 7. Katman karşılaştırması: Mûsâ ve İbrâhim\n\n### Mûsâ: 93 bölümün sonucu\n\nMûsâ'nın, kavminin ve Firavun'un geçtiği bütün bölümler incelendi, 227 bağ yazıldı.\n\n**Kime söylendiği biliniyor.** 93 bölümün hepsinde en az bir muhatap bulundu. 54'ünde muhatabı ayetin kendisi gösteriyor, 33'ünde en az iki bağımsız müfessir ya da güçlü bir işaret var, 6'sında güven düşük.")
d("| En çok kime? | Karşı çıkanlara 47, Peygamber'e 30, inananlara 8 | Kitap ehline 24, inananlara 15, Peygamber'e 8 |\n| Dönem ya da olay bağı | 25 iddiadan 1'i ayakta | 40 iddiadan 24'ü ayakta |","| En çok kime? | Karşı çıkanlara 48, Peygamber'e 30, inananlara 8 | Kitap ehline 25, inananlara 15, Peygamber'e 8 |\n| Dönem ya da olay bağı | 27 iddiadan 2'si ayakta, ikisi de düşük güvenle | 47 iddiadan 32'si ayakta |")
d("Ayakta kalan 26 bağın 13'ü aynı şeyi söylüyor: kıssa, Medine'deki Yahudilerle tartışmanın parçası. Öteki on üç bağ şunlar:","Ayakta kalan 35 bağın 19'u aynı şeyi söylüyor: kıssa, Medine'deki Yahudilerle tartışmanın parçası. Bunların altısı belli bir konuşmaya bağlanıyor, ama hepsi hükmü tartışmalı tek bir rivayet zincirine dayandığı için güvenleri düşük. Öteki on altı bağ şunlar:")
d("- Bedir'de yenilen Kureyş, boğulan Firavun ailesine benzetiliyor (Enfâl 52-54, Âl-i İmrân 11).","- Bedir'de yenilen Kureyş, boğulan Firavun ailesine benzetiliyor (Enfâl 52-54, Âl-i İmrân 11).\n- Peygamber'in Bedir'den sonra Kaynukā çarşısında Yahudileri uyarması (yine Âl-i İmrân 11). İlk taramada bu rivayet kaçmıştı, çünkü kıssanın bir sonraki ayetinde duruyor.")
d("- Savaşa çağrı (Bakara 246-248 ve Saf 5; düşük güvenle Hac 44).","- Savaşa çağrı (Bakara 246-248 ve Saf 5; düşük güvenle Hac 44). Saf suresi ayrıca, inananların \"en sevilen iş hangisi\" sorusuna bağlanıyor; bu rivayet sahih.")
d("- Düşük güvenle: Peygamber'in eşleri (Tahrîm 11), Tebük seferi (Tevbe 111; kıssa değil, Tevrat anılıyor) ve Nahle'de Kur'an okunması (Ahkāf 29-32).","- Peygamber'in eşleriyle yaşadığı kırgınlık (Tahrîm 11).\n- Düşük güvenle: Tebük seferi (Tevbe 111; kıssa değil, Tevrat anılıyor), Nahle'de Kur'an okunması (Ahkāf 29-32) ve Abdullah b. Selâm'ın Müslüman olması (Ahkāf 10).")
d("Sonra dört sıralama soyuyla sınandı:\n\n- **Kayma gerçek.** Dört soyun dördünde de var, Nöldeke çıkarılınca da değişmiyor.","Sonra beş sıralama soyuyla sınandı:\n\n- **Topluluğuyla ilgili konunun artması gerçek.** Beş soyun beşinde de var, Nöldeke çıkarılınca da değişmiyor.\n- **Firavun ve inkârcılarla karşılaşmanın azalması kesin değil.** Oran düşüyor, ama metne dayanan listelerde rastlantıdan ayrılamıyor.")
d("Önceden sorulmuş bir soru olmadığı için ayrıca doğrulanacak.","Aynı ölçüm İbrâhim'de yapıldı, onda da böyle bir azalma çıkmadı. Önceden sorulmuş bir soru olmadığı için ayrıca doğrulanacak.")
i=m.index("### İlk beş durakta deneme sonucu")
ib="""### İbrâhim: 44 bölümün sonucu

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

"""
m=m[:i]+ib+m[i:]
m=m.replace("### İlk beş durakta deneme sonucu","### Mûsâ'nın ilk beş durağında deneme sonucu")
d("### Mekke'de elçi, Medine'de önder mi?","### Mûsâ Mekke'de elçi, Medine'de önder mi?")
d("- **Mekke ve Medine'deki iki Mûsâ:**","- **Karşı görüş:** Bell (1939) uzun Mûsâ kıssalarının bugünkü biçimini Mekke'ye değil, Medine'nin ilk yıllarına koyuyor. Haklıysa kıssaların kime söylendiği değişmez, ama Mekke ile Medine karşılaştırması zayıflar. Tarihi büyük ölçüde kıssanın Yahudilere dönük dilinden çıkardığı için oy kullanmıyor.\n- **Mekke ve Medine'deki iki Mûsâ:**")
d("| Mûsâ'nın 93 bölümünde tanık ve bağ | İlk tur tamam: 480 tanık, 216 bağ. İkinci tur ve uzman gözü gerekli |","| Mûsâ'nın 93 bölümünde tanık ve bağ | İlk tur tamam: @@TM@@ tanık, 227 bağ. İkinci tur ve uzman gözü gerekli |\n| İbrâhim'in 44 bölümünde tanık ve bağ | İlk tur tamam: @@TI@@ tanık, 110 bağ. İkinci tur ve uzman gözü gerekli |")
d("| Sıralama listeleri | 56 liste sistemde, tarihler ve kayma bunlarla ölçüldü. Bell ve Hirschfeld aranıyor |","| Sıralama listeleri | 60 liste sistemde, tarihler ve kayma bunlarla ölçüldü |")
d("| Öteki peygamberler | Tanıkların çoğu toplandı, bağlar yazılmadı. Sırada İbrâhim var |","| Öteki peygamberler | Tanıkların çoğu toplandı, bağlar yazılmadı. Sırada Nûh var |")
open(P,"w",encoding="utf-8").write(m)
