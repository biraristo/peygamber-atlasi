# Devam notu: yöntem ve sistem kolu

Son güncelleme: 26 Aralık 2026, 08.33 (UTC). Bu notu okuyan yeni oturum işe buradan devam edebilir.

## Bu kol ne yapar?

Yöntemi ve veri altyapısını kurar, kıssaların kime söylendiğini (bağları) yazar ve sınar. Site ya da tasarım yapmaz. Bütün içerik Türkçedir. Okunacak ilk iki dosya: `vahiy-zaman-cizgisi-proje.md` ve `sistem/yontem/yontem.md`.

## Bitenler

- **Yöntem kitabı, şema, denetim aracı, sınama aracı, veritabanı** kuruldu.
- **Mûsâ:** 93 bölüm, 227 bağ. **İbrâhim:** 44 bölüm, 110 bağ. İkisi de yöntem kitabının 9. bölümünde ve proje dosyasının 7. bölümünde anlatılıyor.
- **Tarih aralığı hesabı** düzeltildi: yalnız bütün surenin tarihi aktarılır, eşit sıra veren soy çekimser sayılır, en az iki soy sıra belirtmelidir.
- **Tartışmalı zincir kuralı:** "İbn İshak, Muhammed b. Ebû Muhammed, Saîd ya da İkrime, İbn Abbas" yolu `ihtilafli` yazılır. Yalnız ona dayanan olay bağı "düşük"ü aşamaz.
- Derveze'nin ilk tanıkları ve yayın kolunun tanıkları 41 bağa işlendi. Bell'in karşı görüşü yöntem kitabına yazıldı.

## Sıradaki adımlar

1. **Nûh'un bağları yazıldı ve veriye işlendi, belgelere henüz işlenmedi.** 34 bölüm, 85 bağ, 52 yeni tanık (T-sistem-0091…0143; 0102 boş), R-sistem-0018, yeni olay `O-yoksullari-kovma`, yeni koşul `KS-yoksullar` (613-622).
   - Sonuç: 34 bölümün hepsinde muhatap bağı ayakta (en güçlüsü: 18 yüksek, 15 orta, 1 düşük). 23 dönem/olay iddiası: 6 ayakta, 17 gösterilemedi, 0 çürüdü. Mekke 2/14, Medine 3/3, tartışmalı (Hac) 1/0 (ayakta/gösterilemedi).
   - En dikkat çekici sonuç: Hûd 27-31 ile Şuarâ 111-115'teki "İnananları kovacak değilim" sözü, Kureyş önderlerinin yoksul müminleri kovma isteğinin karşılığıdır (orta). Hûd 29-31 ile En'âm 50-52 beş ortak öge taşır. Bağ yıl vermez; "bu ayetler o olay üzerine indi" iddiası gösterilemedi.
   - Kayma ölçüldü: `elci-kavmi`, `elci-hasim`, `elci-allah` üçünde de gösterilemedi (0/5 soy).
   - **Kalan iş:** `sistem/yontem/yontem.md` §9'a Nûh bölümü ve kayma satırı; `vahiy-zaman-cizgisi-proje.md` §7 ve §13 ("Sırada Yûsuf var"). Proje dosyası `sistem-betikler/proje_sablon.md` şablonundan `proje.py` ile üretilir.
   - Denetimde 18 hata var, hepsi `aramalar.veri.csv` içinde: Nûh için "bulunamadi" yazılmış, ama yeni okumada tanık bulundu. Bu satırlar "bulundu" yapılmalı (veri kolunun dosyası).
   - Corpus Coranicum'un Nûh yorumu bağlara henüz katılmadı. Metinler `kaynak-taramasi/corpus-coranicum/sNNN.txt`, tanıklar `taniklar.yayin.csv` içinde (`corpus-coranicum-yorum`, 21 satır; Nûh için 71, 54, 23, 26), açıklamalar `kaynak-taramasi/iddialar.csv` içinde. Yorum bağı olaya değil koşula kurar; sure sırası kısmen kıssalara dayandığı için bağımsız tarih kanıtı sayılmaz. 69 ve 51'de Nûh yalnız ceza örneği sayılır.
   - Sonra Yûsuf, Îsâ (38 bölüm) ve ötekiler, birer birer. Boş kimlikler: T-sistem-0144, R-sistem-0019.
2. Mûsâ'da tek müfessire dayanan bağların tefsir metnini baştan sona oku (gerekçesinde "yalnız" geçenler).
3. Derveze'nin ve yayın kolunun yeni tanıklarını bağlara kat. Mûsâ'nın 93 bölümünün hepsinde Derveze artık kayıtlı; ilk 64'ü işlendi.
4. Sonra: ikinci kodlama turu, uzman kontrolü.

### Bir peygamber için sıra

1. `dok.py <peygamber>` ve `tl.py`: bölümleri, tarihleri ve eldeki tanıkları dök.
2. `indir.py <peygamber adları>`: tefsirleri indir.
3. `komsu.py <peygamber>`: önceki 2 ve sonraki 3 ayetin iniş rivayetleri. `hukum.py <peygamber>`: dipnotlardaki sıhhat hükümleri. İkisi atlanmaz; Mûsâ'da atlandığı için eksik kalmıştı.
4. `tara2.py`, sonra dayanağı zayıf yerleri baştan sona oku: `tam.py`, `kisi.py`, `ara.py`.
5. `<peygamber>_tanik.py` ve `<peygamber>_bag.py` yaz, `pyaz.py <veri> <peygamber>` ile tabloya geçir.
6. `sistem.py denetle`, `ozet.py <peygamber>` ile say, belgeleri güncelle, `sistem.py kur`.

Dikkat: `pyaz.py veri ibrahim` yeniden çalıştırılırsa ardından `derveze_ekle.py` ve `zincir_duzelt.py` de çalıştırılmalı. Sonraki boş numaralar: T-sistem-0144, R-sistem-0019, BG-musa-0228. 21:76 için İbn Atıyye'nin genel sözü (T-sistem-0114) Enbiyâ suresindeki bütün peygamberler için ikinci küme sayılır.

"Genel söz" olduğu için güveni düşük tutulacak yerler: 21:72-73 (İshak, Yakub), 21:74-75 (Lût), 21:85-86 (İdrîs, Zülkifl), 21:89-90 (Zekeriyyâ, Yahyâ), 38:45-47 (İshak, Yakub).

## Çalışma düzeni

- Betikler `devam/sistem-betikler/` klasöründe. İçlerindeki yollar `/root/is` (betikler), `/root/kopya` (`sistem/` klasörünün çalışma kopyası) ve `/root/ham` (indirilen tefsirler) diye yazılı; başka makinede bu klasörleri kur ya da yolları değiştir.
- İndirilen tefsir metinleri (786 MB) buraya konmadı, çünkü yeniden indirilebilir: `indir.py <peygamber adları>` 21 tefsiri `~/ham/tum/` içine çeker.
- `musa_yaz.py` tek başına çalıştırılırsa öteki peygamberlerin bağlarını siler; önce o bölümü düzelt.
- Tek kullanımlık betikler (`yama*`, `sema1*`, `yontem2-5`, `proje_yama`, `proje_yama2`, `deneme`, `kayma*`, `olcek*`, `tarihyaz`) yeniden çalıştırılmaz.
- Her kol yalnız kendi uzantılı dosyasını değiştirir: `.sistem`, `.veri`, `.yayin`, `.siralama`.
- Denetim: `python3 sistem/araclar/sistem.py denetle`. Belge: `vahiy-zaman-cizgisi-proje.md` elle değiştirilmez, `proje_sablon.md` düzenlenip `proje.py` çalıştırılır.
