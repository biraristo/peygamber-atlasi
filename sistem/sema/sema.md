# Vahiy zaman çizgisi kayıt şeması

Sürüm 1.7. Bu belge `sema.json` dosyasından üretilir; elle değiştirilmez.

## Yazım kuralları

- **Biçim:** CSV, UTF-8, virgül ayraçlı, ilk satır sütun adları.
- **Dosya adı:** `<tablo>.<kol>.csv (örnek: pasajlar.veri.csv, kaynaklar.yayin.csv)`. Her kol yalnız kendi dosyasına yazar, böylece kimse kimsenin verisini ezmez.
- **Klasör:** `sistem/veri/`
- **Birden çok değer:** `;` ile ayrılır.
- **Bilinmeyen:** Bilinmeyen değer boş bırakılır, tahmin yazılmaz.

## Tablolar

| Tablo | Aşama | Dolduran kol | Ne tutar |
|---|---|---|---|
| `sureler` | 1 | sistem | 114 surenin değişmez kimliği. Mushaf numarası ve Kûfe ayet sayımı esas alınır. |
| `peygamberler` | 1 | sistem | Kıssası izlenen kişiler ve kısa adları. |
| `kaynaklar` | 1 | herkes | Kullanılan her eser, liste, veri kümesi ve site. Okunmayan ve ulaşılamayan da yazılır. |
| `kaynak_baglari` | 1 | yayın | Hangi eser hangisinden aktarıyor. Tanık sayarken kökleri birleştirmek için kullanılır. |
| `siralamalar` | 1 | sıralama | Toplanan her sıralama: iniş listeleri, akademik sıralamalar, mushaf tertipleri. |
| `sira_degerleri` | 1 | sıralama | Her sıralamanın her sureye ya da parçaya verdiği yer. |
| `pasajlar` | 1 | veri | Kıssa envanteri. Bir satır = bir surede bir peygamberin kesintisiz bir anlatımı ya da anılışı. |
| `ad_gecisleri` | 1 | veri | Peygamber adlarının Arapça metindeki her geçişi. |
| `nuzul_birimleri` | 1 | veri | Tarih verilen parça. Çoğu sure tek birimdir; parça parça indiği söylenen sureler bölünür. |
| `rivayetler` | 1 | veri | Tek tek rivayetler. Aynı rivayet on kitapta geçse de burada bir satırdır. |
| `taniklar` | 1 | veri ve yayın | Bir kaynağın bir pasaj için söylediği tek bir şey. Sistemin temel kanıt birimi. |
| `aramalar` | 1 | veri ve yayın | Neye bakıldı, ne bulunamadı. 'Rivayet yok' ile 'henüz bakılmadı' ayrımını bu tablo sağlar. |
| `siyer_olaylari` | 2 | sistem | 610-632 çizgisinin sabit noktaları ve ne kadar sabit oldukları. |
| `kosullar` | 2 | sistem | Belirli bir aralıkta yaşanan durum: boykot, alay, himayesizlik. |
| `tarihler` | 2 | sistem | Bir nüzul birimi için önerilen tarih. Rakip tarihler ayrı satırdır. |
| `baglar` | 2 | sistem ve veri | Kıssa ile o günkü durum arasındaki ilişki iddiası. |
| `donem_resmi` | 2 | sistem | Kıssa indiğinde çevrede neler oluyordu. Bir satır = bir bölüm için bakılan tek bir koşul ya da olay. Bağ kurulamayanlar da yazılır. |
| `motifler` | 2 | sistem | Kıssaların içindeki konuların ortak listesi. |
| `ayet_motifleri` | 2 | sistem ve veri | Hangi ayette hangi motif var. Ağırlık kayması bundan hesaplanır. |
| `onceki_eserler` | 2 | arka plan | Kur'an'dan önceki ya da onunla çağdaş dinî metinler, yazıtlar, şiirler ve tarih kitapları. |
| `onceki_metinler` | 2 | arka plan | Karşılaştırılan bölümler: eserin hangi yeri, nasıl okundu, nerede açılır. Corpus Coranicum'un 713 metninin hepsi burada durur; kayda bağlanmayanlar da silinmez. |
| `arka_planlar` | 2 | arka plan | Kur'an'daki bir kıssa, söz ya da hükmün önceki dinlerde ve toplumlarda bilinen hikâyesi. Benzerlik, 'oradan alındı' demek değildir. |
| `arka_plan_ayetleri` | 2 | arka plan | Kaydın ilgili olduğu ayet aralıkları. |
| `arka_plan_metinleri` | 2 | arka plan | Kaydın dayandığı metinler ve her birinin ne dediği. |
| `uzman_kontrolu` | 3 | uzman | Bir uzmanın kayıtlar hakkındaki hükmü. Kayıt değişse de hüküm silinmez. |

## sureler

114 surenin değişmez kimliği. Mushaf numarası ve Kûfe ayet sayımı esas alınır.

Anahtar: `sure_no`

| Sütun | Tür | Zorunlu | Açıklama |
|---|---|---|---|
| `sure_no` | tam sayı | evet | Mushaf sırası, 1-114 |
| `ad` | serbest metin | evet | Türkçe sure adı |
| `ayet_sayisi` | tam sayı | evet | Kûfe sayımına göre ayet sayısı |
| `yer` | seçim: `mekki`, `medeni`, `tartismali` |  | Dönem adı veren soyların hepsi aynı yeri söylüyorsa o yer, yoksa tartismali. Listelerden hesaplanır |

## peygamberler

Kıssası izlenen kişiler ve kısa adları.

Anahtar: `peygamber`

| Sütun | Tür | Zorunlu | Açıklama |
|---|---|---|---|
| `peygamber` | küçük harf, Türkçe karaktersiz, tireli: ibn-asur | evet | Dosyalarda kullanılan kısa ad (musa, ibrahim, yunus) |
| `ad` | serbest metin | evet | Türkçe tam yazım |
| `kume` | seçim: `yirmi-bes`, `tartismali`, `adsiz` | evet | 25 peygamberden mi, peygamberliği tartışmalı mı, adı verilmeyen elçi mi |
| `not` | serbest metin |  | Açıklama |

## kaynaklar

Kullanılan her eser, liste, veri kümesi ve site. Okunmayan ve ulaşılamayan da yazılır.

Anahtar: `kaynak_id`

| Sütun | Tür | Zorunlu | Açıklama |
|---|---|---|---|
| `kaynak_id` | küçük harf, Türkçe karaktersiz, tireli: ibn-asur | evet | Yazar ve eser kısa adı: taberi-tefsir, vahidi-esbab, sinai-2017 |
| `ad` | serbest metin | evet | Eserin adı |
| `yazar` | serbest metin | evet | Yazar ya da kurum |
| `vefat_hicri` | tam sayı |  | Klasik yazarlarda hicrî vefat yılı |
| `yil` | tam sayı |  | Klasik yazarlarda miladî vefat yılı, modern eserlerde yayın yılı |
| `dil` | serbest metin | evet | Okunan metnin dili: ar, tr, en, de, fr |
| `tur` | seçim: `tefsir`, `esbab-i-nuzul`, `siyer`, `hadis`, `ulumul-kuran`, `tarih-tabakat`, `kitap`, `makale`, `tez`, `ansiklopedi`, `veri-kumesi`, `site` | evet | Eserin türü |
| `adres` | serbest metin |  | Metnin okunduğu adres |
| `erisim` | seçim: `tam-metin`, `kismi-metin`, `yalniz-ozet`, `ikinci-elden`, `ulasilamadi` | evet | Metnin ne kadarına ulaşıldı |
| `okuma` | seçim: `tamami`, `ilgili-bolumler`, `ozet`, `anahtar-kelime`, `okunmadi` | evet | Gerçekte ne kadarı okundu |
| `telif` | seçim: `kamu-mali`, `acik-lisans`, `telifli`, `belirsiz` | evet | Metnin kullanım durumu |
| `not` | serbest metin |  | Eksik cilt, baskı farkı, güvenilirlik uyarısı |

Kurallar:

- erisim yalniz-ozet, ikinci-elden ya da ulasilamadi ise okuma 'tamami' olamaz.

## kaynak_baglari

Hangi eser hangisinden aktarıyor. Tanık sayarken kökleri birleştirmek için kullanılır.

Anahtar: `alan_id`, `veren_id`

| Sütun | Tür | Zorunlu | Açıklama |
|---|---|---|---|
| `alan_id` | küçük harf, Türkçe karaktersiz, tireli: ibn-asur | evet | Aktaran eser (bağlantı: `kaynaklar.kaynak_id`) |
| `veren_id` | küçük harf, Türkçe karaktersiz, tireli: ibn-asur | evet | Kendisinden aktarılan eser (bağlantı: `kaynaklar.kaynak_id`) |
| `derece` | seçim: `metin-aktarimi`, `surekli-basvuru`, `gorus-takibi`, `zaman-zaman` | evet | Bağımlılığın türü |
| `dayanak` | serbest metin | evet | Bunu nereden biliyoruz: eserin kendi ifadesi, araştırma, metin karşılaştırması |
| `guven` | seçim: `yuksek`, `orta`, `dusuk`, `bilinmiyor` | evet | Bu tespitin güveni |

## siralamalar

Toplanan her sıralama: iniş listeleri, akademik sıralamalar, mushaf tertipleri.

Anahtar: `siralama_id`

| Sütun | Tür | Zorunlu | Açıklama |
|---|---|---|---|
| `siralama_id` | küçük harf, Türkçe karaktersiz, tireli: ibn-asur | evet | Kısa ad: misir-1924, noldeke-schwally, ibn-abbas-ata |
| `ad` | serbest metin | evet | Sıralamanın adı |
| `sahibi` | serbest metin | evet | Düzenleyen ya da kendisinden aktarılan kişi |
| `yil` | tam sayı |  | Miladî yayın ya da vefat yılı |
| `tur` | seçim: `nuzul-rivayet`, `nuzul-derleme`, `metin-tarih-elestirisi`, `uslup-olcumu`, `siyer-eslemesi`, `mushaf-tertibi` | evet | Neye göre dizilmiş |
| `birim` | seçim: `sure`, `parca` | evet | Sure mi diziyor, sure parçası mı |
| `turedigi` | ; ile ayrılmış kısa adlar |  | Dayandığı ya da düzelttiği sıralamalar; birden çoksa ; ile ayır (bağlantı: `siralamalar.siralama_id`) |
| `soy` | küçük harf, Türkçe karaktersiz, tireli: ibn-asur | evet | Bağımsızlık ailesi. Aynı soydaki listeler tek oy sayılır |
| `soy_gerekcesi` | serbest metin | evet | Neden bu soya kondu: ortak ravi, açık alıntı, sıra benzerliği |
| `kissa_icerigi_kullaniyor` | seçim: `evet`, `hayir`, `kismen`, `bilinmiyor` | evet | Tarihlerken surenin konusunu ya da kıssasını ölçüt almış mı |
| `asil_kaynak_id` | küçük harf, Türkçe karaktersiz, tireli: ibn-asur | evet | Listenin okunduğu eser (bağlantı: `kaynaklar.kaynak_id`) |
| `asil_mi` | seçim: `asil`, `ikinci-elden` | evet | Liste kendi kaynağından mı, başka eserden mi alındı |
| `eksik_sureler` | serbest metin |  | Listede yer almayan sureler |
| `not` | serbest metin |  | Nüsha farkı, bilinen hata |

Kurallar:

- mushaf-tertibi türündeki sıralamalar tarih kanıtı olarak kullanılamaz.

## sira_degerleri

Her sıralamanın her sureye ya da parçaya verdiği yer.

Anahtar: `siralama_id`, `sure_no`, `ayet_bas`

| Sütun | Tür | Zorunlu | Açıklama |
|---|---|---|---|
| `siralama_id` | küçük harf, Türkçe karaktersiz, tireli: ibn-asur | evet | Sıralama (bağlantı: `siralamalar.siralama_id`) |
| `sure_no` | tam sayı | evet | Sure (bağlantı: `sureler.sure_no`) |
| `ayet_bas` | tam sayı |  | Parçalı listelerde başlangıç ayeti; bütün sure için boş |
| `ayet_son` | tam sayı |  | Parçalı listelerde bitiş ayeti; bütün sure için boş |
| `sira` | ondalıklı sayı, nokta ile |  | Listedeki yer. Eşit yerdekilere aynı sayı |
| `donem` | serbest metin |  | Listenin kendi verdiği dönem adı |
| `not` | serbest metin |  | Şüphe, nüsha farkı |

## pasajlar

Kıssa envanteri. Bir satır = bir surede bir peygamberin kesintisiz bir anlatımı ya da anılışı.

Anahtar: `pasaj_id`

| Sütun | Tür | Zorunlu | Açıklama |
|---|---|---|---|
| `pasaj_id` | SSS-BBB-SSS-peygamber: 068-048-050-yunus | evet | Sure-başlangıç-bitiş-peygamber: 068-048-050-yunus |
| `sure_no` | tam sayı | evet | Sure (bağlantı: `sureler.sure_no`) |
| `ayet_bas` | tam sayı | evet | İlk ayet |
| `ayet_son` | tam sayı | evet | Son ayet |
| `peygamber` | küçük harf, Türkçe karaktersiz, tireli: ibn-asur | evet | Peygamberin kısa adı (bağlantı: `peygamberler.peygamber`) |
| `anilis` | seçim: `ad`, `lakap-ya-da-sifat`, `adsiz-elci`, `yalniz-kavmi-ya-da-hasmi` | evet | Peygambere nasıl işaret ediliyor |
| `hacim` | seçim: `uzun-kissa`, `sahne`, `kisa-isaret`, `liste-icinde`, `yalniz-ad` | evet | Anlatımın büyüklüğü |
| `sahne` | serbest metin | evet | Ne anlatılıyor, bir cümle; yorum katılmaz |
| `cerceve` | serbest metin |  | Kıssadan hemen önceki ve sonraki ayetlerde kime ne deniyor. Bağ için en güçlü ipucu burada |
| `birim_id` | serbest metin |  | Ait olduğu nüzul birimi (bağlantı: `nuzul_birimleri.birim_id`) |
| `sinir_dayanagi` | serbest metin |  | Başlangıç ve bitiş neye göre seçildi |
| `sinir_guveni` | seçim: `yuksek`, `orta`, `dusuk`, `bilinmiyor` | evet | Sınırın güveni |
| `not` | serbest metin |  |  |

Kurallar:

- pasaj_id sütunlarla aynı bilgiyi taşır, denetim bunu karşılaştırır.
- Ayet numarası surenin ayet sayısını aşamaz.
- Bir ayet birden çok peygamberi anıyorsa her peygamber için ayrı satır açılır.

## ad_gecisleri

Peygamber adlarının Arapça metindeki her geçişi.

Anahtar: `sure_no`, `ayet`, `peygamber`, `gecis_no`

| Sütun | Tür | Zorunlu | Açıklama |
|---|---|---|---|
| `sure_no` | tam sayı | evet | Sure (bağlantı: `sureler.sure_no`) |
| `ayet` | tam sayı | evet | Ayet |
| `peygamber` | küçük harf, Türkçe karaktersiz, tireli: ibn-asur | evet | Peygamber (bağlantı: `peygamberler.peygamber`) |
| `gecis_no` | tam sayı | evet | Aynı ayette kaçıncı geçiş |
| `yazim` | serbest metin | evet | Metindeki Arapça biçim |
| `kullanim` | seçim: `kissa`, `anma`, `hitap`, `liste`, `soy-ifadesi`, `kavim-adi` | evet | Ad ne için geçiyor |
| `pasaj_id` | SSS-BBB-SSS-peygamber: 068-048-050-yunus |  | Hangi pasajın içinde (bağlantı: `pasajlar.pasaj_id`) |

Kurallar:

- soy-ifadesi: Âdemoğulları, İbrahim ailesi gibi kullanımlar. Peygamberin anılma sayısına katılmaz, ayrı sayılır.

## nuzul_birimleri

Tarih verilen parça. Çoğu sure tek birimdir; parça parça indiği söylenen sureler bölünür.

Anahtar: `birim_id`

| Sütun | Tür | Zorunlu | Açıklama |
|---|---|---|---|
| `birim_id` | serbest metin | evet | B-068 (bütün sure) ya da B-096-a, B-096-b |
| `sure_no` | tam sayı | evet | Sure (bağlantı: `sureler.sure_no`) |
| `ayet_bas` | tam sayı | evet | İlk ayet |
| `ayet_son` | tam sayı | evet | Son ayet |
| `bolunme` | seçim: `butun-sure`, `genel-kabul`, `tartismali` | evet | Bu parçanın ayrı indiği ne kadar kabul görüyor |
| `dayanak` | serbest metin |  | Bölünmeyi söyleyen kaynak ve yeri |
| `not` | serbest metin |  |  |

Kurallar:

- Bölünme kıssanın konusuna bakılarak yapılmaz; rivayet, ayet sonu düzeni ya da araştırma gerekir.

## rivayetler

Tek tek rivayetler. Aynı rivayet on kitapta geçse de burada bir satırdır.

Anahtar: `rivayet_id`

| Sütun | Tür | Zorunlu | Açıklama |
|---|---|---|---|
| `rivayet_id` | serbest metin | evet | R-0001 biçiminde, kol adıyla: R-musa-0001 |
| `ozet` | serbest metin | evet | Rivayetin Türkçe özeti |
| `asil_metin` | serbest metin |  | Arapça metnin ilgili kısa parçası |
| `ilk_soyleyen` | serbest metin | evet | Zincirin ulaştığı en eski kişi |
| `tabaka` | seçim: `olayin-tanigi-sahabi`, `tanik-olmayan-sahabi`, `tabii`, `daha-sonraki`, `belirsiz` | evet | İlk söyleyen olaya ne kadar yakın |
| `isnad` | seçim: `kesintisiz`, `kesik`, `zincirsiz`, `bilinmiyor` | evet | Zincirin durumu |
| `sihhat` | seçim: `sahih`, `hasen`, `zayif`, `uydurma`, `ihtilafli`, `hukum-bulunamadi` | evet | Hadisçilerin hükmü |
| `hukmu_veren` | serbest metin |  | Hükmü veren kişi, eser ve yer |
| `kalip` | seçim: `olay-uzerine-indi`, `hakkinda-indi`, `olayda-okundu`, `tarih-bildirir`, `dogrudan-soz-yok` | evet | Rivayet sebebi nasıl söylüyor |
| `olay_id` | serbest metin |  | Söz edilen siyer olayı (bağlantı: `siyer_olaylari.olay_id`) |
| `siyak_uyumu` | seçim: `uyumlu`, `uyumsuz`, `tartismali`, `bakilmadi` |  | Rivayet, ayetin önü ve ardıyla uyuşuyor mu |
| `tarih_celiskisi` | seçim: `yok`, `var`, `tartismali`, `bakilmadi` |  | Rivayette zaman bakımından imkânsız bir öge var mı (örnek: Mekke ayetine Medineli muhatap) |
| `not` | serbest metin |  |  |

Kurallar:

- 'hakkinda-indi' kalıbı çoğu zaman tarih değil yorum bildirir; tek başına tarih kanıtı olamaz.
- 'olay-uzerine-indi' kalıbı daha güçlüdür ama kesin değildir: müfessirler bu kalıbı yorum için de kullanmıştır. siyak_uyumu ve tarih_celiskisi doldurulmadan yüksek güven verilmez.
- 'olayda-okundu' ayetin o gün indiğini göstermez; yalnız o olaydan daha geç inmediğini gösterir.
- 'tarih-bildirir': sebep anlatmaz, doğrudan zaman ya da yer söyler ('Mekke'de, ben çocukken indi').
- sihhat doluysa ve hukum-bulunamadi değilse hukmu_veren zorunludur.

## taniklar

Bir kaynağın bir pasaj için söylediği tek bir şey. Sistemin temel kanıt birimi.

Anahtar: `tanik_id`

| Sütun | Tür | Zorunlu | Açıklama |
|---|---|---|---|
| `tanik_id` | serbest metin | evet | Kol adı ve sayı: T-musa-0001 |
| `pasaj_id` | SSS-BBB-SSS-peygamber: 068-048-050-yunus |  | İlgili pasaj (bağlantı: `pasajlar.pasaj_id`) |
| `birim_id` | serbest metin |  | Söz surenin ya da parçanın bütünü içinse (bağlantı: `nuzul_birimleri.birim_id`) |
| `katman` | seçim: `metin`, `tarih`, `kosul`, `sebep`, `bag`, `yenilik` | evet | Hangi katman için kanıt |
| `kaynak_id` | küçük harf, Türkçe karaktersiz, tireli: ibn-asur | evet | Eser (bağlantı: `kaynaklar.kaynak_id`) |
| `yer` | serbest metin | evet | Cilt-sayfa ya da hangi ayetin tefsiri (20:9) |
| `asil_metin` | serbest metin | evet | Özgün dilde kısa alıntı; aynen |
| `turkce` | serbest metin | evet | Alıntının Türkçe karşılığı; yorum katılmaz |
| `soz_kimin` | seçim: `yazarin-kendi-sozu`, `adiyla-aktarim`, `adsiz-aktarim`, `rivayet` | evet | Söz yazarın kendisinin mi, başkasından mı |
| `kok` | serbest metin | evet | Sözün en eski sahibi: rivayet_id, başka bir tanik_id ya da 'kendi' |
| `yon` | seçim: `destekler`, `karsi-cikar`, `farkli-gorus`, `bilgi-verir` | evet | Kaynak ne yapıyor |
| `okuma` | seçim: `bolum-okundu`, `cumle-okundu`, `yalniz-kelime` | evet | Bölüm baştan sona mı, arananla ilgili cümleler bütün hâlinde mi okundu, yoksa yalnız kelime mi arandı |
| `not` | serbest metin |  |  |

Kurallar:

- pasaj_id ya da birim_id'den en az biri dolu olur.
- okuma yalniz-kelime olan tanık hiçbir bağa ya da tarihe kanıt gösterilemez.
- soz_kimin rivayet ise kok bir rivayet_id olur.
- 'cumle-okundu' kanıt sayılır; ama müfessir ya da rivayete dayanan bir bağın yüksek güven alması için en az bir tanığı 'bolum-okundu' olmalıdır.

## aramalar

Neye bakıldı, ne bulunamadı. 'Rivayet yok' ile 'henüz bakılmadı' ayrımını bu tablo sağlar.

Anahtar: `pasaj_id`, `kaynak_id`, `katman`

| Sütun | Tür | Zorunlu | Açıklama |
|---|---|---|---|
| `pasaj_id` | SSS-BBB-SSS-peygamber: 068-048-050-yunus | evet | Pasaj (bağlantı: `pasajlar.pasaj_id`) |
| `kaynak_id` | küçük harf, Türkçe karaktersiz, tireli: ibn-asur | evet | Bakılan eser (bağlantı: `kaynaklar.kaynak_id`) |
| `katman` | seçim: `metin`, `tarih`, `kosul`, `sebep`, `bag`, `yenilik` | evet | Ne arandı |
| `sonuc` | seçim: `bulundu`, `bulunamadi`, `metin-yok` | evet | Sonuç |
| `not` | serbest metin |  | Örnek: eserde bu ayetin tefsiri atlanmış |

## siyer_olaylari

610-632 çizgisinin sabit noktaları ve ne kadar sabit oldukları.

Anahtar: `olay_id`

| Sütun | Tür | Zorunlu | Açıklama |
|---|---|---|---|
| `olay_id` | serbest metin | evet | O-bedir, O-taif |
| `ad` | serbest metin | evet | Olay |
| `en_erken` | ondalıklı sayı, nokta ile | evet | Kaynakların verdiği en erken yıl |
| `en_gec` | ondalıklı sayı, nokta ile | evet | Kaynakların verdiği en geç yıl |
| `anlatim` | serbest metin | evet | Tarih ve tartışması |
| `tarih_dayanagi` | seçim: `kuran-disi`, `kurana-dayali`, `karisik`, `bilinmiyor` | evet | Tarih neye dayanıyor |
| `kaynaklar` | ; ile ayrılmış kısa adlar | evet | Kaynaklar (bağlantı: `kaynaklar.kaynak_id`) |
| `guven` | seçim: `yuksek`, `orta`, `dusuk`, `bilinmiyor` | evet | Tarihin güveni |

## kosullar

Belirli bir aralıkta yaşanan durum: boykot, alay, himayesizlik.

Anahtar: `kosul_id`

| Sütun | Tür | Zorunlu | Açıklama |
|---|---|---|---|
| `kosul_id` | serbest metin | evet | KS-boykot |
| `ad` | serbest metin | evet | Koşul |
| `taraf` | seçim: `peygamber`, `muminler`, `karsi-cikanlar`, `ehl-i-kitap`, `munafiklar`, `hepsi` | evet | Kimin durumu |
| `en_erken` | ondalıklı sayı, nokta ile | evet | Başlangıç, yıl |
| `en_gec` | ondalıklı sayı, nokta ile | evet | Bitiş, yıl |
| `ayirt_edici` | serbest metin | evet | Bu dönemi ötekilerden ayıran somut özellik |
| `yalniz_kurandan` | seçim: `evet`, `hayir`, `kismen` | evet | Bu koşulu yalnız Kur'an'dan mı biliyoruz |
| `kaynaklar` | ; ile ayrılmış kısa adlar | evet | Kaynaklar (bağlantı: `kaynaklar.kaynak_id`) |

Kurallar:

- yalniz_kurandan evet ise bu koşul dönem ve olay bağında tek dayanak olamaz; döngü olur.

## tarihler

Bir nüzul birimi için önerilen tarih. Rakip tarihler ayrı satırdır.

Anahtar: `tarih_id`

| Sütun | Tür | Zorunlu | Açıklama |
|---|---|---|---|
| `tarih_id` | serbest metin | evet | TR-068-1 |
| `birim_id` | serbest metin | evet | Nüzul birimi (bağlantı: `nuzul_birimleri.birim_id`) |
| `durum` | seçim: `esas`, `rakip` | evet | Esas alınan mı, rakip mi |
| `en_erken` | ondalıklı sayı, nokta ile | evet | Aralığın başı, yıl |
| `en_gec` | ondalıklı sayı, nokta ile | evet | Aralığın sonu, yıl |
| `dayanak_turu` | seçim: `ayette-anilan-olay`, `sebep-rivayeti`, `tarih-rivayeti`, `okunma-rivayeti`, `cipa-yayilimi`, `siralama-uzlasisi`, `uslup-olcumu`, `icerik`, `yalniz-tek-liste` | evet | Tarih neye dayanıyor |
| `kissa_icerigi_kullanildi` | seçim: `evet`, `hayir`, `kismen`, `bilinmiyor` | evet | Tarih kıssanın konusundan mı çıkarıldı |
| `taniklar` | ; ile ayrılmış kimlikler |  | Dayandığı tanıklar (bağlantı: `taniklar.tanik_id`) |
| `destekleyen_soylar` | ; ile ayrılmış kısa adlar |  | Bu aralığı destekleyen sıralama soyları |
| `karsi_soylar` | ; ile ayrılmış kısa adlar |  | Bu aralığa uymayan sıralama soyları |
| `guven` | seçim: `yuksek`, `orta`, `dusuk`, `bilinmiyor` | evet | Yazılan aralığın güveni. Geniş aralık yüksek, aynı surenin dar aralığı düşük olabilir |
| `gerekce` | serbest metin | evet | Güven notunun nedeni |
| `kilit_tarihi` | YYYY-AA-GG |  | Tarihin kilitlendiği gün. Kilitlenmeden dönem ya da olay bağı yazılamaz |

Kurallar:

- kissa_icerigi_kullanildi evet ise bu tarih hiçbir dönem ya da olay bağına dayanak olamaz.
- okunma-rivayeti yalnız en geç tarihi belirler; en erken 610 yazılır.
- cipa-yayilimi: tarihi bilinen surelere göre bütün bağımsız soyların aynı yana koyduğu sureye sınır aktarılması. sina.py aralik komutu hesaplar.
- Her birimin en çok bir 'esas' tarihi olur, ötekiler 'rakip' yazılır ve silinmez.

## baglar

Kıssa ile o günkü durum arasındaki ilişki iddiası.

Anahtar: `bag_id`

| Sütun | Tür | Zorunlu | Açıklama |
|---|---|---|---|
| `bag_id` | serbest metin | evet | BG-musa-0001 |
| `pasaj_id` | SSS-BBB-SSS-peygamber: 068-048-050-yunus | evet | Pasaj (bağlantı: `pasajlar.pasaj_id`) |
| `ayet_bas` | tam sayı |  | Bağ pasajın yalnız bir bölümü içinse ilk ayet |
| `ayet_son` | tam sayı |  | Aynı durumda son ayet |
| `duzey` | seçim: `muhatap`, `donem`, `olay`, `bag-bulunamadi` | evet | İddianın gücü |
| `muhatap` | seçim: `peygamber`, `muminler`, `karsi-cikanlar`, `ehl-i-kitap`, `munafiklar`, `birden-cok`, `belirsiz` | evet | Söz kime |
| `iddia` | serbest metin | evet | Kıssa o duruma ne söylüyor, bir iki cümle |
| `dayanak` | seçim: `ayette-acik`, `rivayet`, `mufessir`, `yorum` | evet | En güçlü dayanak |
| `taniklar` | ; ile ayrılmış kimlikler |  | Destekleyen tanıklar (bağlantı: `taniklar.tanik_id`) |
| `karsi_taniklar` | ; ile ayrılmış kimlikler |  | Karşı çıkan ya da başka açıklayan tanıklar (bağlantı: `taniklar.tanik_id`) |
| `tarih_id` | serbest metin |  | Kilitli tarih kaydı (dönem ve olay düzeyinde zorunlu) (bağlantı: `tarihler.tarih_id`) |
| `kosul_id` | serbest metin |  | Bağlandığı koşul (bağlantı: `kosullar.kosul_id`) |
| `olay_id` | serbest metin |  | Bağlandığı olay (bağlantı: `siyer_olaylari.olay_id`) |
| `baska_donemler` | serbest metin |  | Bu iddia başka hangi dönemlere uyar |
| `ayirt_edici_oge` | serbest metin |  | Pasajda yalnız bu döneme uyan somut öge; yoksa 'yok' |
| `yanlis_olur` | serbest metin |  | Ne çıkarsa bu bağ yanlış sayılır; bakılabilir bir şey yazılır |
| `rakip_aciklama` | serbest metin |  | Bağ olmadan da bu kıssa neden burada olabilir |
| `on_kayit` | YYYY-AA-GG |  | İddianın kanıt aranmadan önce yazıldığı gün |
| `sonuc` | seçim: `sinanmadi`, `ayakta`, `zayifladi`, `gosterilemedi`, `curudu`, `bag-bulunamadi` | evet | Sınama sonucu. gosterilemedi: kanıt bu düzeyi taşımıyor ama aksi de gösterilmedi. curudu: aksini gösteren kanıt var. bag-bulunamadi: arandı, hiçbir düzeyde bağ yok |
| `guven` | seçim: `yuksek`, `orta`, `dusuk`, `bilinmiyor` | evet | Bağ güveni |
| `gerekce` | serbest metin | evet | Güven notunun nedeni |

Kurallar:

- Dönem ve olay bağının güveni tarih güvenini aşamaz.
- ayirt_edici_oge 'yok' ise bağ en çok muhatap düzeyinde kalır.
- dayanak yorum ise güven en çok dusuk olur.
- baska_donemler, yanlis_olur ve rakip_aciklama dönem ve olay bağında zorunludur.
- dayanak mufessir ise orta güven için en az iki bağımsız tanık kümesi gerekir.
- Tutmayan dönem ve olay bağları silinmez: 'gosterilemedi' ya da 'curudu' yazılır, güven 'dusuk' olur, gerekçede neden söylenir.
- Uzun kıssada muhatap bölümden bölüme değişebilir; o zaman her bölüm için ayrı bağ yazılır, ayet_bas ve ayet_son doldurulur.

## donem_resmi

Kıssa indiğinde çevrede neler oluyordu. Bir satır = bir bölüm için bakılan tek bir koşul ya da olay. Bağ kurulamayanlar da yazılır.

Anahtar: `pasaj_id`, `kosul_id`, `olay_id`

| Sütun | Tür | Zorunlu | Açıklama |
|---|---|---|---|
| `pasaj_id` | SSS-BBB-SSS-peygamber: 068-048-050-yunus | evet | Pasaj (bağlantı: `pasajlar.pasaj_id`) |
| `kosul_id` | serbest metin |  | Bakılan koşul. Koşul ile olaydan yalnız biri dolu olur (bağlantı: `kosullar.kosul_id`) |
| `olay_id` | serbest metin |  | Bakılan olay (bağlantı: `siyer_olaylari.olay_id`) |
| `iliski` | seçim: `bagli`, `gosterilemedi`, `curudu`, `arka-plan`, `sonraki-kullanim` | evet | bagli: ayakta bir bağı var. gosterilemedi: bağ öne sürülmüş, kanıtı yetmemiş. curudu: aksi gösterilmiş. arka-plan: o yıllarda yaşanıyordu, kıssayla bağı kurulmadı. sonraki-kullanim: kıssa daha sonra bu olayda anılmış |
| `ne_oluyordu` | serbest metin | evet | O sırada yaşanan, bir iki cümle; kıssa katılmaz |
| `lehte` | serbest metin |  | Kıssayla ilişkisini düşündüren ne |
| `aleyhte` | serbest metin | evet | İlişkiyi zayıflatan ya da tarihi belirsiz bırakan ne |
| `taniklar` | ; ile ayrılmış kimlikler |  | Dayandığı tanıklar (bağlantı: `taniklar.tanik_id`) |

Kurallar:

- Bu tablo kanıt değildir; bir bağın güvenini yükseltmez.
- bagli, gosterilemedi ve curudu için baglar tablosunda aynı pasaj, aynı koşul ya da olay ve aynı sonuçla bir bağ bulunur.
- arka-plan satırının yılları pasajın tarih aralığıyla kesişir.
- sonraki-kullanim iniş zamanını göstermez; tanığı zorunludur.

## motifler

Kıssaların içindeki konuların ortak listesi.

Anahtar: `motif_id`

| Sütun | Tür | Zorunlu | Açıklama |
|---|---|---|---|
| `motif_id` | küçük harf, Türkçe karaktersiz, tireli: ibn-asur | evet | musa-firavunla-tartisma, ortak-yalanlama |
| `ad` | serbest metin | evet | Türkçe ad |
| `eksen` | seçim: `elci-hasim`, `elci-kavmi`, `elci-allah`, `elci-ailesi`, `sonuc-ceza`, `sonuc-kurtulus`, `ogreti`, `diger` | evet | Kiminle ilişki anlatılıyor |
| `tanim` | serbest metin | evet | Ne zaman işaretlenir, ne zaman işaretlenmez |

## ayet_motifleri

Hangi ayette hangi motif var. Ağırlık kayması bundan hesaplanır.

Anahtar: `pasaj_id`, `ayet`, `motif_id`, `kodlayan`

| Sütun | Tür | Zorunlu | Açıklama |
|---|---|---|---|
| `pasaj_id` | SSS-BBB-SSS-peygamber: 068-048-050-yunus | evet | Pasaj (bağlantı: `pasajlar.pasaj_id`) |
| `ayet` | tam sayı | evet | Ayet |
| `motif_id` | küçük harf, Türkçe karaktersiz, tireli: ibn-asur | evet | Motif (bağlantı: `motifler.motif_id`) |
| `kodlayan` | serbest metin | evet | Kodlamayı yapan tur: tur-1, tur-2 |

Kurallar:

- Kodlama tarih bilgisine bakılmadan yapılır.
- En az iki ayrı turda kodlanır, uyuşma ölçülür.

## onceki_eserler

Kur'an'dan önceki ya da onunla çağdaş dinî metinler, yazıtlar, şiirler ve tarih kitapları.

Anahtar: `eser`

| Sütun | Tür | Zorunlu | Açıklama |
|---|---|---|---|
| `eser` | küçük harf, Türkçe karaktersiz, tireli: ibn-asur | evet | Eserin kısa adı: tekvin, talmud-babil |
| `ad` | serbest metin | evet | Türkçe adı |
| `tur` | seçim: `apokrif`, `arap-siiri`, `dua`, `incil`, `iran`, `kilise`, `midras`, `suryani`, `talmud`, `targum`, `tevrat`, `yahudi-yazar`, `yakin-dogu`, `yazit`, `yunan-roma` | evet | Eserin türü |
| `gelenek` | seçim: `arap`, `hristiyan`, `iran`, `yahudi`, `yakin-dogu`, `yunan-roma` | evet | Hangi topluluğun eseri |
| `dil` | serbest metin | evet | Eldeki metnin dili |
| `tarih` | serbest metin | evet | Tahmini tarihin okunur hali |
| `yil_bas` | tam sayı |  | Eldeki biçimin en erken yılı; eksi sayı milattan önce |
| `yil_son` | tam sayı |  | Eldeki biçimin en geç yılı |
| `kuran_oncesi` | seçim: `evet`, `hayir`, `tartismali` | evet | Eldeki biçimi Kur'an'dan önce mi |

Kurallar:

- Tarihi tartışmalı eser kuran_oncesi sütununda 'tartismali' yazılır; çağdaş ya da sonraki metin 'evet' gösterilemez.

## onceki_metinler

Karşılaştırılan bölümler: eserin hangi yeri, nasıl okundu, nerede açılır. Corpus Coranicum'un 713 metninin hepsi burada durur; kayda bağlanmayanlar da silinmez.

Anahtar: `metin_id`

| Sütun | Tür | Zorunlu | Açıklama |
|---|---|---|---|
| `metin_id` | serbest metin | evet | CC-0007 (Corpus Coranicum numarası), SF-... (Sefaria), EK-... (elde açılamayan) |
| `eser` | küçük harf, Türkçe karaktersiz, tireli: ibn-asur | evet | Eser (bağlantı: `onceki_eserler.eser`) |
| `yer` | serbest metin | evet | Bölüm, cümle ya da sayfa |
| `okuma` | seçim: `asil-metinle-karsilastirildi`, `asil-dilden`, `yayindaki-ceviri`, `ingilizce-ceviriden`, `acilmadi` | evet | Metin nasıl okundu |
| `cc_no` | tam sayı |  | Corpus Coranicum metin numarası |
| `karsilastiran` | serbest metin |  | Metni Kur'an'la karşılaştıran araştırmacı |
| `adres` | serbest metin |  | Açık adres |
| `aciklama` | serbest metin |  | Denetim notu |

Kurallar:

- Açılmadan yazılan metin 'acilmadi' diye işaretlenir ve 'aciklama' boş bırakılmaz.
- Alıntının tamamı kopyalanmaz; adres ve kısa özet yeter.

## arka_planlar

Kur'an'daki bir kıssa, söz ya da hükmün önceki dinlerde ve toplumlarda bilinen hikâyesi. Benzerlik, 'oradan alındı' demek değildir.

Anahtar: `arka_plan_id`

| Sütun | Tür | Zorunlu | Açıklama |
|---|---|---|---|
| `arka_plan_id` | küçük harf, Türkçe karaktersiz, tireli: ibn-asur | evet | Kaydın kısa adı: nuh-tufan |
| `peygamberler` | ; ile ayrılmış kısa adlar |  | İlgili peygamberler; genel konularda boş (bağlantı: `peygamberler.peygamber`) |
| `konu` | serbest metin | evet | Kısa başlık |
| `tur` | seçim: `ortak-hikaye`, `ortak-motif`, `ortak-soz`, `ortak-hukum`, `tarihi-cevre` | evet | Ortaklığın türü |
| `onceki` | serbest metin | evet | Önceki metinler ne anlatıyor |
| `kuran` | serbest metin | evet | Kur'an ne anlatıyor |
| `ortak` | serbest metin | evet | Aynı olan |
| `fark` | serbest metin | evet | Farklı olan |
| `karsilastiran` | serbest metin |  | Karşılaştıran araştırmacılar |
| `bilinirlik` | serbest metin |  | Mekke ya da Medine'de bilindiğini gösteren kanıt; yoksa boş |
| `guven` | seçim: `yuksek`, `orta`, `dusuk` | evet | Benzerliğin güveni (alıntı iddiasının değil) |
| `itiraz` | serbest metin |  | Zayıf yan ya da karşı görüş |

Kurallar:

- 'guven' yalnız benzerliğin açıklığını ölçer.
- Bilindiğine dair kanıt bulunamadıysa 'bilinirlik' boş kalır, tahmin yazılmaz.
- Dayandığı metinlerin hiçbiri Kur'an'dan kesin olarak önce değilse 'itiraz' doldurulur.

## arka_plan_ayetleri

Kaydın ilgili olduğu ayet aralıkları.

Anahtar: `arka_plan_id`, `sure_no`, `ayet_bas`, `ayet_son`

| Sütun | Tür | Zorunlu | Açıklama |
|---|---|---|---|
| `arka_plan_id` | küçük harf, Türkçe karaktersiz, tireli: ibn-asur | evet | Kayıt (bağlantı: `arka_planlar.arka_plan_id`) |
| `sure_no` | tam sayı | evet | Sure (bağlantı: `sureler.sure_no`) |
| `ayet_bas` | tam sayı | evet | İlk ayet |
| `ayet_son` | tam sayı | evet | Son ayet |

Kurallar:

- Tabloda bulunmayan ayet 'arka planı yok' demek değildir; taramada görülmedi demektir.

## arka_plan_metinleri

Kaydın dayandığı metinler ve her birinin ne dediği.

Anahtar: `arka_plan_id`, `metin_id`

| Sütun | Tür | Zorunlu | Açıklama |
|---|---|---|---|
| `arka_plan_id` | küçük harf, Türkçe karaktersiz, tireli: ibn-asur | evet | Kayıt (bağlantı: `arka_planlar.arka_plan_id`) |
| `sira` | tam sayı | evet | Gösterim sırası |
| `metin_id` | serbest metin | evet | Metin (bağlantı: `onceki_metinler.metin_id`) |
| `ne` | serbest metin | evet | Bu metin ne diyor, tek cümle |

## uzman_kontrolu

Bir uzmanın kayıtlar hakkındaki hükmü. Kayıt değişse de hüküm silinmez.

Anahtar: `kayit_id`, `uzman`, `tarih`

| Sütun | Tür | Zorunlu | Açıklama |
|---|---|---|---|
| `kayit_id` | serbest metin | evet | Tanık, tarih ya da bağ kimliği |
| `uzman` | serbest metin | evet | Ad ve alan |
| `tarih` | YYYY-AA-GG | evet | Kontrol günü |
| `hukum` | seçim: `dogru`, `duzeltilmeli`, `yanlis`, `karar-verilemez` | evet | Uzmanın hükmü |
| `aciklama` | serbest metin | evet | Gerekçe ve düzeltme |
