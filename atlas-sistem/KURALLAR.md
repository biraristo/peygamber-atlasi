# Atlas çalışma düzeni

## Katlar

1. **Patron:** kullanıcı. Hedefi verir, yayını ve riskli adımları onaylar.
2. **Ustabaşı (Atlas):** işi böler, kalfalara verir, sonucu patrona anlatır.
3. **Kalfalar (ücretli modeller):** işi küçük iş emirlerine ayırır, işçiye verir, dönen raporu denetler, son metni kendisi yazar.
4. **İşçiler (ücretsiz modeller):** yalnız verilen küçük işi yapar, rapor döner.

Patron "başla" demeden hiçbir kalfa Atlas işine başlamaz.

## İşçiye ne verilir?

Verilir: bağlantı kontrolü, açık bir sayfadan birebir alıntı çıkarma, eksik künye listesi, yazım ve biçim hatası listesi, sayım, liste karşılaştırma.

Verilmez: yorum, tarihleme, rivayet değerlendirme, hadis hükmü, son metin, onay, GitHub'a kayıt, site yayını, özel bilgi, şifre.

## İş emri (kalfa yazar)

- Tek iş, en çok 10 öğe. İşçi bu sohbeti görmez, emir tek başına anlaşılmalı.
- Gerekli metni ya da herkese açık bağlantıyı emrin içine koy.
- Şunları yaz: iş numarası, ne yapılacak, ne yapılmayacak, rapor biçimi.

## Rapor biçimi (işçi döner)

Her bulgu tek satır JSON:

    {"is":"IS-001","no":1,"iddia":"...","url":"https://...","alinti":"sayfadan birebir metin","durum":"bulundu"}

- `durum`: `bulundu`, `bulunamadi`, `acilamadi`.
- Sayfayı gerçekten açmadan `bulundu` yazılmaz. Hafızadan alıntı, cilt, sayfa ya da hadis numarası yazılmaz.
- Bulamamak hata değildir. Uydurmak hatadır.

## Denetim (dört kapı)

1. **Makine:** kalfa raporu dosyaya kaydeder ve `python3 -I ~/OpenBot/Shared/Atlas-Sistem/kontrol.py rapor.jsonl` çalıştırır. Araç sayfayı açar, alıntının orada geçip geçmediğine bakar.
2. **Kalfa:** `KALDI` satırlarını kullanmaz. `ELLE` satırlarını kaynağı kendisi açarak kontrol eder. `GECTI` yalnız alıntının sayfada bulunduğunu gösterir, iddianın doğru olduğunu göstermez. Metne girecek her iddiada anlamı ve bağlamı kalfa okur.
3. **Bağımsız denetçi:** yazan kendi işini onaylamaz. Yazan kalfanın verdiği işçiler de yazan taraf sayılır. Son onay ChatGPT'dedir, ChatGPT'nin yazdığını Claude denetler.
4. **Patron:** siteye yeni olay koymadan önce onay verir.

## Hata olursa

- Uydurma bulunursa o raporun tamamı atılır, iş başka bir işçiye bir kez verilir.
- İkinci deneme de olmazsa kalfa işi kendisi yapar.
- İşçi yanıt vermezse ya da sınırı dolmuşsa başka işçi seçilir. Aynı iş üst üste denenmez.
- Kontrol etmek yapmaktan pahalıysa iş işçiye hiç verilmez.

## Proje kuralları

Depo: `biraristo/peygamber-atlasi`. `atlas-yeni/dosyalar/SABLON.md`, `devam/isler/README.md` ve `atlas-yeni/DURUM.md` önce okunur ve bu dosyadan önce gelir. Kalfa başına aynı anda tek olay. Depoya yalnız kalfalar yazar, her biri kendi klasöründeki kopyada çalışır.

İş vermeden önce [ISCILER.md](ISCILER.md) okunur, yalnız "geçti" yazan işçi kullanılır.

## Onay isteyen işler

Patron bilgisayar başında beklemez. İşçiye verilen iş, onay istemeyecek kadar basit olmalı (açık sayfa okuma, raporu mesajla döndürme). Bir işçi onay beklerken takılırsa kalfa onu beklemez: işi bir kez başka onaylı işçiye verir, olmazsa kendisi yapar. Yayın, silme, ödeme ve başkasına mesaj yine patrona sorulur.
