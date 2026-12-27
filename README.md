# Peygamber atlası

Kur'an'daki peygamber kıssalarını iniş sırasına göre inceleyen bir araştırma projesi. Her kıssa için şu soru sorulur: **Bu kıssa indiği gün kime ne söylüyordu, o sırada ne yaşanıyordu?**

Depo gizli tutulmalıdır, çünkü kayıtlarda telifli eserlerden alıntılar var.

## 3.7 · Mûsâ ve Yûsuf dersleri

`python3 harita/derle.py` ile üretilen `harita/index.html` dosyasını tarayıcıda açın. Kıssalar bölümünde Kasas 1–88 ile Yûsuf 1–111 yer alır. Ayetler bölümünde iniş rivayetlerini, Siyer bölümünde ek olayları ve kaynak karşılaştırmalarını arayabilirsiniz.

[Örnek ders, kapsam ve kaynak sınırları](devam/atlas-37.md) · [Güncel devir](DEVAM.md)

## 3.6 · Yûsuf dersleri ve siyer haritası

Haritayı `python3 harita/derle.py` ile üretin. `harita/index.html` dosyasında Kıssalar sekmesinden Yûsuf dersini açın. 111 ayetin okuma notları 12 sahnede incelenebilir. [3.6 kullanım ve devir notu](devam/atlas-36.md) · [Kaynak denetimi](devam/kaynak-07.md)

[Siyer taraması](kaynak-taramasi/siyer/OKU.md), [256 yeni olay](kaynak-taramasi/siyer/yeni-olaylar/OKU.md), [iniş sebebi notları](kaynak-taramasi/ayet-inis/OKU.md) ve [olay kaynakları](kaynak-taramasi/olaylar/OKU.md) ayrı dizinlerdir. Haritadaki 56 çekirdek olayla aynı kapsamda sayılmazlar.

## 3.5 kıssa ve siyer haritası

`python3 harita/derle.py` ile tarayıcıda açılabilir harita/index.html üretilir. [Kullanım ve kaynaklar](devam/harita-35.md) · [Mekân ve ayet bağlantıları](harita/baglar.txt)

## 3.4 araştırma baskısı

[İçerik ve yeniden üretim](devam/atlas-34.md) · [Nûh ve yoksul inananlar](devam/nuh-06.md) · [Otuz atfın kontrolü](devam/nispet-34.md)

## Claude ve ChatGPT ile sırayla çalışma

Güncel kopyada `python3 devam/devir.py` çalıştır. [Tek devir kaydı](DEVAM.md) · [Kesinti ve bağlantısız aktarım](devam/ortak-calisma.md) · [Araştırma denetimi](devam/arastirma-denetimi.md) · [Ayet ve kaynak sorguları](sistem/yontem/inceleme.md)

İlk mesaj olarak “Güncel devir kaydını oku, ortak çalışma düzenine göre sıradaki işi üstlen ve sürdür” yeterlidir. Bu yalnızca en güncel dosyaları gören oturumda geçerlidir.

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
| `kaynak-taramasi/olaylar/` | Siyer olaylarının hadis, tefsir ve araştırma karşılıkları |
| `veri/` | Kıssa envanterinin ek dosyaları ve çalışma betikleri |
| `devam/` | Her iş kolunun kendi ayrıntılı devam notu |
| `arsiv/` | Proje dosyasının ilk hâli |

## Araçlar

Yalnız Python 3 gerekir.

    python3 sistem/araclar/sistem.py denetle    # bütün kayıtları kurallara göre denetler
    python3 sistem/araclar/sistem.py durum      # neyin ne kadarı dolu
    python3 sistem/araclar/sistem.py kur        # tabloları tek veritabanında toplar (sistem/atlas.sqlite)
