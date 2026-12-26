# Peygamber Atlası 3.4

26 Aralık 2026. GitHub ana dalı `3436393`, Claude’un `15f0280` arka plan çalışması ve 3.3 Nûh öncesi araştırmaları aynı kopyada birleştirildi. İlk turdaki 439 kıssa bölümü ve 1.204 bağ ile tarih kilitleri korundu. [Nûh incelemesi](nuh-06.md) ve [30 atfın karşılaştırması](nispet-34.md) bu sürümdedir. [Sıradaki iş](../DEVAM.md) her zaman devir başlığındadır.

## Neler okunabilir?

- 6.236 ayetin tamamı adreslendi. 78 ayette 85 inceleme notu var. 6.158 ayette bu tür yeni bir not yok. Dizin, ayetlerin tek tek araştırılıp bitirildiğini göstermiyor.
- Asıl veri tabanında 56 siyer olayı bulunuyor. Ayrı siyer taramasında 412 olaydan 403’ünde 59 eserden 1.423 kısmi okuma mevcut. 1.493 metin eşleşmesi okuma sayılmadı. İki olay listesinin kimlikleri kendiliğinden birleştirilmedi.
- 255 olay ve ayet aralığında 1.351 kaynak yeri var. 216 aralıkta program en az bir iniş kalıbı saptamış. Aralıklar 696 farklı ayete uzanıyor. Örneğin 22:11’deki bedevisart kodunda yalnız tarama var. Kısmi okuma yok.
- 166 karşılaştırma, 571 ayet aralığı ve 444 kaynak bağlantısı içeriyor. Aralıklar 1.539 farklı ayeti kapsıyor. Yazılı biçimi geç tarihli veya tartışmalı eserler ve açılmamış metinler ayrıca belirtiliyor. Benzerlik doğrudan aktarım göstermez.
- Önceki asistanların okumaları yeniden yapılmış gibi sayılmadı. İlk tur, ikinci tur örneklemi ve yeni okuma notları farklı çalışmalardır. Bir uzman incelemesinin yerini tutmaz.

## Kullanım

Python 3.10 veya üzeri. Depo kökünde çalıştır.

```bash
python3 devam/devir.py
python3 devam/devir.py kontrol
python3 sistem/araclar/ayet.py rapor
python3 sistem/araclar/ayet.py 6:52 --iz
python3 sistem/araclar/ayet.py 11:29 --iz
python3 sistem/araclar/ayet.py aktar ../Tablolar
python3 sistem/araclar/kitap.py ../Atlas.epub
```

E-kitapta Nûh bölümünden ayete, oradan siyer dosyasına veya metin karşılaştırmasına geçilebilir. Her siyer dosyasındaki kısmi okumalar olay düzeyindedir. Taramanın işaretlediği ayet aralığı bu dosyadaki her alıntıya uygulanmaz. Önce kaynak yerini ve ilgili cümleyi doğrula.

Tablolarda Ayetler.csv içindeki siyer_tarama alanı Siyer_tarama.csv ile, arka_plan alanı arka_planlar.arkaplan.csv ile izlenir. Kaynak notları Inceleme.csv ve Nispet.csv dosyalarındadır. Yan tabloları sistem/veri altına kopyalama. Bilgisayar eşleşmesi için Siyer_eslesme.csv, kısmi okuma için Siyer_okuma.csv kullanılır.

## Açık işler

T-sistem-0242 için derleme dipnotu ve T-kissa-0458 ile T-kissa-0891 için aktarım yolu açık. İki hassas bağın asıl tanıkları kontrol edilecek. İlk turdaki 271 uyarı ve ikinci turda kalan 374 bölüm ayrıca izleniyor. Zaman tünelinin özgün arayüzü bu sürümün dosyaları arasında yok. Tasarım ve yayın yapılmadı.
