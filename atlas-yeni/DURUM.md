# Peygamber Atlası (Sıfırdan Kurulum) — İlerleme ve Devir Durumu

Son güncelleyen: Gemini  
Tarih: 2026-12-27  
Aktif aşama: **Aşama 1 tamamlandı → Sıradaki: Aşama 2 (İlk Vahiy ve Erken Mekke, 610–613)**

## Aşama Haritası

| Aşama | Kapsam | Durum | Özet / Çıktı |
|---|---|---|---|
| **Aşama 0** | Temiz mimari, şema, yöntem, doğrulayıcı ve dönem omurgası | **tamamlandı** | `YONTEM.md`, `DURUM.md`, `sema.json`, `veri/donemler.json`, `araclar/dogrula.py` kuruldu ve doğrulandı. |
| **Aşama 1** | 571 Öncesi ve Mekke Öncesi (Necran, Fil Olayı, Kureyş Îlâf, Doğum → Hira 610) | **tamamlandı** | 9 olay (`1A` + `1B`), 4 Kur'an pasajı, 12 klasik kaynak, 8 eski birincil kaynak, 12 akademik çalışma, 37 çapraz bağ doğrulandı ve `main` dalına gönderildi. |
| **Aşama 2** | İlk Vahiy ve Erken Mekke (610–613) | **çalışılıyor** | Hira ilk vahiy, fetret, ilk Müslümanlar, Hz. Yûnus ("balık sahibi gibi olma" — Kalem 68:48–50), erken kıssalar (Âd, Semûd, Firavun, Mûsâ/İbrâhim sayfaları — Fecr 89, Müzzemmil 73, A'lâ 87) ve Tevrat/Süryani Efrem birincil karşılıkları. |
| **Aşama 3** | Açık Davet, Baskı ve Orta Mekke (613–619) | bekliyor | Safâ, işkence, Habeşistan hicretleri, boykot; orta Mekke kıssaları (Mûsâ, Nûh, Âdem, İbrâhim, Lût, Hûd, Sâlih, Şuayb, Meryem/Îsâ) ve birincil eski kaynakları. |
| **Aşama 4** | Hüzün Yılı, Tâif, İsrâ-Mi'râc, Akabe ve Geç Mekke (619–622) | bekliyor | Ebû Tâlib ve Hz. Hatice'nin vefatı, Tâif, İsrâ, Akabe; Yûsuf, Kehf (Zülkarneyn / Ye'cûc-Me'cûc — İskendername, Hezekiel, Süryani metinleri), Kasas, A'râf, Hûd, Avesta/Zerdüştlük paralelleri. |
| **Aşama 5** | Medine Kuruluş ve Büyük Çatışmalar (622–627) | bekliyor | Hicret, Medine Vesikası, Kıble, Bedir, Uhud, Hendek, Yahudi kabileleri; Bakara, Âl-i İmrân, Nisâ kıssaları (Dâvûd-Câlût, Tâlût, Mûsâ-İsrailoğulları) ve Tevrat/Talmud/Midraş birincil metinleri. |
| **Aşama 6** | Hudeybiye'den Fetih, Veda Haccı ve Vefata (627–632) | bekliyor | Hudeybiye, Hayber, Mekke Fethi, Huneyn, Tebük, Necran heyeti (Hristiyanlık tartışmaları), Veda Haccı, Vefat; geç Medine sureleri (Tevbe, Mâide, Fetih, Hucurât). |
| **Aşama 7** | Karşılaştırma ve Hata Denetimi | bekliyor | `atlas-yeni/` verisinin mevcut `sistem/`, `site/` ve `kaynak-taramasi/` ile otomatik karşılaştırılması; eksik, çelişki ve hata raporu. |

## Mevcut Kayıt Sayıları

- Dönemler: 8 (`donemler.json`)
- Olaylar: 9 (`olaylar.jsonl`)
- Sureler: 0
- Kıssalar: 4 (`kissalar.jsonl`)
- Klasik kaynaklar: 12 (`klasik_kaynaklar.jsonl`)
- Eski birincil kaynaklar: 8 (`eski_kaynaklar.jsonl`)
- Modern akademik kaynaklar: 12 (`akademik.jsonl`)
- Çapraz bağlar: 37 (`baglar.jsonl`)

## Sıradaki Somut Adım

**Aşama 2 (610–613 İlk Vahiy ve Erken Mekke):**
1. İlk vahiy (Alak 96:1–5), Varaka b. Nevfel (Mûsâ'ya inen Nâmûs), vahyin kesilmesi (fetret) ve Müddessir 74 / Duhâ 93, ilk Müslümanlar (Hatice, Ali, Zeyd, Ebû Bekir) olaylarını işlemek.
2. Erken Mekke kıssalarını ve birincil eski metinlerini bağlamak: özellikle **Hz. Yûnus / "balık sahibi gibi olma"** (Kalem 68:48–50 ↔ Tevrat Yunus 1–4 ve Efrem'in Süryanice Yunus ilahileri), **Hz. Mûsâ'nın ilk anılışı** (Müzzemmil 73:15–16, Nâziât 79:15–26 ↔ Çıkış 3–14), **İbrâhim ve Mûsâ'nın sayfaları** (A'lâ 87:18–19), **Âd, Semûd ve Firavun** (Fecr 89:6–14).
3. `python3 atlas-yeni/araclar/dogrula.py` ile doğrulayıp `main` dalına göndermek.
