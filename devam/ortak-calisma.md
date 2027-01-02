# Claude ve ChatGPT nasıl sırayla çalışır?

Tek güncel iş kaydı, depo kökündeki [DEVAM.md](../DEVAM.md) başlığıdır. İki asistan aynı anda aynı işte yazmaz. İşlerin geçmişini Git tutar. Program diğer asistanı başlatamaz, kota göremez veya kendi kendine GitHub’a gönderemez.

## Devralma

1. Son paylaşılan dalı veya son paketi aç. Ana dalı ve henüz birleşmemiş dalları kontrol et. Aynı işte daha yeni bir commit varsa onu esas al. Yerel değişiklikleri silme.
2. Depo kökünde `python3 devam/devir.py` çalıştır. `CLAUDE.md`, `DEVAM.md`, ilgili kolun notu, ana proje ve yöntem dosyasını oku. Yeni varsayım eklemeden önce gerçek tanık ve bağ kayıtlarını denetle.
3. Durum açıksa aşağıdaki örnekteki sırayı ve adı güncelle. Komutlar yereldir. Kayıt değiştiğinde commit et ve ortak çalışma dalına aktar. Başka bir yazıcı önce davrandıysa zorla gönderme. Güncel sürümü al ve tekrar kontrol et.

```bash
python3 devam/devir.py al 1 Claude MUSA-05 "Mâide dosyaları açıldı" "Önce 5:41–43 rivayetlerini karşılaştır" devam/karsilastirma-01.md
python3 sistem/araclar/incele.py bag BG-musa-0068
python3 sistem/araclar/incele.py bag BG-musa-0070
```

<a id="ara-kayit"></a>
## Ara kayıt

Her oturumda GitHub’daki son devir ve daha yeni çalışma dalları kontrol edilir. Ana depoya eklenmemiş bir taslak varsa önce taban ve sıra bilgilerini karşılaştır. Kaydı devraldıktan sonra değişecek dosyaları seç. Yeni dosyayı ilk yazıştan hemen sonra listeye ekle. Proje kökünden ayrı bir terminalde örneğin şu komut çalıştırılabilir.

```bash
python3 devam/ara.py ChatGPT --izle harita/kasas.csv harita/birlikte.csv sistem/ayetler/okuma.csv
```

- Claude kendi adıyla çalışır. Örnekteki dosyaların yerine yalnız o anki işin dosyalarını yaz. Çalışan izleyiciye aynı oturumda başka dosyalar eklemek için önce Ctrl+C ile durdurup tam listeyle başlat. Silme veya taşıma için önce mevcut hâli kaydet.
- İlk kayıt hemen yapılır. İzleme açıkken iki saniyede bir değişen dosyalar ve DEVAM.md yerel bir Git dalında tutulur. Değişiklik yoksa yeni commit üretilmez. `--izle` olmadan tek kayıt alınır. Dosya seçimi açıkça yapılır. Gizli dosyalar, ham metinler, kişisel veriler ve anahtarlar taslağa girmemelidir.
- Dal adı ekrana yazılır. Sıra, devir veya HEAD değişince izleyici durur. Yeni işe veya yeni sıraya geçildiğinde yeniden başlat. Ara dal değişiklikleri çalışma dalına, Git hazırlama alanına veya uzak sunucuya kendiliğinden aktarılmaz.
- Yerel kesintiden sonra `git branch --list 'ara/*'` ve `git log -1 DAL` ile kaydı bul. DAL yerine gerçek dal adını yaz. `git diff HEAD DAL -- DOSYA` ile farkı incele. Gerekli satırları çalışma kopyasına al. Geçerli devir başlığını eski bir taslakla değiştirme.
- Denetlenen her küçük adımı aynı oturumda hemen GitHub’a aktar. Uzun bir işte henüz sınanmamış bir adımı da paylaşmak gerekiyorsa yalnızca paylaşım izni olan, gözden geçirilmiş proje dosyalarını ayrı bir çalışma dalına gönder. Ham taslak geçmişini topluca yayımlama. Asistan değiştiğinde paylaşılmamış yerel kayıtların diğer tarafta bulunduğunu varsayma.
- Her uzak kaydın kimliğini doğrula. Uzak dal ilerlemişse farkı incele ve iki çalışmayı koruyarak birleştir. Zorla gönderme. Bağlantı kesilirse yerel dalı koru ve son uzak kayıt noktasını belirt. Ara kayıt bir kota izleyicisi değildir.

<a id="site-yayini"></a>
## Site yayını

> **Değişti (2 Ocak 2027).** Aşağıdaki kalıcı yayın izni artık geçerli değil. Siteye çıkacak her değişiklik için proje sahibinin onayı alınır ([KURALLAR.md](../KURALLAR.md)). Kurma ve sınama adımları geçerlidir.

Proje sahibi 27 Aralık 2026'da şunu istedi: iki asistan da bütün gelişmeleri anlık olarak siteye ekler, o da canlı görür. Bu istek, denetimi geçen her adımı `main` dalına almak için kalıcı izindir. Adım başına yeniden sorma.

Bir adım, sonucu okunabilen en küçük iştir: bir ders sahnesi, bir grup ayet notu, bir kaynak taraması. Her adımda:

1. Yeni içeriğin sitede göründüğünden emin ol. Hangi dosyanın nereye çıktığı [site/README.md](../site/README.md) içinde. Yeri olmayan yeni bir tür eklediysen siteye yerini de aynı adımda aç.
2. `devam/gelismeler.csv` dosyasına bir satır ekle: Türkiye saatiyle zaman, adın, kısa başlık, bir iki cümle sade açıklama, sitedeki adresi (`ders/28/1`, `ayet/28:47` gibi). Proje sahibi bunu ana sayfada görür. Yalnız iç düzenleme yaptıysan satır ekleme.
3. `python3 site/derle.py` çalıştır. Önce veriyi denetler, sonra siteyi kurar. Hata verirse gönderme. Bağlantı yüzünden metin indirilemiyorsa en az `python3 sistem/araclar/sistem.py denetle` geçmeli.
4. Güncel `main` dalını al, birleştir, gönder. Diğer asistan önce davrandıysa iki çalışmayı da koru. Zorla gönderme.
5. Cloudflare siteyi yaklaşık bir dakikada yeniler. Erişimin varsa `surum.json` ya da ana sayfadaki “Son gelişme” satırıyla doğrula. Kurulum hata verirse eski sürüm yayında kalır. Hatayı bir sonraki işten önce düzelt.

Bitmemiş ya da sınanmamış iş `main` dalına girmez, çalışma dalında bekler. İndirilen kitap metni, kişisel bilgi ve anahtar hiçbir dala girmez. Sitenin görünümünü değiştirmek, silmek ya da içeriği toplu kaldırmak bu izne girmez, bunlar için proje sahibine sor.

## Kota kesilmeden kayıt

Her küçük araştırma birimini bitirince gerekçeyi, açık soruyu ve dayanağı yaz. Bitmemiş kanıtı karar diye kaydetme. Her seferinde son sıra numarasını kullan. Aşağıdakiler komut biçimi örneğidir.

```bash
python3 devam/devir.py kaydet 2 Claude MUSA-05 "5:41–43 rivayetleri ayrıldı" "5:44–45 ile karşılaştır" devam/sistem.md
python3 devam/devir.py birak 3 Claude MUSA-05 "Karşılaştırma notu kaydedildi" "Burûc 17–18 nispetini doğrula" devam/sistem.md
```

`kaydet` işi aynı asistanda bırakır. `birak` sıradaki işi açar. Yeni işin kimliğini sonraki `al` belirler. Kayıttan önce veri, testler ve rapor denetlenir. Rapor değişmişse geçici dosyada üret, farkı incele ve güncel raporu koy. Kontrollerden sonra ilgili dosyalar ile DEVAM.md’yi aynı commit içinde paylaş. Büyük bir işi sonuna kadar bekletme.

**Ani kesinti.** Kullanıcı geçişi bildirdiğinde veya önceki oturumun durduğu doğrulandığında, son paylaşılan dosyalardaki işi denetle. `çalışılıyor` kalmışsa `al` yerine `devral` kullan. Güncel sıra ve aynı iş kimliğini ver. Son alanlarda kesinti nedenini, eksik adımı ve kanıtı yaz. Paylaşılmamış son düzenlemeleri diğer asistan göremez. Yerel sıra koruması farklı bilgisayarlarda eşzamanlı yazmayı tek başına engellemez.

## GitHub bağlantısı yokken

Son ortak committen itibaren yalnız bu işe ait değişiklikleri içeren temiz dalda çalış. `python3 devam/devir.py paket TABAN_COMMIT ../Atlas.patch` ile paylaşılabilir farkı üret. Dosyayı önce incele. Ham metin, kişisel bilgi veya ilgisiz değişiklik gönderme. Tam içerik için depo erişimi gereklidir.

Alan asistan paketi çalışma ağacının dışında tutar. Depo kökünde yeni bir çalışma dalı açar. Önce `git apply --reverse --check ../Atlas.patch` başarılıysa paket zaten uygulanmıştır. Yeniden uygulama. Aksi durumda `git -c core.whitespace=cr-at-eol apply --check ../Atlas.patch` ve başarılıysa aynı komutu `--check` yerine `--index` ile çalıştır. Uyuşmazlıkta satırları zorla ekleme. Güncel dosyaları ve paket tabanını karşılaştır. Ardından `python3 devam/devir.py kontrol` ve `python3 devam/devir.py` çalıştır. Doğrulanan değişiklikleri çalışma dalında sakla. Sadece kullanıcı yetkisi olan depoya gönder. Depo görünürlüğünü kendiliğinden değiştirme. Ana dala yalnız [site yayını](#site-yayini) kuralıyla gönder.

## İkinci tur

`python3 devam/devir.py kalan` mevcut örneklemin dışında kalan kimlikleri gösterir. İlk 65’in örneklem ve karar dosyalarını koru. Eski `ikinci_tur.py sec` eski örneklemin üzerine yazabilir. Ayrı bir değerlendirmede ilk hükümler gösterilmeden çalışılmalı. Bu denetim bir uzman değerlendirmesi yerine geçmez.
