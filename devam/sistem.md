# Devam notu: yöntem ve sistem kolu

Son güncelleme: 26 Aralık 2026. Bu notu okuyan yeni oturum işe buradan devam edebilir.

## Bu kol ne yapar?

Yöntemi ve veri altyapısını kurar, kıssaların kime söylendiğini (bağları) yazar ve sınar. Site ya da tasarım yapmaz. Bütün içerik Türkçedir. Okunacak ilk iki dosya: `vahiy-zaman-cizgisi-proje.md` ve `sistem/yontem/yontem.md`.

## Bitenler

- **Yöntem kitabı, şema, denetim aracı, sınama aracı, veritabanı** kuruldu.
- **Mûsâ:** 93 bölüm, 227 bağ. **İbrâhim:** 44 bölüm, 110 bağ. **Nûh:** 34 bölüm, 85 bağ. **Yûsuf:** 3 bölüm, 17 bağ. **Îsâ:** 38 bölüm, 99 bağ. **Âdem:** 36 bölüm, 73 bağ. **Lût:** 24 bölüm, 56 bağ. **Sâlih:** 23 bölüm, 53 bağ. **Hûd:** 20 bölüm, 40 bağ. **Şuayb:** 9 bölüm, 24 bağ. **İshak:** 14 bölüm, 34 bağ. **Ya'kûb:** 14 bölüm, 40 bağ. **Hârûn:** 14 bölüm, 38 bağ. **İsmâil:** 10 bölüm, 29 bağ. **Kalan 17 peygamber ve topluluk:** 63 bölüm, 160 bağ. Toplam 439 bölüm, 1.085 bağ. Hepsi yöntem kitabının 9. ve proje dosyasının 7. bölümünde anlatılıyor.
- **Dönem resmi tablosu** (`donem_resmi.sistem.csv`): ayetler indiğinde neler yaşandığını, kıssayla ilgisi gösterilemeyenleri de katarak yazar. Bağı yazılan bütün peygamberler için dolu. Yûsuf'un satırları `yusuf_bag.py` içinde, ötekiler `resim.py <peygamber>` ile üretilir: sınanmış satırlar bağlardan, arka plan `sure_resmi.py` dosyasından gelir. Bağlar değişince yeniden çalıştır.
- **Yan yana karşılaştırma:** `karsilastir.py` örtüşen bölümleri birleştirip sayar. Bağlar değişince yeniden çalıştır; proje dosyasının 7. bölümündeki sayıları ve tabloyu ona göre düzelt.
- **Ortak ayetler:** `soy_ortak.py` aynı ayetin başka peygamberdeki hükmünü taşır. Kaynak bağ değişirse taşıyan peygamberler için `pyaz.py` yeniden çalıştırılmalı. Bağ numarasında tireli adların yalnız ilk parçası kullanılır (`BG-israil-…`, `BG-yasin-…`).
- **Tarih aralığı hesabı** düzeltildi: yalnız bütün surenin tarihi aktarılır, eşit sıra veren soy çekimser sayılır, en az iki soy sıra belirtmelidir.
- **Tartışmalı zincir kuralı:** "İbn İshak, Muhammed b. Ebû Muhammed, Saîd ya da İkrime, İbn Abbas" yolu `ihtilafli` yazılır. Yalnız ona dayanan olay bağı "düşük"ü aşamaz.
- Derveze'nin ilk tanıkları ve yayın kolunun tanıkları 41 bağa işlendi. Bell'in karşı görüşü yöntem kitabına yazıldı.

## Sıradaki adımlar

1. **İlk tur bitti: 439 bölümün hepsinde bağ ve dönem resmi var.** Kalan ekler aşağıda. Çoğu 1 ve 3 numaralı PR birleşince yapılır.
   - Proje sahibi, bu konuyu daha önce tartışan kitap, makale ve sitelerden sonuç çıkarılmasını istedi. Ölçü dil değil akademik ağırlıktır; klasik eserlerle modern çalışmalar birlikte ele alınır (yöntem kitabı, 6. bölüm). Her peygamberde önce araştırmacıların vardığı sonuçları topla, sonra kendi sınamamızla karşılaştır (proje dosyası, 8. bölümdeki tablo).
   - Corpus Coranicum'un Nûh yorumu bağlara henüz katılmadı. Metinler `kaynak-taramasi/corpus-coranicum/sNNN.txt`, tanıklar `taniklar.yayin.csv` içinde (`corpus-coranicum-yorum`), açıklamalar `kaynak-taramasi/iddialar.csv` içinde. Yorum bağı olaya değil koşula kurar; sure sırası kısmen kıssalara dayandığı için bağımsız tarih kanıtı sayılmaz.
   - Yayın kolunun yeni notları (1 numaralı PR, `taniklar.yayin.csv` T-yayin-0119 ve sonrası) bağlara katılacak. Nûh: 17:3, 21:76-77, 25:37 ve 19:58. Yûsuf: 12:44'teki "karışık düşler" sözü, 21:5'te vahye yöneltilen aynı suçlamaya bakıyor olabilir (yorum "belki" der). Bizans ile Sâsânî savaşı okumaları (17:2-8, 18:83-98, 27:15-44) tek kaynak sayılır.
   - Komşu rivayetlerin bağlara katılması: 3 numaralı PR birleşince yapılacak, çünkü T-komsu numaraları orada. Veri kolunun önerileri, henüz sınanmadı:
     - BG-musa-0062: T-komsu-0060 ekle, güven düşük kalsın; rakip 0062.
     - BG-nuh-0021 ve 0049: 0094, 0095 (17:73 için; Nûh'u anmaz, sonucu değiştirmez).
     - BG-musa-0051 (3:187): 0028, 0029; rakip 0030, 0031.
     - BG-ibrahim-0009, BG-musa-0034: 0007, 0011 (2:142 içindir, 135'in sebebi değildir).
     - BG-ibrahim-0034: 0032 destek, 0033 farklı görüş. BG-ibrahim-0059: 0086 karşı. BG-ibrahim-0105: 0134, 0135.
     - BG-musa-0180: 0127 karşı. 28:51: 0100, 0101 (Medine'yi düşündürür, sure tarihiyle çatışır).
     - 9:30-31'in önündeki 28-29 için tarih tanıkları: 0080-0083. Îsâ yazılırken henüz birleşmemişti; 9:30-31 bağlarına eklenecek.
     - Sonra `resim.py nuh ibrahim musa` çalıştır.
   - Îsâ'da kalanlar:
     - Yayın kolunun `kaynak-taramasi/yayinlardan-sonuclar.md` dosyası (1 numaralı PR) birleşince Zellentin (43:57-65), Topal, Mevdûdî ve Abdel Haleem (Meryem suresinin tarihi) tanıkları bağlara eklenecek.
     - Taramada sonradan bulunan beş söz için tanık yazılmadı, çünkü karşılarında veri kolunun "bulunamadi" kaydı duruyor. O kayıt düzeltilince eklenebilir: Bikāî 5:14 (yerine getirmedikleri bir ad), Râzî 5:75 (yemek yemeleri), Ebû Hayyân 19:34 (yalnız Meryem'in oğlu), Zemahşerî 19:33 (Selam sözü), Ebüssuûd 43:59 (melekler hakkındaki görüşe dokundurma).
     - Mucizelerin yalnız Medine'de anlatıldığı görüşü (Zellentin) ayetlerle ayrıca sınanmadı.
   - Âdem ve Lût'ta kalanlar:
     - 1 numaralı PR birleşince T-yayin-0186…0203 eklenecek: Speyer (Tâhâ 2 ile 117; Bakara; Tahrîm 10; kovma tehdidi 14:13), Corpus Coranicum (Sâd, Hicr, Tâhâ, Neml 56). Neml 54-58 için kovulma bağı o tanık gelince yazılacak.
     - Rashwani'nin aktardığı Bell görüşü (Mâide 27-30 savaş izninden önce) tanık olarak yazılmadı.
     - "Bulunamadi" kaydı yüzünden tanık yazılamayan sözler: Râzî 38:71 (amaç kıskançlık ve büyüklenmekten alıkoymak), İbn Âşûr 36:60 (müşriklere tanıklık), Ebû Hayyân 53:30 (teselli), Râzî 27:59 (müşrikleri susturma), İbn Atıyye 54:43 (Kureyş'e sesleniş), İbn Kesîr 15:72 (yemin Peygamber'e).
     - Leyl suresindeki rivayetin (R-sistem-0024) zinciri ayrıca incelenmedi.
     - `KS-goc` koşulu İbrâhim'in 29:16-27 bölümüne de eklenmeli.
   - Sâlih, Hûd ve Şuayb'da kalanlar:
     - 1 numaralı PR birleşince eklenecek tanıklar: T-yayin-0129, 0187, 0188 (Şems), 0157 ve 0158 (Neml 48-50, ikincisi sınır koyar), 0135 (İsrâ 59), 0189, 0190, 0191, 0195, 0196, 0197, 0198, 0199, 0202, 0203 ve 0127 (Fecr).
     - "Bulunamadi" kaydı yüzünden `bag` tanığı yazılamayan sözler: İbn Atıyye 27:45 (Kureyş'e örnek), İbn Âşûr 46:21, Taberî 46:26, İbn Atıyye 46:27 (Kureyş'e sesleniş). Zemahşerî 7:86, Şinkītî 11:91 `kosul`, İbn Kesîr 26:187 `metin` katmanıyla yazıldı.
     - Şems 11-15'in dönem resmi boş: surenin ilk on ayeti o günlerden bir şey anlatmıyor.
   - Son 21 peygamberde kalanlar:
     - `KS-goc` ile Mukātil'in 2:133 anlatısı (R-sistem-0025) İbrâhim'in kayıtlarına eklenmedi.
     - "Bulunamadi" kaydı yüzünden tanık yazılamayan sözler: Râzî 16:112 (kent Mekke değil, Mekke'ye örnektir), Mâverdî 31:19 ve İbn Atıyye 31:19 (gür sesle övünme).
     - Yûnus kıssasını Mekke'den izinsiz ayrılma düşüncesine bağlayan görüş (Söylemez, Aydın) bağ olarak sınanmadı, çünkü yayın tanığı yok.
     - Sâd 21-26 ile Zeyneb evliliği arasında bağ kuran bir tanık taramada görülmedi.
     - Zülkarneyn için soru anlatısının başka yolları aranmalı; şimdiki zincirde adı verilmeyen bir kişi var.
   - Yûsuf'ta bakılmayanlar: fetihte 12:92'nin okunduğu rivayetin sıhhat hükmü (R-sistem-0019) ve Ali Akbar'ın 2022 tarihli Yûsuf makalesinin bağlara katılması.
2. Mûsâ'da tek müfessire dayanan bağların tefsir metnini baştan sona oku (gerekçesinde "yalnız" geçenler).
3. Derveze'nin ve yayın kolunun yeni tanıklarını bağlara kat. Mûsâ'nın 93 bölümünün hepsinde Derveze artık kayıtlı; ilk 64'ü işlendi.
4. Sonra: ikinci kodlama turu (ilk turu görmeden, rastgele seçilen bölümlerde), uzman kontrolü.

### Bir peygamber için sıra

1. `dok.py <peygamber>` ve `tl.py`: bölümleri, tarihleri ve eldeki tanıkları dök.
2. `indir.py <peygamber adları>`: tefsirleri indir.
3. `komsu.py <peygamber>`: önceki 2 ve sonraki 3 ayetin iniş rivayetleri. `hukum.py <peygamber>`: dipnotlardaki sıhhat hükümleri. İkisi atlanmaz; Mûsâ'da atlandığı için eksik kalmıştı.
4. `tara2.py`, sonra dayanağı zayıf yerleri baştan sona oku: `tam.py`, `kisi.py`, `ara.py`.
5. `<peygamber>_tanik.py` ve `<peygamber>_bag.py` yaz, `pyaz.py <veri> <peygamber>` ile tabloya geçir. Örnek: `isa_tanik.py`, `isa_bag.py`, ardından `resim.py isa`. `_bag` dosyasındaki `DR` listesi dönem resmidir.
6. `sistem.py denetle`, `ozet.py <peygamber>` ile say, belgeleri güncelle, `sistem.py kur`.

Dikkat: `pyaz.py veri ibrahim` yeniden çalıştırılırsa ardından `derveze_ekle.py` ve `zincir_duzelt.py` de çalıştırılmalı. Sonraki boş numaralar: T-sistem-0257 (0209, 0210 ve 0252 de boş), R-sistem-0027, BG-musa-0228. 21:76 için İbn Atıyye'nin genel sözü (T-sistem-0114) Enbiyâ suresindeki bütün peygamberler için ikinci küme sayılır.

Bir dizinin bütünü için söylenen sözler (Enbiyâ 72-90, Sâd 45-48) iki bağımsız küme bulunca "orta" yazıldı, tek küme varsa "düşük".

## Çalışma düzeni

- Betikler `devam/sistem-betikler/` klasöründe. Yukarıdaki sırada geçenler yollarını `yol.py` dosyasından alır ve deponun içinde çalışır; başka ayar gerekmez. Betik klasörüne girip çalıştır, veri klasörü olarak `../../sistem/veri` ver. Tek kullanımlık eski betiklerde `/root/...` yolları duruyor.
- İndirilen tefsir metinleri (786 MB) buraya konmadı, çünkü yeniden indirilebilir: `indir.py <peygamber adları>` 21 tefsiri `ham-metin/tum/` içine çeker. Git bu klasörü görmez.
- `musa_yaz.py` tek başına çalıştırılırsa öteki peygamberlerin bağlarını siler; önce o bölümü düzelt.
- Tek kullanımlık betikler (`yama*`, `sema1*`, `yontem2-5`, `proje_yama`, `proje_yama2`, `deneme`, `kayma*`, `olcek*`, `tarihyaz`) yeniden çalıştırılmaz.
- Her kol yalnız kendi uzantılı dosyasını değiştirir: `.sistem`, `.veri`, `.yayin`, `.siralama`.
- Denetim: `python3 sistem/araclar/sistem.py denetle`. Belge: `vahiy-zaman-cizgisi-proje.md` elle değiştirilmez, `proje_sablon.md` düzenlenip `proje.py` çalıştırılır.
