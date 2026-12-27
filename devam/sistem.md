# Devam notu: yöntem ve sistem kolu

Son güncelleme: 26 Aralık 2026. Bu notu okuyan yeni oturum işe buradan devam edebilir.

## Bu kol ne yapar?

Yöntemi ve veri altyapısını kurar, kıssaların kime söylendiğini (bağları) yazar ve sınar. Site ya da tasarım yapmaz. Bütün içerik Türkçedir. Okunacak ilk iki dosya: `vahiy-zaman-cizgisi-proje.md` ve `sistem/yontem/yontem.md`.

## Bitenler

- **Yöntem kitabı, şema, denetim aracı, sınama aracı, veritabanı** kuruldu.
- **Bütün peygamberler:** 439 bölüm, 1.226 bağ. Hepsi yöntem kitabının 9. ve proje dosyasının 7. bölümünde anlatılıyor. O bölümlerde peygamber peygamber verilen sayılar ilk turun sayılarıdır; güncel sayı için `ozet.py` ve `karsilastir.py`.
- **İkinci tur ve yeni kanıtlar:** `ikinci_tur.py`, `muhatap_tara.py`, `ek_tanik.py`, `ikinci_tur_ek.py`. Sonuç yöntem kitabının 9. bölümünde. **`pyaz.py` bir peygamberin bağlarını baştan yazar; ardından sırayla `ek_tanik.py`, `ikinci_tur_ek.py` ve `resim.py` çalıştırılmalı.** İkinci partinin ve sesleniş kontrolünün düzeltmeleri doğrudan tabloda; bu betikler onları geri getirmez, [notundaki listeden](ikinci-tur-02.md) yeniden işlenir.
- **Dönem resmi tablosu** (`donem_resmi.sistem.csv`): ayetler indiğinde neler yaşandığını, kıssayla ilgisi gösterilemeyenleri de katarak yazar. Bağı yazılan bütün peygamberler için dolu. Yûsuf'un satırları `yusuf_bag.py` içinde, ötekiler `resim.py <peygamber>` ile üretilir: sınanmış satırlar bağlardan, arka plan `sure_resmi.py` dosyasından gelir. Bağlar değişince yeniden çalıştır.
- **Yan yana karşılaştırma:** `karsilastir.py` örtüşen bölümleri birleştirip sayar. Bağlar değişince yeniden çalıştır; proje dosyasının 7. bölümündeki sayıları ve tabloyu ona göre düzelt.
- **Ortak ayetler:** `soy_ortak.py` aynı ayetin başka peygamberdeki hükmünü taşır. Kaynak bağ değişirse taşıyan peygamberler için `pyaz.py` yeniden çalıştırılmalı. Bağ numarasında tireli adların yalnız ilk parçası kullanılır (`BG-israil-…`, `BG-yasin-…`).
- **Tarih aralığı hesabı** düzeltildi: yalnız bütün surenin tarihi aktarılır, eşit sıra veren soy çekimser sayılır, en az iki soy sıra belirtmelidir.
- **Tartışmalı zincir kuralı:** "İbn İshak, Muhammed b. Ebû Muhammed, Saîd ya da İkrime, İbn Abbas" yolu `ihtilafli` yazılır. Yalnız ona dayanan olay bağı "düşük"ü aşamaz.
- Derveze'nin ilk tanıkları ve yayın kolunun tanıkları 41 bağa işlendi. Bell'in karşı görüşü yöntem kitabına yazıldı.

## Sıradaki adımlar

1. **İlk tur bitti: 439 bölümün hepsinde bağ ve dönem resmi var.** Yeni kanıtlar ve ikinci tur işlendi. Kalan ekler aşağıda.
   - Proje sahibi, bu konuyu daha önce tartışan kitap, makale ve sitelerden sonuç çıkarılmasını istedi. Ölçü dil değil akademik ağırlıktır; klasik eserlerle modern çalışmalar birlikte ele alınır (yöntem kitabı, 6. bölüm). Her peygamberde önce araştırmacıların vardığı sonuçları topla, sonra kendi sınamamızla karşılaştır (proje dosyası, 8. bölümdeki tablo).
   - Yayın kolunun T-yayin-0119…0203 ve veri kolunun T-komsu tanıkları bağlara eklendi (`ek_tanik.py`). Atlananlar: sonucu değiştirmeyenler ve 28:51 için 0100, 0101 (Medine'yi düşündürür, sure tarihiyle çatışır), 2:135 için 0007, 0011 (2:142'nin sebebidir).
   - Îsâ'da kalanlar:
     - Zellentin’in iki tanığı zaten bağlı (T-yayin-0181 → BG-isa-0078, T-yayin-0182 → BG-isa-0013). Mevdûdî ve Abdel Haleem (Meryem suresinin tarihi) `kaynak-taramasi/yayinlardan-sonuclar.md` içinde özetli, ama tanık olarak yazılmadıkları için bağlarda yok. Topal eklendi.
     - Taramada sonradan bulunan beş söz için tanık yazılmadı, çünkü karşılarında veri kolunun "bulunamadi" kaydı duruyor. O kayıt düzeltilince eklenebilir: Bikāî 5:14 (yerine getirmedikleri bir ad), Râzî 5:75 (yemek yemeleri), Ebû Hayyân 19:34 (yalnız Meryem'in oğlu), Zemahşerî 19:33 (Selam sözü), Ebüssuûd 43:59 (melekler hakkındaki görüşe dokundurma).
     - Îsâ’nın mucizeleri karşılaştırıldı. Yazar beşikte konuşmayı açıkça mucize sayar. [Çözümleme ve Mûsâ tanıkları](karsilastirma-01.md).
   - Âdem ve Lût'ta kalanlar:
     - Rashwani'nin aktardığı Bell görüşü (Mâide 27-30 savaş izninden önce) tanık olarak yazılmadı.
     - "Bulunamadi" kaydı yüzünden tanık yazılamayan sözler: Râzî 38:71 (amaç kıskançlık ve büyüklenmekten alıkoymak), İbn Âşûr 36:60 (müşriklere tanıklık), Ebû Hayyân 53:30 (teselli), Râzî 27:59 (müşrikleri susturma), İbn Atıyye 54:43 (Kureyş'e sesleniş), İbn Kesîr 15:72 (yemin Peygamber'e).
     - Leyl suresindeki rivayetin (R-sistem-0024) zinciri ayrıca incelenmedi. Bağı ikinci kontrolde "gösterilemedi" oldu; zincir incelenirse yeniden bakılır.
   - Sâlih, Hûd ve Şuayb'da kalanlar:
     - "Bulunamadi" kaydı yüzünden `bag` tanığı yazılamayan sözler: İbn Atıyye 27:45 (Kureyş'e örnek), İbn Âşûr 46:21, Taberî 46:26, İbn Atıyye 46:27 (Kureyş'e sesleniş). Zemahşerî 7:86, Şinkītî 11:91 `kosul`, İbn Kesîr 26:187 `metin` katmanıyla yazıldı.
     - Şems 11-15'in dönem resmi boş: surenin ilk on ayeti o günlerden bir şey anlatmıyor.
   - Son 21 peygamberde kalanlar:
     - "Bulunamadi" kaydı yüzünden tanık yazılamayan sözler: Râzî 16:112 (kent Mekke değil, Mekke'ye örnektir), Mâverdî 31:19 ve İbn Atıyye 31:19 (gür sesle övünme).
     - Yûnus kıssasını Mekke'den izinsiz ayrılma düşüncesine bağlayan görüş (Söylemez, Aydın) bağ olarak sınanmadı, çünkü yayın tanığı yok.
     - Sâd 21-26 ile Zeyneb evliliği arasında bağ kuran bir tanık taramada görülmedi.
     - Zülkarneyn için soru anlatısının başka yolları aranmalı; şimdiki zincirde adı verilmeyen bir kişi var.
   - Yûsuf'ta bakılmayanlar: fetihte 12:92'nin okunduğu rivayetin sıhhat hükmü (R-sistem-0019) ve Ali Akbar'ın 2022 tarihli Yûsuf makalesinin bağlara katılması.
2. Mûsâ'da tek müfessire dayanan bağların tefsir metnini baştan sona oku (gerekçesinde "yalnız" geçenler).
3. Derveze'nin ve yayın kolunun yeni tanıklarını bağlara kat. Mûsâ'nın 93 bölümünün hepsinde Derveze artık kayıtlı; önceki not ilk 64’ün işlendiğini bildiriyor. Sonraki turda altı bölümde sekiz eşleştirme yapıldı. Sıra numarasından tamamlanma sonucu çıkarma. DEVAM.md başındaki güncel işi izle.
4. Uzman kontrolü. İkinci tur 105 bölümde yapıldı ([son parti](ikinci-tur-02.md)). Bütün 439 bölümde yalnız sesleniş kontrolü de yapıldı. Kalan 334 bölümün bütünüyle yinelenmesi önerilmiyor; gerekçe aynı notta. Müminler ve dönem-olay en oynak iki başlık, uzman önce onlara bakmalı.

### Bir peygamber için sıra

1. `dok.py <peygamber>` ve `tl.py`: bölümleri, tarihleri ve eldeki tanıkları dök.
2. `indir.py <peygamber adları>`: tefsirleri indir.
3. `komsu.py <peygamber>`: önceki 2 ve sonraki 3 ayetin iniş rivayetleri. `hukum.py <peygamber>`: dipnotlardaki sıhhat hükümleri. İkisi atlanmaz; Mûsâ'da atlandığı için eksik kalmıştı.
4. `tara2.py`, sonra dayanağı zayıf yerleri baştan sona oku: `tam.py`, `kisi.py`, `ara.py`.
5. `<peygamber>_tanik.py` ve `<peygamber>_bag.py` yaz, `pyaz.py <veri> <peygamber>` ile tabloya geçir. Örnek: `isa_tanik.py`, `isa_bag.py`, ardından `resim.py isa`. `_bag` dosyasındaki `DR` listesi dönem resmidir.
6. `sistem.py denetle`, `ozet.py <peygamber>` ile say, belgeleri güncelle, `sistem.py kur`.

Dikkat: `pyaz.py veri ibrahim` yeniden çalıştırılırsa ardından `derveze_ekle.py` ve `zincir_duzelt.py` de çalıştırılmalı. Önceki oturumun aşağıdaki numaraları artık dolu olabilir. Yeni kimliği güncel tabloların tümünden denetle. Eski adaylar: T-sistem-0257 (0209, 0210 ve 0252 de boş), R-sistem-0027, BG-musa-0228. 21:76 için İbn Atıyye'nin genel sözü (T-sistem-0114) Enbiyâ suresindeki bütün peygamberler için ikinci küme sayılır.

Bir dizinin bütünü için söylenen sözler (Enbiyâ 72-90, Sâd 45-48) iki bağımsız küme bulunca "orta" yazıldı, tek küme varsa "düşük".

## Çalışma düzeni

- Betikler `devam/sistem-betikler/` klasöründe. Yukarıdaki sırada geçenler yollarını `yol.py` dosyasından alır ve deponun içinde çalışır; başka ayar gerekmez. Betik klasörüne girip çalıştır, veri klasörü olarak `../../sistem/veri` ver. Tek kullanımlık eski betiklerde `/root/...` yolları duruyor.
- İndirilen tefsir metinleri (786 MB) buraya konmadı, çünkü yeniden indirilebilir: `indir.py <peygamber adları>` 21 tefsiri `ham-metin/tum/` içine çeker. Git bu klasörü görmez.
- `musa_yaz.py` tek başına çalıştırılırsa öteki peygamberlerin bağlarını siler; önce o bölümü düzelt.
- Tek kullanımlık betikler (`yama*`, `sema1*`, `yontem2-5`, `proje_yama`, `proje_yama2`, `deneme`, `kayma*`, `olcek*`, `tarihyaz`) yeniden çalıştırılmaz.
- Her kol yalnız kendi uzantılı dosyasını değiştirir: `.sistem`, `.veri`, `.yayin`, `.siralama`.
- Denetim: `python3 sistem/araclar/sistem.py denetle`. Belge: `vahiy-zaman-cizgisi-proje.md` elle değiştirilmez, `proje_sablon.md` düzenlenip `proje.py` çalıştırılır.

## 114 surenin yaklaşık iniş dönemi

`devam/sure-donemleri/sureler.json` her sure için yaklaşık sırayı, evreyi, mümkün yıl aralığını, güveni, listelerin ayrıldığı yeri ve ayrı zamanda indiği söylenen ayetleri verir. Atlas sayfası bu dosyayı kullanır.

- Yeniden üretmek için: `python3 devam/sistem-betikler/sure_donemleri.py [quran.json]`. `quran.json` (npm `quran-json`) verilirse elle yazılan ayet numaraları Arapça ilk sözlerle denetlenir.
- Sıra ve uyum `sina.py`'nin soy oylarından gelir. Yıllar `tarihler` tablosundandır; Mekke surelerinin yılı yoktur.
- `bolumler.txt`: 107 ayet öbeği. Ana kaynak Süyûtî'nin el-İtkân'ındaki istisna, yolculukta inenler, ilk ve son inenler bölümleridir; bu bölümler baştan sona okundu. Ağırlığı düşük olanlar itirazıyla birlikte durur.
- `olaylar.csv`: siyer atlasından alınan, yılı dar olaylara bağlı ayetler (`olay_aktar.py`).
- Güven kuralı: Mekke mi Medine mi olduğu tartışılan sure hep düşüktür. Yüksek, ya bütün soyların aynı evrede birleşmesi ya da surenin yılı bilinen bir olayı anlatmasıdır.
- Eksik: İtkân'ın istisnaları tefsirlerin tek tek sure girişleriyle karşılaştırılmadı.
