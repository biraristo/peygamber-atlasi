"""114 surenin yaklaşık iniş dönemini tek dosyada toplar.

  python3 devam/sistem-betikler/sure_donemleri.py [KUR'AN_JSON]   -> devam/sure-donemleri/sureler.json

Sıra ve uyum sina.py'nin soy oylarından, yıllar tarihler tablosundan gelir. Elle yazılan iki dosya:
bolumler.txt (surenin geri kalanından ayrı indiği söylenen ayetler) ve sure-notlari.txt.
olaylar.csv, siyer atlasından alınan tarihli ayetlerdir (olay_aktar ile yenilenir).
KUR'AN_JSON verilirse bolumler.txt'teki ilk sözler, yazılan ayetlerde aranır.
"""
import csv
import json
import re
import statistics
import sys
from collections import Counter
from pathlib import Path

KOK = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(KOK / "sistem/araclar"))
import sina  # noqa: E402

VERI = KOK / "devam/sure-donemleri"
SOYLAR = {"rivayet-iskeleti": "Rivayet listeleri", "noldeke": "Nöldeke çizgisi", "muir": "Muir",
          "ayet-uzunlugu": "Ayet uzunluğu ölçümü", "muhammed-ali": "Muhammad Ali"}
EVRELER = [("mekke-ilk", "Mekke'nin ilk yılları", "yaklaşık 610-614"), ("mekke-orta", "Mekke'nin orta yılları", "yaklaşık 614-619"),
           ("mekke-son", "Mekke'nin son yılları", "yaklaşık 620-622"),
           ("medine-ilk", "Medine'nin ilk yılları", "622-627"), ("medine-son", "Medine'nin son yılları", "627-632")]
EVRE_ADI = {k: a for k, a, _ in EVRELER}
EVREYE = {k: a[:-1] + "ına" for k, a in EVRE_ADI.items()}
MEKKE_SINIR = (0.35, 0.62)
# Her soyun listesinde Mekke surelerinin bittiği yer (Nöldeke 90, Muir 93, ötekiler 86 sure). Ayet uzunluğu ölçümü yer adı vermez, rivayetin sınırı kullanıldı.
MEDINE = {"noldeke": 90 / 114, "muir": 93 / 114}
MEDINE_OLAGAN = 86 / 114
ZAYIF_ITIRAZ = {4, 10, 25, 36, 38, 47, 49, 57, 67}  # yer itirazı güveni düşürmeyecek kadar zayıf
OLAYLA_TARIHLI = {8, 9, 24, 33, 48, 59, 63}  # sure adı ya da ayrıntısıyla yılı bilinen bir olayı anlatıyor


def satirlar(ad):
    return [s.split("|") for s in (VERI / ad).read_text(encoding="utf-8").splitlines() if s and s[0] != "#"]


def sadelestir(s):
    s = re.sub(r"[^\u0621-\u064A\u0671]", "", s).replace("ة", "ه")
    return re.sub("[ـءأإآائؤٱىيو]", "", s)


def ilk_sozleri_denetle(bolumler, yol):
    ayet = {(s["id"], a["id"]): sadelestir(a["text"]) for s in json.load(open(yol, encoding="utf-8")) for a in s["verses"]}
    kotu = []
    for no, bas, son, soz, *_ in bolumler:
        no, bas, son = int(no), int(bas), int(son)
        if (no, son) not in ayet:
            kotu.append((no, bas, son, "ayet yok"))
        elif soz and sadelestir(soz) not in "".join(ayet[no, a] for a in range(bas, min(son, bas + 1) + 1)) and sadelestir(soz) not in ayet[no, son]:
            kotu.append((no, bas, son, soz))
    return kotu


def soy_evresi(soy, konum, yer, medine_siniri):
    """Bir soyun sureyi koyduğu evre. Mekkî surede soylar yerde birleşir, yalnız evre ayrılır."""
    if yer != "mekki":
        yer = "medeni" if konum > MEDINE.get(soy, MEDINE_OLAGAN) else "mekki"
    return evre(konum, yer, medine_siniri)


def evre(konum, yer, medine_siniri):
    if yer == "medeni":
        return "medine-ilk" if konum <= medine_siniri else "medine-son"
    return "mekke-ilk" if konum <= MEKKE_SINIR[0] else "mekke-orta" if konum <= MEKKE_SINIR[1] else "mekke-son"


def ana_tarih(no, yer, birimler, tarihler):
    """Bütün surenin kilitli tarihi; sure bölünmüşse yalnız Mekke ya da Medine aralığı."""
    for b in birimler:
        if int(b["sure_no"]) == no and b["bolunme"] == "butun-sure":
            t = next((t for t in tarihler if t["birim_id"] == b["birim_id"] and t["durum"] == "esas"), None)
            if t:
                return [int(t["en_erken"]), int(t["en_gec"])]
    return {"mekki": [610, 622], "medeni": [622, 632], "tartismali": [610, 632]}[yer]


def main():
    veri = sina.Veri()
    s = sina.Sirala(veri)
    bolumler, notlar = satirlar("bolumler.txt"), satirlar("sure-notlari.txt")
    if len(sys.argv) > 1:
        kotu = ilk_sozleri_denetle(bolumler, sys.argv[1])
        if kotu:
            sys.exit("Ayette bulunmayan ilk sözler:\n" + "\n".join(map(str, kotu)))
    olaylar = list(csv.DictReader(open(VERI / "olaylar.csv", encoding="utf-8")))
    yer_notu = {int(n[1]): n[2] for n in notlar if n[0] == "y"}
    tutamak = {int(n[1]): n[-1] for n in notlar if n[0] == "t"}
    konumlar = {n: s.soy_konumlari(n) for n in range(1, 115)}
    orta = {n: statistics.median(k.values()) for n, k in konumlar.items()}
    dizi = sorted(orta, key=lambda n: (orta[n], statistics.mean(konumlar[n].values()), n))
    medine_siniri = orta[24]  # Nûr 627'deki olayı anlatır; ondan sonra gelenler son yıllardır
    kayit = []
    for sure in veri["sureler"]:
        no, yer, k = int(sure["sure_no"]), sure["yer"], konumlar[int(sure["sure_no"])]
        fark = max(k.values()) - min(k.values())
        uyum = "uyumlu" if fark <= sina.UYUMLU else "kismen" if fark <= sina.KISMEN else "ayrisik"
        soy_evre = {x: soy_evresi(x, v, yer, medine_siniri) for x, v in k.items()}
        medine_diyen = sum(e.startswith("medine") for e in soy_evre.values())
        govde = yer if yer != "tartismali" else "medeni" if medine_diyen * 2 > len(k) else "mekki"
        ev = evre(orta[no], govde, medine_siniri)
        # Medine'de ilk ve son ayrımı sınıra çok yakın düştüğü için yalnız Mekke/Medine karşılaştırılır.
        ayni = [x for x, e in soy_evre.items() if (e == ev if ev.startswith("mekke") else e.startswith("medine"))]
        yil = ana_tarih(no, yer, veri["nuzul_birimleri"], veri["tarihler"])
        if yer == "tartismali":
            guven = "dusuk"
        elif no in OLAYLA_TARIHLI or (ev.startswith("mekke") and uyum == "uyumlu" and len(ayni) == len(k)):
            guven = "yuksek"
        elif len(ayni) / len(k) >= 0.6 and "rivayet-iskeleti" in ayni:
            guven = "orta"
        else:
            guven = "dusuk"
        if guven == "yuksek" and no in yer_notu and no not in ZAYIF_ITIRAZ:
            guven = "orta"
        bolge = EVREYE[ev] if ev.startswith("mekke") else "Medine'ye"
        dayanak = f"{len(k)} çizgiden {len(ayni)} tanesi sureyi {bolge} koyuyor."
        dayanak += f" {tutamak[no]}" if no in tutamak else ""
        sira = {x: max(1, min(114, round(v * 114 + 0.5))) for x, v in k.items()}
        ayrilik = [yer_notu[no]] if no in yer_notu else []
        if uyum != "uyumlu":
            alt, ust = min(k, key=k.get), max(k, key=k.get)
            alt, ust = (f"{SOYLAR[x]} {EVREYE[soy_evre[x]] if x == 'muhammed-ali' else f'{sira[x]}. sıraya'} koyar" for x in (alt, ust))
            ayrilik.append(f"En erken yer: {alt}. En geç yer: {ust}.")
        parca = []
        for _, bas, son, _, by, y1, y2, ne, da, gu, it in (b for b in bolumler if int(b[0]) == no):
            parca.append(dict(bas=int(bas), son=int(son), ne=ne, yil=[int(y1), int(y2)], yer=by, dayanak=da, guven=gu, itiraz=it, tur="ayri", olay=""))
        for o in (o for o in olaylar if int(o["sure"]) == no):
            bas, son = int(o["bas"]), int(o["son"])
            if any(p["bas"] <= son and p["son"] >= bas and p["son"] - p["bas"] < 60 for p in parca if p["tur"] == "ayri"):
                continue
            parca.append(dict(bas=bas, son=son, ne=f"{o['olay_adi']}: {o['ne']}", yil=[int(o["en_erken"]), int(o["en_gec"])], yer="Medine", dayanak="Ayet olayı kendisi anlatır" if o["sinif"] == "A" else "İniş sebebi rivayeti",
                              guven="yuksek" if o["sinif"] == "A" else "orta", itiraz="", tur="olay", olay=o["olay_id"]))
        parca.sort(key=lambda p: (p["bas"], p["son"]))
        sirali = [v for x, v in sira.items() if x != "muhammed-ali"]
        kayit.append(dict(no=no, ad=sure["ad"], ayet=int(sure["ayet_sayisi"]), yer={"mekki": "Mekke", "medeni": "Medine", "tartismali": "tartışmalı"}[yer], evre=ev,
                          sira=dizi.index(no) + 1, yil=yil, sira_araligi=[min(sirali), max(sirali)],
                          soylar=[dict(ad=SOYLAR[x], sira=None if x == "muhammed-ali" else sira[x],
                                       evre=soy_evre[x]) for x, _ in sorted(k.items(), key=lambda z: list(SOYLAR).index(z[0]))],
                          uyum=uyum, guven=guven, dayanak=dayanak, ayrilik=" ".join(ayrilik), bolumler=parca))
    assert len(kayit) == 114 and sorted(r["sira"] for r in kayit) == list(range(1, 115))
    for r in kayit:
        for p in r["bolumler"]:
            assert 1 <= p["bas"] <= p["son"] <= r["ayet"] and p["yil"][0] <= p["yil"][1], (r["ad"], p)
    aciklama = ("Sıra, beş sıralama çizgisinin ortancasıdır; kesin iniş sırası değildir. Her çizginin tek oyu vardır, ama Nöldeke, Muir ve ayet uzunluğu ölçümü birbirinden tam bağımsız değildir: üçü de kısa ayetli sureyi eski sayar. Mekke surelerinin yılı bilinmiyor: "
                "“yil” alanı yalnız mümkün olan en geniş aralıktır, ilk, orta ve son ayrımı sıralamadan çıkar ve evrelere yazılan yıllar Muhammad Ali ile Doğrul'un bölümlemesinden alınmış kaba sınırlardır. "
                "“bolumler” içinde tur=ayri, surenin geri kalanından ayrı indiği söylenen ayetlerdir; tur=olay, yılı bilinen bir olaya bağlı ayetlerdir. Bölümlerde yer=Medine, hicretten sonrası demektir. "
                "Muhammad Ali yalnız dönem verir, sıra vermez.")
    cikti = dict(aciklama=aciklama, evreler=[dict(id=k, ad=a, yil=y) for k, a, y in EVRELER], sureler=kayit)
    with open(VERI / "sureler.json", "w", encoding="utf-8") as f:
        json.dump(cikti, f, ensure_ascii=False, indent=1)
    print("evre", Counter(r["evre"] for r in kayit))
    print("uyum", Counter(r["uyum"] for r in kayit), "güven", Counter(r["guven"] for r in kayit))
    print("bölüm", Counter((p["tur"], p["guven"]) for r in kayit for p in r["bolumler"]), "bölümü olan sure", sum(bool(r["bolumler"]) for r in kayit))


if __name__ == "__main__":
    main()
