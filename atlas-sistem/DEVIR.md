# Devir notu (Atlas, yeni sohbet buradan başlar)

> **DURDURULDU (28 Aralık 2026, 21:54).** Patron bu düzendeki bütün işleri durdurdu, yeni düzene geçilecek. Yazım, denetim, düzeltme ve kaynak taramasına başlama. Sıradaki işler bölümleri yalnız kayıttır. Patronun yeni talimatını bekle.

Yazıldığı an: 27 Aralık 2026, 22:15 civarı. Güncel durum her zaman DEFTER.md ve kuyruk `durum` çıktısıdır.

## Düzen
- Patron: Bünyamin. Atlas: ustabaşı. Kalfalar: Gemini, İHAM KALFA, ChatGPT. İşçiler: DeepSeek, Muse, MiMo, Hy4, Iceman.
- Kurallar: KURALLAR-v3.md. Tasarım: TASARIM.md. Örnek sayfa: olaylar/001-necran/necran-yolculuk.html (patron beğendi).
- Metin tasarıma sığmıyor diye kırpılmaz. Amaç en çok ve en ayrıntılı bilgi.

## Süren işler
1. **Yazım ve düzeltme:** "Atlas: olayları sırayla hazırlama" konusu yürütüyor (openbot-thread-fc495cbd-49b2-4b14-8684-64d28cbd10a9). Aynı işi başka yerde başlatma.
2. **Sürekli kaynak toplama:** beş işçinin her birinde 10 dakikada bir çalışan "Atlas sürekli kaynak toplama" rutini var. İşi kuyruk/kuyruk.py verir. 98 olay, ilk turda 1012 iş. Sonuç: olaylar/<no>-<ad>/isci-havuzu.md.
3. **Nöbet:** Atlas'ta saatlik "Atlas işçi nöbeti". Yalnız aksama olunca uyanır.

Durum komutu: `python3 -I ~/OpenBot/Shared/Atlas-Sistem/kuyruk/kuyruk.py durum`

## Dağılım
OLAY-DAGILIMI.md: 90 yeni olay, her kalfaya 30. Yazılmış olaylar önce düzeltilir.

## İlk teslim kontrolü (27 Aralık 2026, 23:56)
- **Doğrulandı:** İşçi Iceman rutinden çalışıyor: 13 iş bitirdi, 20 kayıt topladı. İlk iş 22:11'de alındı, son teslim 23:02. Betiği çalıştırabiliyor, Shared klasörüne yazabiliyor, internete çıkabiliyor. Rapor 00052'nin ilk alıntısı canlı sayfada ayrıca görüldü. Betik hatası görülmedi.
- **Hâlâ doğrulanmamış:** DeepSeek, Muse, MiMo ve Hy4 henüz hiç iş almadı. Son turları (23:56) ortak ücretsiz kullanım sınırına takıldı; OpenBot yenilenme için 62-75 dakika bildirdi (yaklaşık 00:58-01:12). Bu dördünün betik, dosya ve internet erişimi sınanmadı.
- **Uyku:** Bilgisayar 23:02'den sonra çoğunlukla uykudaydı (kapak kapalı, pil 23:28'de %5). Iceman'in 53 numaralı işi 23:31'de alındı, 23:56'da hâlâ açıktı.
- 20 kaydın hepsi hakem bekliyor; makine kontrolü yalnız alıntının sayfada olduğunu gösterir.

## Sınırlar
- Patron onayı olmadan GitHub'a ve canlı siteye yazılmaz.
- Yazan kendi işini onaylamaz. İşçinin "doğru" demesi onay değildir.
- kuyruk.sqlite silinmez.
- Bilgisayar ve OpenBot kapalıyken işçiler çalışmaz.
