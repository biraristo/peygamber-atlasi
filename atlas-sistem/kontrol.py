"""İşçi raporunu denetler: alıntı, verilen sayfada gerçekten geçiyor mu?

Kullanım: python3 -I kontrol.py rapor.jsonl
Sonuç: GECTI (alıntı sayfada var), KALDI (yok ya da kayıt bozuk), ELLE (makine bakamadı).
"""
import html
import json
import re
import subprocess
import sys
import unicodedata

DURUMLAR = {"bulundu", "bulunamadi", "acilamadi"}
EN_AZ = 15  # daha kısa alıntı rastlantıyla eşleşebilir


def sade(metin):
    metin = unicodedata.normalize("NFKD", html.unescape(metin))
    metin = "".join(c for c in metin if not unicodedata.combining(c))
    metin = metin.replace("ı", "i").replace("ـ", "").casefold()
    return " ".join(re.findall(r"\w+", metin))


ROBOT_DUVARI = ("anubis", "making sure you re not a bot", "verify you are human",
                "checking your browser", "enable javascript and cookies to continue")


def metinler(v):
    """JSON içindeki metin değerleri, sırasıyla."""
    if isinstance(v, str):
        yield v
    elif isinstance(v, (list, dict)):
        for x in (v.values() if isinstance(v, dict) else v):
            yield from metinler(x)


def indir(url):
    s = subprocess.run(
        ["curl", "-sSL", "--fail", "--proto", "=http,https", "--proto-redir", "=http,https",
         "--max-time", "30", "--max-filesize", "20000000", "-A", "Mozilla/5.0",
         "-w", "%{stderr}%{content_type}", "--", url],
        capture_output=True)
    if s.returncode:
        return None, "sayfa açılamadı"
    if s.stdout[:4] == b"%PDF":
        return None, "PDF, elle bak"
    tur = s.stderr.strip().splitlines()[-1:] or [b""]
    m = (re.search(rb"(?i)charset=[\"']?([\w-]+)", tur[0])
         or re.search(rb"(?i)charset=[\"']?([\w-]+)", s.stdout[:4000]))
    try:
        t = s.stdout.decode(m.group(1).decode() if m else "utf-8", "replace")
    except LookupError:
        t = s.stdout.decode("utf-8", "replace")
    if b"json" in tur[0].lower():
        try:
            return sade(" ".join(metinler(json.loads(t)))), ""
        except ValueError:
            pass
    t = re.sub(r"(?is)<(script|style)\b.*?</\1>", " ", t)
    t = re.sub(r"(?s)<!--.*?-->", " ", t)
    t = re.sub(r"(?i)</?(a|b|i|em|strong|span|sup|sub|u|font)\b[^>]*>", "", t)
    t = sade(re.sub(r"(?s)<[^>]+>", " ", t))
    if len(t) < 3000 and any(x in t for x in ROBOT_DUVARI):
        return None, "site robotları engelliyor, sayfayı kalfa açıp okur"
    return t, ""


def denetle(k, onbellek):
    if not isinstance(k, dict):
        return "KALDI", "kayıt nesne değil"
    if k.get("durum") not in DURUMLAR:
        return "KALDI", "durum geçersiz"
    if k["durum"] != "bulundu":
        return "ELLE", "işçi: " + k["durum"]
    url, alinti = k.get("url"), k.get("alinti")
    if not isinstance(url, str) or not re.match(r"https?://", url):
        return "KALDI", "bağlantı yok"
    if not isinstance(alinti, str) or not sade(alinti):
        return "KALDI", "alıntı yok"
    if url not in onbellek:
        onbellek[url] = indir(url)
    sayfa, neden = onbellek[url]
    if sayfa is None:
        return "ELLE", neden
    if len(sayfa) < 200:
        return "ELLE", "sayfada okunur metin az"
    if f" {sade(alinti)} " not in f" {sayfa} ":
        return "KALDI", "alıntı sayfada yok"
    if len(sade(alinti)) < EN_AZ:
        return "ELLE", "alıntı çok kısa"
    return "GECTI", "alıntı sayfada var, anlamını kalfa okur"


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    sayim, onbellek = {"GECTI": 0, "KALDI": 0, "ELLE": 0}, {}
    with open(sys.argv[1], encoding="utf-8") as f:
        for n, satir in enumerate(f, 1):
            if not satir.strip():
                continue
            try:
                k = json.loads(satir)
            except ValueError:
                k = None
            sonuc, neden = denetle(k, onbellek)
            sayim[sonuc] += 1
            print(f"{sonuc}\tsatır {n}\t{neden}")
    print(" ".join(f"{a}={b}" for a, b in sayim.items()))
    if not sum(sayim.values()):
        sys.exit("Rapor boş")
    sys.exit(1 if sayim["KALDI"] else 0)


if __name__ == "__main__":
    main()
