# Peygamber atlası

Kur'an'daki peygamber kıssalarını iniş sırasına göre inceleyen bir araştırma projesi. Her kıssa için şu soru sorulur: **Bu kıssa indiği gün kime ne söylüyordu, o sırada ne yaşanıyordu?**

Depo gizli tutulmalıdır, çünkü kayıtlarda telifli eserlerden alıntılar var.

## Başka bir Claude hesabında devam etmek

1. Öteki Claude hesabında GitHub'ı aynı GitHub hesabıyla bağla.
2. Yeni bir proje ya da oturum aç, bu depoyu ekle.
3. İlk mesaj olarak şunu yaz:

> Depodaki CLAUDE.md ve DEVAM.md dosyalarını oku. Projeye kaldığı yerden devam et.

## Nerede ne var?

| Yer | İçinde ne var? |
|---|---|
| `DEVAM.md` | Projenin şu anki durumu, kalan işler ve sıradaki adım |
| `CLAUDE.md` | Claude'un uyacağı kurallar |
| `vahiy-zaman-cizgisi-proje.md` | Projenin ana dosyası: fikir, yöntem, sonuçlar |
| `sistem/veri/` | Bütün kayıtlar, birbirine bağlı CSV tabloları |
| `sistem/yontem/yontem.md` | Bir bağın ne zaman kabul, ne zaman reddedileceği |
| `sistem/sema/sema.md` | Tabloların ve sütunların açıklaması |
| `sistem/araclar/` | Denetim ve sınama araçları |
| `siralama/` | İniş listelerinin raporu, karşılaştırma tablosu, betikleri |
| `kaynak-taramasi/` | Kitap, makale ve site taraması, temin listesi |
| `veri/` | Kıssa envanterinin ek dosyaları ve çalışma betikleri |
| `devam/` | Her iş kolunun kendi ayrıntılı devam notu |
| `arsiv/` | Proje dosyasının ilk hâli |

## Araçlar

Yalnız Python 3 gerekir.

    python3 sistem/araclar/sistem.py denetle    # bütün kayıtları kurallara göre denetler
    python3 sistem/araclar/sistem.py durum      # neyin ne kadarı dolu
    python3 sistem/araclar/sistem.py kur        # tabloları tek veritabanında toplar (sistem/atlas.sqlite)
