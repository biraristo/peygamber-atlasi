"""Açık makaleleri yeniden indirir ve metne çevirir.

Kullanım: python3 -I indir.py LISTE CIKIS_KLASORU
LISTE satırları: "kısa-ad dergipark-numarası". Metin için pdftotext gerekir.
"""
import pathlib
import subprocess
import sys
import time

liste, cikis = sys.argv[1], pathlib.Path(sys.argv[2])
cikis.mkdir(parents=True, exist_ok=True)
for satir in open(liste, encoding="utf-8"):
    parca = satir.split()
    if len(parca) != 2:
        continue
    ad, no = parca
    pdf = cikis / f"{ad}.pdf"
    if not pdf.exists():
        adres = f"https://dergipark.org.tr/tr/download/article-file/{no}"
        subprocess.run(["curl", "-sSL", "-o", str(pdf), adres], check=False)
        time.sleep(2)
    sonuc = subprocess.run(["pdftotext", "-layout", str(pdf), str(pdf.with_suffix(".txt"))], check=False)
    print(ad, "tamam" if sonuc.returncode == 0 else "OLMADI")
