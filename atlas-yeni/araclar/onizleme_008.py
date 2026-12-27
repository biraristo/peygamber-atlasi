#!/usr/bin/env python3
"""008 dosyasının görsellerini ve önizleme sayfasını üretir.

Kullanım: python3 atlas-yeni/araclar/onizleme_008.py   (gereken: markdown, Pillow)
Metin değişince yeniden çalıştırılır, onizleme/olay-008-adak.html elle düzenlenmez.
"""
import base64, html, io, json, re
from pathlib import Path
import markdown
from PIL import Image

KOK = Path(__file__).resolve().parents[2]
AY = KOK / "atlas-yeni"
MD = AY / "dosyalar/008-O-560-570-abdullah-adak.md"
GOR = AY / "gorseller/008"
GOR.mkdir(parents=True, exist_ok=True)

YESIL, KAHVE, KUM, MUREKKEP, SOLUK = "#184e43", "#8b4f1c", "#eeeadd", "#302d25", "#6b665a"


def yazi(x, y, s, boy=15, renk=MUREKKEP, kalin=False, hiza="start", ek=""):
    return (f'<text x="{x}" y="{y}" font-size="{boy}" fill="{renk}" text-anchor="{hiza}"'
            f'{" font-weight=\"600\"" if kalin else ""} {ek}>{html.escape(s)}</text>')


def svg(ad, g, y, baslik, ic):
    s = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {g} {y}" role="img" aria-label="{html.escape(baslik)}" '
         f'font-family="system-ui, Segoe UI, Arial, sans-serif"><rect width="{g}" height="{y}" fill="#fffdf6"/>{ic}</svg>')
    (GOR / f"{ad}.svg").write_text(s, encoding="utf-8")
    return s


def kutu(x, y, g, h, satirlar, dolgu="#fffdf6", cizgi=YESIL, renk=MUREKKEP, kesik=False):
    p = [f'<rect x="{x}" y="{y}" width="{g}" height="{h}" rx="6" fill="{dolgu}" stroke="{cizgi}" stroke-width="1.5"'
         f'{" stroke-dasharray=\"5 4\"" if kesik else ""}/>']
    ust = y + h / 2 - (len(satirlar) - 1) * 9.5 + 5
    for i, s in enumerate(satirlar):
        p.append(yazi(x + g / 2, ust + i * 19, s, 14 if i else 15, renk, i == 0, "middle"))
    return "".join(p)


def cizgi(x1, y1, x2, y2, renk=SOLUK, kesik=False):
    return (f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{renk}" stroke-width="1.6" fill="none"'
            f'{" stroke-dasharray=\"5 4\"" if kesik else ""}/>')


# ---------------------------------------------------------------- harita
def harita():
    a = json.loads((KOK / "site/harita/kare/arazi.json").read_text())
    k = next(d for d in a["yakin"] if d["d"] == "yh")
    tam = Image.new("RGB", tuple(k["boy"]))
    for f in (KOK / "site/harita/kare").glob("yh-*.webp"):
        # dosya adı: yh-<satır ya da sütun>; küçük olan boyut sütundur
        i, j = map(int, f.stem.split("-")[1:])
        tam.paste(Image.open(f).convert("RGB"), (i * k["t"], j * k["t"]))
    px, py = k["res"] * a["kx"], k["res"]
    b, d, kz, g = 38.45, 40.95, 25.98, 21.0
    kes = tam.crop((int((b - k["lon0"]) * px), int((k["lat1"] - kz) * py),
                    int((d - k["lon0"]) * px), int((k["lat1"] - g) * py)))
    w = 620
    h = round(w * kes.height / kes.width)
    kes = kes.resize((w, h), Image.LANCZOS)
    tampon = io.BytesIO()
    kes.save(tampon, "WEBP", quality=72)
    gom = base64.b64encode(tampon.getvalue()).decode()
    X = lambda lon: (lon - b) / (d - b) * w
    Y = lambda lat: (kz - lat) / (kz - g) * h
    yer = json.loads((KOK / "site/harita/harita-yerleri.json").read_text())
    hay = _bul(yer, "hicaz:hayber")
    N = {"Mekke": (21.4225, 39.8262), "Medine": (24.4672, 39.6111), "Hayber": (hay["enlem"], hay["boylam"])}
    P = {n: (X(q[1]), Y(q[0])) for n, q in N.items()}
    not_ = {"Mekke": "Kura ve kurban", "Medine": "Ezrakī: kadın buradaydı", "Hayber": "İbn İshak: kadın buradaydı"}
    ic = [f'<image href="data:image/webp;base64,{gom}" width="{w}" height="{h}"/>']
    pts = " ".join(f"{P[n][0]:.0f},{P[n][1]:.0f}" for n in ("Mekke", "Medine", "Hayber"))
    ic.append(f'<polyline points="{pts}" fill="none" stroke="#fffdf6" stroke-width="6" opacity=".75"/>'
              f'<polyline points="{pts}" fill="none" stroke="#80391e" stroke-width="3" stroke-dasharray="10 8"/>')
    hal = 'paint-order="stroke" stroke="#fffdf6" stroke-width="5" stroke-linejoin="round"'
    for n, (x, y) in P.items():
        ic.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="9" fill="#80391e" stroke="#fffdf6" stroke-width="3"/>')
        ic.append(yazi(round(x + 18), round(y - 2), n, 26, "#143f38", True, ek=hal))
        ic.append(yazi(round(x + 18), round(y + 20), not_[n], 18, MUREKKEP, False, ek=hal))
    for u, v, s in (("Mekke", "Medine", "yaklaşık 340 km"), ("Medine", "Hayber", "yaklaşık 140 km")):
        ic.append(yazi(round((P[u][0] + P[v][0]) / 2 - 16), round((P[u][1] + P[v][1]) / 2), s, 18, "#80391e", True, "end", hal))
    ic.append(f'<rect x="0" y="{h}" width="{w}" height="62" fill="#fffdf6"/>')
    ic.append(yazi(16, h + 26, "Kesik çizgi: yolculuk yalnız İbn İshak hattında geçer.", 18))
    ic.append(yazi(16, h + 50, "Uzaklıklar kuş uçuşudur, kervan yolu bilinmiyor.", 18, SOLUK))
    return svg("harita-yol", w, h + 62, "Mekke, Medine ve Hayber arasındaki kâhin yolculuğu", "".join(ic))


def _bul(o, ad):
    if isinstance(o, dict):
        if ad in o:
            return o[ad]
        for v in o.values():
            r = _bul(v, ad)
            if r:
                return r
    return None


# ---------------------------------------------------------------- zaman
def zaman():
    g, y = 900, 470
    X = lambda t: 60 + (t - 530) / 50 * 790
    ic = [yazi(30, 34, "Vâkıdî'nin takvimi ile öteki tarihler", 20, YESIL, True),
          yazi(30, 58, "Fil olayı ve Hz. Peygamber'in doğumu 570 sayılırsa. Bütün yıllar yaklaşıktır.", 15, SOLUK)]
    for t in range(530, 581, 10):
        ic.append(f'<path d="M{X(t)} 80V430" stroke="#e4dfd0"/>' + yazi(X(t), 452, str(t), 15, SOLUK, hiza="middle"))
    ic.append(f'<rect x="{X(565)-4}" y="80" width="8" height="350" fill="#b28147" opacity=".28"/>')
    sat = [("Zemzem kazısı", 535, None, "535", 0), ("Abdullah'ın doğumu (Vâkıdî'nin yaşıyla)", 545, None, "545", 0),
           ("Abdullah'ın doğumu (Hişâm b. Kelbî)", 552, None, "552", 1), ("Hakîm b. Hizâm'ın doğumu", 557, None, "557", 0),
           ("Adak ve yüz deve (Vâkıdî)", 565, None, "565", 2), ("Hamza'nın doğumu", 566, None, "566", 0),
           ("Abbas'ın doğumu", 567, None, "567", 0), ("Adak (İbn İshak'ın sırası: evlilikten hemen önce)", 569, None, "569", 1),
           ("Fil olayı ve Hz. Peygamber'in doğumu", 570, None, "570", 0), ("Abdülmuttalib'in ölümü", 578, None, "578", 0)]
    for i, (ad, t, _, s, tur) in enumerate(sat):
        yy = 104 + i * 34
        renk = {0: YESIL, 1: SOLUK, 2: "#80391e"}[tur]
        ic.append(f'<circle cx="{X(t)}" cy="{yy}" r="{9 if tur == 2 else 6}" fill="{renk if tur != 1 else "#fffdf6"}" stroke="{renk}" stroke-width="2"/>')
        sol = t > 555
        ic.append(yazi(X(t) + (-15 if sol else 15), yy + 5, f"{ad}, {s}", 15, renk if tur else MUREKKEP, tur == 2, "end" if sol else "start",
                       'paint-order="stroke" stroke="#fffdf6" stroke-width="5"'))
    return svg("zaman-cizgisi", g, y, "Zemzem kazısından Abdülmuttalib'in ölümüne zaman çizgisi", "".join(ic))


# ---------------------------------------------------------------- iki anlatım
def iki():
    g, y = 900, 560
    ic = [yazi(225, 34, "Kısa anlatım", 20, YESIL, True, "middle"), yazi(225, 57, "İbn Abbas, Zührî, Belâzürî", 15, SOLUK, hiza="middle"),
          yazi(675, 34, "Yaygın anlatım", 20, KAHVE, True, "middle"), yazi(675, 57, "İbn İshak", 15, SOLUK, hiza="middle"),
          f'<path d="M450 20V540" stroke="#e4dfd0" stroke-width="2"/>']
    A = [["On oğul için verilen söz"], ["Kura Abdullah'a çıkar"], ["“Allah'ım, o mu,", "yoksa yüz deve mi?”"], ["Tek çekim: develere çıkar"], ["Yüz deve kesilir"]]
    yb = [80, 170, 260, 368, 458]
    for i, (s, yy) in enumerate(zip(A, yb)):
        hh = 72 if len(s) == 2 else 56
        ic.append(kutu(75, yy, 300, hh, s, "#e6efe9" if i == 2 else "#fffdf6"))
        if i < 4:
            ic.append(cizgi(225, yy + hh, 225, yb[i + 1]))
    B = [["On oğul için verilen söz"], ["Kura Abdullah'a çıkar"], ["Kureyş ve Mahzûm engeller"], ["Medine, sonra Hayber:", "kâhin kadına sorulur"], ["On deveden yüze, onar onar"], ["Üç çekim daha, yüz deve kesilir"]]
    yb = [80, 158, 236, 314, 408, 486]
    for i, (s, yy) in enumerate(zip(B, yb)):
        hh = 72 if len(s) == 2 else 50
        ic.append(kutu(525, yy, 300, hh, s, "#f5e9da" if i in (3, 4) else "#fffdf6", KAHVE))
        if i < 5:
            ic.append(cizgi(675, yy + hh, 675, yb[i + 1]))
    return svg("iki-anlatim", g, y, "Olayın kısa ve yaygın anlatımının adımları", "".join(ic))


# ---------------------------------------------------------------- kura
def kura():
    g, y = 900, 400
    ic = [yazi(30, 34, "İbn İshak'a göre çekimler", 20, YESIL, True),
          yazi(30, 58, "Çubuğun boyu deve sayısıdır. Ok on çekimin dokuzunda Abdullah'a çıkar.", 15, SOLUK)]
    taban = 330
    for i in range(13):
        n = min((i + 1) * 10, 100)
        dev = i >= 9
        x = 40 + i * 64 + (24 if i > 9 else 0)
        h = n * 2.2
        ic.append(f'<rect x="{x}" y="{taban-h}" width="46" height="{h}" rx="3" fill="{YESIL if dev else "#d9b98c"}"/>')
        ic.append(yazi(x + 23, taban - h - 8, str(n), 15, MUREKKEP, True, "middle"))
        ic.append(yazi(x + 23, taban + 20, f"{i+1}.", 14, SOLUK, hiza="middle"))
    ic.append(f'<path d="M{40+10*64+3} 90V350" stroke="{SOLUK}" stroke-dasharray="5 4"/>')
    ic.append(f'<rect x="40" y="370" width="16" height="16" fill="#d9b98c"/>' + yazi(64, 383, "Ok Abdullah'a çıktı", 15))
    ic.append(f'<rect x="240" y="370" width="16" height="16" fill="{YESIL}"/>' + yazi(264, 383, "Ok develere çıktı", 15))
    ic.append(yazi(870, 383, "11–13: Abdülmuttalib'in istediği üç çekim", 15, SOLUK, hiza="end"))
    return svg("kura-cekimleri", g, y, "On deveden yüz deveye on çekim ve üç doğrulama çekimi", "".join(ic))


# ---------------------------------------------------------------- kollar
def kollar():
    g, y = 1040, 600
    ic = [kutu(370, 16, 300, 44, ["Adak ve yüz deve anlatısı"], YESIL, YESIL, "#fffdf6")]
    kok = [(20, 400, ["1. İbn Abbas", "torunu, ö. 687"], False), (440, 150, ["2. Muhammed", "b. Rebîa"], False),
           (605, 140, ["3. Hakîm", "b. Hizâm"], False), (760, 120, ["4. Ebû Miclez", "mürsel"], False), (895, 130, ["Adı verilmeyen", "kaynak"], True)]
    for x, w, s, k in kok:
        ic.append(cizgi(520, 60, x + w / 2, 100, kesik=k) + kutu(x, 100, w, 58, s, KUM, KAHVE if k else YESIL, kesik=k))
    for x, a, b_ in ((20, "Kabîsa", ["Zührî"]), (122, "Şa'bî", ["Dâvûd b.", "Ebû Hind"]), (224, "İkrime", ["(ara râviler)"]), (326, "Ebû Sâlih", ["Kelbî"])):
        ic.append(cizgi(x + 47, 158, x + 47, 190) + kutu(x, 190, 94, 40, [a]) + cizgi(x + 47, 230, x + 47, 262) + kutu(x, 262, 94, 52, b_))
    for x, s in ((20, ["Taberî", "Fâkihî", "Abdürrezzâk"]), (122, ["İbn Ebî", "Şeybe"]), (224, ["Fâkihî", "İbn Sa'd"]), (326, ["Belâzürî"])):
        ic.append(cizgi(x + 47, 314, x + 47, 350) + kutu(x, 350, 94, 76, s, "#e6efe9"))
    ic.append(cizgi(515, 158, 515, 190) + kutu(445, 190, 140, 40, ["A'rec, Şeybe"]) + cizgi(515, 230, 560, 350))
    ic.append(cizgi(675, 158, 675, 190) + kutu(605, 190, 140, 58, ["Ebû Habîbe", "Mûsâ b. Ukbe"]) + cizgi(675, 248, 640, 350))
    ic.append(kutu(520, 350, 160, 50, ["Vâkıdî"], "#f5e9da", KAHVE) + cizgi(560, 400, 540, 450) + cizgi(640, 400, 660, 450))
    ic.append(kutu(480, 450, 110, 44, ["İbn Sa'd"], "#e6efe9") + kutu(605, 450, 140, 44, ["İbnü'l-Cevzî"], "#e6efe9"))
    ic.append(cizgi(820, 158, 820, 190) + kutu(760, 190, 120, 58, ["Süleymân", "Mu'temir"]) + cizgi(820, 248, 820, 350) + kutu(765, 350, 110, 50, ["İbn Sa'd"], "#e6efe9"))
    ic.append(cizgi(960, 158, 960, 190) + kutu(895, 190, 130, 40, ["İbn İshak"], "#f5e9da", KAHVE) + cizgi(960, 230, 960, 350)
              + kutu(895, 350, 130, 76, ["İbn Hişâm", "Yûnus, Ezrakī", "Beyhakī"], "#e6efe9"))
    ic.append(yazi(20, 535, "Vâkıdî, Kabîsa yolunu da ikinci kolla birleştirerek aktarır. İki kol yalnız ona dayanır.", 16, KAHVE, True))
    ic.append(yazi(20, 562, "Kâhin kadın yalnız en sağdaki kesik çizgili hatta vardır. O hattın kaynağı adsızdır.", 16, KAHVE, True))
    return svg("aktarim-kollari", g, y, "Olayın aktarım kolları", "".join(ic))


# ---------------------------------------------------------------- aile
def aile():
    g, y = 900, 430
    ic = [kutu(340, 20, 220, 50, ["Abdülmuttalib"], YESIL, YESIL, "#fffdf6")]
    es = [(20, ["Safiyye", "bint Cündeb"], ["Hâris"]), (195, ["Fâtıma bint Amr", "Mahzûmoğulları"], ["Zübeyr", "Ebû Tâlib", "Abdullah"]),
          (370, ["Hâle", "Zühreoğulları"], ["Hamza"]), (545, ["Nüteyle", "Nemr b. Kāsıt"], ["Abbas", "Dırâr"]), (720, ["Lübnâ", "Huzâa"], ["Ebû Leheb"])]
    for x, e, c in es:
        ic.append(cizgi(450, 70, x + 80, 120) + kutu(x, 120, 160, 58, e, KUM, KAHVE) + cizgi(x + 80, 178, x + 80, 215))
        genc = c[0] in ("Hamza",)
        ic.append(kutu(x, 215, 160, 30 + 22 * len(c), c, "#fffdf6", YESIL, kesik=genc))
    ic.append(cizgi(275, 311, 275, 345) + kutu(150, 345, 250, 58, ["Abdullah ile Âmine", "Hz. Muhammed"], "#e6efe9"))
    ic.append(yazi(430, 350, "Vâkıdî'nin tarihine göre Hamza ile Abbas", 16, KAHVE, True) + yazi(430, 373, "adak günü daha doğmamıştı.", 16, KAHVE, True)
              + yazi(430, 398, "Çocukların hepsi gösterilmedi. Sıra yaş sırası değildir.", 15, SOLUK))
    return svg("aile-agi", g, y, "Abdülmuttalib'in eşleri ve anlatıda adı geçen oğulları", "".join(ic))


STIL = """*{box-sizing:border-box}body{--green:#184e43;--rule:#d9d3c3;--fs:18px;background:#faf8f1;color:#302d25;font:16px/1.6 system-ui;margin:0}header{background:#143f38;color:#f7f2e5}
.row,main,nav{max-width:1050px;margin:auto;padding:0 4%}.row{display:flex;justify-content:space-between;align-items:center;gap:12px;padding-block:15px}
header strong{font:22px Georgia}button{font:inherit;padding:9px 13px;border-radius:5px;border:1px solid #bfbcae;background:#fffdf6;color:var(--green);cursor:pointer}header button{background:transparent;color:#fff;border-color:#688b80}
h1,h2,h3{font-family:Georgia,serif;line-height:1.17;font-weight:500;color:#143f38}h1{font-size:clamp(36px,6vw,60px);max-width:760px;margin:14px 0}h2{font-size:clamp(27px,4vw,38px);margin:4px 0 22px}h3{font-size:24px;margin:32px 0 12px}
.intro{padding:40px 0 22px}.intro p{font-size:21px;margin:12px 0}.k{font:600 13px/1.6 system-ui;color:#8b4f1c}.band{display:flex;border-block:1px solid var(--rule);padding:16px 0;gap:10px 25px;flex-wrap:wrap;font-size:15px}
nav{display:flex;gap:18px;overflow:auto;padding-block:12px;white-space:nowrap;font-size:15px}aside{background:#eeeadd;border-bottom:1px solid var(--rule);position:sticky;top:0;z-index:4}a{color:#145a50;text-underline-offset:3px}nav a{text-decoration:none}
section{padding:36px 0 27px;border-bottom:1px solid var(--rule);scroll-margin-top:52px}p,li{font:var(--fs)/1.8 Georgia,serif;max-width:73ch;overflow-wrap:anywhere}
blockquote{border-left:3px solid #b28147;padding:6px 20px;background:#eeeadd;margin:22px 0}blockquote p{direction:rtl;text-align:right;font:24px/1.9 "Amiri","Scheherazade New","Noto Naskh Arabic",serif;max-width:none}
code{font-size:.88em;overflow-wrap:anywhere}table{border-collapse:collapse;min-width:100%;font-size:15px}td,th{text-align:left;vertical-align:top;padding:11px;border-bottom:1px solid var(--rule)}td{min-width:110px}th{color:#fff;background:var(--green);font-weight:500}tr:nth-child(even){background:#f2efe5}
.scroll{overflow:auto;margin:15px 0}pre{overflow:auto;background:#eeeadd;padding:16px;font-size:14px;line-height:1.5}figure{margin:24px 0}figure svg{display:block;width:100%;height:auto;border:1px solid var(--rule)}figcaption{font-size:15px;color:#6b665a;margin-top:8px}
.harita{max-width:560px}.genis svg{min-width:760px}.genis{overflow:auto}.footnote{font-size:15px}.footnote p{font-size:16px}.footnote hr{display:none}
@media(max-width:620px){.intro{padding-top:28px}td,th{padding:9px;font-size:14px}blockquote p{font-size:21px}}"""


def sayfa(G):
    s = MD.read_text(encoding="utf-8")
    cumle = re.search(r"^CÜMLE: (.*)$", s, re.M).group(1)
    ozet = re.search(r"^\*\*Üç cümlede sonuç\.\*\* (.*)$", s, re.M).group(1)
    say = len(re.findall(r"^\| `T-565-adak-\d+`", s, re.M))
    notlar = "\n".join(re.findall(r"^\[\^\d+\]: .*$", s, re.M))
    s = re.sub(r"\n---\n", "\n", s)
    par = re.split(r"^## (Modül [IVX]+): (.*)$", s, flags=re.M)[1:]
    nav, govde = [], []
    kisa = dict(I="Kimlik", II="Harita", III="Dönem", IV="Anlatı", V="Kur'an", VI="Metinler", VII="Rivayetler", VIII="Eski metinler",
                IX="Karşılaştır", X="Aile", XI="Araştırmalar", XII="Kaynaklar")
    fig = lambda ad, alt, sinif="genis": f'\n\n<figure><div class="{sinif}">{G[ad]}</div><figcaption>{alt}</figcaption></figure>\n\n'
    kapsam = lambda m: m.group(0)
    for i in range(0, len(par), 3):
        no, bas, met = par[i].split()[1], par[i + 1], par[i + 2]
        met = re.sub(r"^!\[.*$", "", met, flags=re.M)
        met = re.sub(r"^DENETİM:.*$", "", met, flags=re.M)
        if no in ("VII", "X"):
            met = re.sub(r"```\n.*?```", "", met, count=1, flags=re.S)
        if no == "IX":
            met = re.sub(r"```\n.*?```", fig("kura", "Öteki anlatımlarda ondan yüze giden bu dizi yoktur, yalnız Vâkıdî'de vardır."), met, count=1, flags=re.S)
        # Python-Markdown: tablo ve liste öncesi boş satır ister
        met = re.sub(r"(^(?![-|>]|\d+\.).+)\n(?=(- |\|))", r"\1\n\n", met, flags=re.M)
        met = re.sub(r"(^> .*)\n(?=[^>\n])", r"\1\n\n", met, flags=re.M)
        h = markdown.markdown(met, extensions=["tables", "fenced_code", "footnotes", "sane_lists"])
        h = h.replace("<table>", '<div class="scroll" tabindex="0"><table>').replace("</table>", "</table></div>")
        bag = "https://github.com/biraristo/peygamber-atlasi/blob/main/"
        h = h.replace('href="../../', f'href="{bag}').replace('href="003-', f'href="{bag}atlas-yeni/dosyalar/003-')
        on = {"I": fig("zaman", "Dolu noktalar ana hesabı, boş noktalar rakip tarihleri gösterir."),
              "II": fig("harita", "Arazi zemini atlasın kendi haritasındandır.", "harita"),
              "IV": fig("iki", "Aynı olayın iki kuruluşu."),
              "VII": fig("kollar", "Yukarıdan aşağıya: en eski ad, aktaranlar, elimizdeki kitap."),
              "X": fig("aile", "Anlatıda adı geçen aile bağları.")}.get(no, "")
        nav.append(f'<a href="#{no}">{kisa[no]}</a>')
        govde.append(f'<section id="{no}"><span class="k">Bölüm {no}</span><h2>{html.escape(bas, quote=False)}</h2>{on}{h}</section>')
    return f"""<!doctype html>
<html lang="tr"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Abdullah'ın kurban edilmekten kurtulması · Peygamber Atlası 008</title>
<style>{STIL}</style>
<header><div class="row"><strong>Peygamber Atlası</strong><div><button id="az" aria-label="Yazıyı küçült">A−</button> <button id="cok" aria-label="Yazıyı büyüt">A+</button></div></div></header>
<aside><nav aria-label="Bölümler">{''.join(nav)}</nav></aside>
<main><div class="intro"><span class="k">Olay 008, doğum öncesi</span><h1>Abdullah'ın kurban edilmekten kurtulması</h1><p>{cumle}</p>
<div class="band"><b>Mekke</b><span>Yaklaşık 565–570</span><a href="#XII">{say} kaynak fişi</a><strong>Önizleme, bağımsız denetim bekliyor</strong></div>
<p style="font-size:18px">{ozet}</p></div>
{''.join(govde)}</main>
<script>let b=18;const f=d=>{{b=Math.min(24,Math.max(15,b+d));document.body.style.setProperty('--fs',b+'px')}};az.onclick=()=>f(-1);cok.onclick=()=>f(1)</script></html>"""


if __name__ == "__main__":
    G = dict(harita=harita(), zaman=zaman(), iki=iki(), kura=kura(), kollar=kollar(), aile=aile())
    (AY / "onizleme/olay-008-adak.html").write_text(sayfa(G), encoding="utf-8")
    print("tamam", {k: len(v) for k, v in G.items()})
