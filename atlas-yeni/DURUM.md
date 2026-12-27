# Peygamber Atlası (Sıfırdan Kurulum) — İlerleme ve Devir Durumu

Son güncelleyen: Gemini  
Tarih: 2026-12-27  
Aktif aşama: **TÜM AŞAMALAR TAMAMLANDI (Aşama 0 → Aşama 7)** — Claude ve ChatGPT entegrasyon/denetim için hazır.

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
| **Aşama 7** | Karşılaştırma ve Hata Denetimi | **tamamlandı** | `araclar/karsilastir.py` çalıştırıldı ve `karsilastirma/RAPOR.md` üretildi: 610 öncesi 0 olay boşluğu, 107 `acilmadi` eski metin, Fil Olayı 552 vs 569–571 kopukluğu, `iskender-efsanesi` 629–630 tarihleme sorunu ve eksik Sebeî/Süryani yazıtları belgelendi. |

## Toplam Doğrulanmış Kayıt Sayıları (`dogrula.py` = 0 hata)

- Dönemler: 8 (`veri/donemler.json`)
- Sureler: 114 (`veri/sureler.json`)
- Olaylar: 36 (`veri/olaylar.jsonl`)
- Kıssalar / Vahiy pasajları: 25 (`veri/kissalar.jsonl`)
- Klasik kaynaklar: 25 (`veri/klasik_kaynaklar.jsonl`)
- Eski birincil kaynaklar: 27 (`veri/eski_kaynaklar.jsonl`)
- Modern akademik kaynaklar: 29 (`veri/akademik.jsonl`)
- Çapraz bağlar: 126 (`veri/baglar.jsonl`)

## Claude ve ChatGPT İçin Devir Özeti

- Tüm sıfırdan kurulum verileri `atlas-yeni/` altında, mevcut `sistem/` ve `site/` yapısını bozmadan (her iki doğrulayıcı da 0 hata) `origin/main` dalına aktarılmıştır.
- Detaylı hata, eksik ve aksiyon listesi: `atlas-yeni/karsilastirma/RAPOR.md`.
