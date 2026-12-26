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

Alan asistan paketi çalışma ağacının dışında tutar. Depo kökünde yeni bir çalışma dalı açar. Önce `git apply --reverse --check ../Atlas.patch` başarılıysa paket zaten uygulanmıştır. Yeniden uygulama. Aksi durumda `git -c core.whitespace=cr-at-eol apply --check ../Atlas.patch` ve başarılıysa aynı komutu `--check` yerine `--index` ile çalıştır. Uyuşmazlıkta satırları zorla ekleme. Güncel dosyaları ve paket tabanını karşılaştır. Ardından `python3 devam/devir.py kontrol` ve `python3 devam/devir.py` çalıştır. Doğrulanan değişiklikleri çalışma dalında sakla. Sadece kullanıcı yetkisi olan depoya gönder. Ana dalı veya depo görünürlüğünü kendiliğinden değiştirme.

## İkinci tur

`python3 devam/devir.py kalan` mevcut örneklemin dışında kalan kimlikleri gösterir. İlk 65’in örneklem ve karar dosyalarını koru. Eski `ikinci_tur.py sec` eski örneklemin üzerine yazabilir. Ayrı bir değerlendirmede ilk hükümler gösterilmeden çalışılmalı. Bu denetim bir uzman değerlendirmesi yerine geçmez.
