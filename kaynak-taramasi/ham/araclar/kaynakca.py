"""İndirilen metinlerin kaynakça bölümlerini ayırır ve maddelere böler.

Kullanım: python3 -I kaynakca.py CIKIS_TSV METIN [METIN ...]
Çıktı: metin adı, kaynakça maddesi
"""
import pathlib
import re
import sys

BASLIK = re.compile(
    r"^\s*(?:\d+\.?\s*)?(KAYNAK[ÇC]A|KAYNAKLAR|KAYNAKÇALAR|B[İI]BL[İI]YOGRAFYA|BIBLIOGRAPHY|REFERENCES|Kaynakça|Kaynaklar|Bibliyografya|Bibliography|References)\s*[:.]?\s*(?:\d+)?\s*$",
    re.M,
)
cikti = open(sys.argv[1], "w", encoding="utf-8")
for yol in sys.argv[2:]:
    ad = pathlib.Path(yol).stem
    metin = open(yol, encoding="utf-8", errors="replace").read()
    yerler = [m for m in BASLIK.finditer(metin) if m.start() > len(metin) * 0.4]
    if not yerler:
        print(ad, "KAYNAKÇA BULUNAMADI")
        continue
    bolum = metin[yerler[-1].end():]
    satirlar = [s.rstrip() for s in bolum.replace("\f", "\n").split("\n")]
    maddeler, simdiki, onceki_bos = [], "", True
    girintiler = [len(s) - len(s.lstrip()) for s in satirlar if s.strip()]
    taban = sorted(girintiler)[len(girintiler) // 10] if girintiler else 0
    for s in satirlar:
        ic = re.sub(r"\s+", " ", s).strip()
        if not ic:
            onceki_bos = True
            continue
        if re.fullmatch(r"[\d\W]+", ic):
            continue
        girinti = len(s) - len(s.lstrip())
        yeni = girinti <= taban + 1 and re.match(r"[-–•*\[\d.\]\s]*[A-ZÇĞİÖŞÜÂÎÛ“\"'‘el-]", ic)
        # girintisiz kaynakçada nokta ile biten satırdan sonra yeni madde başlar
        if simdiki and yeni and (onceki_bos or simdiki.endswith((".", ")")) or re.match(r"[A-ZÇĞİÖŞÜÂÎÛ][^\s,]+, [A-ZÇĞİÖŞÜ]", ic)):
            maddeler.append(simdiki)
            simdiki = ic
        else:
            simdiki = (simdiki[:-1] + ic if simdiki.endswith("-") else (simdiki + " " + ic).strip())
        onceki_bos = False
    if simdiki:
        maddeler.append(simdiki)
    maddeler = [m for m in maddeler if 25 < len(m) < 700]
    for m in maddeler:
        cikti.write(f"{ad}\t{m}\n")
    print(ad, len(maddeler), end=" ; ")
