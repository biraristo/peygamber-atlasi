p="/mnt/project-files/sistem/araclar/sina.py"; a=open(p,encoding="utf-8").read()
def d(x,y):
    global a
    assert a.count(x)==1,(a.count(x),x[:80]); a=a.replace(x,y)
d('''kıssa içeriğine bakarak tarihleyen listeler oy kullanmaz; --icerikli ile ikinciler eklenir.
"""
import csv
''','''kıssa içeriğine bakarak tarihleyen listeler oy kullanmaz; --icerikli ile ikinciler eklenir.
--haric=SOY bir soyu dışarıda bırakır: sonuç tek bir soya mı dayanıyor, böyle görülür.
"""
import bisect
import csv
''')
d('''  python3 araclar/sina.py aralik ''','''  python3 araclar/sina.py katman musa          bir peygamberin anlatımları hangi sırayla geldi, neresi kesin
  python3 araclar/sina.py aralik ''')
i=a.index("class Sirala:"); j=a.index("    def konum(self")
a=a[:i]+'''class Sirala:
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

'''+a[j:]
d('''        if bas is None:
            boylar = [(min(p[1], 300) - p[0] + 1, p[2]) for p in parcalar]
            return sum(b * k for b, k in boylar) / sum(b for b, _ in boylar)
        ortusme = [(min(son, p[1]) - max(bas, p[0]), p[2]) for p in parcalar]
        en_iyi = max(ortusme)
        return en_iyi[1] if en_iyi[0] >= 0 else None''','''        if bas is None:
            return self._ortalama(parcalar)
        ortak = [(max(bas, b), min(son, s), k) for b, s, k in parcalar if max(bas, b) <= min(son, s)]
        return self._ortalama(ortak) if ortak else None''')
d('''UYUMLU, KISMEN = 0.15, 0.30''','''HARIC = set()  # --haric=SOY ile dışarıda bırakılan soylar
UYUMLU, KISMEN = 0.15, 0.30''')
d('''            print(f"# {ad}: ortanca tau {statistics.median(d):.2f} ({len(d)} çift)")
''','''            print(f"# {ad}: ortanca tau {statistics.median(d):.2f} ({len(d)} çift)")
    oy = Sirala(veri, icerikli)
    yer = {n: oy.soy_konumlari(n) for n in range(1, 115)}
    print("# soyların ortak yerleri arasında tau")
    for a, b in combinations(sorted({s["soy"] for s in oy.bilgi.values()}), 2):
        ortak = [n for n in yer if a in yer[n] and b in yer[n]]
        if len(ortak) >= 20:
            print(f"#   {a} ile {b}: {tau([yer[n][a] for n in ortak], [yer[n][b] for n in ortak]):.2f} ({len(ortak)} sure)")
''')
d('''def komut_aralik(veri''','''def komut_katman(veri, arg, icerikli):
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


def komut_aralik(veri''')
d('''t["dayanak_turu"] in ("ayette-anilan-olay", "sebep-rivayeti", "okunma-rivayeti"):''','''t["dayanak_turu"] in ("ayette-anilan-olay", "sebep-rivayeti", "tarih-rivayeti", "okunma-rivayeti"):''')
d('''    KOMUTLAR[ad](''','''    KOMUTLAR[ad](''') if a.count("    KOMUTLAR[ad](")==1 else None
open(p,"w",encoding="utf-8").write(a)
