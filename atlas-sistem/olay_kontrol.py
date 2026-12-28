"""Biten olayın biçimini denetler. Bilginin doğruluğuna karar vermez.

Kullanım: python3 -I olay_kontrol.py metin.md taniklar.jsonl
HATA varsa çıkış kodu 1'dir. UYARI satırlarına insan bakar.
"""
import json
import re
import sys

MODULLER = "I II III IV V VI VII VIII IX X XI XII".split()
ALANLAR = ("id olay_id katman kaynak_adi yazar_ravi yer_no tarih_tabakasi dil "
           "ozet_ve_alinti ihtilaf_notu okuma_durumu baglanti").split()
KATMAN = set("kuran hadis siyer_tarih tefsir epigrafi eski_metin akademi".split())
OKUMA = set("birincil_okundu ceviri_okundu ozet_okundu ikincil_aktarim".split())


def denetle(metin, satirlar):
    hata, uyari = [], []
    var = re.findall(r"(?m)^## Modül ([IVX]+)\b", metin)
    if var != MODULLER:
        hata.append("12 modül sırayla yok, bulunan: " + " ".join(var))
    sade = metin.replace("*", "").replace("`", "")
    m = re.search(r"CÜMLE:\s*(.+)", sade)
    if not m:
        hata.append("CÜMLE: satırı yok")
    elif len(m.group(1).split()) > 20:
        hata.append("CÜMLE: 20 kelimeyi aşıyor")
    if "SİTE KİMLİĞİ:" not in sade:
        hata.append("SİTE KİMLİĞİ: satırı yok")
    if not re.search(r"(?i)okunmayan|okunmadı", sade):
        hata.append("okunmayan kaynaklar listesi yok")
    if not re.search(r"DENETİM:.*\d{4}-\d\d-\d\d.*onaylandı", sade):
        uyari.append("bağımsız onay satırı henüz yok, yayımlanamaz")

    kimlikler = set()
    for n, s in enumerate(satirlar, 1):
        if not s.strip():
            continue
        try:
            k = json.loads(s)
        except ValueError:
            k = None
        if not isinstance(k, dict):
            hata.append(f"tanık satırı {n}: JSON nesnesi değil")
            continue
        ad = str(k.get("id") or f"satır {n}")
        eksik = [a for a in ALANLAR if not isinstance(k.get(a), str)]
        if eksik:
            hata.append(f"{ad}: eksik alan: {', '.join(eksik)}")
        if ad in kimlikler:
            hata.append(f"{ad}: kimlik iki kez var")
        kimlikler.add(ad)
        if str(k.get("katman")) not in KATMAN:
            hata.append(f"{ad}: katman geçersiz")
        if str(k.get("okuma_durumu")) not in OKUMA:
            hata.append(f"{ad}: okuma_durumu geçersiz")
        url = str(k.get("baglanti") or "")
        if "wikipedia.org" in url:
            hata.append(f"{ad}: Vikipedi kaynak sayılmaz")
        if not url:
            uyari.append(f"{ad}: bağlantı yok, tam künyesine bak")
        if ad not in metin:
            uyari.append(f"{ad}: metinde anılmıyor")
    if not kimlikler:
        hata.append("tanık kaydı yok")
    for t in sorted(set(re.findall(r"\bT-\d+-[a-z0-9-]+-\d+\b", metin)) - kimlikler):
        hata.append(f"{t}: metinde var, tanık dosyasında yok")

    for n, s in enumerate(metin.splitlines(), 1):
        if re.search(r"(?i)örtüş|birebir aynı|teyit eder", s) and re.search(r"\d", s):
            uyari.append(f"metin {n}: karşılaştırma var, aynı şeyi mi ölçüyor?")
        if re.search(r"\bHÖ\b", s) and not re.search(r"(?i)güneş|kamer|ay yılı", s):
            uyari.append(f"metin {n}: HÖ yılının takvim türü yazılmamış")
    return hata, uyari


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    with open(sys.argv[1], encoding="utf-8") as f:
        metin = f.read()
    with open(sys.argv[2], encoding="utf-8") as f:
        hata, uyari = denetle(metin, f)
    for x in hata:
        print("HATA\t" + x)
    for x in uyari:
        print("UYARI\t" + x)
    print(f"HATA={len(hata)} UYARI={len(uyari)}")
    sys.exit(1 if hata else 0)


if __name__ == "__main__":
    main()
