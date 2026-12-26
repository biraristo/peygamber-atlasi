p="/mnt/project-files/sistem/yontem/yontem.md"; t=open(p,encoding="utf-8").read()
def d(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:60]); t=t.replace(a,b)
d("4. **Tanıkları topla.** Tefsir, rivayet ve araştırmalar tek tek kaydedilir. Bakılıp bulunamayan da yazılır.",
"4. **Tanıkları topla.** Tefsir, rivayet ve araştırmalar tek tek kaydedilir. Bakılıp bulunamayan da yazılır. Arama yalnız kıssanın ayetlerinde yapılmaz: surenin başı ve sonu, bir önceki surenin son ayeti ve kıssadan hemen sonraki \"sabret\", \"sana anlatıyoruz\" türü ayetler de taranır. Müfessirler bağı çoğu zaman orada kurar.")
d("## 10. Eleştirinin değerlendirmesi","""### Bütün Mûsâ bölümlerinde sonuç

Beş duraktan sonra yöntem, Mûsâ'nın, kavminin ve Firavun'un geçtiği 93 bölümün hepsine uygulandı. 207 bağ yazıldı (yukarıdaki on ikisi de içinde).

**Kime söylendiği:** 93 bölümün hepsinde en az bir muhatap bağı ayakta kaldı.

| Bölümün en güçlü muhatap bağı | Mekke sureleri | Medine sureleri | Hac | Toplam |
|---|---|---|---|---|
| Ayette açık, yüksek | 30 | 25 | 1 | 56 |
| Orta | 21 | 8 | 0 | 29 |
| Düşük | 6 | 2 | 0 | 8 |

Bir bölüm birden çok tarafa seslenebilir. Mekke'de 47 bölüm karşı çıkanlara, 30 bölüm Peygamber'e, 8 bölüm inananlara dönük. Medine'de 23 bölüm Kitap ehline, 12 bölüm inananlara, 8 bölüm Peygamber'e dönük.

**Dönem ve olay:** 62 iddia sınandı.

| | Sınanan | Ayakta | Gösterilemedi | Çürüdü |
|---|---|---|---|---|
| Mekke sureleri | 25 | 1 | 21 | 3 |
| Medine sureleri | 36 | 21 | 13 | 2 |
| Hac (yeri tartışmalı) | 1 | 1 | 0 | 0 |

Bu tablo dört uyarıyla okunmalı:

1. **Ayakta kalan 23 bağın 13'ü aynı sözü söylüyor:** "Medine'de Yahudilerle tartışma". Bunlar on üç ayrı buluş değil, on üç bölümde görülen tek bir buluştur.
2. **Mekke'de bağın çıkmaması, bağın olmadığını göstermez.** Mekke surelerinin aralığı 610-622'dir. Bu kadar geniş bir aralıkla hiçbir dönem bağı kurallardan geçemez. Engel önce tarihtedir.
3. **Medine'de bağın kolay çıkması da ölçülü okunmalı.** Oradaki ayetler karşısındakini adıyla söyler. Sureyi Medine'ye koyan listeler bu seslenişten etkilenmiş olabilir.
4. **Bağları yazan ve sınayan tek kişidir** (Claude). İkinci bir kodlama turu ve uzman gözü henüz yok.

**Teselli:** Peygamber'e dönük 40 bağın 18'i ayette açık. Kalan 22'si, çoğu teselli yorumu olmak üzere, yalnız müfessirlerin sözüne dayanıyor (13'ü orta, 9'u düşük). "Mûsâ kıssası Peygamber'i teselli etmek için anlatıldı" cümlesi bu yüzden topluca söylenemez, bölüm bölüm söylenir.

**Çürüyenler:** Kamer'in Bedir günü inmesi, A'râf'ın buzağı bölümünün Medine'deki Yahudilere karşı teselli olması, 2:135-141'in Necran heyetiyle birlikte inmesi, 9:111'in Akabe'de inmesi, 17:8'in Kurayza ile Nadîr'i anlatması.

### Taramadaki boşluk ve düzeltmesi

İlk tarama yalnız kıssanın kendi ayetlerine baktı. Sonra 14 tefsirde sure başları, sure sonları ve dayanağı zayıf bölümler yeniden tarandı, 24 tanık çıktı. Sonuçları değiştirdi:

- Yedi bağın güveni "düşük"ten "orta"ya yükseldi (4:153, 5:20-26, 10:83, 11:96-99, 46:29-32, 48:29, 50:13).
- Kehf 60-82 için "muhatap bağı kurulamadı" denmişti. Râzî'nin sözünü Bikāî'nin de ayrıca söylediği görüldü. Bağ düşük güvenle ayakta.
- Kasas için en açık bağ kıssada değil, surenin 85. ayetinin tefsirindeydi. Bikāî, Mûsâ'nın yurdundan korkuyla çıkıp dönmesini Peygamber'in Mekke'ye dönüş sözüne hazırlık sayıyor.

Aynı denetimde iki bağın notu kurala göre fazla yüksek bulundu ve düzeltildi. 14:5-8 "orta"ya indi. 17:103'teki bağın dayanağı "ayette açık"tan "müfessir"e çevrildi, çünkü benzetmeyi ayet kendisi kurmuyor.

### Açık kalan üç soru

1. **Mâide ne zaman?** Buhârî'ye göre Mikdâd, Bedir günü (624) "Mûsâ'nın kavmi gibi, sen ve Rabbin gidin savaşın demeyiz" dedi. Bu söz Kur'an'da yalnız Mâide 24'te var, Mâide ise geç sayılıyor. Ya bu bölüm surenin geri kalanından eski, ya kıssa başka yoldan biliniyordu, ya da rivayetin sözü sonradan ayete göre biçimlendi.
2. **Geç Mekke'de yurttan çıkarılma teması var mı?** İki güçlü aday aynı yönü gösteriyor. "Yurttan sürüp çıkarmak" deyimi yalnız İsrâ 76 ve 103'te, "geri döndüreceğiz" sözü yalnız Kasas 7 ve 85'te geçiyor. İkisinde de biri Mûsâ için, öteki Peygamber için söyleniyor. Tarihler daralmadan dönem bağı sayılamaz, sınanacak yeni bir varsayımdır.
3. **Saf 5 Uhud'a mı bakıyor?** İbn Âşûr bunu olası görüyor, Semerkandî zincirsiz bir anlatı veriyor. Şimdilik gösterilemedi.

## 10. Eleştirinin değerlendirmesi""")
d("- **Tam körlük yok.**","- **Bağların çoğunda ikinci göz yok.** Mûsâ'nın 207 bağı bir kez yazıldı ve bir kez denetlendi. Ayet işaretlerinde olduğu gibi ikinci bir tur yapılmalı.\n- **Yeni bulunan tanıkların yalnız cümlesi okundu.** Sure başı ve sonu taraması, amaç bildiren sözcüklerle yapıldı. Başka sözle kurulan bağlar gözden kaçmış olabilir.\n- **Tam körlük yok.**")
open(p,"w",encoding="utf-8").write(t)
