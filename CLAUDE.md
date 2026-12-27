# Peygamber atlası: çalışma kuralları
## Kesintiye karşı kayıt

Her oturumun başında DEVAM.md ile güncel uzak dalı ve varsa daha yeni `ara/` dallarını karşılaştır. [Ara kayıt düzenini](devam/ortak-calisma.md#ara-kayit) uygula. İşi alır almaz düzenleyeceğin kaynaklarda yerel izlemeyi başlat. Her küçük adımı bitirince sonucu ve sıradaki adımı kaydet, doğrulayıp yetkili ortak GitHub dalına hemen gönder ve uzak kaydı doğrula. Oturum sonunu bekleme. Kota kesintisinde yalnızca karşı tarafa ulaşmış kayıtlar diğer asistan tarafından görülebilir.

Önce `python3 devam/devir.py` çalıştır ve `devam/ortak-calisma.md` içindeki ortak devir düzenini uygula. `DEVAM.md` dosyasını oku: durum, kalan işler ve sıradaki adım orada. Sonra `vahiy-zaman-cizgisi-proje.md` ve `sistem/yontem/yontem.md`.

## İş bölümü

Proje sahibi 27 Aralık 2026'da işleri böldü: Gemini ve Claude araştırıp yazar, ChatGPT denetler, Claude arayüzü yapar. Yazan, olayı önce çizelgede üstlenir. Olaylar tek tek, [şablondaki](atlas-yeni/dosyalar/SABLON.md) ana ilke ve beş kuralla, en ayrıntılı biçimde yazılır. İş asla basite kaçırılmaz. Sıra [atlas-yeni/DURUM.md](atlas-yeni/DURUM.md) içinde. Kendi işini [iş listesinden](devam/isler/isler.csv) al, kuralları [devam/isler/README.md](devam/isler/README.md) içinde oku. Bu bölümdeki işler DEVAM.md başlığındaki tek yazıcı sırasını beklemez, çünkü dosyaları ayrıdır.

## Her adım siteye çıkar

Proje sahibinin kalıcı isteği (27 Aralık 2026): Claude ve ChatGPT bitirdiği her adımı hemen `main` dalına alır. Proje sahibi gelişmeyi canlı sitede görür: https://peygamber-atlasi.bunyaminatalay07.workers.dev

Adımları [site yayını kuralında](devam/ortak-calisma.md#site-yayini) oku ve uygula.

## Proje

Bu projede Kur'an'daki peygamber kıssalarını iniş sırasına göre inceliyoruz. Amaç, her kıssanın indiği dönemde kime ne söylediğini bulmak ve aynı peygamberin farklı yıllardaki anlatımlarını karşılaştırmak.

## Proje sahibinin istekleri

- Bulunabilen bütün mushaf ve iniş sıralamaları, kitaplar, makaleler ve siteler kapsamda. Kolaya kaçma, acele etme.
- Kapsam dünya. Yalnız Türkçe yayınlar değil, bütün dillerdeki çalışmalar ve yalnız bu konuya yoğunlaşan projeler taranır.
- Makalelerin kullandığı kaynaklar da araştırma verisi sayılır, kaynakçaları incele.
- Bütün içerik Türkçe olacak. Sade yaz. Olay dosyaları ayrıntılıdır, öteki notlar kısa kalır.
- Konuyla ilgili kitapları okuyup yararlı olanı sisteme ekle. Eksik kitapları proje sahibinden isteme, onda yok ve satın alamıyor. Yasal açık kopyalarını sen ara. Sci-Hub gibi yasal olmayan yollar kullanılmaz.
- Site onun isteğiyle yayında. Bitirilen her içerik adımı siteye çıkar. Görünümü o istemeden değiştirme.

## Araştırma kuralları

- Önce tarih belirlenip kilitlenir, sonra bağ aranır. Tarih kıssanın konusundan çıkarılmaz.
- Tarih ve bağ için ayrı güven notu yazılır.
- Bütün iniş listeleri kapsamdadır, her bağımsız soyun tek oyu vardır. Mushaf tertipleri oy kullanmaz.
- On tefsirin aynı sözü on kanıt değildir, bağımsız kök sayılır.
- Tarih ve rivayet uydurma. Bulamadığını ve okumadığını açıkça yaz.
- Yorumu kaynaktan ayır. Tutmayan bağları silme, nedeniyle birlikte göster.
- "Bulunamadı" kayıtlarının çoğunda bölümün tamamı okunmadı. Onları "bağ yok" diye değil, "taramada görülmedi" diye oku.
- Önemli sonuçlar bir tefsir uzmanına gösterilmeden kesin sayılmaz.

## Dosya kuralları

- Kayıtların biçimi `sistem/sema/sema.md` dosyasındadır. Bu belge `sema.json` dosyasından `sistem.py belge` ile üretilir, elle değiştirilmez.
- `sistem/veri/` içindeki her dosyanın uzantısı onu dolduran kolu gösterir: `.sistem`, `.veri`, `.yayin`, `.siralama`, `.hesap`. Bir kol başka kolun dosyasını değiştirmez.
- Veri değişince `python3 sistem/araclar/sistem.py denetle` çalıştır. Hatalı kayıt bırakma.
- `sistem/atlas.sqlite` depoda yok. `python3 sistem/araclar/sistem.py kur` ile kurulur.
- `siralama/` ile `sistem/` yan yana durmalı, betikler birbirini öyle buluyor.
- Eski notlarda ve betiklerde `/mnt/project-files/` geçen yerler bu deponun kök klasörü demektir. `/root/...` yolları eski çalışma ortamına aittir, kullanmadan önce değiştir.
- İndirilen kitap ve tefsir metinlerini depoya koyma. `ham-metin/` klasörü bunun için ayrıldı, git onu görmez.
