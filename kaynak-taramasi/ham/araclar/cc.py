"""Corpus Coranicum yorum dosyalarını bölüm başlıklı düz metne çevirir.

Kullanım: python3 -I cc.py KAYNAK_KLASORU CIKIS_KLASORU
"""
import pathlib
import re
import sys
import xml.etree.ElementTree as ET

N = "{http://www.tei-c.org/ns/1.0}"
kaynak, cikis = map(pathlib.Path, sys.argv[1:3])
cikis.mkdir(parents=True, exist_ok=True)


def duz(e):
    return re.sub(r"\s+", " ", "".join(e.itertext())).strip()


for f in sorted(kaynak.glob("sura-*.xml")):
    kok = ET.parse(f).getroot()
    satir = [duz(kok.find(f".//{N}title")), "ÇEVİRİ VE ÇÖZÜMLEME: " + duz(kok.find(f".//{N}sourceDesc"))]
    say = []

    def gez(e, derinlik):
        for c in e:
            if c.tag == N + "div":
                tur = c.get("type", "")
                if tur == "Textstruktur":
                    continue
                satir.append(f"\n{'#' * (derinlik + 1)} [{tur}] {c.get('n', '')} {c.get('corresp', '')}")
                gez(c, derinlik + 1)
            elif c.tag in (N + "lg",):
                continue
            else:
                t = duz(c)
                if t:
                    satir.append(t)
                    say.append(len(t))

    gez(kok.find(f".//{N}body"), 0)
    (cikis / (f.stem.replace("sura-00", "s") + ".txt")).write_text("\n".join(satir), encoding="utf-8")
    print(f.stem[-3:], sum(say), end="; ")
