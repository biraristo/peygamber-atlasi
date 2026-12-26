# Önceki dinlerin ve toplumların arka planı

26 Aralık 2026. Proje sahibinin isteği: Kur'an'daki bir olay, söz ya da hüküm önceki dinlerde veya toplumlarda da geçiyorsa o hikâyeyi bul ve ekle.

## Durum

İlk tarama bitti. 436 kayıt, 114 surenin hepsinde en az bir ayete bağlı; 6.236 ayetin 3.517'si bir kayda bağlı. Kalan ayetler için "arka planı yok" denemez, taramada görülmedi. Liste: `sistem/arka-plan/kapsam.md`.

- Corpus Coranicum'un 713 karşılaştırma metninin 696'sı kayda bağlandı. 17'sinde yalnız bir sözcük ortak; nedenleri `yalniz-sozcuk.csv` içinde.
- Kayıtların dayandığı 1.102 metnin 392'si asıl metinle otomatik karşılaştırıldı, 3'ü asıl dilinden okundu, 600'ü yayındaki çevirilerden okundu. 107'si bu çalışmada açılamadı, genel bilgiden yazıldı ve öyle işaretli.
- 385 kayıtta metnin Mekke ya da Medine'de bilindiğini gösteren özel bir kanıt yazılmadı. Benzerlik, alıntı kanıtı değildir.

## Dosyalar

`sistem/arka-plan/OKU.md` kayıt biçimini anlatır. Metin dosyaları değişince sırayla çalıştır:

```
python3 sistem/araclar/arka_plan.py yaz
python3 sistem/araclar/arka_plan.py kapsam
python3 sistem/araclar/sistem.py denetle
```

Atlas sayfası için: `python3 sistem/araclar/arka_plan.py site <dosya>`.

## Kalan işler

1. Açılamayan 107 metni yasal açık kopyalarından bulup okumak (`okuma` sütunu `acilmadi`).
2. Kapsam listesinde görülmeyen ayetleri sure sure taramak.
3. Hayvan adakları (Mâide 103, En'âm 136-138), av yasağı (Mâide 1, 95) ve zıhâr (Mücâdele 2) için Kur'an öncesi kaynak bulunamadı. Güney Arabistan yazıtlarında aranabilir.
4. Benzerlikleri bir dinler tarihi uzmanına göstermek.
