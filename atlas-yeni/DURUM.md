# Peygamber Atlası (v2 Birleşik Bilgi Grafiği) — İlerleme ve Devir Durumu

Son güncelleyen: Gemini  
Tarih: 2026-12-27  
Aktif aşama: **Bölüm 1 (610'a Kadar Her Şey — 37 tam olay + 5 katman) TAMAMLANDI → Sıradaki: Bölüm 2 (610–613 İlk Vahiy ve Erken Mekke Tam Derinleştirme)**

## Bölümler ve İlerleme

| Bölüm | Kapsam | Durum | Özet / Çıktı |
|---|---|---|---|
| **Temel v1 + v2** | Mimari, 114 sure + 60 sıralama, 31 peygamber evrimi, SQLite/FTS5, karşılaştırma raporu (`RAPOR.md`), dünya kaynak haritası (`KAYNAK_HARITASI.md`), önizleme (`onizleme/index.html`) | **tamamlandı** | 0 hata (`dogrula.py` ve `sistem.py denetle`). |
| **Bölüm 1 (610'a Kadar)** | **Blok 1A** (Kadim Arabistan & Kureyş öncesi, 14 olay) + **Blok 1B** (Fil, Doğum, Çocukluk, Gençlik, 13 olay) + **Blok 1C** (Hz. Hatice, Aile, Kâbe, Bizans–Sâsânî 602, Hanîfler, Sadık Rüyalar/Hira, 10 olay) = **37 tam derinlikli 610 öncesi olay** | **tamamlandı** | Me'rib `CIH 540/541` (`TUK_1259`), `Ry 506/508`, `Ja 1028`, `Murayghān 3`, Theophanes (Yemen Sâsânî fethi), Prokopios, Süryani metinler, DİA/SAMER/Peters/Bowersock/Robin/Rubin; `Sebe' 34`, `Duhân 44`, `Burûc 85`, `Fîl 105`, `Kureyş 106`, `Duhâ 93`, `İnşirâh 94`, `Rûm 30`, `Bakara 2:125–129` bağları. |
| **Bölüm 2 (610–613)** | İlk Vahiy, Gizli Davet, İlk Müslümanların tek tek girişi, Dârü'l-Erkam, Erken Mekke sure ve kıssaları | **sıradaki** | `olaylar.md` içindeki 610–613 olaylarının tamamı + 5 katman kaynak + `Vahiy-` makale eşleştirmesi. |
| **Bölüm 3 (613–619)** | Açık Davet, Baskı, Habeşistan 1–2, Hamza–Ömer, Boykot, Orta Mekke kıssaları | bekliyor | — |
| **Bölüm 4 (619–622)** | Hüzün Yılı, Tâif, İsrâ–Mi'râc, Akabe, Geç Mekke kıssaları | bekliyor | — |
| **Bölüm 5 (622–627)** | Hicret, Medine Vesikası, Kıble, Bedir, Uhud, Hendek, Yahudi kabileleri, gazveler/seriyyeler | bekliyor | — |
| **Bölüm 6 (627–632)** | Hudeybiye, Hayber, Mektuplar, Mûte, Mekke Fethi, Huneyn, Tebük, Necran, Veda Haccı, Vefat | bekliyor | — |

## Toplam Doğrulanmış Kayıt Sayıları (`dogrula.py` = 0 hata)

- Dönemler: 8 (`veri/donemler.json`)
- Sureler: 114 (`veri/sureler.json` + 60 sıralamalı `birlesik/sure_matrisi.json`)
- Tam Derinlikli Olaylar: **64** (`veri/olaylar.jsonl`, bunun **37'si 610 öncesi**) + 56 sistem mikro olayı + 668 site olayı (`birlesik/olay_agaci.json`)
- Kıssalar / Vahiy pasajları: **36** (`veri/kissalar.jsonl`) + 439 sistem pasajı
- Klasik kaynaklar: **25** (`veri/klasik_kaynaklar.jsonl`) + 3.696 klasik tanık
- Eski birincil kaynaklar: **35** (`veri/eski_kaynaklar.jsonl`) + 208 sistem eseri / 1.119 metin
- Modern akademik & DİA kaynakları: **43** (`veri/akademik.jsonl`)
- Çapraz bağlar: **180** (`veri/baglar.jsonl`)
- FTS5 Tam Metin İndeksi: **6.156 belge** (`birlesik/atlas.sqlite`)
