"""Açık üniversite arşivlerinden (DSpace 7) tez indirir ve metne çevirir.

Kullanım: python3 -I dspace.py CIKIS_KLASORU ad=sunucu/kimlik [ad=sunucu/kimlik ...]
"""
import json
import pathlib
import subprocess
import sys

cikis = pathlib.Path(sys.argv[1])
cikis.mkdir(parents=True, exist_ok=True)


def al(adres):
    return subprocess.run(["curl", "-sSL", "-m", "60", adres], capture_output=True, check=False).stdout


for arg in sys.argv[2:]:
    ad, yer = arg.split("=", 1)
    sunucu, kimlik = yer.split("/", 1)
    kok = f"https://{sunucu}/server/api/core"
    try:
        paketler = json.loads(al(f"{kok}/items/{kimlik}/bundles?embed=bitstreams"))["_embedded"]["bundles"]
    except (ValueError, KeyError) as hata:
        print(ad, "kayıt okunamadı", repr(hata))
        continue
    for paket in paketler:
        if paket["name"] != "ORIGINAL":
            continue
        for i, dosya in enumerate(paket["_embedded"]["bitstreams"]["_embedded"]["bitstreams"]):
            hedef = cikis / (f"{ad}.pdf" if i == 0 else f"{ad}-{i + 1}.pdf")
            subprocess.run(["curl", "-sSL", "-m", "110", "-o", str(hedef), f"{kok}/bitstreams/{dosya['uuid']}/content"], check=False)
            subprocess.run(["pdftotext", "-layout", str(hedef), str(hedef.with_suffix(".txt"))], check=False)
            metin = hedef.with_suffix(".txt")
            print(ad, dosya["name"], dosya["sizeBytes"], "metin", metin.stat().st_size if metin.exists() else 0)
