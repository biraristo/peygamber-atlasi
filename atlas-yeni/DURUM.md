# Peygamber Atlası (Sıfırdan Kurulum) — İlerleme ve Devir Durumu

Son güncelleyen: Gemini  
Tarih: 2026-12-27  
Aktif aşama: **Aşama 5 tamamlandı → Sıradaki: Aşama 6 (Hudeybiye'den Fetih, Veda Haccı ve Vefata, 627–632)**

## Aşama Haritası

| Aşama | Kapsam | Durum | Özet / Çıktı |
|---|---|---|---|
| **Aşama 0** | Temiz mimari, şema, yöntem, doğrulayıcı ve dönem omurgası | **tamamlandı** | `YONTEM.md`, `DURUM.md`, `sema.json`, `veri/donemler.json`, `araclar/dogrula.py` kuruldu ve doğrulandı. |
| **Aşama 1** | 571 Öncesi ve Mekke Öncesi (Necran, Fil Olayı, Kureyş Îlâf, Doğum → Hira 610) | **tamamlandı** | 9 olay (`1A` + `1B`), 4 Kur'an pasajı, 12 klasik kaynak, 8 eski birincil kaynak, 12 akademik çalışma, 37 çapraz bağ. |
| **Aşama 2** | İlk Vahiy ve Erken Mekke (610–613) | **tamamlandı** | 4 olay, 5 erken kıssa (Hz. Yûnus Kalem 68:48–50, Mûsâ, İbrâhim, Âd-Semûd), 4 eski birincil kaynak (Tevrat Yunus, Midraş, Efrem, Hegra/İrem), 3 klasik, 4 akademik, 16 çapraz bağ. |
| **Aşama 3** | Açık Davet, Baskı, Habeşistan, Boykot ve Orta Mekke (613–619) | **tamamlandı** | 5 olay, 4 orta Mekke kıssası (Meryem 19, Nûh Şuarâ 26, İbrâhim Enbiyâ 21, Mûsâ Tâhâ 20), 3 eski birincil kaynak (Luka/Protoevangelium/Pseudo-Matthew, Bereşit Rabbah 38:13, Çıkış 3–14), 2 klasik, 3 akademik, 12 çapraz bağ. |
| **Aşama 4** | Hüzün Yılı, Tâif, İsrâ-Mi'râc, Akabe ve Geç Mekke (619–622) | **tamamlandı** | 5 olay (Hüzün Yılı, Tâif/Nahle, İsrâ-Mi'râc, Kureyş'in üç sorusu, Akabe biatları), 4 geç Mekke kıssası (Yûsuf 12, Ashâb-ı Kehf 18, Zülkarneyn/Ye'cûc-Me'cûc 18, Kasas 28), 5 eski birincil kaynak (Süryani İskender Efsanesi *Neṣḥānā*, Hezekiel 38–39/Josephus/Hieronymus, Yakub Serûgî, Tekvin 37–50, Zerdüşt *Ardā Wīrāz Nāmag*/Avesta Çinvat), 2 klasik, 2 akademik, 13 çapraz bağ. |
| **Aşama 5** | Medine Kuruluş ve Büyük Çatışmalar (622–627) | **tamamlandı** | 6 olay (Hicret, Medine Vesikası, Kıble, Bedir, Uhud, Hendek/Benî Kurayza), 4 kıssa (Tâlût–Dâvûd–Câlût Bakara 2:246–251, Süleymân ve Hârût–Mârût Bakara 2:102, Süleymân ve Sebe Melikesi Neml 27, Mûsâ–İsrâiloğulları Bakara 2:40–93), 4 eski birincil kaynak (1. Samuel 17 & Hakimler 7, Avesta *Haurvatāt–Ameretāt*, 1. Krallar 10 / *Targum Şeni* / Talmud Gittin 68a, Çıkış 32–34), 3 klasik, 4 akademik, 24 çapraz bağ. |
| **Aşama 6** | Hudeybiye'den Fetih, Veda Haccı ve Vefata (627–632) + 114 Sure Omurgası | **çalışılıyor** | Hudeybiye, Hayber ve mektuplar, Mekke Fethi, Huneyn–Tebük, Necran heyeti (523 Necran'la köprü + Mübâhele Âl-i İmrân 3:59–64), Veda Haccı, Vefat; geç Medine kıssa/ayetleri (Fetih 48, Âl-i İmrân 3, Mâide 5, Tevbe 9) ve `veri/sureler.json`. |
| **Aşama 7** | Karşılaştırma ve Hata Denetimi | bekliyor | `atlas-yeni/` verisinin mevcut `sistem/`, `site/` ve `kaynak-taramasi/` ile otomatik karşılaştırılması; eksik, çelişki ve hata raporu. |

## Mevcut Kayıt Sayıları

- Dönemler: 8 (`donemler.json`)
- Olaylar: 29 (`olaylar.jsonl`)
- Sureler: 0 (Aşama 6'da `sureler.json` eklenecek)
- Kıssalar: 21 (`kissalar.jsonl`)
- Klasik kaynaklar: 22 (`klasik_kaynaklar.jsonl`)
- Eski birincil kaynaklar: 24 (`eski_kaynaklar.jsonl`)
- Modern akademik kaynaklar: 25 (`akademik.jsonl`)
- Çapraz bağlar: 102 (`baglar.jsonl`)

## Sıradaki Somut Adım

**Aşama 6 (627–632 Hudeybiye'den Vefata + 114 Sure Omurgası):**
1. Hudeybiye Barışı (628), Hayber ve Hükümdarlara Mektuplar (628), Mekke'nin Fethi (630), Huneyn ve Tebük Seferleri (630), Necran Hristiyan Heyeti ve Mübâhele (631 — 523 Necran olayıyla bağ!), Veda Haccı ve Veda Hutbesi (632), Hz. Muhammed'in Vefatı (Haziran 632).
2. Geç Medine kıssa/pasajları: Âl-i İmrân 3:33–64 (Hz. Îsâ'nın yaratılışı ve Necran Mübâhelesi ↔ Süryani/İncil Kristolojisi & İznik/Kalkedon arka planı), Mâide 5:20–26 (Hz. Mûsâ'nın Kutsal Toprak çağrısı ↔ Çölde Sayım 13–14), Mâide 5:110–115 (Hz. Îsâ'nın çamurdan kuş & sofra mucizesi ↔ *Infancy Gospel of Thomas* & Matta/Yuhanna), Fetih 48 ve Tevbe 9 (Tebük/Bizans).
3. `atlas-yeni/veri/sureler.json` (114 surenin çoklu nüzul sırası omurgası) eklenip `dogrula.py` ile doğrulanacak ve `main` dalına gönderilecek.
