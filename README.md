# Peygamber Atlası

Hz. Muhammed'in hayatını olay olay ve Kur'an'daki peygamber kıssalarını iniş sırasına göre inceleyen bir araştırma projesi.

**Ana soru:** Bu kıssa indiği gün kime ne söylüyordu, o sırada ne yaşanıyordu?

**Site:** https://peygamber-atlasi.bunyaminatalay07.workers.dev

## Durum (2 Ocak 2027)

Çalışma yeni bir düzene geçti, yeni iş proje sahibinin isteğiyle başlar. Ayrıntı: [DEVAM.md](DEVAM.md).

| İş | Durum |
|---|---|
| Mushaf ve iniş sıralamaları | 60 liste karşılaştırıldı |
| Kıssa bölümleri | 439 bölüm, 1.226 bağ değerlendirmesi, 3.696 tanık. İkinci kontrol 105 bölümde tamam, uzman kontrolü yapılmadı |
| Siyer olayları | 668 kayıt bu depoda. Genişletilmiş liste ve makaleler proje sahibinin bilgisayarında |
| Olay dosyaları | 16 olay üzerinde çalışıldı, 9'u onaylı (biri sınırlı): [atlas-sistem](atlas-sistem/README.md) |
| Peygamber makaleleri | Hızır yazıldı, Mûsâ sürüyor. Yayımlanmadığı için burada yok |

## Önce bunları oku

| Dosya | İçinde ne var? |
|---|---|
| [KURALLAR.md](KURALLAR.md) | Geçerli çalışma, araştırma, makale ve tasarım kuralları |
| [DEVAM.md](DEVAM.md) | Durum, kalan işler, eski devir kayıtları |
| [devam/karar-gecmisi.md](devam/karar-gecmisi.md) | Hangi karar ne zaman, neden alındı |
| [devam/makale-yazim-kilavuzu.md](devam/makale-yazim-kilavuzu.md) | Makale nasıl yazılır |
| [vahiy-zaman-cizgisi-proje.md](vahiy-zaman-cizgisi-proje.md) | Projenin fikri, yöntemi ve ilk sonuçları |

## Nerede ne var?

| Yer | İçinde ne var? |
|---|---|
| `sistem/veri/` | Kayıtlar, birbirine bağlı CSV tabloları ([açıklaması](sistem/sema/sema.md)) |
| `sistem/yontem/` | [Bir bağ ne zaman kabul edilir](sistem/yontem/yontem.md), [ayet ve kaynak sorguları](sistem/yontem/inceleme.md) |
| `sistem/araclar/` | Denetim ve sınama araçları |
| `siralama/` | İniş listelerinin raporu ve karşılaştırması |
| `kaynak-taramasi/` | Kitap, makale ve site taraması: [siyer](kaynak-taramasi/siyer/OKU.md), [yeni olaylar](kaynak-taramasi/siyer/yeni-olaylar/OKU.md), [iniş sebepleri](kaynak-taramasi/ayet-inis/OKU.md), [olay kaynakları](kaynak-taramasi/olaylar/OKU.md) |
| `harita/` | Kıssa ve siyer haritası, Kasas ve Yûsuf dersleri |
| `site/` | Siteyi kuran kod ([açıklaması](site/README.md)) |
| `atlas-yeni/` | İlk olay şablonu ve dosyaları (eski düzen) |
| `atlas-sistem/` | 27–28 Aralık olay yazım kaydı ve Necran tasarımı (eski düzen) |
| `veri/` | Kıssa envanterinin ek dosyaları |
| `devam/` | Her iş kolunun ayrıntılı notu |
| `arsiv/` | Proje dosyasının ilk hâli |

Sürüm notları: [3.4](devam/atlas-34.md) · [3.5](devam/harita-35.md) · [3.6](devam/atlas-36.md) · [3.7](devam/atlas-37.md)

## Araçlar

Python 3.12 ya da üstü yeter.

    python3 sistem/araclar/sistem.py denetle    # bütün kayıtları kurallara göre denetler
    python3 sistem/araclar/sistem.py durum      # neyin ne kadarı dolu
    python3 sistem/araclar/sistem.py kur        # tabloları tek veritabanında birleştirir
    python3 harita/derle.py                     # harita/index.html dosyasını üretir
    python3 site/derle.py                       # siteyi site/cikti içine kurar

## Açık depo

Depo herkese açıktır. Kitapların tam metni, kişisel bilgi, anahtar ve yayımlanmamış makale konmaz. Kayıtlarda telifli eserlerden alıntılar kaynağıyla birlikte yer alır.
