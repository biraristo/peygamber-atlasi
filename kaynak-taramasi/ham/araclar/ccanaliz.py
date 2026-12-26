"""Bir sure yorumunun yalnız tarihleme ve durum çözümlemesi bölümlerini yazar.

Kullanım: python3 -I ccanaliz.py KLASOR 054 026 ...
"""
import re
import sys

for s in sys.argv[2:]:
    t = open(f"{sys.argv[1]}/s{s}.txt", encoding="utf-8").read()
    print("=====", t.split("\n")[0], "|", t.split("\n")[1])
    for p in re.split(r"\n(?=# \[)", t):
        if re.match(r"# \[(analysedeutung|datierung|ueberblick|aufbauinhalt)\]", p):
            print(p.strip())
