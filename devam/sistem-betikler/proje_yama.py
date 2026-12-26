p="/root/is/proje_sablon.md"; t=open(p,encoding="utf-8").read()
def d(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:70]); t=t.replace(a,b)
d("Sürüm 2, 25 Aralık 2026. İlk sürüm `arsiv/vahiy-zaman-cizgisi-proje-ozgun-2026-12-25.md` dosyasında olduğu gibi duruyor. Neyin neden değiştiği 14. bölümde.",
"Sürüm 2.1, 26 Aralık 2026. Bu sürümde Mûsâ'nın 93 bölümünün hepsinin sonucu eklendi (7. bölüm). İlk sürüm `arsiv/vahiy-zaman-cizgisi-proje-ozgun-2026-12-25.md` dosyasında olduğu gibi duruyor. Neyin neden değiştiği 14. bölümde.")
d("4. **Tanıkları topla:** Tefsir, rivayet ve araştırmalar tek tek kaydedilir. Bakılıp bulunamayan da yazılır.",
"4. **Tanıkları topla:** Tefsir, rivayet ve araştırmalar tek tek kaydedilir. Bakılıp bulunamayan da yazılır. Surenin başı ve sonu da taranır, müfessirler bağı çoğu zaman orada kurar.")
d("## 7. Katman karşılaştırması: Mûsâ ile başla\n\n### İlk beş durakta deneme sonucu\n","""## 7. Katman karşılaştırması: Mûsâ ile başla

### 93 bölümün sonucu

Mûsâ'nın, kavminin ve Firavun'un geçtiği bütün bölümler incelendi, 207 bağ yazıldı.

**Kime söylendiği biliniyor.** 93 bölümün hepsinde en az bir muhatap bulundu. 56'sında muhatabı ayetin kendisi gösteriyor, 29'unda en az iki bağımsız müfessir ya da güçlü bir işaret var, 8'inde güven düşük.

| | Mekke sureleri (57 bölüm) | Medine sureleri (35 bölüm) |
|---|---|---|
| En çok kime? | Karşı çıkanlara 47, Peygamber'e 30, inananlara 8 | Kitap ehline 23, inananlara 12, Peygamber'e 8 |
| Dönem ya da olay bağı | 25 iddiadan 1'i ayakta | 36 iddiadan 21'i ayakta |

Bir bölüm birden çok tarafa seslenebilir. Yeri tartışmalı olan Hac suresindeki tek bölüm tabloda yok; onun bir iddiası da düşük güvenle ayakta.

**Hangi olay üzerine söylendiği Mekke'de bilinmiyor.** Bunun ilk nedeni tarihlerdir: Mekke surelerinin aralığı 610-622'den daralmadığı için hiçbir dönem bağı sınavı geçemiyor. Bu, bağ yok demek değildir.

**Medine'de tablo daha açık, ama abartılmamalı.** Ayakta kalan 23 bağın 13'ü aynı şeyi söylüyor: kıssa, Medine'deki Yahudilerle tartışmanın parçası. Öteki on bağ şunlar:

- Bedir'de yenilen Kureyş, boğulan Firavun ailesine benzetiliyor (Enfâl 52-54, Âl-i İmrân 11).
- Yahudilerin bir dava için Peygamber'i hakem yapması (Mâide 41-45, iki bölüm).
- Savaşa çağrı (Bakara 246-248; düşük güvenle Hac 44).
- Peygamber'in incitilmesi (Ahzâb 69).
- Hudeybiye'de "Allah'ın elçisi" yazısına itiraz (Fetih 29; kıssa değil, Tevrat anılıyor).
- Düşük güvenle: Peygamber'in eşleri (Tahrîm 11) ve Nahle'de Kur'an okunması (Ahkāf 29-32).

Çürüyen beş iddianın ikisi aşağıda. Öteki üçü: Bakara 135-141'in Necran heyetiyle birlikte indiği, Tevbe 111'in Akabe'de indiği ve İsrâ 8'in Medine'deki Yahudi kabilelerini anlattığı.

### İlk beş durakta deneme sonucu
""")
d("### İlk seçki\n\nBu tablo ilk sürümdeki 15 duraktır. \"Sınanacak mesaj\" sütunu, denenmemiş duraklarda hâlâ **varsayımdır**.","### İlk seçki\n\nBu tablo ilk sürümdeki 15 duraktır, hepsi sınandı. \"Durum\" sütunu, ilk sürümdeki mesajın tutup tutmadığını söyler. Yanındaki not muhatap bağının güvenidir.")
d("| Sınanacak mesaj | Durum | Sıra |","| İlk sürümdeki mesaj | Durum | Sıra |")
def s(bas,son):
    global t
    k=[l for l in t.split("\n") if l.startswith("| ") and bas in l and "| Sırada |" in l]; assert len(k)==1,(bas,len(k)); t=t.replace(k[0],k[0].replace("| Sırada |",f"| {son} |"))
s("Tâhâ 9-98","Tuttu, orta. Peygamber'e anlatıldığı ayette açık, teselli dört müfessirin sözü")
s("Şuarâ 10-68","Tuttu, orta. Mekkelilere uyarı yönü ayette açık")
s("Kasas 3-46","Tuttu, orta. Bağ surenin 85. ayetinde kuruluyor. Hangi yıl olduğu gösterilemedi")
s("Yûnus 75-93","Kısmen, orta. Asıl mesaj Mekkelilere uyarı")
s("Mü'min 23-54","Kısmen, orta. İnananlara yardım sözü var, \"koruyan biri\" bizim yorumumuz")
s("Zuhruf 46-56","Tuttu, orta")
s("Kehf 60-82","Kısmen, düşük. İki müfessire göre yoksullara tepeden bakanlara cevap")
s("Bakara 49-74","Tuttu, yüksek. Dönem bağı da ayakta (orta)")
s("Ahzâb 69","Tuttu, yüksek. Dönem bağı da ayakta (orta)")
s("Mâide 20-26","Kısmen, orta. Yahudilere atalarının Mûsâ'yı yalnız bıraktığı hatırlatılıyor; Müslümanlar Bedir'de bu kıssayı örnek almış")
d("Mûsâ bölümlerinin hepsi işlenecek. İlk seçkide olmayan sureler:","Mûsâ bölümlerinin hepsi işlendi. İlk seçkide olmayan sureler:")
d("özgün hadis kitapları henüz doğrudan okunmadı, tefsirlerin aktardığı kadarıyla kullanıldı.","özgün hadis kitapları baştan sona okunmadı, tefsirlerin aktardığı kadarıyla kullanıldı. Buhârî'den yalnız gereken birkaç hadise bakıldı.")
i=t.index("## 9. İlk taramadan notlar"); j=t.index("## 10. Doğruluk kuralları")
t=t[:i]+"""## 9. Açık sorular

İlk sürümdeki tarama notları kayda dönüştü. İncelemeden üç yeni soru çıktı:

1. **Mâide'deki kıssa ne zaman biliniyordu?** Buhârî'ye göre Mikdâd, Bedir günü (624) "Mûsâ'nın kavmi gibi, sen ve Rabbin gidin savaşın demeyiz" dedi. Bu söz Kur'an'da yalnız Mâide 24'te var, Mâide ise geç sayılıyor. Ya bu bölüm daha eski, ya kıssa başka yoldan biliniyordu, ya da rivayet sonradan ayete göre biçimlendi.
2. **Mekke'nin sonunda Mûsâ, yurdundan çıkarılıp dönen biri olarak mı anlatılıyor?** "Yurttan sürüp çıkarmak" deyimi Kur'an'da yalnız İsrâ 76 ve 103'te, "geri döndüreceğiz" sözü yalnız Kasas 7 ve 85'te geçiyor. İkisinde de biri Mûsâ için, öteki Hz. Muhammed için söyleniyor. İki güçlü aday aynı yönü gösteriyor, ama tarihler daralmadan kanıt sayılmaz.
3. **Saf 5 Uhud'a mı bakıyor?** İbn Âşûr olası görüyor, sağlam rivayet yok.

"Mûsâ kıssaları Peygamber'i teselli etmek için anlatıldı" cümlesi topluca söylenemez. Peygamber'e dönük 40 bağın 18'i ayette açık, 22'si yalnız müfessirlerin yorumu.

"Teselli" kelimesi bazen Mûsâ'nın kendi kavmini teselli etmesini anlatır. Yalnız kelimeyle bulunan kayıt kanıt sayılmaz, bölüm okunur.

"""+t[j:]
d("| Yöntem, kayıt biçimi, denetim araçları | Tamam, beş durakta denendi |","| Yöntem, kayıt biçimi, denetim araçları | Tamam, Mûsâ'nın bütün bölümlerinde denendi |")
d("| Mûsâ'nın kalan bölümlerinde tanık toplama | Sürüyor |","| Mûsâ'nın 93 bölümünde tanık ve bağ | İlk tur tamam: 431 tanık, 207 bağ. İkinci tur ve uzman gözü gerekli |")
d("| Öteki peygamberler | Mûsâ'dan sonra |","| Öteki peygamberler | Tanık toplama sürüyor, bağlar yazılmadı. Sırada İbrâhim var |")
open(p,"w",encoding="utf-8").write(t)
