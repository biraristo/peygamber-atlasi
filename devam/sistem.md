# Devam notu: yöntem ve sistem kolu

Son güncelleme: 26 Aralık 2026, 08.10 (UTC). Bu notu okuyan yeni oturum işe buradan devam edebilir.

## Bu kol ne yapar?

Yöntemi ve veri altyapısını kurar, kıssaların kime söylendiğini (bağları) yazar ve sınar. Site ya da tasarım yapmaz. Bütün içerik Türkçedir. Okunacak ilk iki dosya: `vahiy-zaman-cizgisi-proje.md` ve `sistem/yontem/yontem.md`.

## Bitenler

- **Yöntem kitabı, şema, denetim aracı, sınama aracı, veritabanı** kuruldu.
- **Mûsâ:** 93 bölüm, 216 bağ. Yöntem kitabının 9. bölümünde ve proje dosyasında anlatılıyor.
- **İbrâhim:** 44 bölümün hepsine bağ yazıldı: 110 bağ, 46 yeni tanık (T-sistem-0032 – 0077), 6 yeni rivayet, 4 yeni olay. Kayıtlar `sistem/veri/*.sistem.csv` içinde.

## Yarım kalanlar

1. **İbrâhim'in sonucu belgelere işlenmedi.** `yontem.md` ve proje dosyası hâlâ yalnız Mûsâ'yı anlatıyor. `sistem/atlas.sqlite` da İbrâhim'den önceki hâlinde; `python3 sistem/araclar/sistem.py kur` ile yeniden kurulur.
2. **Tarih aralığı hesabında kural açığı bulundu** (`sistem/araclar/sina.py`, `araliklar`). Yeni 60 listeyle hesap yanlış daralıyordu, iki nedeni vardı: birkaç ayetin tarihi (Hadîd 16) bütün surelere çıpa oluyordu, eşit sıra veren liste de karşı oy sayılıyordu. Düzeltme `devam/sistem-betikler/sina_duzeltilmis.py` dosyasında. Eski liste verisiyle eski sonucun aynısını verdi. Yeni veriyle üç sure değişiyor: Âl-i İmrân 624-629, Ankebût 610-622, Ahzâb 622-632. 30 testten biri bu değişiklikle hata veriyor; testin örnek verisine bakılmalı. `tarihler.hesap.csv` bu yüzden henüz yenilenmedi.
3. **Mûsâ'da düzeltilecek not:** 003-084-084-musa "düşük" değil "orta" olmalı. İbn Âşûr (T-okuma-0009), Ebüssuûd (T-sistem-0072) ve Bikāî (T-okuma-0011) aynı şeyi ayrı ayrı söylüyor.
4. **Mûsâ'ya eklenecek iddia:** 4:163-165 için "Yahudiler 'Mûsâ'dan sonra vahiy gelmedi' dedi, ayet indi" (T-kissa-0074), sonuç: gösterilemedi. İbrâhim'de yazıldı, Mûsâ'da eksik.
5. **"Bulunamadı"ya dayanan 29 düşük güvenli Mûsâ bağı** için tefsir metni baştan sona okunmalı.
6. **Bell'in karşı görüşü** (`bell-musa-1939`): Uzun Mûsâ kıssalarının bugünkü biçimini Medine'nin ilk yıllarına koyar. Tarihi kıssanın Yahudilere dönük dilinden çıkardığı için oy kullanmaz. Yöntem kitabına karşı görüş olarak yazılmalı; doğruysa Mekke-Medine karşılaştırması zayıflar.
7. **Derveze'nin tefsiri:** Veri kolu yeni tanıklar ekliyor (T-okuma-0554 ve sonrası). A'lâ 16 için belli bir muhatap görmez (0562, 0563), Necm 33-41'in kişi rivayetlerini metne uymaz bulur (0626, 0627). İki bağa karşı tanık olarak eklenmeli.
8. **Yayın kolu:** `taniklar.yayin.csv` içinde `kok` sütununa kaynak adı yazılmış satırlar denetimden geçmiyor. Nasıl düzeltileceği o kola yazıldı.
9. **`aramalar.veri.csv`:** İbrâhim'in yeni tanıkları yüzünden 16 satırdaki "bulunamadi" sözü artık yanlış; veri kolunun betiği yeniden çalışınca düzelir.

## Sıradaki adımlar

1. Yukarıdaki 2, 3 ve 4'ü düzelt, denetimi çalıştır.
2. İbrâhim'in sonucunu yöntem kitabına ve proje dosyasına işle, veritabanını yeniden kur.
3. Aynı yöntemle sırayla: Nûh, Yûsuf, Îsâ, sonra ötekiler. Bir peygamber için sıra şudur: bölümleri ve tanıkları dök (`dok.py`, `tl.py`), tefsirleri indir (`indir.py`), tara (`tara2.py`), dayanağı zayıf yerleri baştan sona oku (`tam.py`, `kisi.py`, `ara.py`), `<peygamber>_tanik.py` ile `<peygamber>_bag.py` dosyalarını yaz, `pyaz.py` ile tabloya geçir, denetle.
4. Yayın kolunun ve Derveze'nin sonuçlarını bağlara kat.
5. Sonra: ikinci kodlama turu, uzman kontrolü.

## İbrâhim'de öne çıkanlar (belgelere yazılacak)

- Her bölümde en az bir muhatap bağı ayakta.
- Olay düzeyinde ayakta kalanlar: 2:124-134 ile kıble değişikliği; 2:125 ile Ömer'in isteği (Buhârî); 4:54-55 ile Yahudi önderlerin Kureyş'e "siz daha doğru yoldasınız" demesi; 9:113-114 ile müşrik ana baba için bağışlanma sorusu (Tirmizî, hasen); 60:4-6 ile Hâtıb'ın mektubu (Buhârî, Müslim).
- Çürüyenler: 2:135-141'in Necran heyetiyle birlikte inmesi; 9:113'ün Ebû Tâlib'in ölümünde inmesi.
- Mekke surelerinde sınanan dönem ve olay iddialarının hiçbiri gösterilemedi.

## Çalışma düzeni

- Betikler `devam/sistem-betikler/` klasöründe. İçlerindeki yollar `/root/is` (betikler), `/root/kopya` (`sistem/` klasörünün çalışma kopyası) ve `/root/ham` (indirilen tefsirler) diye yazılı; başka makinede bu klasörleri kur ya da yolları değiştir.
- İndirilen tefsir metinleri (786 MB) buraya konmadı, çünkü yeniden indirilebilir: `indir.py <peygamber adları>` 21 tefsiri `~/ham/tum/` içine çeker.
- `musa_yaz.py` tek başına çalıştırılırsa öteki peygamberlerin bağlarını siler; önce o bölümü düzelt.
- Tek kullanımlık betikler (`yama*`, `sema1*`, `yontem2-4`, `proje_yama`, `deneme`, `kayma*`, `olcek*`, `tarihyaz`) yeniden çalıştırılmaz.
- Her kol yalnız kendi uzantılı dosyasını değiştirir: `.sistem`, `.veri`, `.yayin`, `.siralama`.
- Denetim: `python3 sistem/araclar/sistem.py denetle`. Belge: `vahiy-zaman-cizgisi-proje.md` elle değiştirilmez, `proje_sablon.md` düzenlenip `proje.py` çalıştırılır.
