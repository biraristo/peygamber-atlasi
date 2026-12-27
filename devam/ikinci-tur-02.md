# İkinci kontrol, ikinci parti (IKINCI-02)

27 Aralık 2026, Claude. Kalan 374 bölümden 40'ı yeniden değerlendirildi. İkinci tur artık 105/439 bölümde, 334 bölüm bir kez yargılanmış durumda.

## Nasıl yapıldı?

- `python3 devam/sistem-betikler/ikinci_tur2.py sec` güveni en düşük ve en tartışmalı bölümleri seçti. Aynı yer iki kez alınmadı, ilk 65'in kayıtları değişmedi.
- `goster` ilk hükmü, güveni ve gerekçeyi göstermeden ayeti, tanıkları ve iddiayı verdi. Hükümler ilk turla karşılaştırılmadan önce donduruldu.
- `olc` uyuşmayı hesaplar. İki turun hükmü ve her farkın kararı `devam/ikinci-tur-kod.csv` içindedir.

40 bölümün 5'inde kayıt değişti. Kalan 35'inde ilk hüküm korundu.

## Değişen kayıtlar

| Yer | Ne değişti? | Neden? |
|---|---|---|
| Mâide 12-13 | Peygamber muhatap olarak eklendi (BG-musa-0252, yüksek) | 13. ayet ona "yine de affet" der |
| Mâide 41-43 | Peygamber (BG-musa-0253, yüksek) ve münafıklar (BG-musa-0254, orta) eklendi | 41. ayet "Ey Elçi" diye başlar, "ağızlarıyla inandık" diyenleri anlatır |
| Kehf 83-98 | Bizans zaferi iddiası: gösterilemedi → çürüdü (BG-zulkarneyn-0005) | Zafer 628-629, sure 610-622 |
| Hadîd 16 | Üç Medine iddiası: gösterilemedi → çürüdü (BG-musa-0190, 0191, 0192) | Müslim'deki İbn Mes'ûd sözüyle ayet 613-618'e kilitli |
| Leyl 3 | Bilâl'in azat edilmesi: ayakta (düşük) → gösterilemedi (BG-adem-0073) | Rivayetin sağlamlık hükmü bulunamadı, karşısında başka bir anlatı var |

Hadîd 16'nın Îsâ altındaki aynı iki iddiası da düzeltildi (BG-isa-0084, 0085). O bölüm 40'ın içinde değildir.

## Dokunulmayanlar

- **Necran heyeti, on iddia:** Kilitli tarihle kesişmiyor ama heyetin yılı tartışmalı. "Gösterilemedi" kaldı.
- **Bedir'e bağlanan Mekke ayetleri, altı iddia:** Önceden verilmiş işaret olarak okunabilir. "Gösterilemedi" kaldı.
- Tek müfessire dayanan düşük güvenli muhataplar silinmedi. İkinci tur onları görmese de sözün kaynağı kayıtlı.

## Sınırlar

- İki turu da aynı model yaptı. Bu, ikinci bir uzman görüşü yerine geçmez.
- Tefsir metinleri baştan okunmadı, kayıtlı tanıklar yeniden tartıldı.
- Tübba' ve çok soru soranlar gibi adsız elçiler içinde BG-adsiz-0012'nin ilk hükmü turdan önce görülmüştü. O satır kör sayılmaz.
- Örneklem en zayıflardan seçildi. Oranlar bütün tabloya genellenemez.

## Kalan 334 bölüm için öneri

Hepsini tek tek yeniden yargılatmak önerilmiyor. En zayıf 40 bölümde bile değişen beş kaydın ikisi kural taramasıyla, ikisi ayetin seslenişine bakarak bulunabilirdi. Daha az kotayla daha çok şey bulacak yol:

1. Bütün bölümlerde "ayet kime sesleniyor?" taraması: "Ey Elçi", "sen", "Ey inananlar", "Ey Kitap ehli" sözleri olup o muhatap yazılmamışsa yalnız o bölüme bak.
2. Bir tefsir uzmanına önce müminler ile dönem ve olay bağlarını göster.
