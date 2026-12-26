"""Metin dosyasının belirli sayfalarını tek satır hâlinde yazar: python3 -I sf.py DOSYA ILK SON (PDF sayfası, 1'den başlar)"""
import re
import sys

sayfalar = open(sys.argv[1], encoding="utf-8", errors="replace").read().split("\f")
for i in range(int(sys.argv[2]) - 1, min(int(sys.argv[3]), len(sayfalar))):
    print(f"[{i + 1}]", re.sub(r"\s+", " ", sayfalar[i]).strip())
