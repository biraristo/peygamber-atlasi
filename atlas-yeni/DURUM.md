# Peygamber Atlası (Sıfırdan Kurulum) — İlerleme ve Devir Durumu

Son güncelleyen: Gemini  
Tarih: 2026-12-27  
Aktif aşama: **Aşama 1 — Parça 1A tamamlandı → Sıradaki: Aşama 1 — Parça 1B (Doğum, Çocukluk, Gençlik, Hz. Hatice, Kâbe Hakemliği, Hira → 610)**

## Aşama Haritası

| Aşama | Kapsam | Durum | Özet / Çıktı |
|---|---|---|---|
| **Aşama 0** | Temiz mimari, şema, yöntem, doğrulayıcı ve dönem omurgası | **tamamlandı** | `YONTEM.md`, `DURUM.md`, `sema.json`, `veri/donemler.json`, `araclar/dogrula.py` kuruldu ve doğrulandı. |
| **Aşama 1** | 571 Öncesi ve Mekke Öncesi (Eski toplumlar, Necran/Zûnüvâs, Fil Olayı, Doğum → 610) | **çalışılıyor (1A bitti)** | **1A bitti:** Necran/Ashâb-ı Uhdûd (523), Ebrehe/Fil Olayı (~552–571), Kusay/Hâşim Îlâf — 3 olay, 3 kıssa/sure pasajı, 7 klasik kaynak, 7 eski birincil kaynak (Ry 508, Ja 1028, Ry 507, CIH 541, Ry 506, Murayghān 3, Fa 74/3, Prokopios, Himyerîler Kitabı, Daniel 3, 3. Makabiler), 7 akademik çalışma, 23 çapraz bağ. **Sırada 1B:** Doğumdan Hira'ya (569/571–610). |
| **Aşama 2** | İlk Vahiy ve Erken Mekke (610–613) | bekliyor | Hira, ilk vahiy, fetret, ilk müminler, Hz. Yûnus ("balık sahibi gibi olma" — Kalem 48), erken kıssalar (Âd, Semûd, Firavun, Mûsâ/İbrâhim ilk pasajları) ve Tevrat/Midraş/Süryani birincil karşılıkları. |
| **Aşama 3** | Açık Davet, Baskı ve Orta Mekke (613–619) | bekliyor | Safâ, işkence, Habeşistan hicretleri, boykot; orta Mekke kıssaları (Mûsâ, Nûh, Âdem, İbrâhim, Lût, Hûd, Sâlih, Şuayb, Meryem/Îsâ) ve birincil eski kaynakları. |
| **Aşama 4** | Hüzün Yılı, Tâif, İsrâ-Mi'râc, Akabe ve Geç Mekke (619–622) | bekliyor | Ebû Tâlib ve Hz. Hatice'nin vefatı, Tâif, İsrâ, Akabe; Yûsuf, Kehf (Zülkarneyn / Ye'cûc-Me'cûc — İskendername, Hezekiel, Süryani metinleri), Kasas, A'râf, Hûd, Avesta/Zerdüştlük paralelleri. |
| **Aşama 5** | Medine Kuruluş ve Büyük Çatışmalar (622–627) | bekliyor | Hicret, Medine Vesikası, Kıble, Bedir, Uhud, Hendek, Yahudi kabileleri; Bakara, Âl-i İmrân, Nisâ kıssaları (Dâvûd-Câlût, Tâlût, Mûsâ-İsrailoğulları) ve Tevrat/Talmud/Midraş birincil metinleri. |
| **Aşama 6** | Hudeybiye'den Fetih, Veda Haccı ve Vefata (627–632) | bekliyor | Hudeybiye, Hayber, Mekke Fethi, Huneyn, Tebük, Necran heyeti (Hristiyanlık tartışmaları), Veda Haccı, Vefat; geç Medine sureleri (Tevbe, Mâide, Fetih, Hucurât). |
| **Aşama 7** | Karşılaştırma ve Hata Denetimi | bekliyor | `atlas-yeni/` verisinin mevcut `sistem/`, `site/` ve `kaynak-taramasi/` ile otomatik karşılaştırılması; eksik, çelişki ve hata raporu. |

## Mevcut Kayıt Sayıları

- Dönemler: 8 (`donemler.json`)
- Olaylar: 3 (`olaylar.jsonl`)
- Sureler: 0
- Kıssalar: 3 (`kissalar.jsonl`)
- Klasik kaynaklar: 7 (`klasik_kaynaklar.jsonl`)
- Eski birincil kaynaklar: 7 (`eski_kaynaklar.jsonl`)
- Modern akademik kaynaklar: 7 (`akademik.jsonl`)
- Çapraz bağlar: 23 (`baglar.jsonl`)

## Sıradaki Somut Adım

**Aşama 1 — Parça 1B (569/571–610 Mekke Öncesi):**
1. Hz. Muhammed'in doğumu, süt anne/çocukluk, annesi ve dedesinin vefatı, Ebû Tâlib'in himayesi, Şam yolculuğu, Ficâr ve Hilfü'l-Fudûl, Hz. Hatice ile evliliği, çocukları, Kâbe hakemliği ve Hira inzivası olaylarını sıfırdan klasik (İbn Hişâm, İbn Sa'd, Taberî, Buhârî, Müslim) ve modern (DergiPark, uluslararası siyer/kronoloji çalışmaları) kaynaklarla işlemek; Duhâ 93:6–8 ve ilgili ayet bağlarını eklemek.
2. `python3 atlas-yeni/araclar/dogrula.py` ile doğrulayıp `main` dalına göndermek.
