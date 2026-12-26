#!/usr/bin/env python3
"""Vahiy zaman çizgisi: sınama aracı.

Kullanım (sistem klasöründe):
  python3 araclar/sina.py bagimsizlik          sıralamalar birbirine ne kadar benziyor, soy ayrımı tutuyor mu
  python3 araclar/sina.py uzlasi [SURE ...]    bağımsız soylar bir surenin yerinde uyuşuyor mu
  python3 araclar/sina.py once A B             A mı önce B mi: soyların oyu (A, B: sure no ya da pasaj_id)
  python3 araclar/sina.py katman musa          bir peygamberin anlatımları hangi sırayla geldi, neresi kesin
  python3 araclar/sina.py aralik               tarihi bilinen surelerden ötekilere yıl sınırı aktarır
  python3 araclar/sina.py tarih-yaz            bu sınırları tarihler.hesap.csv dosyasına yazar
  python3 araclar/sina.py kayma musa elci-kavmi   bir eksenin ağırlığı zamanla kaymış mı, rastlantı mı
  python3 araclar/sina.py uyusma               iki kodlama turu ne kadar uyuşuyor
  python3 araclar/sina.py kor-uret DOSYA       bağlar için kör eşleştirme sınaması hazırlar
  python3 araclar/sina.py kor-puanla DOSYA     doldurulmuş sınamayı puanlar

Oy kuralı: Her soyun tek oyu vardır (üyelerinin ortanca konumu). Mushaf tertipleri ve
kıssa içeriğine bakarak tarihleyen listeler oy kullanmaz; --icerikli ile ikinciler eklenir.
--haric=SOY bir soyu dışarıda bırakır: sonuç tek bir soya mı dayanıyor, böyle görülür.
--mekki kaymayı yalnız tartışmasız Mekkî surelerde ölçer: değişim Mekke içinde de var mı?
"""
import bisect
import csv
import math
import random
import statistics
import sys
from collections import defaultdict
from datetime import date
from itertools import combinations
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from sistem import PASAJ_ID, TABLOLAR, VERI, Veri, parcala  # noqa: E402

TOHUM = 610  # sonuçlar her çalıştırmada aynı çıksın
KARISTIRMA = 5000
YALNIZ_MEKKI = False  # --mekki ile kayma yalnız tartışmasız Mekkî surelerde ölçülür
HARIC = set()  # --haric=SOY ile dışarıda bırakılan soylar
UYUMLU, KISMEN = 0.15, 0.30  # soylar arası en büyük fark, listenin boyuna oranla


class Sirala:
    """Her sıralamada bir pasajın 0 ile 1 arasındaki yeri.

    Listeler aynı uzunlukta değil: kimi yalnız erken Mekke'yi dizer, kimi sureleri yüzlerce parçaya
    böler. Bu yüzden her liste önce ortak ölçeğe oturtulur: listenin kendi dizilişi korunur, ama
    sureleri, aynı surelerin tam listelerde kapladığı yerlere yayılır.
    """

    def __init__(self, veri, icerikli=False):
        self.bilgi = {s["siralama_id"]: s for s in veri["siralamalar"] if s["tur"] != "mushaf-tertibi"
                      and s["soy"] not in HARIC and (icerikli or s["kissa_icerigi_kullaniyor"] != "evet")}
        ham = defaultdict(lambda: defaultdict(list))
        for d in veri["sira_degerleri"]:
            if d["siralama_id"] in self.bilgi and d["sira"]:
                ham[d["siralama_id"]][int(d["sure_no"])].append((int(d["ayet_bas"] or 1), int(d["ayet_son"] or 999), float(d["sira"])))
        sure_yeri = {k: {n: self._ortalama(p) for n, p in sureler.items()} for k, sureler in ham.items()}
        tam_boy = max(map(len, sure_yeri.values()), default=0)
        tamlar = {k: {n: (r + 0.5) / tam_boy for n, r in zip(y, siralar(list(y.values())))}
                  for k, y in sure_yeri.items() if len(y) == tam_boy}
        self.parcalar = defaultdict(dict)
        for kimlik, yerler in sure_yeri.items():
            ornek = [y for k, y in tamlar.items() if self.bilgi[k]["soy"] == self.bilgi[kimlik]["soy"]] or list(tamlar.values())
            hedef = sorted(statistics.median(y[n] for y in ornek if n in y) for n in yerler if any(n in y for y in ornek))
            if len(hedef) < len(yerler):  # örnek listelerde olmayan sure: düz ölçek
                hedef = [(i + 0.5) / len(yerler) for i in range(len(yerler))]
            esler = defaultdict(list)
            for x, y in zip(sorted(yerler.values()), hedef):
                esler[x].append(y)
            xs = sorted(esler)
            ys = [statistics.mean(esler[x]) for x in xs]
            for n, parcalar in ham[kimlik].items():
                self.parcalar[kimlik][n] = [(b, s, self._ara(xs, ys, x)) for b, s, x in parcalar]

    @staticmethod
    def _ortalama(parcalar):
        boylar = [(min(s, 300) - b + 1, x) for b, s, x in parcalar]
        return sum(b * x for b, x in boylar) / sum(b for b, _ in boylar)

    @staticmethod
    def _ara(xs, ys, x):
        i = bisect.bisect_left(xs, x)
        if i == len(xs):
            return ys[-1]
        if xs[i] == x or i == 0:
            return ys[i]
        return ys[i - 1] + (ys[i] - ys[i - 1]) * (x - xs[i - 1]) / (xs[i] - xs[i - 1])

    def yontem(self, soy):
        """Soy geleneğe mi (rivayet, derleme) yoksa metne mi (üslup, ayet uzunluğu, siyer eşlemesi) dayanıyor?

        Metne bakan soylar ortak bir varsayım taşır: kısa ayetli sure eskidir. Üçünün uyuşması üç ayrı kanıt sayılmaz.
        """
        turler = [b["tur"].startswith("nuzul-") for b in self.bilgi.values() if b["soy"] == soy]
        return "gelenek" if sum(turler) * 2 > len(turler) else "metin"

    def konum(self, kimlik, sure, bas=None, son=None):
        parcalar = self.parcalar[kimlik].get(sure)
        if not parcalar:
            return None
        if bas is None:
            return self._ortalama(parcalar)
        ortak = [(max(bas, b), min(son, s), k) for b, s, k in parcalar if max(bas, b) <= min(son, s)]
        return self._ortalama(ortak) if ortak else None

    def soy_konumlari(self, sure, bas=None, son=None):
        soylar = defaultdict(list)
        for kimlik, s in self.bilgi.items():
            k = self.konum(kimlik, sure, bas, son)
            if k is not None:
                soylar[s["soy"]].append(k)
        return {soy: statistics.median(k) for soy, k in soylar.items()}


def coz(hedef):
    m = PASAJ_ID.match(hedef)
    if m:
        return int(m[1]), int(m[2]), int(m[3])
    if hedef.isdigit() and 1 <= int(hedef) <= 114:
        return int(hedef), None, None
    sys.exit(f"Sure numarası ya da pasaj_id bekleniyordu: {hedef}")


def tau(a, b):
    """Kendall tau-b: iki liste her sure çiftini aynı yöne mi diziyor. 1 aynı, 0 ilişkisiz, -1 ters."""
    ayni = ters = a_esit = b_esit = 0
    for (x1, y1), (x2, y2) in combinations(zip(a, b), 2):
        dx, dy = x1 - x2, y1 - y2
        if dx == 0 and dy == 0:
            continue
        if dx == 0:
            a_esit += 1
        elif dy == 0:
            b_esit += 1
        elif dx * dy > 0:
            ayni += 1
        else:
            ters += 1
    payda = math.sqrt((ayni + ters + a_esit) * (ayni + ters + b_esit))
    return (ayni - ters) / payda if payda else 0.0


def siralar(degerler):
    duzen = sorted(degerler)
    ilk = {}
    for i, d in enumerate(duzen):
        ilk.setdefault(d, []).append(i)
    return [statistics.mean(ilk[d]) for d in degerler]


def spearman(a, b):
    a, b = siralar(a), siralar(b)
    ma, mb = statistics.mean(a), statistics.mean(b)
    pay = sum((x - ma) * (y - mb) for x, y in zip(a, b))
    payda = math.sqrt(sum((x - ma) ** 2 for x in a) * sum((y - mb) ** 2 for y in b))
    return pay / payda if payda else 0.0


def komut_bagimsizlik(veri, arg, icerikli):
    s = Sirala(veri, icerikli=True)
    konumlar = {k: {n: s.konum(k, n) for n in range(1, 115)} for k in s.bilgi}
    ciftler = []
    for a, b in combinations(sorted(konumlar), 2):
        ortak = [n for n in range(1, 115) if konumlar[a][n] is not None and konumlar[b][n] is not None]
        if len(ortak) >= 20:
            t = tau([konumlar[a][n] for n in ortak], [konumlar[b][n] for n in ortak])
            ciftler.append((t, a, b, len(ortak), s.bilgi[a]["soy"] == s.bilgi[b]["soy"]))
    print("tau,liste_a,liste_b,ortak_sure,ayni_soy,uyari")
    for t, a, b, n, ayni in sorted(ciftler, reverse=True):
        uyari = "ayrı soyda ama neredeyse aynı: soy ayrımını gözden geçir" if t > 0.85 and not ayni else \
                "aynı soyda ama uzak: gerekçeyi gözden geçir" if t < 0.5 and ayni else ""
        print(f"{t:.2f},{a},{b},{n},{'evet' if ayni else 'hayır'},{uyari}")
    for ad, secim in (("aynı soy içinde", True), ("soylar arasında", False)):
        d = [c[0] for c in ciftler if c[4] == secim]
        if d:
            print(f"# {ad}: ortanca tau {statistics.median(d):.2f} ({len(d)} çift)")
    oy = Sirala(veri, icerikli)
    yer = {n: oy.soy_konumlari(n) for n in range(1, 115)}
    print("# soyların ortak yerleri arasında tau")
    for a, b in combinations(sorted({s["soy"] for s in oy.bilgi.values()}), 2):
        ortak = [n for n in yer if a in yer[n] and b in yer[n]]
        if len(ortak) >= 20:
            print(f"#   {a} ile {b}: {tau([yer[n][a] for n in ortak], [yer[n][b] for n in ortak]):.2f} ({len(ortak)} sure)")


def uzlasi_sinifi(oylar):
    if len(oylar) < 2:
        return "tek soy", None
    fark = max(oylar.values()) - min(oylar.values())
    return ("uyumlu" if fark <= UYUMLU else "kismen uyumlu" if fark <= KISMEN else "ayrisik"), fark


def komut_uzlasi(veri, arg, icerikli):
    s = Sirala(veri, icerikli)
    adlar = {int(x["sure_no"]): x["ad"] for x in veri["sureler"]}
    print("yer,ad,soy_sayisi,ortanca,en_dusuk,en_yuksek,fark,sonuc")
    for hedef in arg or [str(n) for n in range(1, 115)]:
        sure, bas, son = coz(hedef)
        oylar = s.soy_konumlari(sure, bas, son)
        if not oylar:
            print(f"{hedef},{adlar[sure]},0,,,,,sıra yok")
            continue
        sinif, fark = uzlasi_sinifi(oylar)
        d = list(oylar.values())
        print(f"{hedef},{adlar[sure]},{len(d)},{statistics.median(d):.2f},{min(d):.2f},{max(d):.2f},{'' if fark is None else f'{fark:.2f}'},{sinif}")


def oncelik_oyu(s, a, b):
    ka, kb = s.soy_konumlari(*a), s.soy_konumlari(*b)
    ortak = sorted(set(ka) & set(kb))
    return [x for x in ortak if ka[x] < kb[x]], [x for x in ortak if ka[x] > kb[x]]


def komut_once(veri, arg, icerikli):
    if len(arg) != 2:
        sys.exit("İki yer gerekir: python3 araclar/sina.py once 20 7")
    s = Sirala(veri, icerikli)
    a, b = oncelik_oyu(s, coz(arg[0]), coz(arg[1]))
    print(f"{arg[0]} önce diyen soylar ({len(a)}): {', '.join(a) or '-'}")
    print(f"{arg[1]} önce diyen soylar ({len(b)}): {', '.join(b) or '-'}")
    n = len(a) + len(b)
    print("Sonuç:", "karşılaştırılamaz" if n < 2 else "bütün soylar aynı yönde" if not a or not b else "tartışmalı; katman farkı 'sonradan eklendi' diye yazılamaz")


def komut_katman(veri, arg, icerikli):
    """Bir peygamberin pasajlarını ortanca yere göre dizer; hangi çiftlerin sırasında bütün soylar uyuşuyor, sayar."""
    if len(arg) != 1:
        sys.exit("Peygamber gerekir: python3 araclar/sina.py katman musa")
    s = Sirala(veri, icerikli)
    yerler = {}
    for p in veri["pasajlar"]:
        if p["peygamber"] == arg[0]:
            oylar = s.soy_konumlari(int(p["sure_no"]), int(p["ayet_bas"]), int(p["ayet_son"]))
            if len(oylar) > 1:
                yerler[p["pasaj_id"]] = oylar
    kesin = {k: [0, 0, 0] for k in yerler}
    for a, b in combinations(yerler, 2):
        if a[:3] == b[:3]:
            continue  # aynı suredeki pasajlar arasında sıra iddiası kurulmaz
        ortak = set(yerler[a]) & set(yerler[b])
        once = [yerler[a][x] < yerler[b][x] for x in ortak]
        for k, durum in ((a, 0 if all(once) else 1 if not any(once) else 2), (b, 1 if all(once) else 0 if not any(once) else 2)):
            kesin[k][durum] += 1
    print("pasaj_id,ortanca,en_dusuk,en_yuksek,sonuc,kesin_once_geldigi,kesin_sonra_geldigi,sirasi_tartismali")
    for k, o in sorted(yerler.items(), key=lambda x: statistics.median(x[1].values())):
        print(f"{k},{statistics.median(o.values()):.2f},{min(o.values()):.2f},{max(o.values()):.2f},{uzlasi_sinifi(o)[0]},{','.join(map(str, kesin[k]))}")
    toplam, tartismali = sum(map(sum, kesin.values())) // 2, sum(k[2] for k in kesin.values()) // 2
    if toplam:
        print(f"# {toplam} pasaj çiftinin {toplam - tartismali} tanesinde (%{100 * (toplam - tartismali) / toplam:.0f}) bütün soylar aynı sırayı veriyor")


def araliklar(veri, s):
    """Birim -> (en_erken, en_gec, erken_cipasi, gec_cipasi, soylar).

    Bütün soylar X'i çıpadan önce koyuyorsa X çıpanın en geç tarihinden sonra inmemiştir; tersi de geçerli.
    İkisine eşit sıra veren soy çekimser sayılır: yalnız dönem veren listeler aynı dönemdeki sureleri ayırmaz.
    Yalnız bütün surenin tarihi çıpa olur. Listeler sureyi tek sıraya koyar; içindeki birkaç ayetin
    tarihi (örneğin Hadîd 16) surenin sırasıyla ötekilere aktarılamaz.
    """
    birimler = veri.sozluk("nuzul_birimleri")
    cipalar = []
    for t in veri["tarihler"]:
        if t["durum"] == "esas" and t["kilit_tarihi"] and t["kissa_icerigi_kullanildi"] == "hayir" and \
                t["dayanak_turu"] in ("ayette-anilan-olay", "sebep-rivayeti", "tarih-rivayeti", "okunma-rivayeti") and \
                birimler[t["birim_id"]]["bolunme"] == "butun-sure":
            b = birimler[t["birim_id"]]
            cipalar.append((t, s.soy_konumlari(int(b["sure_no"]), int(b["ayet_bas"]), int(b["ayet_son"]))))
    if not cipalar:
        sys.exit("Kilitlenmiş dış çıpa yok; önce tarihler tablosuna girilmeli.")
    sonuc = {}
    for b in veri["nuzul_birimleri"]:
        k = s.soy_konumlari(int(b["sure_no"]), int(b["ayet_bas"]), int(b["ayet_son"]))
        erken, gec = (610.0, "-"), (632.5, "-")
        for t, kc in cipalar:
            ortak = {x for x in set(k) & set(kc) if abs(k[x] - kc[x]) > 1e-9}
            if len(ortak) < 2 or birimler[t["birim_id"]]["sure_no"] == b["sure_no"]:
                continue
            if all(k[x] < kc[x] for x in ortak) and float(t["en_gec"]) < gec[0]:
                gec = (float(t["en_gec"]), t["birim_id"])
            if all(k[x] > kc[x] for x in ortak) and t["dayanak_turu"] != "okunma-rivayeti" and float(t["en_erken"]) > erken[0]:
                erken = (float(t["en_erken"]), t["birim_id"])
        sonuc[b["birim_id"]] = (erken[0], gec[0], erken[1], gec[1], sorted(k))
    return sonuc


def komut_aralik(veri, arg, icerikli):
    print("birim_id,en_erken,en_gec,erken_cipasi,gec_cipasi,soy_sayisi,not")
    for birim, (erken, gec, ec, gc, soylar) in araliklar(veri, Sirala(veri, icerikli)).items():
        print(f"{birim},{erken:g},{gec:g},{ec},{gc},{len(soylar)},{'sınırlar çelişiyor; elle incelenmeli' if erken > gec else ''}")


def komut_tarih_yaz(veri, arg, icerikli):
    """Elle tarihlenmemiş surelere sıralamalardan aralık hesaplar ve tarihler.hesap.csv dosyasına yazar."""
    yazilacak = VERI / "tarihler.hesap.csv"
    veri.tablolar["tarihler"] = [t for t in veri["tarihler"] if not t["_yer"].startswith(yazilacak.name)]
    dolu = {t["birim_id"] for t in veri["tarihler"] if t["durum"] == "esas"}
    yerler = {x["sure_no"]: x["yer"] for x in veri["sureler"]}
    taban = {"mekki": (610, 622, "Mekke"), "medeni": (622, 632, "Medine"), "tartismali": (610, 632, "")}
    hesap, bugun, satirlar = araliklar(veri, Sirala(veri, icerikli)), date.today().isoformat(), []
    for b in veri["nuzul_birimleri"]:
        if b["bolunme"] != "butun-sure" or b["birim_id"] in dolu:
            continue
        yer = yerler[b["sure_no"]]
        erken, gec, ad = taban[yer]
        ce, cg, ec, gc, soylar = hesap[b["birim_id"]]
        dar = [f"{c} üzerinden {n}" for c, n in ((ec, "alt sınır"), (gc, "üst sınır")) if (ce > erken if n == "alt sınır" else cg < gec)]
        yeni = max(erken, ce), min(gec, cg)
        celiski = yeni[0] > yeni[1]
        if celiski:
            yeni, dar = (erken, gec), []
        gerekce = f"Dönem adı veren bütün soylar sureyi {ad} dönemine koyuyor." if ad else "Soylar surenin Mekkî mi Medenî mi olduğunda ayrılıyor."
        gerekce += f" Aralık daraltıldı: {'; '.join(dar)}." if dar else " Sınırı daraltacak bir çıpa yok."
        gerekce += " Çıpalar çelişti, daraltma uygulanmadı." if celiski else ""
        satirlar.append(dict(tarih_id=f"TR-{int(b['sure_no']):03}-9", birim_id=b["birim_id"], durum="esas", en_erken=f"{yeni[0]:g}", en_gec=f"{yeni[1]:g}",
                             dayanak_turu="cipa-yayilimi" if dar else "siralama-uzlasisi", kissa_icerigi_kullanildi="kismen", taniklar="",
                             destekleyen_soylar=";".join(soylar), karsi_soylar="", guven="orta" if ad and not celiski else "dusuk",
                             gerekce=gerekce, kilit_tarihi=bugun))
    with open(yazilacak, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, [x["ad"] for x in TABLOLAR["tarihler"]["sutunlar"]], lineterminator="\n")
        w.writeheader()
        w.writerows(satirlar)
    print(f"Yazıldı: {yazilacak} ({len(satirlar)} sure, {sum(x['dayanak_turu'] == 'cipa-yayilimi' for x in satirlar)} tanesinin aralığı daraltıldı)")


def eksen_paylari(veri, eksen, peygamberler):
    """Pasaj -> o eksene giren ayetlerin payı. Birden çok tur varsa ortalaması alınır."""
    eksenler = {m["motif_id"]: m["eksen"] for m in veri["motifler"]}
    pasajlar = veri.sozluk("pasajlar")
    ayetler = defaultdict(lambda: defaultdict(set))
    for a in veri["ayet_motifleri"]:
        p = pasajlar.get(a["pasaj_id"])
        if p and p["peygamber"] in peygamberler and eksenler.get(a["motif_id"]) == eksen:
            ayetler[a["pasaj_id"]][a["kodlayan"]].add(a["ayet"])
    mekki = {x["sure_no"] for x in veri["sureler"] if x.get("yer") == "mekki"}
    kodlanan = defaultdict(set)
    for a in veri["ayet_motifleri"]:
        kodlanan[a["pasaj_id"]].add(a["kodlayan"])
    sonuc = {}
    for kimlik, turlar in kodlanan.items():
        p = pasajlar.get(kimlik)
        if p and p["peygamber"] in peygamberler and (not YALNIZ_MEKKI or p["sure_no"] in mekki):
            boy = int(p["ayet_son"]) - int(p["ayet_bas"]) + 1
            sonuc[kimlik] = statistics.mean(len(ayetler[kimlik][t]) / boy for t in turlar)
    return sonuc


def olasilik(p):
    return "<0.001" if p < 0.001 else f"{p:.3f}"


def sure_birimleri(s, paylar):
    """Soy -> sure -> (konum, pay). Aynı suredeki pasajlar birbirinden bağımsız olmadığı için sınama birimi suredir."""
    sureler = defaultdict(lambda: defaultdict(list))
    for kimlik, pay in paylar.items():
        sure, bas, son = coz(kimlik)
        for soy, k in s.soy_konumlari(sure, bas, son).items():
            sureler[soy][sure].append((k, pay, son - bas + 1))
    return {soy: {n: (statistics.mean(x[0] for x in v), sum(x[1] * x[2] for x in v) / sum(x[2] for x in v)) for n, v in b.items()}
            for soy, b in sureler.items() if len(b) >= 6}


def kayma_olc(birimler, rnd):
    """Konum-pay ilişkisi ve sureler karıştırıldığında bu kadar güçlü ilişkinin çıkma olasılığı."""
    konum, pay = zip(*birimler.values())
    gozlenen, asan = spearman(konum, pay), 0
    a, b = siralar(konum), siralar(pay)  # karıştırmak sıraları değiştirmez; ortalama ve payda sabit kalır
    ma, mb = statistics.mean(a), statistics.mean(b)
    a, b = [x - ma for x in a], [y - mb for y in b]
    esik = abs(sum(x * y for x, y in zip(a, b))) - 1e-9
    for _ in range(KARISTIRMA):
        rnd.shuffle(b)
        asan += abs(sum(x * y for x, y in zip(a, b))) >= esik
    return gozlenen, (asan + 1) / (KARISTIRMA + 1), len(birimler)


def fark_araligi(birimler, kontrol, rnd):
    """Peygamberin ilişkisi eksi kontrol grubununki; sureler yeniden çekilerek bulunan %95 aralığı.

    "Birinde belirgin, öbüründe değil" demek ikisi farklı demek değildir; bu yüzden fark doğrudan sınanır.
    """
    sureler = sorted(set(birimler) | set(kontrol))
    farklar = []
    for _ in range(max(200, KARISTIRMA // 5)):
        cekilen = rnd.choices(sureler, k=len(sureler))
        a, b = ([g[n] for n in cekilen if n in g] for g in (birimler, kontrol))
        if len(a) > 2 and len(b) > 2:
            farklar.append(spearman(*zip(*a)) - spearman(*zip(*b)))
    farklar.sort()
    return farklar[int(0.025 * len(farklar))], farklar[int(0.975 * len(farklar)) - 1]


def komut_kayma(veri, arg, icerikli):
    if len(arg) != 2:
        sys.exit("Peygamber ve eksen gerekir: python3 araclar/sina.py kayma musa elci-kavmi")
    peygamber, eksen = arg
    s, rnd = Sirala(veri, icerikli), random.Random(TOHUM)
    tumu = {p["peygamber"] for p in veri["pasajlar"]}
    olcum, kontrol = (sure_birimleri(s, eksen_paylari(veri, eksen, g)) for g in ({peygamber}, tumu - {peygamber}))
    if not olcum:
        sys.exit("Yeterli kodlanmış sure yok; en az 6 sure gerekir.")
    print("soy,sure_sayisi,iliski,rastlanti_olasiligi,kontrol_iliskisi,kontrol_olasiligi,fark_alt,fark_ust")
    sonuclar, ozgu, guclu_yontem = [], 0, defaultdict(list)
    for soy in sorted(olcum):
        r, p, n = kayma_olc(olcum[soy], rnd)
        sonuclar.append((r, p))
        guclu_yontem[s.yontem(soy)].append(p < 0.05)
        satir = f"{soy},{n},{r:+.2f},{olasilik(p)}"
        if soy in kontrol:
            kr, kp, _ = kayma_olc(kontrol[soy], rnd)
            alt, ust = fark_araligi(olcum[soy], kontrol[soy], rnd)
            ozgu += alt > 0 if r > 0 else ust < 0
            satir += f",{kr:+.2f},{olasilik(kp)},{alt:+.2f},{ust:+.2f}"
        print(satir)
    guclu = sum(p < 0.05 for _, p in sonuclar)
    ayni_yon = len({r > 0 for r, _ in sonuclar}) == 1
    zayif = [y for y, g in guclu_yontem.items() if sum(g) * 2 <= len(g)]
    if len(sonuclar) < 2:
        print("Sonuç: tek soyla karar verilemez.")
    elif not ayni_yon or guclu * 2 <= len(sonuclar):
        print(f"Sonuç: kayma gösterilemedi ({guclu}/{len(sonuclar)} soyda belirgin, yönler {'aynı' if ayni_yon else 'farklı'}).")
    elif zayif:
        print(f"Sonuç: tartışmalı; yön aynı ama {' ve '.join(zayif)} soylarında belirgin değil, yalnız ötekilere dayanıyor.")
    elif ozgu * 2 <= len(sonuclar):
        print(f"Sonuç: kayma ayakta ({guclu}/{len(sonuclar)} soyda belirgin), ama bu peygambere özgü olduğu gösterilemedi ({ozgu}/{len(sonuclar)} soyda öteki peygamberlerden ayrılıyor).")
    else:
        print(f"Sonuç: kayma ayakta ({guclu}/{len(sonuclar)} soyda belirgin) ve öteki peygamberlerden ayrılıyor ({ozgu}/{len(sonuclar)} soyda).")


def komut_uyusma(veri, arg, icerikli):
    """İki kodlama turu ne kadar uyuşuyor? 'eksen' yazılırsa motif yerine eksen düzeyinde ölçer;
    kayma sınaması eksenle yapıldığı için asıl önemli olan odur."""
    pasajlar = veri.sozluk("pasajlar")
    eksenler = {m["motif_id"]: m["eksen"] for m in veri["motifler"]}
    kodlar = defaultdict(lambda: defaultdict(set))
    for a in veri["ayet_motifleri"]:
        ad = eksenler[a["motif_id"]] if arg == ["eksen"] else a["motif_id"]
        kodlar[a["kodlayan"]][a["pasaj_id"]].add((a["ayet"], ad))
    motifler = list(dict.fromkeys(eksenler.values() if arg == ["eksen"] else eksenler))
    if len(kodlar) < 2:
        sys.exit("Uyuşma için en az iki kodlama turu gerekir.")
    for x, y in combinations(sorted(kodlar), 2):
        ortak = sorted(set(kodlar[x]) & set(kodlar[y]))
        print(f"{x} ve {y}: {len(ortak)} ortak pasaj\nmotif,ikisi_de,yalniz_{x},yalniz_{y},kappa")
        for m in motifler:
            tablo = [0, 0, 0, 0]
            for kimlik in ortak:
                p = pasajlar[kimlik]
                for ayet in range(int(p["ayet_bas"]), int(p["ayet_son"]) + 1):
                    a, b = (str(ayet), m) in kodlar[x][kimlik], (str(ayet), m) in kodlar[y][kimlik]
                    tablo[0 if a and b else 1 if a else 2 if b else 3] += 1
            n = sum(tablo)
            if tablo[3] == n or not n:
                continue
            gozlenen = (tablo[0] + tablo[3]) / n
            pa, pb = (tablo[0] + tablo[1]) / n, (tablo[0] + tablo[2]) / n
            beklenen = pa * pb + (1 - pa) * (1 - pb)
            kappa = (gozlenen - beklenen) / (1 - beklenen) if beklenen < 1 else 1.0
            print(f"{m},{tablo[0]},{tablo[1]},{tablo[2]},{kappa:.2f}{'  <- tanımı gözden geçir' if kappa < 0.6 else ''}")


def komut_kor_uret(veri, arg, icerikli):
    """Her dönem bağı için dört koşul sunulur, biri bizim bağladığımızdır. Yanıtlayan hangisi olduğunu bilmez."""
    if len(arg) != 1:
        sys.exit("Dosya adı gerekir: python3 araclar/sina.py kor-uret /tmp/kor.csv")
    rnd = random.Random(TOHUM)
    kosullar, pasajlar = veri.sozluk("kosullar"), veri.sozluk("pasajlar")
    yol = Path(arg[0])
    sorular = []
    for b in veri["baglar"]:
        k = kosullar.get(b["kosul_id"])
        if b["duzey"] != "donem" or not k:
            continue
        uzak = [x for x in kosullar.values() if x["taraf"] in (k["taraf"], "hepsi") and
                (float(x["en_gec"]) <= float(k["en_erken"]) or float(x["en_erken"]) >= float(k["en_gec"]))]
        if len(uzak) >= 3:
            secenekler = rnd.sample(uzak, 3) + [k]
            rnd.shuffle(secenekler)
            sorular.append((b, secenekler, secenekler.index(k)))
    if not sorular:
        sys.exit("Sınanacak dönem bağı yok.")
    rnd.shuffle(sorular)
    with yol.open("w", encoding="utf-8", newline="") as f, yol.with_suffix(".anahtar.csv").open("w", encoding="utf-8", newline="") as g:
        w, a = csv.writer(f, lineterminator="\n"), csv.writer(g, lineterminator="\n")
        w.writerow(["soru", "sure", "ayetler", "sahne", "A", "B", "C", "D", "yanit"])
        a.writerow(["soru", "bag_id", "dogru"])
        for i, (b, secenekler, dogru) in enumerate(sorular, 1):
            p = pasajlar[b["pasaj_id"]]
            w.writerow([i, p["sure_no"], f"{p['ayet_bas']}-{p['ayet_son']}", p["sahne"]] + [f"{x['ad']}: {x['ayirt_edici']}" for x in secenekler] + [""])
            a.writerow([i, b["bag_id"], "ABCD"[dogru]])
    print(f"{len(sorular)} soru yazıldı: {yol}\nAnahtar ayrı dosyada; yanıtlayana verilmez.")


def komut_kor_puanla(veri, arg, icerikli):
    if len(arg) != 1:
        sys.exit("Doldurulmuş dosya gerekir.")
    yol = Path(arg[0])
    with yol.open(encoding="utf-8-sig") as f, yol.with_suffix(".anahtar.csv").open(encoding="utf-8") as g:
        yanit = {r["soru"]: r["yanit"].strip().upper() for r in csv.DictReader(f)}
        anahtar = {r["soru"]: r for r in csv.DictReader(g)}
    dolu = [q for q in anahtar if yanit.get(q) in tuple("ABCD")]
    if not dolu:
        sys.exit("Yanıtlanmış soru yok.")
    dogru = sum(yanit[q] == anahtar[q]["dogru"] for q in dolu)
    n = len(dolu)
    p = sum(math.comb(n, i) * 0.25 ** i * 0.75 ** (n - i) for i in range(dogru, n + 1))
    print(f"{n} yanıttan {dogru} doğru. Rastgele yanıtla beklenen: {n / 4:.1f}. Rastlantı olasılığı: {p:.3f}")
    print("Bağlar kıssadan tanınabiliyor." if p < 0.05 else "Kıssalar dönemini ele vermiyor: bağların ayırt edici olduğu gösterilemedi.")
    for q in dolu:
        if yanit[q] != anahtar[q]["dogru"]:
            print(f"  tanınmadı: {anahtar[q]['bag_id']}")


KOMUTLAR = {"bagimsizlik": komut_bagimsizlik, "uzlasi": komut_uzlasi, "once": komut_once, "katman": komut_katman, "aralik": komut_aralik, "tarih-yaz": komut_tarih_yaz,
            "kayma": komut_kayma, "uyusma": komut_uyusma, "kor-uret": komut_kor_uret, "kor-puanla": komut_kor_puanla}

if __name__ == "__main__":
    argumanlar = [a for a in sys.argv[1:] if not a.startswith("--")]
    YALNIZ_MEKKI = "--mekki" in sys.argv
    HARIC.update(a.split("=", 1)[1] for a in sys.argv if a.startswith("--haric="))
    if not argumanlar or argumanlar[0] not in KOMUTLAR:
        sys.exit(__doc__)
    KOMUTLAR[argumanlar[0]](Veri(), argumanlar[1:], "--icerikli" in sys.argv)
