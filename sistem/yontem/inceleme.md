# Kaynaktan karara inceleme

Komutlar depo kökünde Python 3 ile çalışır. Ağ ya da ek paket gerekmez. İnceleme aracı yalnız okur.

| Soru | Komut |
|---|---|
| Hangi iddia hangi söze dayanıyor? | `python3 sistem/araclar/incele.py bag BG-musa-0205` |
| Aynı ayete hangi bağlar atanmış? | `python3 sistem/araclar/incele.py ayet 66:10-12` |
| İki pasajın öncelik oyu bir soy çıkınca değişiyor mu? | `python3 sistem/araclar/incele.py sira 43:63-65 3:49` |
| Hangi esere ne ölçüde bağımlıyız? | `python3 sistem/araclar/incele.py etki` |
| Paralel kayıtlarda nerede fark var? | `python3 sistem/araclar/incele.py ortak` |
| Hangi aktarımlarda kök eksik? | `python3 sistem/araclar/incele.py koksuz` |
| Aynı suredeki metinlerde asıl sözün adayı var mı? | `python3 sistem/araclar/incele.py aday` |
| Tüm pasaj çiftlerinde soy oyları nasıl? | `python3 sistem/araclar/incele.py ciftler` |
| Güncel toplu sonuç ne? | `python3 sistem/araclar/incele.py rapor` |

etki, ortak, koksuz, aday ve ciftler komutları CSV üretir, rapor Markdown’dır. Güncellemek için `python3 sistem/araclar/incele.py rapor > yeni-rapor.md` çalıştır, sonucu [önceki taramayla](../../devam/arastirma-denetimi.md) karşılaştırıp ilgili dosyayı yenile. `python3 sistem/araclar/sistem.py kur` veriyi doğrular, SQLite bütünlük denetiminden sonra dosyayı tek işlemde yeniler.

```sql
SELECT bag_id, taraf, tanik_id, kok, kume, kaynak_id, yer, sihhat
FROM kanit_izi WHERE bag_id = 'BG-musa-0205' ORDER BY taraf, kume, tanik_id;
```

## Bağımsızlık sınırı

Aktarım zinciri yazarın kendi sözüne veya kayıtlı bir rivayete ulaşmıyorsa söz görünür, bağımsız küme sayısına girmez. Aynı kök tek kümedir. Aynı yöndeki kök eserler arasında kayda geçmiş sürekli başvuru, görüş takibi veya metin aktarımı da kümeleri birleştirir. Kayıtlı olmayan ilişkilere hükmedilmez. Kümeler yalnız aynı bağ ve aynı taraf içinde numaralandırılır. Rivayet kimliklerinin ayrı olması, isnatların mutlaka bağımsız olduğunu göstermez.

**Tek eser çıkarma.** Her denemede bir esere doğrudan veya aktarım zincirinde başvuran destek tanıkları dışarı alınır, kümeler baştan kurulur. Bir eser birden çok bağımsız kökü taşıyabilir. Bu nedenle etkilenen kayıt sayısı, tam iki kümesi olanlardan fazla olabilir. Sonuç bir güven notu önerisi üretmez. Açık ayetler ve rivayet sıhhati kendi yöntemleriyle sınanır.

**Aynı ayet.** İki farklı peygamber, kesişen ayet aralığı, aynı bağ düzeyi ve aynı hedef aranır. Fark iki iddianın çeliştiğini tek başına göstermez. Örneğin Bakara 133’te İshak için dar bir öğüt ile İbrâhim için bütün 124–134 aralığından Kâbe’ye dair çıkarım ayrı tutulabilir.

**Öncelik.** Aynı peygamberin farklı surelerdeki her iki pasajı için mevcut `Sirala` konumları kullanılır. Her soyun ortancası bir oy verir. +1 ilk pasajı, −1 ikinciyi önce sayar. Eşitlik 0, eksik konum oy dışıdır. En az iki yönlü oy gerekir. Sabit konumlar üzerinden her defasında bir soyun oyu çıkarılır. Listelerin ölçeği yeniden kurulmaz. Oybirliği ortak bir yanlış tarihlendirmeyi dışlamaz.

## İlk düzeltmenin izi

Arapça metinde hareke, tatvil, boşluk ve bazı elif-yâ farkları aramaya özel sadeleştirildi. En az 24 alfasayısal karakter içeren aynı suredeki sözler arandı. Öneriler insan denetimi için adaydır. Üç eşleşmede Arapça metin ve atıf ayrıca karşılaştırıldı.

| Aktarım | Asıl kayıt | Gerekçe |
|---|---|---|
| T-kissa-0424 | T-sistem-0132 | Ebû Hayyân’da aktarılan sözü Zemahşerî’nin [el-Keşşâf, IV, 566](https://ketabonline.com/ar/books/3061/read?page=2632&part=4) metniyle kontrol ettik. Hem Tahrîm 11 hem 12 için aynı söz. |
| T-kissa-0425 | T-okuma-0065 | İbn Âşûr’un aktardığı İbn Atıyye itirazı. Aynı metnin T-sistem-0131 kaydı da var. Bölümü okunan T-okuma-0065 seçildi. |
| T-okuma-0266 | T-kissa-0871 | Saff 6 için derlemenin İbn Atıyye’ye nispet ettiği cümle aynı müfessirin kaydında bulunuyor. |

İlk taramada 11 orta güvenli kayıtta eşik riski vardı. İlk eşleşme iki olay bağının ikinci dayanağını doğruladı. Kalan dokuz muhatap bağı için [önceki ve yeni gerekçeler](../../devam/guven-gecmisi.csv) saklandı. Hükümler ayakta, güven düşük. Tam kaynak bulunursa yeniden sınanabilirler. Bir kaynak adı dipnotta göründü diye söz otomatik olarak bağlanmaz. Tahrîm 10’daki Râzî yorumu ile Zemahşerî arasındaki olası aktarım ayrıca incelenmelidir.
