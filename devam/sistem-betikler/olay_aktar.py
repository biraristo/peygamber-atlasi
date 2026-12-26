"""Siyer atlasındaki yılı dar olaylara bağlı ayetleri devam/sure-donemleri/olaylar.csv dosyasına aktarır.

  python3 devam/sistem-betikler/olay_aktar.py ATLAS_VERI_JSON

Alınanlar: ayetin olayı kendisinin anlattığı (A) ya da en az dört tefsirin aynı olaya bağladığı (R) kayıtlar,
yıl aralığı en çok üç yıl olanlar ve hicretten sonrası.
"""
import csv
import json
import re
import sys
from pathlib import Path

HEDEF = Path(__file__).resolve().parents[2] / "devam/sure-donemleri/olaylar.csv"
satir, gorulen = [], set()
for o in json.load(open(sys.argv[1], encoding="utf-8"))["olay"]:
    yillar = [int(y) for y in re.findall(r"\b6[1-3]\d\b", o["yil"])]
    if o["tur"] == "K" or o["evre"] in ("once", "belirsiz") or not yillar or min(yillar) < 622 or max(yillar) - min(yillar) > 3 or "sonrası" in o["yil"]:
        continue
    for sure, bas, son, sinif, sayi, tur, ne in o["ay"]:
        if tur == "D" and (sinif == "A" or sinif == "R" and sayi >= 4) and (sure, bas, son) not in gorulen:
            gorulen.add((sure, bas, son))
            satir.append([sure, bas, son, min(yillar), max(yillar), sinif, o["id"], o["ad"], ne])
with open(HEDEF, "w", newline="", encoding="utf-8") as f:
    y = csv.writer(f, lineterminator="\n")
    y.writerow("sure bas son en_erken en_gec sinif olay_id olay_adi ne".split())
    y.writerows(sorted(satir))
print(len(satir), "ayet öbeği")
