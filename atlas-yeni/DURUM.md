# Peygamber Atlası (Sıfırdan Kurulum) — İlerleme ve Devir Durumu

Son güncelleyen: Gemini  
Tarih: 2026-12-27  
Aktif aşama: **Aşama 4 tamamlandı → Sıradaki: Aşama 5 (Medine Kuruluş ve Büyük Çatışmalar, 622–627)**

## Aşama Haritası

| Aşama | Kapsam | Durum | Özet / Çıktı |
|---|---|---|---|
| **Aşama 0** | Temiz mimari, şema, yöntem, doğrulayıcı ve dönem omurgası | **tamamlandı** | `YONTEM.md`, `DURUM.md`, `sema.json`, `veri/donemler.json`, `araclar/dogrula.py` kuruldu ve doğrulandı. |
| **Aşama 1** | 571 Öncesi ve Mekke Öncesi (Necran, Fil Olayı, Kureyş Îlâf, Doğum → Hira 610) | **tamamlandı** | 9 olay (`1A` + `1B`), 4 Kur'an pasajı, 12 klasik kaynak, 8 eski birincil kaynak, 12 akademik çalışma, 37 çapraz bağ. |
| **Aşama 2** | İlk Vahiy ve Erken Mekke (610–613) | **tamamlandı** | 4 olay, 5 erken kıssa (Hz. Yûnus Kalem 68:48–50, Mûsâ, İbrâhim, Âd-Semûd), 4 eski birincil kaynak (Tevrat Yunus, Midraş, Efrem, Hegra/İrem), 3 klasik, 4 akademik, 16 çapraz bağ. |
| **Aşama 3** | Açık Davet, Baskı, Habeşistan, Boykot ve Orta Mekke (613–619) | **tamamlandı** | 5 olay, 4 orta Mekke kıssası (Meryem 19, Nûh Şuarâ 26, İbrâhim Enbiyâ 21, Mûsâ Tâhâ 20), 3 eski birincil kaynak (Luka/Protoevangelium/Pseudo-Matthew, Bereşit Rabbah 38:13, Çıkış 3–14), 2 klasik, 3 akademik, 12 çapraz bağ. |
| **Aşama 4** | Hüzün Yılı, Tâif, İsrâ-Mi'râc, Akabe ve Geç Mekke (619–622) | **tamamlandı** | 5 olay (Hüzün Yılı, Tâif/Nahle, İsrâ-Mi'râc, Kureyş'in üç sorusu, Akabe biatları), 4 geç Mekke kıssası (Yûsuf 12, Ashâb-ı Kehf 18, Zülkarneyn/Ye'cûc-Me'cûc 18, Kasas 28), 5 eski birincil kaynak (Süryani İskender Efsanesi *Neṣḥānā*, Hezekiel 38–39/Josephus/Hieronymus, Yakub Serûgî, Tekvin 37–50, Zerdüşt *Ardā Wīrāz Nāmag*/Avesta Çinvat), 2 klasik, 2 akademik, 13 çapraz bağ. |
| **Aşama 5** | Medine Kuruluş ve Büyük Çatışmalar (622–627) | **çalışılıyor** | Hicret, Medine Vesikası, Kıble, Bedir, Uhud, Hendek; Bakara 2:246–251 (Tâlût ve Dâvûd–Câlût ↔ 1. Samuel 17 & Hakimler 7), Bakara 2:102 (Süleymân ve Hârût–Mârût ↔ Talmud Gittin 68a & Avesta Haurvatāt–Ameretāt), Bakara 2:40–93 (Mûsâ–İsrailoğulları Medine hitabı). |
| **Aşama 6** | Hudeybiye'den Fetih, Veda Haccı ve Vefata (627–632) | bekliyor | Hudeybiye, Hayber, Mekke Fethi, Huneyn, Tebük, Necran heyeti (Hristiyanlık tartışmaları), Veda Haccı, Vefat; geç Medine sureleri (Tevbe, Mâide, Fetih, Hucurât). |
| **Aşama 7** | Karşılaştırma ve Hata Denetimi | bekliyor | `atlas-yeni/` verisinin mevcut `sistem/`, `site/` ve `kaynak-taramasi/` ile otomatik karşılaştırılması; eksik, çelişki ve hata raporu. |

## Mevcut Kayıt Sayıları

- Dönemler: 8 (`donemler.json`)
- Olaylar: 23 (`olaylar.jsonl`)
- Sureler: 0
- Kıssalar: 17 (`kissalar.jsonl`)
- Klasik kaynaklar: 19 (`klasik_kaynaklar.jsonl`)
- Eski birincil kaynaklar: 20 (`eski_kaynaklar.jsonl`)
- Modern akademik kaynaklar: 21 (`akademik.jsonl`)
- Çapraz bağlar: 78 (`baglar.jsonl`)

## Sıradaki Somut Adım

**Aşama 5 (622–627 Medine Kuruluş ve Büyük Çatışmalar):**
1. Hicret (622), Medine Vesikası (Michael Lecker), Kıblenin değişmesi (624, Bakara 2:142–150), Bedir Savaşı (624, Enfâl 8), Uhud Savaşı (625, Âl-i İmrân 3:121–175), Hendek/Ahzâb Savaşı (627, Ahzâb 33).
2. Medine dönemindeki kıssa dönüşümü ve birincil eski metinler: **Tâlût ve Dâvûd–Câlût** (Bakara 2:246–251 ↔ Tevrat 1. Samuel 17 & Hakimler 7:4–7 Gidyon'un nehir testi — Bedir'de 313 sayısıyla paralel!), **Hz. Süleymân ve Bâbil'de Hârût–Mârût** (Bakara 2:102 ↔ Talmud Gittin 68a / Targum Şeni & Avesta *Haurvatāt–Ameretāt*), **Hz. Mûsâ ve İsrailoğulları ahit vurgusu** (Bakara 2:40–93 ↔ Çıkış 32–34).
3. `python3 atlas-yeni/araclar/dogrula.py` ile doğrulayıp `main` dalına göndermek.
