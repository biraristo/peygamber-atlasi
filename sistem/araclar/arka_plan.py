#!/usr/bin/env python3
"""Arka plan kayıtlarını (sistem/arka-plan/kayitlar/*.txt) tablolara çevirir.

Kullanım:
  python3 sistem/araclar/arka_plan.py yaz            tabloları sistem/veri/ altına yazar
  python3 sistem/araclar/arka_plan.py site <dosya>   atlas sayfasının okuduğu JSON dosyasını ve kayıtları yinelemeyen -sade.json eşini yazar
  python3 sistem/araclar/arka_plan.py kapsam         114 surenin kapsam listesini sistem/arka-plan/kapsam.md dosyasına yazar

Kayıt biçimi sistem/arka-plan/OKU.md dosyasındadır.
"""
import csv
import json
import re
import sys
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent
GIRDI = KOK / "arka-plan"
VERI = KOK / "veri"
TURLER = {"hikaye": "ortak-hikaye", "motif": "ortak-motif", "soz": "ortak-soz", "hukum": "ortak-hukum", "tarih": "tarihi-cevre"}
ALANLAR = {"O": "onceki", "K": "kuran", "=": "ortak", "#": "fark", "B": "bilinirlik", "I": "itiraz", "Y": "karsilastiran"}
SORUMLU = "arkaplan"


def eserleri_oku():
    adlar = "eser ad tur gelenek dil tarih yil_bas yil_son kuran_oncesi cc_deseni sefaria".split()
    eserler = {}
    for satir in (GIRDI / "eserler.txt").read_text(encoding="utf-8").splitlines():
        if not satir.strip() or satir.startswith("#"):
            continue
        parca = satir.split("|")
        if len(parca) != len(adlar):
            raise SystemExit(f"eserler.txt: sütun sayısı yanlış: {satir[:60]}")
        eser = dict(zip(adlar, parca))
        if eser["eser"] in eserler:
            raise SystemExit(f"eserler.txt: kimlik iki kez geçiyor: {eser['eser']}")
        eserler[eser["eser"]] = eser
    return eserler


def cc_oku():
    with open(GIRDI / "cc-metinleri.csv", encoding="utf-8", newline="") as f:
        return {s["no"]: s for s in csv.DictReader(f)}


def ayet_araliklari(metin):
    sonuc = []
    for parca in metin.split():
        m = re.fullmatch(r"(\d+):(\d+)(?:-(\d+))?", parca)
        if not m:
            raise SystemExit(f"ayet yeri okunamadı: {parca}")
        sonuc.append((int(m[1]), int(m[2]), int(m[3] or m[2])))
    return sorted(sonuc)


def kayitlari_oku():
    kayitlar = []
    for dosya in sorted((GIRDI / "kayitlar").glob("*.txt")):
        kayit = None
        for no, satir in enumerate(dosya.read_text(encoding="utf-8").splitlines(), 1):
            yer = f"{dosya.name}:{no}"
            if not satir.strip():
                continue
            if satir.startswith("@"):
                parca = satir[1:].split("|")
                if len(parca) != 6:
                    raise SystemExit(f"{yer}: başlıkta 6 bölüm olmalı")
                kimlik, peygamberler, konu, tur, guven, ayetler = parca
                kayit = {"arka_plan_id": kimlik, "peygamberler": [p for p in peygamberler.split(",") if p], "konu": konu,
                         "tur": TURLER[tur], "guven": guven, "ayetler": ayet_araliklari(ayetler), "metinler": []}
                kayitlar.append(kayit)
                continue
            kod, _, deger = satir.partition(": ")
            if kod == "W":
                yeri, _, cumle = deger.partition(" | ")
                if not cumle:
                    raise SystemExit(f"{yer}: metnin ne dediği yazılmamış")
                kayit["metinler"].append((yeri.strip(), cumle.strip()))
            elif kod in ALANLAR:
                if ALANLAR[kod] in kayit:
                    raise SystemExit(f"{yer}: {kod} iki kez yazılmış")
                kayit[ALANLAR[kod]] = deger.strip()
            else:
                raise SystemExit(f"{yer}: bilinmeyen satır türü")
    return kayitlar


def sefaria_dizini(eserler):
    """Sefaria adı ve yeri -> (eser kimliği, Türkçe yer, adres adı)."""
    adlar = {e["sefaria"]: k for k, e in eserler.items() if e["sefaria"] and not e["sefaria"].startswith("@")}
    talmud = {"Avodah Zarah": "Avoda Zara", "Shabbat": "Şabat", "Chagigah": "Hagiga", "Berakhot": "Berahot", "Taanit": "Taanit",
              "Pesachim": "Pesahim", "Kiddushin": "Kiduşin", "Bava Kamma": "Bava Kama", "Bava Batra": "Bava Batra", "Bava Metzia": "Bava Metsia",
              "Sotah": "Sota", "Megillah": "Megila", "Yevamot": "Yevamot", "Ketubot": "Ketubot", "Niddah": "Nida", "Moed Katan": "Moed Katan"}
    philon = {"On the Life of Moses": "Mûsâ'nın Hayatı", "On Abraham": "İbrâhim Üzerine", "On the Special Laws": "Özel Yasalar",
              "On the Decalogue": "On Emir Üzerine"}

    def coz(yer):
        for ad in sorted(adlar, key=len, reverse=True):
            if yer.startswith(ad + " ") or yer == ad:
                kalan = yer[len(ad):].strip()
                return ("philon", (philon.get(ad, ad) + " " + kalan).strip(), ad) if ad in philon else (adlar[ad], kalan, ad)
        m = re.match(r"Onkelos (\w+) (.+)", yer)
        if m:
            return "targum-onkelos", {"Genesis": "Tekvin", "Exodus": "Çıkış"}.get(m[1], m[1]) + " " + m[2], "Onkelos " + m[1]
        for ad, tr in philon.items():
            if yer.startswith(ad):
                return "philon", (tr + " " + yer[len(ad):].strip()).strip(), ad
        m = re.match(r"(.+?) (\d+[ab].*)", yer)
        if m:
            return "talmud-babil", talmud.get(m[1], m[1]) + " " + m[2], m[1]
        raise SystemExit(f"Sefaria yeri çözülemedi: {yer}")
    return coz


def derle():
    eserler, cc, kayitlar = eserleri_oku(), cc_oku(), kayitlari_oku()
    coz = sefaria_dizini(eserler)
    metinler, bagli = {}, []
    for no, s in cc.items():
        okuma = "asil-metinle-karsilastirildi" if s["denetim"] == "asil-metinle-tuttu" else "yayindaki-ceviri"
        metinler[f"CC-{int(no):04d}"] = {
            "eser": s["eser"], "yer": s["yer"], "okuma": okuma, "cc_no": no, "karsilastiran": s["karsilastiran"],
            "adres": f"https://corpuscoranicum.de/de/intertexts/{no}", "aciklama": s["denetim_notu"]}
    for k in kayitlar:
        for sira, (yeri, cumle) in enumerate(k["metinler"], 1):
            if re.fullmatch(r"c\d+", yeri):
                kimlik = f"CC-{int(yeri[1:]):04d}"
                if kimlik not in metinler:
                    raise SystemExit(f"{k['arka_plan_id']}: Corpus Coranicum'da {yeri} yok")
            elif yeri[:2] in ("s:", "a:"):
                eser, yer, ad = coz(yeri[2:])
                kimlik = "SF-" + re.sub(r"[^a-z0-9]+", "-", yeri[2:].lower()).strip("-")
                adres_yeri = re.sub(r"^.*?(?=\d)", "", yeri[2 + len(ad):].strip(), count=1) if ad != "Sefer HaYashar (midrash)" else ""
                metinler[kimlik] = {"eser": eser, "yer": re.sub(r"(\d)\.(?=\d)", r"\1:", yer) or "bütünü", "okuma": "asil-dilden" if yeri[0] == "a" else "ingilizce-ceviriden", "cc_no": "", "karsilastiran": "",
                                    "adres": "https://www.sefaria.org/" + (ad + (" " + adres_yeri if adres_yeri else "")).replace(" ", "_").replace("'", "%27"), "aciklama": ""}
            elif yeri.startswith("x:"):
                eser, _, yer = yeri[2:].partition(" ")
                if eser not in eserler:
                    raise SystemExit(f"{k['arka_plan_id']}: eserler.txt içinde {eser} yok")
                kimlik = "EK-" + eser + "-" + re.sub(r"[^a-z0-9]+", "-", yer.lower().translate(str.maketrans("çğıöşüâîû", "cgiosuaiu"))).strip("-")
                metinler[kimlik] = {"eser": eser, "yer": yer, "okuma": "acilmadi", "cc_no": "", "karsilastiran": "", "adres": "",
                                    "aciklama": "Metin bu çalışmada açılmadı, genel bilgiden yazıldı"}
            else:
                raise SystemExit(f"{k['arka_plan_id']}: metin yeri tanınmadı: {yeri}")
            bagli.append((k["arka_plan_id"], sira, kimlik, cumle))
    return eserler, metinler, kayitlar, bagli


def karsilastiranlar(k, metinler, bagli):
    """Kayıttaki açık ad, yoksa Corpus Coranicum'un andığı araştırmacılar."""
    adlar = []
    for kimlik in [b[2] for b in bagli if b[0] == k["arka_plan_id"]]:
        for parca in re.split(r"; (?=[A-Z])", metinler[kimlik]["karsilastiran"]):
            m = re.match(r"\W*(?:Vgl\. (?:auch )?)?([^,\"„“(]{4,60})", parca)
            ad = m[1].strip(" .?") if m else ""
            sayfa = re.search(r"S\. ?\d[\d\-–, f.]*", parca)
            if ad:
                adlar.append(ad + (f" ({sayfa[0].strip(' ,.').replace('S. ', 's. ').replace('S.', 's. ')})" if sayfa else ""))
    metin = "; ".join(dict.fromkeys(adlar))
    ek = "Corpus Coranicum: " + metin if metin else ""
    return " | ".join(p for p in (k.get("karsilastiran", ""), ek) if p)


def yaz(hedef=VERI):
    hedef.mkdir(parents=True, exist_ok=True)
    eserler, metinler, kayitlar, bagli = derle()

    def dosya(tablo, sutunlar, satirlar):
        with open(hedef / f"{tablo}.{SORUMLU}.csv", "w", encoding="utf-8", newline="") as f:
            y = csv.writer(f, lineterminator="\n")
            y.writerow(sutunlar)
            y.writerows(satirlar)
        print(f"{tablo}: {len(satirlar)}")
    dosya("onceki_eserler", "eser ad tur gelenek dil tarih yil_bas yil_son kuran_oncesi".split(),
          [[e[a] for a in "eser ad tur gelenek dil tarih yil_bas yil_son kuran_oncesi".split()] for e in eserler.values()])
    dosya("onceki_metinler", "metin_id eser yer okuma cc_no karsilastiran adres aciklama".split(),
          [[i] + [m[a] for a in "eser yer okuma cc_no karsilastiran adres aciklama".split()] for i, m in sorted(metinler.items())])
    dosya("arka_planlar", "arka_plan_id peygamberler konu tur onceki kuran ortak fark karsilastiran bilinirlik guven itiraz".split(),
          [[k["arka_plan_id"], ";".join(k["peygamberler"]), k["konu"], k["tur"], k.get("onceki", ""), k.get("kuran", ""), k.get("ortak", ""), k.get("fark", ""),
            karsilastiranlar(k, metinler, bagli), k.get("bilinirlik", ""), k["guven"], k.get("itiraz", "")] for k in kayitlar])
    dosya("arka_plan_ayetleri", "arka_plan_id sure_no ayet_bas ayet_son".split(), [[k["arka_plan_id"], *a] for k in kayitlar for a in k["ayetler"]])
    dosya("arka_plan_metinleri", "arka_plan_id sira metin_id ne".split(), bagli)


def yaz_json(hedef, veri):
    Path(hedef).write_text(json.dumps(veri, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")


def site(hedef):
    eserler, metinler, kayitlar, bagli = derle()
    ozetler = json.loads((GIRDI / "peygamber-ozetleri.json").read_text(encoding="utf-8")) if (GIRDI / "peygamber-ozetleri.json").exists() else {}
    kullanilan, parcalar = set(), []
    okuma_adi = {"asil-metinle-karsilastirildi": "asıl metinle karşılaştırıldı", "yayindaki-ceviri": "yayındaki çeviriden okundu",
                 "ingilizce-ceviriden": "İngilizce çevirisinden okundu", "asil-dilden": "asıl dilindeki metinden okundu", "acilmadi": "metin açılmadı"}
    for k in kayitlar:
        kaynak = []
        for _, _, kimlik, cumle in [b for b in bagli if b[0] == k["arka_plan_id"]]:
            m = metinler[kimlik]
            kullanilan.add(m["eser"])
            kaynak.append({"eser": m["eser"], "yer": m["yer"], "ne": cumle, "okuma": "metin" if m["okuma"] in ("asil-metinle-karsilastirildi", "asil-dilden") else ("acilmadi" if m["okuma"] == "acilmadi" else "ikincil"),
                           "okuma_notu": okuma_adi[m["okuma"]], "adres": m["adres"]})
        for sure, bas, son in k["ayetler"]:
            parcalar.append({"id": k["arka_plan_id"], "peygamber": (k["peygamberler"] or [""])[0], "peygamberler": k["peygamberler"], "sure": sure, "bas": bas, "son": son,
                             "konu": k["konu"], "tur": k["tur"], "onceki": k.get("onceki", ""), "kaynak": kaynak, "kuran": k.get("kuran", ""), "ortak": k.get("ortak", ""),
                             "fark": k.get("fark", ""), "karsilastiran": karsilastiranlar(k, metinler, bagli) or "Karşılaştıran araştırmacı bu çalışmada belirlenmedi.", "bilinirlik": k.get("bilinirlik", ""),
                             "bilinirlik_notu": "" if k.get("bilinirlik") else "Mekke ya da Medine'de bilindiğini gösteren özel bir kanıt bulunamadı.",
                             "guven": k["guven"], "itiraz": k.get("itiraz", "")})
    cikti = {"not": "Benzerlik, 'oradan alındı' demek değildir. Kur'an'dan sonra yazılan ya da tarihi tartışmalı metinler kuran_oncesi alanında işaretlidir.",
             "eserler": {i: {a: eserler[i][a] for a in "ad tur gelenek dil tarih kuran_oncesi".split()} for i in eserler if i in kullanilan},
             "peygamberler": ozetler, "kissalar": sorted(parcalar, key=lambda p: (p["sure"], p["bas"], p["id"]))}
    for i, e in cikti["eserler"].items():
        e["adres"] = "https://www.sefaria.org/" + eserler[i]["sefaria"].replace(" ", "_") if eserler[i]["sefaria"] and eserler[i]["sefaria"][0] != "@" else ""
    yaz_json(hedef, cikti)
    # Aynı içerik, her kayıt bir kez: sayfa hızlı açılsın isteniyorsa bu dosya kullanılır.
    kayit_alanlari = {p["id"]: {a: d for a, d in p.items() if a not in ("id", "sure", "bas", "son")} for p in cikti["kissalar"]}
    sade = {**{a: d for a, d in cikti.items() if a != "kissalar"}, "kayitlar": kayit_alanlari,
            "yerler": [[p["sure"], p["bas"], p["son"], p["id"]] for p in cikti["kissalar"]]}
    yaz_json(Path(hedef).with_name(Path(hedef).stem + "-sade.json"), sade)
    print(f"{hedef}: {len(kayitlar)} kayıt, {len(parcalar)} ayet yeri, {len(kullanilan)} eser")


def aralik_yaz(ayetler):
    """1,2,3,7 -> 1-3, 7"""
    parcalar = []
    for a in sorted(ayetler):
        if parcalar and parcalar[-1][1] == a - 1:
            parcalar[-1][1] = a
        else:
            parcalar.append([a, a])
    return ", ".join(str(b) if b == s else f"{b}-{s}" for b, s in parcalar)


def kapsam():
    _, metinler, kayitlar, bagli = derle()
    with open(VERI / "sureler.sistem.csv", encoding="utf-8", newline="") as f:
        sureler = list(csv.DictReader(f))
    with open(GIRDI / "yalniz-sozcuk.csv", encoding="utf-8", newline="") as f:
        sozcukler = list(csv.DictReader(f))
    bagli_cc = {metinler[b[2]]["cc_no"] for b in bagli}
    ayrilan = {s["no"] for s in sozcukler}
    if ayrilan & bagli_cc:
        raise SystemExit(f"hem kayıtta hem yalnız sözcük listesinde: {sorted(ayrilan & bagli_cc)}")
    unutulan = {m["cc_no"] for m in metinler.values() if m["cc_no"]} - bagli_cc - ayrilan
    if unutulan:
        raise SystemExit(f"ne kayda bağlı ne listede: {sorted(unutulan)}")
    ayetler, kayit_sayisi = {}, {}
    for k in kayitlar:
        for sure, bas, son in k["ayetler"]:
            ayetler.setdefault(sure, set()).update(range(bas, son + 1))
            kayit_sayisi.setdefault(sure, set()).add(k["arka_plan_id"])
    toplam = sum(int(s["ayet_sayisi"]) for s in sureler)
    dolu = sum(len(a) for a in ayetler.values())
    cikti = ["# Arka plan kapsamı", "", "Bu dosya `arka_plan.py kapsam` ile üretilir, elle değiştirilmez.", "",
             f"{len(kayitlar)} kayıt, {toplam} ayetin {dolu} tanesine bağlı. Bağlı olmayan ayet için \"arka planı yok\" denemez; taramada görülmedi.", "",
             "Taranan yerler: Corpus Coranicum'un 713 karşılaştırma metninin hepsi ve bunlara ek olarak bakılan kaynaklar. Kur'an ayet ayet bütün eski metinlerle karşılaştırılmadı.", "",
             "| Sure | Kayıt | Bağlı ayet | Taramada görülmeyen ayetler |", "|---|---|---|---|"]
    for s in sureler:
        no, n = int(s["sure_no"]), int(s["ayet_sayisi"])
        var = ayetler.get(no, set())
        cikti.append(f"| {no}. {s['ad']} | {len(kayit_sayisi.get(no, ()))} | {len(var)}/{n} | {aralik_yaz(set(range(1, n + 1)) - var) or 'yok'} |")
    cikti += ["", "## Kayda bağlanmayan metinler", "", "Bu metinlerde yalnız bir sözcük ya da söz biçimi ortak. Ortak hikâye ya da düşünce göstermedikleri için kayda bağlanmadılar.", "",
              "| Corpus Coranicum | Sözcük | Neden |", "|---|---|---|"]
    cikti += [f"| [{s['no']}](https://corpuscoranicum.de/de/intertexts/{s['no']}) | {s['sozcuk']} | {s['neden']} |" for s in sozcukler]
    (GIRDI / "kapsam.md").write_text("\n".join(cikti) + "\n", encoding="utf-8")
    print(f"kapsam.md: {dolu}/{toplam} ayet, kaydı olmayan sure: {[s['ad'] for s in sureler if int(s['sure_no']) not in ayetler]}")


if __name__ == "__main__":
    if len(sys.argv) == 2 and sys.argv[1] == "yaz":
        yaz()
    elif len(sys.argv) == 2 and sys.argv[1] == "kapsam":
        kapsam()
    elif len(sys.argv) == 3 and sys.argv[1] == "site":
        site(sys.argv[2])
    else:
        raise SystemExit(__doc__)
