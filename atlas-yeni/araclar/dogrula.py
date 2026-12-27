#!/usr/bin/env python3
"""atlas-yeni veri doğrulayıcısı.

Kullanım:
    python3 atlas-yeni/araclar/dogrula.py
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent
SEMA_YOLU = KOK / "sema.json"
VERI_DIZINI = KOK / "veri"


def jsonl_oku(yol: Path) -> list[tuple[int, dict]]:
    if not yol.exists():
        return []
    satirlar: list[tuple[int, dict]] = []
    with yol.open(encoding="utf-8") as f:
        for no, ham in enumerate(f, 1):
            ham = ham.strip()
            if not ham:
                continue
            satirlar.append((no, json.loads(ham)))
    return satirlar


def ana() -> int:
    sema = json.loads(SEMA_YOLU.read_text(encoding="utf-8"))
    enumlar = sema["enumlar"]
    zorunlu = sema["zorunlu_alanlar"]
    hatalar: list[str] = []

    # 1. Dönemler
    donemler_yolu = VERI_DIZINI / "donemler.json"
    if not donemler_yolu.exists():
        hatalar.append("donemler.json bulunamadı")
        donemler = []
    else:
        donemler = json.loads(donemler_yolu.read_text(encoding="utf-8"))
    donem_idler: set[str] = set()
    for i, d in enumerate(donemler, 1):
        for alan in zorunlu["donemler"]:
            if alan not in d or d[alan] in ("", None):
                hatalar.append(f"donemler.json[{i}]: eksik alan '{alan}'")
        did = d.get("id")
        if did in donem_idler:
            hatalar.append(f"donemler.json[{i}]: mükerrer id '{did}'")
        if did:
            donem_idler.add(did)

    # 2. JSONL tabloları
    tablolar = [
        ("olaylar", "olaylar.jsonl"),
        ("kissalar", "kissalar.jsonl"),
        ("klasik_kaynaklar", "klasik_kaynaklar.jsonl"),
        ("eski_kaynaklar", "eski_kaynaklar.jsonl"),
        ("akademik", "akademik.jsonl"),
        ("baglar", "baglar.jsonl"),
        ("taniklar", "taniklar.jsonl"),
    ]
    kimlikler: dict[str, set[str]] = {"donem": donem_idler}
    sayim: dict[str, int] = {"donemler": len(donemler)}
    veriler: dict[str, list[tuple[int, dict]]] = {}

    tip_esleme = {
        "olaylar": "olay",
        "kissalar": "kissa",
        "klasik_kaynaklar": "klasik_kaynak",
        "eski_kaynaklar": "eski_kaynak",
        "akademik": "akademik",
        "baglar": "bag",
        "taniklar": "tanik",
    }

    for ad, dosya in tablolar:
        yol = VERI_DIZINI / dosya
        try:
            kayitlar = jsonl_oku(yol)
        except json.JSONDecodeError as e:
            hatalar.append(f"{dosya}: JSON hatası: {e}")
            kayitlar = []
        veriler[ad] = kayitlar
        sayim[ad] = len(kayitlar)
        id_seti: set[str] = set()
        for no, k in kayitlar:
            for alan in zorunlu[ad]:
                if alan not in k or k[alan] is None or k[alan] == "":
                    hatalar.append(f"{dosya}:{no}: eksik alan '{alan}'")
            kid = k.get("id")
            if kid in id_seti:
                hatalar.append(f"{dosya}:{no}: mükerrer id '{kid}'")
            if kid:
                id_seti.add(kid)
        kimlikler[tip_esleme[ad]] = id_seti

    # 3. Alan / enum / referans kontrolleri
    for no, k in veriler["olaylar"]:
        if k.get("donem_id") not in donem_idler:
            hatalar.append(f"olaylar.jsonl:{no}: geçersiz donem_id '{k.get('donem_id')}'")
        if k.get("onem") not in enumlar["onem"]:
            hatalar.append(f"olaylar.jsonl:{no}: geçersiz onem '{k.get('onem')}'")
        if k.get("tarih_guven") not in enumlar["guven"]:
            hatalar.append(f"olaylar.jsonl:{no}: geçersiz tarih_guven '{k.get('tarih_guven')}'")

    for no, k in veriler["kissalar"]:
        if k.get("donem_id") not in donem_idler:
            hatalar.append(f"kissalar.jsonl:{no}: geçersiz donem_id '{k.get('donem_id')}'")
        if k.get("baglam_guven") not in enumlar["guven"]:
            hatalar.append(f"kissalar.jsonl:{no}: geçersiz baglam_guven '{k.get('baglam_guven')}'")
        for m in k.get("muhataplar", []):
            if m not in enumlar["muhatap"]:
                hatalar.append(f"kissalar.jsonl:{no}: geçersiz muhatap '{m}'")
        s = k.get("sure")
        if not isinstance(s, int) or not (1 <= s <= 114):
            hatalar.append(f"kissalar.jsonl:{no}: geçersiz sure '{s}'")

    for no, k in veriler["klasik_kaynaklar"]:
        if k.get("tur") not in enumlar["klasik_tur"]:
            hatalar.append(f"klasik_kaynaklar.jsonl:{no}: geçersiz tur '{k.get('tur')}'")
        if k.get("okuma_durumu") not in enumlar["okuma_durumu"]:
            hatalar.append(f"klasik_kaynaklar.jsonl:{no}: geçersiz okuma_durumu '{k.get('okuma_durumu')}'")

    for no, k in veriler["eski_kaynaklar"]:
        if k.get("gelenek") not in enumlar["eski_gelenek"]:
            hatalar.append(f"eski_kaynaklar.jsonl:{no}: geçersiz gelenek '{k.get('gelenek')}'")
        if k.get("okuma_durumu") not in enumlar["okuma_durumu"]:
            hatalar.append(f"eski_kaynaklar.jsonl:{no}: geçersiz okuma_durumu '{k.get('okuma_durumu')}'")

    for no, k in veriler["akademik"]:
        if k.get("okuma_durumu") not in enumlar["okuma_durumu"]:
            hatalar.append(f"akademik.jsonl:{no}: geçersiz okuma_durumu '{k.get('okuma_durumu')}'")

    gecerli_tipler = {"olay", "kissa", "klasik_kaynak", "eski_kaynak", "akademik", "ayet", "donem"}
    for no, k in veriler["baglar"]:
        if k.get("bag_turu") not in enumlar["bag_turu"]:
            hatalar.append(f"baglar.jsonl:{no}: geçersiz bag_turu '{k.get('bag_turu')}'")
        if k.get("guven") not in enumlar["guven"]:
            hatalar.append(f"baglar.jsonl:{no}: geçersiz guven '{k.get('guven')}'")
        for rol in ("kaynak", "hedef"):
            tip = k.get(f"{rol}_tip")
            hid = k.get(f"{rol}_id")
            if tip not in gecerli_tipler:
                hatalar.append(f"baglar.jsonl:{no}: geçersiz {rol}_tip '{tip}'")
            elif tip != "ayet" and hid not in kimlikler.get(tip, set()):
                hatalar.append(f"baglar.jsonl:{no}: bulunamayan {rol} '{tip}:{hid}'")

    for no, k in veriler["taniklar"]:
        if k.get("olay_id") not in kimlikler.get("olay", set()):
            hatalar.append(f"taniklar.jsonl:{no}: bulunamayan olay_id '{k.get('olay_id')}'")
        if k.get("katman") not in enumlar["tanik_katman"]:
            hatalar.append(f"taniklar.jsonl:{no}: geçersiz katman '{k.get('katman')}'")
        if k.get("okuma_durumu") not in enumlar["okuma_durumu"]:
            hatalar.append(f"taniklar.jsonl:{no}: geçersiz okuma_durumu '{k.get('okuma_durumu')}'")

    # 4. Onayı yalnız ChatGPT verir; dosyada denetim satırı yoksa çizelgede onay olamaz
    durum = (KOK / "DURUM.md").read_text(encoding="utf-8")
    for no, satir in re.findall(r"^\| \*\*(\d{3})\*\* (.*)$", durum, re.M):
        if "onaylandı" not in satir:
            continue
        metin = "".join(p.read_text(encoding="utf-8") for p in (KOK / "dosyalar").glob(f"{no}-*.md"))
        if not re.search(r"^DENETİM: ChatGPT, \d{4}-\d{2}-\d{2}, onaylandı", metin, re.M):
            hatalar.append(f"DURUM.md: {no} onaylı görünüyor ama dosyasında ChatGPT'nin DENETİM satırı yok")

    baglantisiz = [k["id"] for _, k in veriler["taniklar"] if not k.get("baglanti")]
    viki = [k["id"] for _, k in veriler["taniklar"] if "wikipedia.org" in (k.get("baglanti") or "")]
    if baglantisiz:
        print(f"UYARI: {len(baglantisiz)} tanığın bağlantısı yok, tam künyesi denetlenmeli: {', '.join(baglantisiz)}")
    if viki:
        print(f"UYARI: Vikipedi kaynak sayılmaz: {', '.join(viki)}")

    ozet = ", ".join(f"{k}={v}" for k, v in sayim.items())
    if hatalar:
        for h in hatalar:
            print(f"HATA: {h}", file=sys.stderr)
        print(f"Doğrulama başarısız ({len(hatalar)} hata). Kayıtlar: {ozet}", file=sys.stderr)
        return 1

    print(f"Doğrulama başarılı (0 hata). Kayıtlar: {ozet}")
    return 0


if __name__ == "__main__":
    raise SystemExit(ana())
