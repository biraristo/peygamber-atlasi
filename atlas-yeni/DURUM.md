# Peygamber Atlası (Sıfırdan Kurulum) — İlerleme ve Devir Durumu

Son güncelleyen: Gemini  
Tarih: 2026-12-27  
Aktif aşama: **Aşama 6 tamamlandı → Sıradaki: Aşama 7 (Karşılaştırma ve Hata Denetimi)**

## Aşama Haritası

| Aşama | Kapsam | Durum | Özet / Çıktı |
|---|---|---|---|
| **Aşama 0** | Temiz mimari, şema, yöntem, doğrulayıcı ve dönem omurgası | **tamamlandı** | `YONTEM.md`, `DURUM.md`, `sema.json`, `veri/donemler.json`, `araclar/dogrula.py` kuruldu ve doğrulandı. |
| **Aşama 1** | 571 Öncesi ve Mekke Öncesi (Necran, Fil Olayı, Kureyş Îlâf, Doğum → Hira 610) | **tamamlandı** | 9 olay (`1A` + `1B`), 4 Kur'an pasajı, 12 klasik kaynak, 8 eski birincil kaynak, 12 akademik çalışma, 37 çapraz bağ. |
| **Aşama 2** | İlk Vahiy ve Erken Mekke (610–613) | **tamamlandı** | 4 olay, 5 erken kıssa (Hz. Yûnus Kalem 68:48–50, Mûsâ, İbrâhim, Âd-Semûd), 4 eski birincil kaynak (Tevrat Yunus, Midraş, Efrem, Hegra/İrem), 3 klasik, 4 akademik, 16 çapraz bağ. |
| **Aşama 3** | Açık Davet, Baskı, Habeşistan, Boykot ve Orta Mekke (613–619) | **tamamlandı** | 5 olay, 4 orta Mekke kıssası (Meryem 19, Nûh Şuarâ 26, İbrâhim Enbiyâ 21, Mûsâ Tâhâ 20), 3 eski birincil kaynak (Luka/Protoevangelium/Pseudo-Matthew, Bereşit Rabbah 38:13, Çıkış 3–14), 2 klasik, 3 akademik, 12 çapraz bağ. |
| **Aşama 4** | Hüzün Yılı, Tâif, İsrâ-Mi'râc, Akabe ve Geç Mekke (619–622) | **tamamlandı** | 5 olay (Hüzün Yılı, Tâif/Nahle, İsrâ-Mi'râc, Kureyş'in üç sorusu, Akabe biatları), 4 geç Mekke kıssası (Yûsuf 12, Ashâb-ı Kehf 18, Zülkarneyn/Ye'cûc-Me'cûc 18, Kasas 28), 5 eski birincil kaynak (Süryani İskender Efsanesi *Neṣḥānā*, Hezekiel 38–39/Josephus/Hieronymus, Yakub Serûgî, Tekvin 37–50, Zerdüşt *Ardā Wīrāz Nāmag*/Avesta Çinvat), 2 klasik, 2 akademik, 13 çapraz bağ. |
| **Aşama 5** | Medine Kuruluş ve Büyük Çatışmalar (622–627) | **tamamlandı** | 6 olay (Hicret, Medine Vesikası, Kıble, Bedir, Uhud, Hendek/Benî Kurayza), 4 kıssa (Tâlût–Dâvûd–Câlût Bakara 2:246–251, Süleymân ve Hârût–Mârût Bakara 2:102, Süleymân ve Sebe Melikesi Neml 27, Mûsâ–İsrâiloğulları Bakara 2:40–93), 4 eski birincil kaynak (1. Samuel 17 & Hakimler 7, Avesta *Haurvatāt–Ameretāt*, 1. Krallar 10 / *Targum Şeni* / Talmud Gittin 68a, Çıkış 32–34), 3 klasik, 4 akademik, 24 çapraz bağ. |
| **Aşama 6** | Hudeybiye'den Fetih, Veda Haccı ve Vefata (627–632) + 114 Sure Omurgası | **tamamlandı** | 7 olay (Hudeybiye, Hayber/Mektuplar, Mekke Fethi, Huneyn–Tebük, Necran Heyeti ↔ 523 Necran köprüsü, Veda Haccı, Vefat), 4 kıssa/pasaj (Fetih 48, Âl-i İmrân 3:33–64 Mübâhele, Mâide 5:20–26 Mûsâ, Mâide 5:110–115 Îsâ), 3 eski birincil kaynak (*Infancy Gospel of Thomas*, Çölde Sayım 13–14, Matta/Yuhanna), 3 klasik, 4 akademik, 24 çapraz bağ ve 114 surelik `veri/sureler.json` (Mısır + Nöldeke). |
| **Aşama 7** | Karşılaştırma ve Hata Denetimi | **çalışılıyor** | `atlas-yeni/` verisinin mevcut `sistem/`, `site/` ve `devam/` ile otomatik karşılaştırılması (`araclar/karsilastir.py`) ve `karsilastirma/RAPOR.md` üretimi. |

## Mevcut Kayıt Sayıları

- Dönemler: 8 (`donemler.json`)
- Sureler: 114 (`sureler.json`)
- Olaylar: 36 (`olaylar.jsonl`)
- Kıssalar / Vahiy pasajları: 25 (`kissalar.jsonl`)
- Klasik kaynaklar: 25 (`klasik_kaynaklar.jsonl`)
- Eski birincil kaynaklar: 27 (`eski_kaynaklar.jsonl`)
- Modern akademik kaynaklar: 29 (`akademik.jsonl`)
- Çapraz bağlar: 126 (`baglar.jsonl`)

## Sıradaki Somut Adım

**Aşama 7 (Karşılaştırma ve Hata Denetimi):**
1. `atlas-yeni/araclar/karsilastir.py` ile mevcut repodaki `sistem/veri/`, `sistem/arka-plan/`, `site/metin/` ve `devam/isler/olaylar.md` verilerini `atlas-yeni/veri/` ile sistematik karşılaştırmak.
2. Somut tarihleme çelişkileri, eksik birincil eski kaynaklar, doğrulanmamış/`acilmadi` arka plan kayıtları, eksik kıssa-siyer bağları ve Claude/ChatGPT için öncelikli düzeltme listesini `atlas-yeni/karsilastirma/RAPOR.md` dosyasına yazmak.
3. Doğrulayıp `main` dalına göndermek.
