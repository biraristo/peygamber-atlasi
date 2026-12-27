#!/usr/bin/env python3
"""
Peygamber Atlası v2 — Birleşik Bilgi Grafiği Derleyicisi (Aşama 8, 9, 10, 11)

Füzyon kaynakları:
  1. atlas-yeni/veri/*.json(l)      (temiz 523–632 kronoloji, 114 sure, 27 birincil eski kaynak, 29 akademik, 126 bağ)
  2. sistem/veri/*.csv              (56 siyer olayı, 439 pasaj, 60 nüzul sıralaması, 3.696 tanık, 208 eser, 1.119 eski metin)
  3. devam/isler/olaylar.md         (668 ince taneli kronolojik olay)
  4. atlas-yeni/v2/eski_yama.jsonl  (varsa: acilmadi kapanış yamaları ve tarihleme düzeltmeleri)

Çıktılar (atlas-yeni/birlesik/):
  - olay_agaci.json         (3 katmanlı birleşik olay omurgası)
  - sure_matrisi.json       (60 sıralamalı dinamik sure kronoloji matrisi)
  - peygamber_evrimi.json   (32 peygamberin dönemlere göre vahiy-siyer-motif evrim matrisi)
  - eski_kaynak_birlesik.json (birleşik eski eser & metin kataloğu + doğrulama durumu)
  - ozet_graf.json          (arayüz için kompakt genel graf özeti)
  - atlas.sqlite            (ilişkisel + FTS5 tam metin aramalı veritabanı)
"""

import csv
import json
import re
import sqlite3
import statistics
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
YENI = ROOT / "atlas-yeni" / "veri"
V2 = ROOT / "atlas-yeni" / "v2"
SISTEM = ROOT / "sistem" / "veri"
OLAYLAR_MD = ROOT / "devam" / "isler" / "olaylar.md"
OUT = ROOT / "atlas-yeni" / "birlesik"

# sistem/veri/siyer_olaylari.sistem.csv -> atlas-yeni/veri/olaylar.jsonl eşleştirme haritası
SIYER_TO_CORE = {
    "O-ilk-vahiy": "O-610-ilk-vahiy",
    "O-acik-davet": "O-613-acik-davet-safa",
    "O-habes-1": "O-615-616-habesistan-necas",
    "O-habes-2": "O-615-616-habesistan-necas",
    "O-hamza": "O-616-hamza-omer",
    "O-omer": "O-616-hamza-omer",
    "O-boykot": "O-616-619-boykot",
    "O-huzun-yili": "O-619-huzun-yili",
    "O-taif": "O-619-620-taif-nahle",
    "O-nahle": "O-619-620-taif-nahle",
    "O-isra": "O-620-621-isra-mirac",
    "O-yesrib-sorusu": "O-619-622-kureys-sorulari-kehf",
    "O-akabe": "O-621-622-akabe",
    "O-hicret": "O-622-hicret",
    "O-kible": "O-624-kible",
    "O-bedir": "O-624-bedir",
    "O-uhud": "O-625-uhud",
    "O-nadir-girisimi": "O-625-uhud",
    "O-hendek": "O-627-hendek",
    "O-hudeybiye": "O-628-hudeybiye",
    "O-hayber": "O-628-hayber-mektuplar",
    "O-fetih": "O-630-mekke-fethi",
    "O-tebuk": "O-630-huneyn-tebuk",
    "O-necran": "O-631-necran-heyeti",
    "O-veda": "O-632-veda-hacci",
    "O-vefat": "O-632-vefat",
    "O-bilal-azat": "O-613-617-iskence-yoksullar",
    "O-yoksullari-kovma": "O-613-617-iskence-yoksullar",
}


def load_jsonl(path: Path):
    if not path.exists():
        return []
    return [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]


def load_csv(path: Path):
    with path.open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def infer_donem_from_years(y1_str: str, y2_str: str) -> str:
    try:
        y1 = float(y1_str)
    except Exception:
        return "D7-donemsiz"
    try:
        y2 = float(y2_str)
    except Exception:
        y2 = y1
    mid = (y1 + y2) / 2.0
    if y2 - y1 >= 15:
        return "D7-donemsiz"
    if mid < 570:
        return "D0-eski-arka-plan"
    if mid < 610:
        return "D1-mekke-oncesi"
    if mid < 613:
        return "D2-erken-mekke"
    if mid < 619:
        return "D3-orta-mekke"
    if mid < 622:
        return "D4-gec-mekke"
    if mid < 627.5:
        return "D5-medine-kurulus"
    return "D6-medine-olgunluk"


def infer_donem_from_md_date(date_text: str) -> str:
    t = date_text.lower()
    if any(k in t for k in ["yüzyıl önce", "kuşak önce", "doğumundan önce", "523", "569", "570", "571", "fil"]):
        if any(k in t for k in ["569", "570", "571", "doğum"]):
            return "D1-mekke-oncesi"
        return "D0-eski-arka-plan"
    if any(k in t for k in ["yaşında", "yaşlarında", "çocukluk", "gençliği", "doğduğu", "süt"]):
        return "D1-mekke-oncesi"
    years = [int(m) for m in re.findall(r"\b(5\d\d|6\d\d)\b", t)]
    if years:
        y = years[0]
        if y < 570:
            return "D0-eski-arka-plan"
        if y < 610:
            return "D1-mekke-oncesi"
        if y < 613:
            return "D2-erken-mekke"
        if y < 619:
            return "D3-orta-mekke"
        if y < 622:
            return "D4-gec-mekke"
        if y < 628:
            return "D5-medine-kurulus"
        return "D6-medine-olgunluk"
    return "D7-donemsiz"


def build_event_tree(y_donemler, y_olaylar, s_siyer):
    # Olayı yazan kişinin verdiği site kimliği, serbest tarih tahmininden önceliklidir.
    site_kayitlari = {}
    for olay in y_olaylar:
        slug = olay.get("site_kimligi")
        if not slug or slug == "yeni":
            continue
        if slug in site_kayitlari:
            raise ValueError(f"Tekrarlanan site kimliği: {slug}")
        site_kayitlari[slug] = olay
    # Parse devam/isler/olaylar.md
    md_events = []
    for idx, line in enumerate(OLAYLAR_MD.read_text(encoding="utf-8").splitlines(), 1):
        s = line.strip()
        if not s.startswith("- "):
            continue
        parts = [p.strip() for p in s[2:].split("|")]
        if len(parts) < 4:
            continue
        slug, ad, tarih, yer = parts[0], parts[1], parts[2], parts[3]
        ana = site_kayitlari.get(slug)
        md_events.append({
            "id": f"MD-{slug}",
            "slug": slug,
            "ad": ad,
            "tarih": tarih,
            "yer": yer,
            "donem_id": ana["donem_id"] if ana else infer_donem_from_md_date(tarih),
            **({"ust_olay_id": ana["id"]} if ana else {}),
            "kaynak_katman": "site_olaylar_md",
        })

    eksik = set(site_kayitlari) - {e["slug"] for e in md_events}
    if eksik:
        raise ValueError(f"Site listesinde olmayan kimlikler: {sorted(eksik)}")

    # Attach sistem siyer_olaylari
    sistem_nodes = []
    for r in s_siyer:
        parent_core = SIYER_TO_CORE.get(r["olay_id"])
        donem_id = None
        if parent_core:
            for co in y_olaylar:
                if co["id"] == parent_core:
                    donem_id = co["donem_id"]
                    break
        if not donem_id:
            donem_id = infer_donem_from_years(r["en_erken"], r["en_gec"])
        sistem_nodes.append({
            "id": r["olay_id"],
            "ust_olay_id": parent_core,
            "donem_id": donem_id,
            "ad": r["ad"],
            "en_erken": r["en_erken"],
            "en_gec": r["en_gec"],
            "guven": r["guven"],
            "anlatim": r["anlatim"],
            "kaynaklar": r["kaynaklar"],
            "kaynak_katman": "sistem_siyer_csv",
        })

    # Build period-grouped hierarchy
    donem_map = {d["id"]: {**d, "ana_olaylar": [], "sistem_mikro_olaylar": [], "site_olay_sayisi": 0} for d in y_donemler}
    core_by_id = {}
    for co in y_olaylar:
        node = {**co, "eslesen_sistem_olaylari": []}
        core_by_id[co["id"]] = node
        donem_map[co["donem_id"]]["ana_olaylar"].append(node)

    for sn in sistem_nodes:
        if sn["ust_olay_id"] and sn["ust_olay_id"] in core_by_id:
            core_by_id[sn["ust_olay_id"]]["eslesen_sistem_olaylari"].append(sn["id"])
        else:
            donem_map[sn["donem_id"]]["sistem_mikro_olaylar"].append(sn["id"])

    for me in md_events:
        donem_map[me["donem_id"]]["site_olay_sayisi"] += 1

    return {
        "ozet": {
            "donem_sayisi": len(y_donemler),
            "ana_olay_sayisi": len(y_olaylar),
            "sistem_olay_sayisi": len(sistem_nodes),
            "eslesen_sistem_olayi": sum(1 for s in sistem_nodes if s["ust_olay_id"]),
            "bagimsiz_mikro_olay": sum(1 for s in sistem_nodes if not s["ust_olay_id"]),
            "site_olay_sayisi": len(md_events),
        },
        "donemler": list(donem_map.values()),
        "sistem_olaylari": sistem_nodes,
        "site_olaylari": md_events,
    }


def build_surah_matrix(y_sureler, s_siralamalar, s_sira_degerleri):
    by_sure_ranks = defaultdict(list)
    by_sure_donem = defaultdict(Counter)
    # Birbirinden türeyen listeler tek oy, mushaf tertipleri oysuz.
    soylar = {s["siralama_id"]: s["soy"] for s in s_siralamalar if s["tur"] != "mushaf-tertibi"}
    by_sure_soy = defaultdict(lambda: defaultdict(Counter))
    for r in s_sira_degerleri:
        if r["ayet_bas"] or r["ayet_son"]:
            # Sure düzeyindeki sıralamaları ana istatistikte tut
            continue
        sno = int(r["sure_no"])
        try:
            by_sure_ranks[sno].append(int(r["sira"]))
        except Exception:
            pass
        d = (r["donem"] or "").strip().lower()
        if "mekk" in d:
            by_sure_donem[sno]["mekki"] += 1
            if r["siralama_id"] in soylar:
                by_sure_soy[sno][soylar[r["siralama_id"]]]["mekki"] += 1
        elif "med" in d:
            by_sure_donem[sno]["medeni"] += 1
            if r["siralama_id"] in soylar:
                by_sure_soy[sno][soylar[r["siralama_id"]]]["medeni"] += 1
        elif d:
            by_sure_donem[sno]["diger"] += 1

    matrix = []
    for s in y_sureler:
        sno = s["sure_no"]
        ranks = by_sure_ranks.get(sno, [])
        d_cnt = by_sure_donem.get(sno, Counter())
        oylar = by_sure_soy.get(sno, {}).values()
        mekki_soy = sum(o["mekki"] > o["medeni"] for o in oylar)
        medeni_soy = sum(o["medeni"] > o["mekki"] for o in oylar)
        total_d = mekki_soy + medeni_soy
        mekki_oran = round(mekki_soy / total_d, 3) if total_d else None
        matrix.append({
            **s,
            "siralama_gozlem_sayisi": len(ranks),
            "en_erken_sira": min(ranks) if ranks else None,
            "medyan_sira": round(statistics.median(ranks), 1) if ranks else None,
            "en_gec_sira": max(ranks) if ranks else None,
            "sira_yayilimi": (max(ranks) - min(ranks)) if ranks else None,
            "mekki_oy": d_cnt["mekki"],
            "medeni_oy": d_cnt["medeni"],
            "mekki_soy": mekki_soy,
            "medeni_soy": medeni_soy,
            "mekki_uzlasma_orani": mekki_oran,
            "yuksek_tartismali": (mekki_oran is not None and 0.15 < mekki_oran < 0.85),
        })

    return {
        "toplam_siralama_sistemi": len(s_siralamalar),
        "toplam_sira_degeri": len(s_sira_degerleri),
        "yuksek_tartismali_sureler": [m["sure_no"] for m in matrix if m["yuksek_tartismali"]],
        "sureler": matrix,
    }


def build_prophet_evolution(y_sureler, s_peygamberler, s_pasajlar, s_baglar, s_donem_resmi, s_ayet_motifleri, s_motifler, s_arka_planlar, s_ap_ayetler):
    sure_donem = {s["sure_no"]: s["varsayilan_donem_id"] for s in y_sureler}
    motif_ad = {m["motif_id"]: m["ad"] for m in s_motifler}
    peyg_ad = {p["peygamber"]: p["ad"] for p in s_peygamberler}

    # Index bags, donem_resmi, motifs by pasaj_id
    bag_by_pasaj = defaultdict(list)
    for b in s_baglar:
        bag_by_pasaj[b["pasaj_id"]].append(b)

    dr_by_pasaj = defaultdict(list)
    for dr in s_donem_resmi:
        dr_by_pasaj[dr["pasaj_id"]].append(dr)

    motif_by_pasaj = defaultdict(Counter)
    for am in s_ayet_motifleri:
        motif_by_pasaj[am["pasaj_id"]][motif_ad.get(am["motif_id"], am["motif_id"])] += 1

    # Index arka_plan by sure_no
    ap_by_id = {a["arka_plan_id"]: a for a in s_arka_planlar}
    ap_by_sure = defaultdict(set)
    for apa in s_ap_ayetler:
        ap_by_sure[int(apa["sure_no"])].add(apa["arka_plan_id"])

    by_prophet = defaultdict(lambda: defaultdict(lambda: {
        "pasaj_sayisi": 0,
        "pasajlar": [],
        "muhataplar": Counter(),
        "motifler": Counter(),
        "bagli_olaylar": set(),
        "arka_plan_sayisi": 0,
    }))

    for p in s_pasajlar:
        pr = p["peygamber"]
        sno = int(p["sure_no"])
        did = sure_donem.get(sno, "D7-donemsiz")
        slot = by_prophet[pr][did]
        slot["pasaj_sayisi"] += 1
        slot["pasajlar"].append(f"{sno}:{p['ayet_bas']}-{p['ayet_son']}")
        for b in bag_by_pasaj.get(p["pasaj_id"], []):
            if b["muhatap"]:
                slot["muhataplar"][b["muhatap"]] += 1
            if b["olay_id"]:
                slot["bagli_olaylar"].add(SIYER_TO_CORE.get(b["olay_id"], b["olay_id"]))
        for dr in dr_by_pasaj.get(p["pasaj_id"], []):
            if dr["olay_id"]:
                slot["bagli_olaylar"].add(SIYER_TO_CORE.get(dr["olay_id"], dr["olay_id"]))
        slot["motifler"].update(motif_by_pasaj.get(p["pasaj_id"], Counter()))
        # Count relevant arka_plan entries mentioning this prophet
        for apid in ap_by_sure.get(sno, set()):
            if pr in (ap_by_id[apid].get("peygamberler") or ""):
                slot["arka_plan_sayisi"] += 1

    result = []
    donem_order = ["D2-erken-mekke", "D3-orta-mekke", "D4-gec-mekke", "D5-medine-kurulus", "D6-medine-olgunluk", "D7-donemsiz"]
    for pr, dmap in sorted(by_prophet.items(), key=lambda kv: -sum(v["pasaj_sayisi"] for v in kv[1].values())):
        donem_evrimi = []
        for did in donem_order:
            if did not in dmap:
                continue
            v = dmap[did]
            donem_evrimi.append({
                "donem_id": did,
                "pasaj_sayisi": v["pasaj_sayisi"],
                "ornek_pasajlar": v["pasajlar"][:8],
                "baskin_muhataplar": v["muhataplar"].most_common(4),
                "baskin_motifler": v["motifler"].most_common(5),
                "bagli_olaylar": sorted(v["bagli_olaylar"]),
                "arka_plan_eslesme": v["arka_plan_sayisi"],
            })
        result.append({
            "peygamber_id": pr,
            "ad": peyg_ad.get(pr, pr),
            "toplam_pasaj": sum(v["pasaj_sayisi"] for v in dmap.values()),
            "donem_sayisi": len(donem_evrimi),
            "evrim": donem_evrimi,
        })

    return {
        "toplam_peygamber": len(result),
        "toplam_pasaj": len(s_pasajlar),
        "peygamberler": result,
    }


def build_ancient_unified(y_eski, s_eserler, s_metinler, yama_records):
    yama_by_id = {y["metin_id"]: y for y in yama_records if "metin_id" in y}
    metinler_out = []
    cozulen_acilmadi = 0
    for m in s_metinler:
        rec = dict(m)
        if m["metin_id"] in yama_by_id:
            y = yama_by_id[m["metin_id"]]
            if rec["okuma"] == "acilmadi" and y.get("okuma") != "acilmadi":
                cozulen_acilmadi += 1
            rec["okuma"] = y.get("okuma", rec["okuma"])
            rec["adres"] = y.get("adres", rec["adres"])
            rec["aciklama"] = y.get("aciklama", rec["aciklama"])
            rec["v2_dogrulandi"] = True
        else:
            rec["v2_dogrulandi"] = False
        metinler_out.append(rec)

    # Apply tarihleme fixes on eserler (e.g. iskender-efsanesi)
    eserler_out = []
    for e in s_eserler:
        rec = dict(e)
        if rec["eser"] == "iskender-efsanesi":
            rec["tarih_eski"] = rec["tarih"]
            rec["tarih"] = "6. yüzyıl sonu – 630 (Tesei / van Bladel / Reinink tarihleme tartışmalı)"
            rec["v2_not"] = "Tek tarih (629-630) Kehf 18 ile yapay çelişki ürettiği için akademik aralık eklendi."
        eserler_out.append(rec)

    okuma_son = Counter(m["okuma"] for m in metinler_out)
    return {
        "ozet": {
            "sistem_eser_sayisi": len(eserler_out),
            "atlas_yeni_birincil_ek": len(y_eski),
            "sistem_metin_sayisi": len(metinler_out),
            "yama_ile_kapatilan_acilmadi": cozulen_acilmadi,
            "kalan_acilmadi": okuma_son.get("acilmadi", 0),
            "okuma_dagilimi": dict(okuma_son),
        },
        "atlas_yeni_birincil": y_eski,
        "sistem_eserler": eserler_out,
        "sistem_metinler": metinler_out,
    }


def build_sqlite(db_path: Path, y_donemler, y_olaylar, y_kissalar, y_klasik, y_eski, y_akademik, y_baglar, y_taniklar, sure_matrisi, event_tree, s_pasajlar, s_taniklar, ancient_unified):
    if db_path.exists():
        db_path.unlink()
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()

    cur.executescript("""
    CREATE TABLE donemler (id TEXT PRIMARY KEY, sira INTEGER, ad TEXT, tarih_araligi TEXT, ozet TEXT);
    CREATE TABLE sureler (
        sure_no INTEGER PRIMARY KEY, ad TEXT, ayet_sayisi INTEGER,
        misir_donem TEXT, misir_nuzul_sira INTEGER, noldeke_donem TEXT,
        varsayilan_donem_id TEXT, medyan_sira REAL, en_erken_sira INTEGER,
        en_gec_sira INTEGER, mekki_uzlasma_orani REAL, yuksek_tartismali INTEGER
    );
    CREATE TABLE olaylar (
        id TEXT PRIMARY KEY, donem_id TEXT, katman TEXT, ust_olay_id TEXT,
        ad TEXT, tarih TEXT, yer TEXT, onem TEXT, guven TEXT, tek_cumle TEXT, anlatim TEXT
    );
    CREATE TABLE kissalar (
        id TEXT PRIMARY KEY, peygamber_veya_konu TEXT, sure INTEGER, ayet_bas INTEGER,
        ayet_son INTEGER, donem_id TEXT, mesaj TEXT, anlatim TEXT, baglam_guven TEXT
    );
    CREATE TABLE pasajlar (
        pasaj_id TEXT PRIMARY KEY, sure_no INTEGER, ayet_bas INTEGER, ayet_son INTEGER,
        peygamber TEXT, hacim TEXT, sahne TEXT
    );
    CREATE TABLE taniklar (
        tanik_id TEXT PRIMARY KEY, pasaj_id TEXT, kaynak_id TEXT, yer TEXT,
        asil_metin TEXT, turkce TEXT, soz_kimin TEXT, katman TEXT
    );
    CREATE TABLE olay_taniklari (
        id TEXT PRIMARY KEY, olay_id TEXT, katman TEXT, kaynak_adi TEXT,
        yazar_ravi TEXT, yer_no TEXT, tarih_tabakasi TEXT, dil TEXT,
        ozet_ve_alinti TEXT, ihtilaf_notu TEXT, okuma_durumu TEXT, baglanti TEXT
    );
    CREATE TABLE eski_kaynaklar (
        id TEXT PRIMARY KEY, kaynak_koku TEXT, gelenek TEXT, eser TEXT,
        yer TEXT, okuma TEXT, adres TEXT, ozet TEXT
    );
    CREATE TABLE akademik (
        id TEXT PRIMARY KEY, yazar TEXT, yil INTEGER, baslik TEXT,
        yayin TEXT, dil TEXT, bulgu TEXT, erisim_yolu TEXT
    );
    CREATE TABLE baglar (
        id TEXT PRIMARY KEY, kaynak_tip TEXT, kaynak_id TEXT,
        hedef_tip TEXT, hedef_id TEXT, bag_turu TEXT, guven TEXT, gerekce TEXT
    );

    CREATE VIRTUAL TABLE arama_fts USING fts5(
        tur, kayit_id, baslik, metin, tokenize='unicode61'
    );
    """)

    cur.executemany(
        "INSERT INTO donemler VALUES (?,?,?,?,?)",
        [(d["id"], d["sira"], d["ad"], d["tarih_araligi"], d["ozet"]) for d in y_donemler],
    )
    cur.executemany(
        "INSERT INTO sureler VALUES (?,?,?,?,?,?,?,?,?,?,?,?)",
        [(s["sure_no"], s["ad"], s["ayet_sayisi"], s["misir_donem"], s["misir_nuzul_sira"],
          s["noldeke_donem"], s["varsayilan_donem_id"], s["medyan_sira"], s["en_erken_sira"],
          s["en_gec_sira"], s["mekki_uzlasma_orani"], int(s["yuksek_tartismali"]))
         for s in sure_matrisi["sureler"]],
    )

    fts_rows = []
    # Core events
    for o in y_olaylar:
        cur.execute(
            "INSERT INTO olaylar VALUES (?,?,?,?,?,?,?,?,?,?,?)",
            (o["id"], o["donem_id"], "ana", None, o["ad"], o["tarih"], o["yer"], o["onem"], o["tarih_guven"], o["tek_cumle"], o["anlatim"]),
        )
        fts_rows.append(("olay_ana", o["id"], o["ad"], f"{o['tarih']} {o['yer']} {o['tek_cumle']} {o['anlatim']}"))

    # Sistem micro events
    for sn in event_tree["sistem_olaylari"]:
        cur.execute(
            "INSERT OR IGNORE INTO olaylar VALUES (?,?,?,?,?,?,?,?,?,?,?)",
            (sn["id"], sn["donem_id"], "sistem_mikro", sn["ust_olay_id"], sn["ad"], f"{sn['en_erken']}..{sn['en_gec']}", "", "ara", sn["guven"], "", sn["anlatim"]),
        )
        fts_rows.append(("olay_mikro", sn["id"], sn["ad"], sn["anlatim"]))

    # Site MD events
    for me in event_tree["site_olaylari"]:
        cur.execute(
            "INSERT OR IGNORE INTO olaylar VALUES (?,?,?,?,?,?,?,?,?,?,?)",
            (me["id"], me["donem_id"], "site_md", me.get("ust_olay_id"), me["ad"], me["tarih"], me["yer"], "ayrinti", "orta", me["ad"], ""),
        )
        fts_rows.append(("olay_site", me["id"], me["ad"], f"{me['tarih']} {me['yer']}"))

    # Kissalar
    for k in y_kissalar:
        cur.execute(
            "INSERT INTO kissalar VALUES (?,?,?,?,?,?,?,?,?)",
            (k["id"], k["peygamber_veya_konu"], k["sure"], k["ayet_bas"], k["ayet_son"], k["donem_id"], k["mesaj"], k["anlatim"], k["baglam_guven"]),
        )
        fts_rows.append(("kissa", k["id"], k["peygamber_veya_konu"], f"{k['mesaj']} {k['anlatim']}"))

    # Pasajlar
    for p in s_pasajlar:
        cur.execute(
            "INSERT OR IGNORE INTO pasajlar VALUES (?,?,?,?,?,?,?)",
            (p["pasaj_id"], int(p["sure_no"]), int(p["ayet_bas"]), int(p["ayet_son"]), p["peygamber"], p["hacim"], p["sahne"]),
        )
        fts_rows.append(("pasaj", p["pasaj_id"], f"{p['peygamber']} ({p['sure_no']}:{p['ayet_bas']}-{p['ayet_son']})", p["sahne"]))

    # Taniklar
    for t in s_taniklar:
        cur.execute(
            "INSERT OR IGNORE INTO taniklar VALUES (?,?,?,?,?,?,?,?)",
            (t["tanik_id"], t["pasaj_id"], t["kaynak_id"], t["yer"], t["asil_metin"], t["turkce"], t["soz_kimin"], t["katman"]),
        )
        fts_rows.append(("tanik", t["tanik_id"], f"{t['kaynak_id']} {t['yer']}", f"{t['turkce']} {t['asil_metin']}"))

    # Eski kaynaklar (atlas-yeni + sistem_metinler)
    for e in y_eski:
        cur.execute(
            "INSERT INTO eski_kaynaklar VALUES (?,?,?,?,?,?,?,?)",
            (e["id"], "atlas_yeni", e["gelenek"], e["eser"], e["yer"], e["okuma_durumu"], e["erisim_yolu"], e["eski_metin_ozeti"]),
        )
        fts_rows.append(("eski_birincil", e["id"], e["eser"], f"{e['eski_metin_ozeti']} {e['ortak_yonler']} {e['farkli_yonler']}"))

    for m in ancient_unified["sistem_metinler"]:
        cur.execute(
            "INSERT OR IGNORE INTO eski_kaynaklar VALUES (?,?,?,?,?,?,?,?)",
            (m["metin_id"], "sistem_arkaplan", "", m["eser"], m["yer"], m["okuma"], m["adres"], m["aciklama"]),
        )
        fts_rows.append(("eski_sistem", m["metin_id"], f"{m['eser']} {m['yer']}", m["aciklama"]))

    # Akademik
    for a in y_akademik:
        cur.execute(
            "INSERT INTO akademik VALUES (?,?,?,?,?,?,?,?)",
            (a["id"], a["yazar"], a["yil"], a["baslik"], a["yayin"], a["dil"], a["bulgu"], a["erisim_yolu"]),
        )
        fts_rows.append(("akademik", a["id"], f"{a['yazar']} ({a['yil']}) {a['baslik']}", a["bulgu"]))

    # Baglar
    for b in y_baglar:
        cur.execute(
            "INSERT INTO baglar VALUES (?,?,?,?,?,?,?,?)",
            (b["id"], b["kaynak_tip"], b["kaynak_id"], b["hedef_tip"], b["hedef_id"], b["bag_turu"], b["guven"], b["gerekce"]),
        )

    # Derin olay taniklari (atlas-yeni/veri/taniklar.jsonl)
    for ot in y_taniklar:
        cur.execute(
            "INSERT INTO olay_taniklari VALUES (?,?,?,?,?,?,?,?,?,?,?,?)",
            (
                ot["id"], ot["olay_id"], ot["katman"], ot["kaynak_adi"],
                ot["yazar_ravi"], ot["yer_no"], ot["tarih_tabakasi"], ot["dil"],
                ot["ozet_ve_alinti"], ot.get("ihtilaf_notu", ""), ot["okuma_durumu"], ot.get("baglanti", ""),
            ),
        )
        fts_rows.append((
            "olay_tanik", ot["id"], f"{ot['olay_id']} | {ot['kaynak_adi']} ({ot['yer_no']})",
            f"{ot['yazar_ravi']} {ot['ozet_ve_alinti']} {ot.get('ihtilaf_notu', '')}",
        ))

    cur.executemany("INSERT INTO arama_fts VALUES (?,?,?,?)", fts_rows)
    conn.commit()
    conn.close()
    return len(fts_rows)


def main():
    OUT.mkdir(parents=True, exist_ok=True)

    y_donemler = json.loads((YENI / "donemler.json").read_text(encoding="utf-8"))
    y_sureler = json.loads((YENI / "sureler.json").read_text(encoding="utf-8"))
    y_olaylar = load_jsonl(YENI / "olaylar.jsonl")
    y_kissalar = load_jsonl(YENI / "kissalar.jsonl")
    y_klasik = load_jsonl(YENI / "klasik_kaynaklar.jsonl")
    y_eski = load_jsonl(YENI / "eski_kaynaklar.jsonl")
    y_akademik = load_jsonl(YENI / "akademik.jsonl")
    y_baglar = load_jsonl(YENI / "baglar.jsonl")
    y_taniklar = load_jsonl(YENI / "taniklar.jsonl")

    s_siyer = load_csv(SISTEM / "siyer_olaylari.sistem.csv")
    s_siralamalar = load_csv(SISTEM / "siralamalar.siralama.csv")
    s_sira_degerleri = load_csv(SISTEM / "sira_degerleri.siralama.csv")
    s_peygamberler = load_csv(SISTEM / "peygamberler.sistem.csv")
    s_pasajlar = load_csv(SISTEM / "pasajlar.veri.csv")
    s_baglar = load_csv(SISTEM / "baglar.sistem.csv")
    s_donem_resmi = load_csv(SISTEM / "donem_resmi.sistem.csv")
    s_ayet_motifleri = load_csv(SISTEM / "ayet_motifleri.sistem.csv") + load_csv(SISTEM / "ayet_motifleri.veri.csv")
    s_motifler = load_csv(SISTEM / "motifler.sistem.csv")
    s_arka_planlar = load_csv(SISTEM / "arka_planlar.arkaplan.csv")
    s_ap_ayetler = load_csv(SISTEM / "arka_plan_ayetleri.arkaplan.csv")
    s_eserler = load_csv(SISTEM / "onceki_eserler.arkaplan.csv")
    s_metinler = load_csv(SISTEM / "onceki_metinler.arkaplan.csv")
    s_taniklar = load_csv(SISTEM / "taniklar.veri.csv") + load_csv(SISTEM / "taniklar.sistem.csv") + load_csv(SISTEM / "taniklar.yayin.csv")

    yama_records = load_jsonl(V2 / "eski_yama.jsonl")

    event_tree = build_event_tree(y_donemler, y_olaylar, s_siyer)
    sure_matrisi = build_surah_matrix(y_sureler, s_siralamalar, s_sira_degerleri)
    peyg_evrimi = build_prophet_evolution(
        y_sureler, s_peygamberler, s_pasajlar, s_baglar, s_donem_resmi,
        s_ayet_motifleri, s_motifler, s_arka_planlar, s_ap_ayetler
    )
    ancient_unified = build_ancient_unified(y_eski, s_eserler, s_metinler, yama_records)

    (OUT / "olay_agaci.json").write_text(json.dumps(event_tree, ensure_ascii=False, indent=2), encoding="utf-8")
    (OUT / "sure_matrisi.json").write_text(json.dumps(sure_matrisi, ensure_ascii=False, indent=2), encoding="utf-8")
    (OUT / "peygamber_evrimi.json").write_text(json.dumps(peyg_evrimi, ensure_ascii=False, indent=2), encoding="utf-8")
    (OUT / "eski_kaynak_birlesik.json").write_text(json.dumps(ancient_unified, ensure_ascii=False, indent=2), encoding="utf-8")

    fts_count = build_sqlite(
        OUT / "atlas.sqlite", y_donemler, y_olaylar, y_kissalar, y_klasik,
        y_eski, y_akademik, y_baglar, y_taniklar, sure_matrisi, event_tree,
        s_pasajlar, s_taniklar, ancient_unified
    )

    ozet = {
        "surum": "2.0",
        "olay_agaci": event_tree["ozet"],
        "sure_matrisi": {
            "toplam_siralama_sistemi": sure_matrisi["toplam_siralama_sistemi"],
            "yuksek_tartismali_sureler": sure_matrisi["yuksek_tartismali_sureler"],
        },
        "peygamber_evrimi": {
            "toplam_peygamber": peyg_evrimi["toplam_peygamber"],
            "toplam_pasaj": peyg_evrimi["toplam_pasaj"],
            "en_cok_gecen_5": [(p["ad"], p["toplam_pasaj"], p["donem_sayisi"]) for p in peyg_evrimi["peygamberler"][:5]],
        },
        "eski_kaynaklar": ancient_unified["ozet"],
        "tanik_sayisi": len(s_taniklar),
        "derin_olay_tanik_sayisi": len(y_taniklar),
        "fts5_indekslenen_belge": fts_count,
    }
    (OUT / "ozet_graf.json").write_text(json.dumps(ozet, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(ozet, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
