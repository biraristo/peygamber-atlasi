# Peygamber Atlası v2 — Birleşik Bilgi Grafiği Mimarisi

Bu mimari, sıfırdan kurulan `atlas-yeni/` (temiz 523–632 kronolojisi, birincil antik kaynaklar, modern akademi, çapraz bağlar) ile mevcut `sistem/veri/` (439 pasaj, 3.696 tanık, 60 nüzul sıralaması, 208 eski eser, 1.119 eski metin) ve `devam/isler/olaylar.md` (668 ince taneli olay) verilerini **tek bir bütünleşik, sorgulanabilir ve doğrulanabilir bilgi grafiğinde (`atlas-yeni/birlesik/`)** birleştirir.

## 1. Üç Katmanlı Olay ve Kronoloji Omurgası (Aşama 8)
- **Katman 1 — Dönemler (`8 dönem`, `D0`–`D7`):** 571 öncesi arka plandan 632 vefata ve dönemsiz/bağımsız anlatılara.
- **Katman 2 — Ana Olay Düğümleri (`36 çekirdek düğüm`):** Çift tarihleme (ör. Fil Olayı `552 Ry 506` vs `569–571`), koordinat, uzun erimli tarihî köprüler (`O-523-necran ↔ O-631-necran-heyeti`), Medine Vesikası ve Huneyn dâhil.
- **Katman 3 — Alt / Mikro Olaylar (`56 sistem olayı` + `668 site olayı`):** `siyer_olaylari.sistem.csv` içindeki Kur'an'a doğrudan bağlı mikro olaylar (`O-yoksullari-kovma`, `O-nadr-oykuleri`, `O-ibnuz-zibara`, `O-bizans-yenilgisi` vb.) ilgili ana olaya/döneme bağlanır; `olaylar.md` içindeki 668 madde dönem ve ana olay kümelerine eşlenir.

## 2. 60 Sıralamalı Dinamik Vahiy Motoru ve Peygamber Evrim Matrisi (Aşama 9)
- **Çoklu Nüzul Motoru:** 60 farklı klasik ve modern nüzul sıralaması (`siralamalar.siralama.csv`) tek bir sure istatistik tablosunda birleştirilir: her sure için medyan sıra, en erken/en geç sıra, Mekki/Medeni uzlaşma oranı ve sıralamalar arası sapma otomatik hesaplanır.
- **Peygamber Evrim Matrisi (`peygamber_evrimi.json`):** Kur'an'da adı geçen tüm peygamberler (Mûsâ, İbrâhim, Îsâ, Nûh, Yûnus, Yûsuf, Süleymân, Dâvûd vd.) için **Dönem × Pasaj × Muhatap × Motif × Eşzamanlı Siyer Olayı × Eski Birincil Metin** matrisi çıkarılır.

## 3. Birleşik ve Doğrulanmış Birincil Eski Kaynak Katmanı (Aşama 10)
- `onceki_eserler.arkaplan.csv` (208 eser) + `onceki_metinler.arkaplan.csv` (1.119 metin) + `atlas-yeni/veri/eski_kaynaklar.jsonl` (27 birincil kaynak) tek çatıda birleştirilir.
- Eksik kritik kaynaklar (`Ry 508`, `Ja 1028`, `Ry 507`, `Murayghān 3`, `Fa 74/3`, Yakub Serûgî, Sergius Bahîrâ) eklenir; `iskender-efsanesi` için Reinink/Tesei tarihleme tartışması işlenir; 107 `acilmadi` kaydı için öncelikli doğrulama katmanı (`eski_dogrulama_yamasi.jsonl`) uygulanır.

## 4. Tek Çıktı Paketi: SQLite + FTS5 + JSON Graf (Aşama 11)
- `atlas-yeni/birlesik/atlas.sqlite`: İlişkisel tablolar + **FTS5 tam metin arama** (Arapça/Türkçe tanıklar, olaylar, pasajlar, eski metinler ve modern akademide milisaniyelik arama).
- `atlas-yeni/birlesik/ozet_graf.json`: Claude'un canlı site arayüzünde doğrudan tüketebileceği derlenmiş JSON graf paketi.
