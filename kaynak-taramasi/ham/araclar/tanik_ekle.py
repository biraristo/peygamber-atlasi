"""Yeni alıntıları, eskilere dokunmadan tanık tablosunun sonuna ekler.

tanik.py bütün alıntıları baştan denetler ve makale metinlerinin hepsini ister.
Makaleler elde yoksa bu betik yalnız verilen dosyayı işler. Alıntılar depodaki
Corpus Coranicum metinlerinde aranır. Başka eserler için metinlerin bulunduğu
klasör ikinci sırada verilir.

Kullanım: python3 -I tanik_ekle.py ../tanik14.jsonl
          python3 -I tanik_ekle.py ../tanik15.jsonl /home/user/pdf/yeni
"""
import csv
import json
import pathlib
import re
import sys
import unicodedata

KOK = pathlib.Path(__file__).resolve().parents[3]
VERI = KOK / "sistem" / "veri"
TABLO = VERI / "taniklar.yayin.csv"
METIN = KOK / "kaynak-taramasi" / "corpus-coranicum"


def sade(s):
    return re.sub(r"[\W\d_]+", "", unicodedata.normalize("NFKC", s).lower())


def kimlikler(dosya, alan):
    with open(VERI / dosya, encoding="utf-8") as f:
        return {r[alan] for r in csv.DictReader(f)}


def main():
    metin_yeri = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else METIN
    pasajlar = kimlikler("pasajlar.veri.csv", "pasaj_id")
    birimler = kimlikler("nuzul_birimleri.veri.csv", "birim_id")
    with open(TABLO, encoding="utf-8", newline="") as f:
        eski = list(csv.DictReader(f))
    var = {(r["kaynak_id"], r["pasaj_id"], r["birim_id"], r["asil_metin"]) for r in eski}
    sira = max(int(r["tanik_id"].rsplit("-", 1)[1]) for r in eski)
    metin, yeni, sorun, atlanan = {}, [], 0, 0
    for no, satir in enumerate(open(sys.argv[1], encoding="utf-8"), 1):
        if not satir.strip():
            continue
        r = json.loads(satir)
        pasaj, birim = r.get("pasaj", ""), r.get("birim", "")
        ad = r["dosya"].split("/")[-1]
        if ad not in metin:
            metin[ad] = sade((metin_yeri / f"{ad}.txt").read_text(encoding="utf-8", errors="replace"))
        hata = [p for p in r["alinti"].split(" [...] ") if sade(p) not in metin[ad]]
        if hata:
            print("BULUNAMADI", no, hata[0][:90])
        if pasaj and pasaj not in pasajlar or birim and birim not in birimler or not (pasaj or birim):
            hata.append("kimlik")
            print("KİMLİK YOK", no, pasaj or birim)
        if hata:
            sorun += 1
            continue
        if (r["kaynak"], pasaj, birim, r["alinti"]) in var:
            atlanan += 1
            continue
        notu = r.get("not", "")
        if r.get("kok", "kendi") != "kendi":
            notu = "Asıl söz: " + r["kok"] + (". " + notu if notu else "")
        sira += 1
        yeni.append([f"T-yayin-{sira:04d}", pasaj, birim, r["katman"], r["kaynak"], r["yer"],
                     r["alinti"], r["turkce"], r.get("kimin", "yazarin-kendi-sozu"),
                     r.get("kok_id", "kendi"), r["yon"], r.get("okuma", "bolum-okundu"), notu])
    if sorun:
        sys.exit(f"{sorun} sorun var, tabloya hiçbir şey yazılmadı")
    with open(TABLO, "a", encoding="utf-8", newline="") as f:
        csv.writer(f).writerows(yeni)
    print(len(yeni), "tanık eklendi,", atlanan, "zaten vardı")


if __name__ == "__main__":
    main()
