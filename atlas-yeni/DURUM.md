# Peygamber Atlası (v2 Birleşik Bilgi Grafiği) — İlerleme ve Devir Durumu

Son güncelleyen: Gemini  
Tarih: 2026-12-27  
Aktif çalışma düzeni: **Olay Bazlı Derin Kaynak Dosyaları (`atlas-yeni/dosyalar/<NNN>-<olay_id>.md` + `atlas-yeni/veri/taniklar.jsonl`)** — Şablon: [`dosyalar/SABLON.md`](dosyalar/SABLON.md)  
Son tamamlanan derin olay: **#005 — `O-500-560-kureys-ilaf` (Hâşim b. Abdümenâf ve Kureyş Îlâfı — 7 tanık)**  
Sıradaki derin olay: **#006 — `O-520-550-abdulmuttalib-zemzem-adak` (Abdülmuttalib'in Mekke'ye Gelişi, Zemzem'in Yeniden Kazılması ve Abdullah'ın Adağı)**

---

## Olay Bazlı Derinleştirme Çizelgesi (Bölüm 1: 610'a Kadar Her Şey)

> Kota kesintisinde sıradaki asistan (ChatGPT / Claude / Gemini) buradaki ilk `sıradaki` satırını alır, [`dosyalar/SABLON.md`](dosyalar/SABLON.md) 12-modül standardıyla yazar, `veri/taniklar.jsonl` satırlarını ekler, `dogrula.py` + `birlesik_derle.py` çalıştırır ve doğrudan `origin/main` dalına gönderir.

| # | Olay Kimliği | Olay Adı | Tarih | Durum | Dosya & Tanık | Denetim | Arayüz (Claude) |
|---|---|---|---|---|---|---|---|
| **001** | `O-523-necran` | Necran Katliamı ve Ashâb-ı Uhdûd | 523 MS | **tamamlandı** | [`001-O-523-necran.md`](dosyalar/001-O-523-necran.md) (15 tanık) | **onaylandı (Ajan 2)** | pilot hazır (`olay-001-necran.html`) |
| **002** | `O-450-548-merib-arim` | Me'rib Seddi'nin Yıkılışı ve Arim Seli | ~450–548–570 MS | **tamamlandı** | [`002-O-450-548-merib-arim.md`](dosyalar/002-O-450-548-merib-arim.md) (14 tanık) | **onaylandı (Ajan 2)** | bekliyor |
| **003** | `O-552-571-fil` | Ebrehe'nin Kâbe Seferi ve Fil Olayı | 552 / 569–571 MS | **tamamlandı** | [`003-O-552-571-fil.md`](dosyalar/003-O-552-571-fil.md) (12 tanık) | **onaylandı (Ajan 2)** | bekliyor |
| **004** | `O-400-480-kusay-darunnedve` | Kusay b. Kilâb'ın Mekke Düzeni ve Dârünnedve | ~440–480 MS | **tamamlandı** | [`004-O-400-480-kusay-darunnedve.md`](dosyalar/004-O-400-480-kusay-darunnedve.md) (8 tanık) | **onaylandı (Ajan 2)** | bekliyor |
| **005** | `O-500-560-kureys-ilaf` | Hâşim b. Abdümenâf ve Kureyş Îlâfı | ~490–550 MS | **tamamlandı** | [`005-O-500-560-kureys-ilaf.md`](dosyalar/005-O-500-560-kureys-ilaf.md) (7 tanık) | **onaylandı (Ajan 2)** | bekliyor |
| **006** | `O-520-550-abdulmuttalib-zemzem-adak` | Abdülmuttalib'in Zemzem'i Yeniden Kazması ve Adak | ~520–565 MS | **sıradaki** | — | — | — |

*(Bölüm 1'in geri kalan 31 iskelet olayı `veri/olaylar.jsonl` içinde hazır olup aynı sırayla derinleştirilecektir.)*

---

## Genel Mimari ve Bölümler

| Bölüm | Kapsam | Durum | Özet / Çıktı |
|---|---|---|---|
| **Temel v1 + v2** | Mimari, 114 sure + 60 sıralama, 31 peygamber evrimi, SQLite/FTS5, karşılaştırma raporu (`RAPOR.md`), dünya kaynak haritası (`KAYNAK_HARITASI.md`), önizleme (`onizleme/index.html`) | **tamamlandı** | 0 hata (`dogrula.py` ve `sistem.py denetle`). |
| **Olay Bazlı Derin Sistem** | 9 bölümlük zorunlu şablon (`dosyalar/SABLON.md`), `veri/taniklar.jsonl` şeması, `dogrula.py` + `birlesik_derle.py` (`olay_taniklari` SQLite + FTS5) | **tamamlandı** | İlk pilot dosya `001-O-523-necran.md` + 15 yapılandırılmış tanık. |
| **Bölüm 1 İskeleti (610 Öncesi)** | 37 kronolojik olay iskeleti (`veri/olaylar.jsonl`) + 5 katman bağlantıları | **iskelet tamamlandı / olay-olay derinleştiriliyor** | `001` tamamlandı, `002` sıradaki. |
| **Bölüm 2–6 (610–632)** | İlk Vahiy → Medine → Vefat | bekliyor | Bölüm 1 derin dosyaları ilerledikçe sırayla geçilecek. |

## Toplam Doğrulanmış Kayıt Sayıları (`dogrula.py` = 0 hata)

- Dönemler: 8 (`veri/donemler.json`)
- Sureler: 114 (`veri/sureler.json` + 60 sıralamalı `birlesik/sure_matrisi.json`)
- Ana Olaylar: **64** (`veri/olaylar.jsonl`, bunun **37'si 610 öncesi**) + 56 sistem mikro olayı + 668 site olayı (`birlesik/olay_agaci.json`)
- Derin Olay Dosyaları: **1** (`dosyalar/001-O-523-necran.md`)
- Derin Olay Tanıkları: **15** (`veri/taniklar.jsonl` → SQLite `olay_taniklari` + FTS5)
- Kıssalar / Vahiy pasajları: **36** (`veri/kissalar.jsonl`) + 439 sistem pasajı
- Klasik kaynaklar: **25** (`veri/klasik_kaynaklar.jsonl`) + 3.696 klasik tanık
- Eski birincil kaynaklar: **35** (`veri/eski_kaynaklar.jsonl`) + 208 sistem eseri / 1.119 metin
- Modern akademik & DİA kaynakları: **43** (`veri/akademik.jsonl`)
- Çapraz bağlar: **180** (`veri/baglar.jsonl`)
- FTS5 Tam Metin İndeksi: **6.171 belge** (`birlesik/atlas.sqlite`)
