# Peygamber Atlası (Sıfırdan Kurulum + v2 Birleşik Bilgi Grafiği) — İlerleme ve Devir Durumu

Son güncelleyen: Gemini  
Tarih: 2026-12-27  
Aktif aşama: **v2 Birleşik Graf + DİA / Yabancı Akademi / Yeni Kıssa–Siyer Derinleştirmesi tamamlandı** — Claude ve ChatGPT için hazır.

## Aşama Haritası

| Aşama | Kapsam | Durum | Özet / Çıktı |
|---|---|---|---|
| **Aşama 0–6** | Sıfırdan 523–632 kronoloji, 114 sure, klasik/eski/akademik çekirdek | **tamamlandı** | 8 dönem, 114 sure, 36 çekirdek olay, 25 kıssa, 25 klasik, 27 eski, 29 akademik, 126 bağ. |
| **Aşama 7** | Mevcut `sistem/` + `devam/` ile otomatik karşılaştırma ve hata denetimi | **tamamlandı** | `araclar/karsilastir.py` ve `karsilastirma/RAPOR.md` (0 pre-610 olay boşluğu, 107 `acilmadi`, Fil 552 vs 569–571, *Neṣḥānā* tarihleme). |
| **v2 (Aşama 8–9 & 11)** | Birleşik 3 katmanlı olay ağacı + 60 sıralamalı sure motoru + 31 peygamber evrim matrisi + SQLite/FTS5 + önizleme | **tamamlandı** | `araclar/birlesik_derle.py`, `birlesik/*.json`, `birlesik/atlas.sqlite` (6.118 FTS5 belgesi), `onizleme/index.html`. |
| **Derinleştirme Dalgası 1** | DİA maddeleri, yabancı akademi, yeni antik metinler ve 7 yeni kıssa–siyer köprüsü | **tamamlandı** | +7 kıssa (Kavm-i Tübba', Hz. Âdem–İblîs, Hz. Lût, Hz. Şuayb, Hz. Eyyûb, Hz. Mûsâ–Hızır, Hz. Lokmân), +6 birincil eski metin (*Life of Adam and Eve* / *Cave of Treasures*, Tekvin 18–19, Eyüp Kitabı, İskender Romanı / Yeşua b. Levi, Ahikar, Himyer Abū Karib yazıtları), +10 DİA & uluslararası akademi (Mustafa Fayda, Algül/Uslu/Azizova, Nebes/Sönmez, Robin 2020, Neuwirth 2021, Vicchio, Watt/Peters, Crone/Webb), +28 yeni çapraz bağ. |
| **Sıradaki (Aşama 10)** | 107 `acilmadi` kaydın kapatılması (`v2/eski_yama.jsonl`) ve kalan olaylara tek tek DİA/makale genişletmesi | **sıradaki** | Prokopios, Babil Talmudu, Matta/Yuhanna, Süleyman Vasiyeti, Gılgamış birincil doğrulama yamaları. |

## Toplam Doğrulanmış Kayıt Sayıları (`dogrula.py` = 0 hata)

- Dönemler: 8 (`veri/donemler.json`)
- Sureler: 114 (`veri/sureler.json` + 60 sıralamalı `birlesik/sure_matrisi.json`)
- Çekirdek Olaylar: 36 (`veri/olaylar.jsonl`) + 56 sistem mikro olayı + 668 site olayı (`birlesik/olay_agaci.json`)
- Kıssalar / Vahiy pasajları: 32 (`veri/kissalar.jsonl`) + 439 sistem pasajı (`birlesik/peygamber_evrimi.json`)
- Klasik kaynaklar: 25 (`veri/klasik_kaynaklar.jsonl`) + 3.696 klasik tanık
- Eski birincil kaynaklar: 33 (`veri/eski_kaynaklar.jsonl`) + 208 sistem eseri / 1.119 metin
- Modern akademik & DİA kaynakları: 39 (`veri/akademik.jsonl`)
- Çapraz bağlar: 154 (`veri/baglar.jsonl`)
- FTS5 Tam Metin İndeksi: 6.118 belge (`birlesik/atlas.sqlite`)
