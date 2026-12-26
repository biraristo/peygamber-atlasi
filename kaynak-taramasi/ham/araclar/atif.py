"""kaynakca.tsv içindeki konu ile ilgili eserleri kümeler ve kaç metinde geçtiğini sayar.

Kullanım: python3 -I atif.py kaynakca.tsv
Çıktı: metin sayısı, örnek künye, geçtiği metinler
"""
import collections
import re
import sys
import unicodedata

KONU = re.compile(
    r"k[ıi]ssa|kasas|qi[sş][sş]a|n[uü]z[uüû]l|tarihlendir|kronoloj|mekk[iîı]|meden[iîı]|tertib|s[iî]ret|siyer|s[ıi]ra |asr[- ]?ı?[’']?n|peygamber|prophet|narrativ|punish|chronolog|stor(?:y|ies)|sura|koran|qur.?.?an|halefullah|derveze|c[aâ]bir[iî]|tarihsel|ba[ğg]lam",
    re.I,
)
DUR = set("bir ve ile kur kuran kurani kerim kerimin ilmi hz the of and in an on der die des la le et bi fi el al ila min an baskı yayınları istanbul ankara".split())


def sade(s):
    s = unicodedata.normalize("NFKD", s.lower().replace("ı", "i").replace("ğ", "g").replace("ş", "s").replace("ç", "c"))
    return "".join(c for c in s if not unicodedata.combining(c))


def anahtar(m):
    kelime = [k for k in re.findall(r"[a-z]{3,}", sade(m)) if k not in DUR]
    return kelime


kumeler = []
for satir in open(sys.argv[1], encoding="utf-8"):
    ad, madde = satir.rstrip("\n").split("\t", 1)
    if not KONU.search(madde):
        continue
    k = anahtar(madde)
    if len(k) < 3:
        continue
    soyad, govde = k[0], set(k[:9])
    for kume in kumeler:
        ortak = govde & kume["govde"]
        if (soyad in kume["govde"] or kume["soyad"] in govde) and len(ortak) >= 0.6 * min(len(govde), len(kume["govde"])) and len(ortak) >= 3:
            kume["metin"].add(ad)
            kume["madde"].append(madde)
            break
    else:
        kumeler.append({"soyad": soyad, "govde": govde, "metin": {ad}, "madde": [madde]})
kumeler.sort(key=lambda x: (-len(x["metin"]), x["soyad"]))
print(len(kumeler), "küme")
for x in kumeler:
    ornek = min(x["madde"], key=lambda m: abs(len(m) - 130))
    print(len(x["metin"]), "|", ornek[:210], "|", ",".join(sorted(x["metin"]))[:110])
