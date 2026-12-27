# Peygamber Atlası — Sıfırdan Kurulum (`atlas-yeni`) ile Mevcut Sistem (`sistem/` + `devam/`) Karşılaştırma ve Hata Denetimi Raporu

Bu rapor, mevcut repoya bakılmadan sıfırdan kurulan `atlas-yeni/` veri setinin (`36 olay, 114 sure, 25 kıssa, 25 klasik kaynak, 27 eski birincil kaynak, 29 akademik çalışma, 126 çapraz bağ`) mevcut `sistem/veri/` ve `devam/isler/olaylar.md` ile otomatik karşılaştırılması sonucu üretilmiştir (`python3 atlas-yeni/araclar/karsilastir.py`).

## 1. Genel Ölçek Karşılaştırması

| Katman | Mevcut Repo (`sistem/` + `devam/`) | Sıfırdan Kurulum (`atlas-yeni/`) | Temel Fark |
|---|---|---|---|
| **Siyer Olayları (sistem)** | 56 olay (`siyer_olaylari.sistem.csv`, **0'ı 610 öncesi**) | 64 çekirdek olay (**9'u 610 öncesi**, 523–632) | Mevcut sistem tablosu 610'dan başlıyor; 571 öncesi ve Mekke öncesi eksik. |
| **Site Olay Listesi** | 668 madde (`devam/isler/olaylar.md`) | 36 ana/çekirdek düğüm | Mevcut repoda 668 maddelik site listesi ile 56 maddelik sistem tablosu birbirinden kopuk. |
| **Sureler** | 114 sure (`sureler.sistem.csv`, 6 tartışmalı) | 114 sure (`sureler.json`, Mısır + Nöldeke) | Ayet sayıları birebir tutarlı (0 fark); tartışmalı surelerde örtüşme yüksek. |
| **Kur'an Pasaj / Kıssa** | 439 pasaj, 1226 bağ, 937 dönem resmi | 36 ana kıssa/pasaj, 180 çapraz bağ | Mevcut repo pasaj granülaritesinde çok zengin; `atlas-yeni` siyer↔kıssa↔eski metin köprüsünü tek şemada birleştiriyor. |
| **Eski Birincil Eser / Metin** | 208 eser, 1119 metin (**107 `acilmadi`**) | 35 birincil kaynak (**0 açılmamış**) | Mevcut sistemde 107 eski metin açılmamış ve URL'siz duruyor; kritik Sebeî/Süryani yazıtları eksik. |
| **Klasik Tanık / Kaynak** | 3225 tanık (`taniklar.veri.csv`) | 25 klasik kaynak + 43 akademik | Mevcut sistem klasik Arapça tanıklarda çok derin; modern DergiPark/CNRS/Iranica bağlantıları sınırlı. |

## 2. Tespit Edilen Somut Hatalar, Eksikler ve Çelişkiler

### Hata / Eksik 1: `sistem/veri/siyer_olaylari.sistem.csv` içinde 610 öncesi tek bir olay yok (0 / 56)
- Mevcut `siyer_olaylari.sistem.csv` doğrudan `O-ilk-vahiy (610..610)` ile başlıyor.
- **Sonuç:** 523 Necran (Ashâb-ı Uhdûd), 552/570 Fil Olayı, Kureyş Îlâf ticareti, 570 Doğum, Yetimlik/Ebû Tâlib, Bahîrâ/Hilfü'l-Fudûl, 595 Hz. Hatice evliliği, 605 Kâbe Hakemliği ve Hira inzivası **sistemin vahiy-olay grafiğinde hiç temsil edilmiyor**.
- Ayrıca 610 sonrası çekirdek olaylardan **Medine Vesikası (`Sahîfe`)**, **Huneyn Gazvesi** ve **Hükümdarlara Mektuplar** da `siyer_olaylari.sistem.csv` içinde müstakil olay olarak bulunmuyor (örneğin `medine vesikası` araması: **yok**, `huneyn`: **yok**).
- **Öneri (Claude/ChatGPT):** `devam/isler/olaylar.md` ile `siyer_olaylari.sistem.csv` tek kimlik haritasında birleştirilmeli ve 523–610 arası 9 temel olay + Medine Vesikası + Huneyn `siyer_olaylari.sistem.csv` içine eklenmelidir. Özellikle **523 Necran (`O-523-necran`) ↔ 631 Necran Heyeti (`O-631-necran-heyeti`)** 108 yıllık tarihî köprüsü siteye yansıtılmalıdır.

### Hata / Eksik 2: Fil Olayı tarih çelişkisi iki dosya arasında gizli kalmış
- `devam/isler/olaylar.md` satırı: `- fil | Fil olayı | 569-571 | Mekke` → yalnızca klasik `569-571` aralığını veriyor.
- Oysa `sistem/veri/onceki_eserler.arkaplan.csv` içinde Ebrehe'nin kendi yazıtı `ry506` doğru biçimde **`552`** olarak tarihlenmiş!
- **Sorun:** İki dosya birbirine bağlı olmadığı için kullanıcı sitede Fil Olayı'nı 569–571 görürken, epigrafik 552 kanıtı (ve 552 sonrası `Murayghān 3` yazıtı) olay kartına yansımıyor.

### Hata / Eksik 3: `onceki_metinler.arkaplan.csv` içinde 107 kayıt `okuma=acilmadi` ve URL'si boş
- Toplam 1119 eski metin kaydının dağılımı: `asil-metinle-karsilastirildi`=395, `yayindaki-ceviri`=318, `ingilizce-ceviriden`=296, `acilmadi`=107, `asil-dilden`=3.
- **`107` kayıt (%9.6) hiç açılmamış (`acilmadi`)** ve tam `107` kaydın `adres` sütunu boş.
- En çok açılmamış kayıt içeren eserler: `matta` (13), `yuhanna` (6), `korintliler1` (5), `markos` (5), `elciler` (3), `gilgames` (3), `suleyman-vasiyeti` (3), `talmud-babil` (3), `atrahasis` (2), `epifanius` (2).
- Özellikle **Prokopios (`prokopios`, 2 kayıt)**, **Babil Talmudu (`talmud-babil`, 3 kayıt)**, **Matta (13)** ve **Yuhanna (6)** gibi temel kaynaklar açılmamış bekliyor.

### Hata / Eksik 4: Kritik birincil antik kaynak eksikleri ve tarihleme tek-görüşlülüğü

| Birincil Antik Kaynak / Grup (`atlas-yeni`) | Mevcut `onceki_eserler.arkaplan.csv` Durumu |
|---|---|
| Necran 523 Sebeî yazıtları (`Ry 508`, `Ja 1028`, `Ry 507`) | **EKSİK** |
| Ebrehe `Murayghān 3` (552 sonrası ikinci yazıt) & `Fa 74/3` (*Raḥmānān*) | **EKSİK** |
| Ebrehe `Ry 506` (552) ve `CIH 541` (548) | `cih541` (548), `ry506` (552) |
| Süryani *Himyerliler Kitabı* & Beth Arşamlı Şem'ûn mektupları (523–524) | `himyer-ilahisi` (520-600) |
| Süryani *Sergius Bahîrâ Efsanesi* (Roggema 2009) | **EKSİK** |
| Yakub Serûgî (*Ashâb-ı Kehf* Süryani vaazı, ~500) | **EKSİK** |
| Süryani İskender Efsanesi (*Neṣḥānā*) | `iskender-efsanesi` (629-630 dolayı) |
| Zerdüşt Avesta (*Yasna*, *Yeşt*, *Vendîdâd*) & *Ardā Wīrāz Nāmag* | `yasna` (sözlü biçimi MÖ 2. binyıl sonu; yazıya geçişi MS 500'den sonra), `yast` (sözlü biçimi MÖ 6. yüzyıl dolayı; yazıya geçişi MS 500'den sonra), `arda-viraf` (Sâsânî dönemi malzemesi, son hâli 9.-10. yüzyıl) |
| Tevrat *Hakimler 7* & *1. Samuel 17* (Tâlût–Gidyon–Dâvûd) | `hakimler` (MÖ 6. yüzyıl dolayı), `samuel1` (MÖ 6. yüzyıl dolayı) |
| Aramice *Targum Şeni* (Süleymân–Belkıs) | `targum-seni` (tarihi tartışmalı, çoğunlukla 7.-9. yüzyıl) |
| *Tomas'ın Çocukluk İncili* (Çamurdan kuş) | `tomas-cocukluk` (2. yüzyıl sonu) |
| Prokopios (*Savaşlar*, 550 dolayı) | `prokopios` (550 dolayı) |

- **Özellikle dikkat çeken tarihleme sorunu (`iskender-efsanesi`):** Mevcut `onceki_eserler.arkaplan.csv` Süryani İskender Efsanesi'ni (*Neṣḥānā*) tek tarihle **`629-630 dolayı`** olarak etiketlemiş. Bu tarih Reinink'in eski görüşünü yansıtır; ancak Tommaso Tesei (2013/2023) ve Kevin van Bladel'in ortaya koyduğu daha erken tarihleme tartışması belirtilmeden `629-630` yazıldığında, Geç Mekke'ye (619–622) tarihlenen Kehf 18:83–99 ile kronolojik çelişki doğar.
- **Necran 523 çağdaş yazıtları eksik:** Zûnüvâs'ın kendi komutanlarının 523'te kayaya kazıdığı **`Ry 508`**, **`Ja 1028`** ve **`Ry 507`** yazıtları ile **`Murayghān 3`** ve **`Fa 74/3` (*Raḥmānān*)** mevcut `onceki_eserler.arkaplan.csv` içinde yok.
- **Ashâb-ı Kehf Süryani birincil kaynağı (Yakub Serûgî) ve Sergius Bahîrâ Efsanesi eksik.**

### Hata / Eksik 5: Sure kronolojisi ve tartışmalı surelerin örtüşmesi
- Ayet sayısı uyuşmazlığı: **0** (114 surenin tamamı birebir tutarlı).
- Mevcut `sureler.sistem.csv` içinde `tartismali` işaretli sureler: `[13, 22, 55, 76, 98, 99]`.
- `atlas-yeni/veri/sureler.json` içinde Mısır (1924) ile Nöldeke–Schwally arasında Mekki/Medeni uyuşmazlığı çıkan sureler: `[13, 55, 76, 99]`.
- Bu örtüşme her iki sistemin sure omurgasında sağlıklı ve güvenilir olduğunu doğruluyor.

## 3. Mevcut Sistemin Güçlü Yönleri (Korunmalı)

- `sistem/veri/pasajlar.veri.csv` (439 pasaj), `taniklar.veri.csv` (3.225 Arapça/Türkçe klasik tanık) ve `siralamalar.siralama.csv` (60 farklı nüzul sıralaması) son derece güçlü bir veri altyapısı sunuyor.
- `siyer_olaylari.sistem.csv` içinde `O-yoksullari-kovma`, `O-nadr-oykuleri`, `O-ibnuz-zibara`, `O-bizans-yenilgisi`, `O-bizans-zaferi` gibi doğrudan Kur'an pasajlarına bağlanan ince taneli mikro-olaylar çok değerli.

## 4. Claude ve ChatGPT İçin Öncelikli Aksiyon Listesi

1. **ChatGPT (Denetim & Veri Tamamlama):** `onceki_metinler.arkaplan.csv` içindeki **107 `acilmadi` kaydı** öncelik sırasıyla (Prokopios, Talmud, İnciller, Süleyman Vasiyeti) birincil metinlerden doğrulayıp `adres` alanlarını doldurmalı; `Ry 508`, `Ja 1028`, `Ry 507`, `Murayghān 3`, `Fa 74/3`, Yakub Serûgî ve Sergius Bahîrâ kayıtlarını `onceki_eserler.arkaplan.csv` tablosuna eklemeli.
2. **ChatGPT (Tarihleme Düzeltmesi):** `iskender-efsanesi` tarihini `629-630 dolayı` yerine tartışmalı aralık (`6. yüzyıl sonu – 630; Tesei / Reinink tartışmalı`) olarak güncellemeli; `fil` olayına `552 (Ry 506) / 569–571 (klasik)` çift tarih notu eklemeli.
3. **Claude (Arayüz & Veri Köprüsü):** `siyer_olaylari.sistem.csv` ile `devam/isler/olaylar.md` arasındaki kopukluğu gidermeli; 523–610 arası 9 temel olayı, Medine Vesikası'nı ve Huneyn'i ana zaman çizelgesine entegre edip `atlas-yeni/veri/baglar.jsonl` modelindeki **olay ↔ kıssa ↔ eski birincil kaynak ↔ modern akademik** 4'lü kart görünümünü canlı siteye yansıtmalı.
