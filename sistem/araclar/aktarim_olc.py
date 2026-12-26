#!/usr/bin/env python3
"""Tefsirlerin birbirinden ne kadar metin aktardığını ölçer.

Kullanım: python3 aktarim_olc.py TEFSIR_KLASORU KURAN_JSON [SURE_NO ...]

TEFSIR_KLASORU içinde KITAP-SURE.json dosyaları beklenir (spa5k/tafsir_api biçimi).
KURAN_JSON, [{id, verses:[{id, text}]}] biçiminde Kur'an metnidir.

Yöntem: Metin harekesizleştirilir, art arda altı kelimelik dizilere bölünür. Kur'an metninde
geçen diziler atılır, çünkü ayet alıntısı aktarım değildir. Geriye kalan dizilerden kaçının daha
eski bir eserde de bulunduğuna bakılır.

  ortak : sonraki eserin dizilerinden önceki eserde de bulunanların oranı
  ozgul : bunlardan, daha eski öteki kitapların hiçbirinde bulunmayanların oranı.
          Yüksekse aktarım büyük olasılıkla doğrudan, düşükse ortak bir kaynaktan olabilir.

Bu ölçü yalnız harfi harfine aktarımı yakalar. Görüşü başka sözle aktarma yakalanmaz, bu yüzden
düşük sonuç bağımsızlık kanıtı değildir.
"""
import json
import re
import sys
from pathlib import Path

DIZI = 6
VEFAT = {  # miladî vefat yılı; aktarım yönünü belirler
    "ar-tafsir-al-tabari": 923, "al-kashshaf-al-zamakhshari": 1144, "al-muharrar-al-wajiz-ibn-atiyyah": 1147,
    "tafsir-al-razi": 1210, "ar-tafseer-al-qurtubi": 1273, "nazam-al-durar-al-biqa-i": 1480,
    "al-durr-al-manthur": 1505, "tafsir-abi-al-su-ood": 1574, "fath-al-qadir-al-shawkani": 1834,
    "tafsir-al-alusi": 1854, "ar-tafseer-tahrir-al-tanwir": 1973,
}


def kelimeler(metin):
    metin = re.sub(r"<[^>]+>|\[\[.*?\]\]", " ", metin)
    metin = metin.replace("ٱ", "ا").replace("ٰ", "")
    metin = re.sub(r"[\u0610-\u061a\u064b-\u065f\u06d6-\u06ed\u0640]", "", metin)
    metin = re.sub("[أإآ]", "ا", metin).replace("ى", "ي").replace("ة", "ه").replace("ؤ", "و").replace("ئ", "ي")
    # Kur'an yazımı ile bugünkü yazım arasındaki elif farkı ayet alıntılarının süzülmesini bozar; elif sayılmaz.
    return [k for k in re.findall(r"[\u0621-\u064a]+", metin.replace("ا", "").replace("ء", "")) if k]


def diziler(metin):
    k = kelimeler(metin)
    return {" ".join(k[i:i + DIZI]) for i in range(len(k) - DIZI + 1)}


def sure_metni(yol):
    veri = json.loads(yol.read_text(encoding="utf-8"))
    kayitlar = veri if isinstance(veri, list) else veri.get("ayahs", [])
    # Bir ayet grubunun tefsiri gruptaki her ayette yinelenir; bir kez alınır.
    return "\n".join(dict.fromkeys(k["text"] for k in kayitlar))


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    klasor, sureler = Path(sys.argv[1]), sys.argv[3:]
    kuran = set()
    for s in json.loads(Path(sys.argv[2]).read_text(encoding="utf-8")):
        kuran |= diziler(" ".join(v["text"] for v in s["verses"]))
    kitaplar = {}
    for yol in sorted(klasor.glob("*.json")):
        kitap, sure = yol.stem.rsplit("-", 1)
        if kitap in VEFAT and (not sureler or sure in sureler):
            kitaplar.setdefault(kitap, set()).update((sure, d) for d in diziler(sure_metni(yol)) - kuran)
    sirali = sorted(kitaplar, key=VEFAT.get)
    print("alan,veren,alan_dizi_sayisi,ortak_yuzde,ozgul_yuzde")
    for i, alan in enumerate(sirali):
        for veren in sirali[:i]:
            ortak = kitaplar[alan] & kitaplar[veren]
            digerleri = set().union(*(kitaplar[k] for k in sirali[:i] if k != veren))
            print(f"{alan},{veren},{len(kitaplar[alan])},{100 * len(ortak) / len(kitaplar[alan]):.1f},{100 * len(ortak - digerleri) / len(kitaplar[alan]):.1f}")


if __name__ == "__main__":
    main()
