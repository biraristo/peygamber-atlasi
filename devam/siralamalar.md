# Sıralama kolu: devam notu

26 Aralık 2026. Bu not, işi başka bir oturumda sürdürecek olan içindir.

## Bitenler

- 60 liste toplandı: 50 iniş sıralaması, 10 mushaf tertibi. Denetim: 0 hata, 3 uyarı. Üç uyarı (Weil, İslamoğlu, Mevdûdî) bilerek duruyor; gerekçeleri `soy_gerekcesi` sütunundadır.
- Veri: `sistem/veri/` içinde `kaynaklar.siralama.csv`, `siralamalar.siralama.csv`, `sira_degerleri.siralama.csv`.
- Karşılaştırma tablosu: `siralama/sure-siralamalari-karsilastirma.xlsx`.
- Rapor: `siralama/rapor.md` (26 Aralık 2026 kopyası). Asıl belge https://claude.ai/artifact/FdsPvdjS8mFiK3jS7zjQkA adresindedir ve sahibinin hesabına özeldir; başka hesaptan açılmazsa kopyayla devam et.
- Kitabın aslından okunanlar: Weil 1844, Muir 1861 ve 1878, Rodwell 1861, Grimme 1895, Hirschfeld 1902, Muhammad Ali 1917, Bell 1937-39 (yalnız Mûsâ pasajları) ve Bell 1953. Klasik Arapça listeler OpenITI metinlerinden çıkarıldı. Adresler kaynaklar tablosundadır.

## Ana sonuçlar

- 50 iniş listesi sekiz soya iner: rivayet iskeleti 33, Nöldeke 7, ayet uzunluğu 3, Muir 2, Muhammad Ali 2, Mevdûdî 1, Hirschfeld 1, Bell 1.
- Dört ana soy (rivayet, Nöldeke, Muir, ayet uzunluğu) 63 surenin dönemini aynı verir. 19 surede fark 40 sırayı aşar.
- Mûsâ için ortak sıra: Necm; sonra Tâhâ ile Şuarâ; sonra Kasas ve Yûnus; sonra Bakara; en sonda Mâide. Tâhâ ile Şuarâ'nın kendi arasındaki sıra kurulamıyor. A'râf en belirsiz durak.
- Bell, uzun Mûsâ kıssalarının bugünkü biçimini Medine'nin ilk yıllarına koyar. Karşı görüş olarak tutuldu.

## Yarım kalan ya da bekleyen

1. Yöntem kolunun ölçümü bu son verilerle yeniden çalıştırılmalı. Doğrul, Nöldeke soyundan yeni Muhammad Ali soyuna geçti. Bu kola haber verildi; çalıştırıp çalıştırmadığı buradan görülmedi.
2. Bell'in çevirisi yalnız Mûsâ pasajları için okundu. Öteki peygamberlerin pasajları için de dönem notu verir; okunmadı.
3. Hirschfeld listesinde Flügel sayımından çevrilen sınırlar birkaç yerde bir ayet oynayabilir. 7:174 ile 25:73-77 listede görülmedi.
4. Weil'de Şuarâ'nın baştaki parçası taramada "112-118" okunuyor; içerikten 212-218 diye düzeltildi. Sayfa görüntüsünden doğrulanmadı.
5. Muir'in Bell'deki Medine sırasının hangi baskıdan geldiği bilinmiyor.

## Bulunamayanlar

- Tam listesi: Zeki Duman, Hamidullah, Behbûdî, Behcetpûr, Hakkı Yılmaz'ın 722 parçalık bölümlemesi.
- 1924 Mısır mushafının ilk baskısı, San'a mushafının alt yazısı, Enderâbî'nin el-Îzâh'ındaki liste.
- İslamoğlu listesi bir blog dökümünden geldi; kitapla karşılaştırılmalı. Nöldeke, Blachère, Sadeghi, Bâzergân, Câbirî, Doğrul, Mevdûdî ve Saîdî ikinci eldendir.

## Sıradaki adım

Önce 1. maddeyi yap, sonra Bell'in çevirisini öteki peygamberler için oku.

## Yeniden üretme

Betikler `siralama/araclar/` içindedir ve birlikte çalışır; konumlarını proje klasörüne göre kendileri bulur.

    python3 siralama/araclar/yaz.py cikti        # üç CSV'yi üretir
    cp cikti/*.siralama.csv sistem/veri/
    python3 sistem/araclar/sistem.py denetle siralamalar sira_degerleri kaynaklar
    python3 siralama/araclar/analiz.py           # uyuşma ve ayrışma
    python3 siralama/araclar/xl.py               # xlsx (openpyxl ister)

- `ham_diziler.json`: kaynaklardan çıkarılmış ham sure dizileri. `yaz.py`: künyeler, notlar, elle okunan listeler (Weil, Muhammad Ali, Bell). `hirs.py`: Hirschfeld listesi ve ayet sayımı çevirisi.
- Yeni liste eklemek için `yaz.py` içine bir `k(...)` kaynak kaydı, bir `ekle(...)` liste kaydı yazılır.
- Kitapların tarama metinleri depoya konmadı. archive.org adreslerinden yeniden indirilebilir: `https://archive.org/stream/<kimlik>/<dosya>_djvu.txt`.

## Kurallar

- Sıra hafızadan doldurulmaz; kaynakta görülmeyen yer boş bırakılır.
- Şüphede kalınan liste en yakın soyun içine konur; her soyun tek oyu vardır.
- Mushaf tertipleri ile kıssanın konusundan tarih çıkaran listeler (`kissa_icerigi_kullaniyor` = evet) oy kullanmaz.
- Bütün içerik Türkçedir.
