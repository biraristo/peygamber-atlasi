# Peygamber Atlası (Sıfırdan Kurulum) — İlerleme ve Devir Durumu

Son güncelleyen: Gemini  
Tarih: 2026-12-27  
Aktif aşama: **Aşama 0 tamamlandı → Sıradaki: Aşama 1 (571 Öncesi ve Mekke Öncesi Dönem)**

## Aşama Haritası

| Aşama | Kapsam | Durum | Özet / Çıktı |
|---|---|---|---|
| **Aşama 0** | Temiz mimari, şema, yöntem, doğrulayıcı ve dönem omurgası | **tamamlandı** | `YONTEM.md`, `DURUM.md`, `sema.json`, `veri/donemler.json`, `araclar/dogrula.py` kuruldu ve doğrulandı. |
| **Aşama 1** | 571 Öncesi ve Mekke Öncesi (Eski toplumlar, Necran/Zûnüvâs, Fil Olayı, Doğum → 610) | bekliyor | Olaylar, klasik siyer/tarih, eski birincil kaynaklar (Güney Arabistan yazıtları, Prokopios, Süryani kaynaklar), modern akademi ve ilk ayet bağları (Fîl 105, Kureyş 106, Burûc 85, Duhâ 93). |
| **Aşama 2** | İlk Vahiy ve Erken Mekke (610–613) | bekliyor | Hira, ilk vahiy, fetret, ilk müminler, Hz. Yûnus ("balık sahibi gibi olma" — Kalem 48), erken kıssalar (Âd, Semûd, Firavun, Mûsâ/İbrâhim ilk pasajları) ve Tevrat/Midraş/Süryani birincil karşılıkları. |
| **Aşama 3** | Açık Davet, Baskı ve Orta Mekke (613–619) | bekliyor | Safâ, işkence, Habeşistan hicretleri, boykot; orta Mekke kıssaları (Mûsâ, Nûh, Âdem, İbrâhim, Lût, Hûd, Sâlih, Şuayb, Meryem/Îsâ) ve birincil eski kaynakları. |
| **Aşama 4** | Hüzün Yılı, Tâif, İsrâ-Mi'râc, Akabe ve Geç Mekke (619–622) | bekliyor | Ebû Tâlib ve Hz. Hatice'nin vefatı, Tâif, İsrâ, Akabe; Yûsuf, Kehf (Zülkarneyn / Ye'cûc-Me'cûc — İskendername, Hezekiel, Süryani metinleri), Kasas, A'râf, Hûd, Avesta/Zerdüştlük paralelleri. |
| **Aşama 5** | Medine Kuruluş ve Büyük Çatışmalar (622–627) | bekliyor | Hicret, Medine Vesikası, Kıble, Bedir, Uhud, Hendek, Yahudi kabileleri; Bakara, Âl-i İmrân, Nisâ kıssaları (Dâvûd-Câlût, Tâlût, Mûsâ-İsrailoğulları) ve Tevrat/Talmud/Midraş birincil metinleri. |
| **Aşama 6** | Hudeybiye'den Fetih, Veda Haccı ve Vefata (627–632) | bekliyor | Hudeybiye, Hayber, Mekke Fethi, Huneyn, Tebük, Necran heyeti (Hristiyanlık tartışmaları), Veda Haccı, Vefat; geç Medine sureleri (Tevbe, Mâide, Fetih, Hucurât). |
| **Aşama 7** | Karşılaştırma ve Hata Denetimi | bekliyor | `atlas-yeni/` verisinin mevcut `sistem/`, `site/` ve `kaynak-taramasi/` ile otomatik karşılaştırılması; eksik, çelişki ve hata raporu. |

## Mevcut Kayıt Sayıları

- Dönemler: 8 (`donemler.json`)
- Olaylar: 0
- Sureler: 0
- Kıssalar: 0
- Klasik kaynaklar: 0
- Eski birincil kaynaklar: 0
- Modern akademik kaynaklar: 0
- Çapraz bağlar: 0

## Sıradaki Somut Adım

**Aşama 1 — Parça 1A:** 571 Öncesi kritik tarihî arka plan ve Fil Olayı (Necran/Ashâb-ı Uhdûd 523, Ebrehe'nin Arabistan seferleri ve Fil Olayı ~552–571, Kureyş'in ticaret antlaşmaları) için:
1. Birincil eski kaynakları (Güney Arabistan yazıtları — Murayğan/Ry 506, Prokopios *Pers Savaşları*, Süryani *Himyerîler Kitabı* / Simeon of Beth Arsham) internetten açıp doğrulamak,
2. Klasik İslâmî kaynakları (İbn Hişâm, Taberî, Ezrakî, Buhârî, Tefsirler) ve modern akademik çalışmaları (Corpus Coranicum, Christian Robin, Iwona Gajda, Ilkka Lindstedt, DergiPark vb.) tarayıp işlemek,
3. `olaylar.jsonl`, `klasik_kaynaklar.jsonl`, `eski_kaynaklar.jsonl`, `akademik.jsonl` ve `baglar.jsonl` dosyalarına yazıp `dogrula.py` ile doğrulamak.
