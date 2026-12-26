import json,csv,re,glob,collections
R="/mnt/project-files/sistem/"
# --- sureler.yer
p=R+"sema/sema.json"; s=json.load(open(p)); T={t["tablo"]:t for t in s["tablolar"]}; s["surum"]="1.5"
if not any(c["ad"]=="yer" for c in T["sureler"]["sutunlar"]):
    T["sureler"]["sutunlar"].append(dict(ad="yer",tip="secim",zorunlu=False,secenekler=["mekki","medeni","tartismali"],aciklama="Dönem adı veren soyların hepsi aynı yeri söylüyorsa o yer, yoksa tartismali. Listelerden hesaplanır"))
json.dump(s,open(p,"w"),ensure_ascii=False,indent=1)
soy={r["siralama_id"]:r for r in csv.DictReader(open(R+"veri/siralamalar.siralama.csv"))}
def yer(d):
    if "edine" in d: return "medeni"
    if "ekke" in d: return "mekki"
    m=re.fullmatch(r"(\d{3})-(\d{3})",d)
    if m: return "medeni" if int(m[1])>=622 else "mekki" if int(m[2])<=622 else None
D=collections.defaultdict(lambda:collections.defaultdict(collections.Counter))
for r in csv.DictReader(open(R+"veri/sira_degerleri.siralama.csv")):
    b=soy[r["siralama_id"]]
    if b["tur"]=="mushaf-tertibi" or b["kissa_icerigi_kullaniyor"]=="evet" or not yer(r["donem"]): continue
    D[int(r["sure_no"])][b["soy"]][yer(r["donem"])]+=1
p=R+"veri/sureler.sistem.csv"; S=list(csv.DictReader(open(p)))
for x in S:
    oy={c.most_common(1)[0][0] for c in D[int(x["sure_no"])].values()}
    x["yer"]=oy.pop() if len(oy)==1 else "tartismali"
with open(p,"w",newline="",encoding="utf-8") as f:
    w=csv.DictWriter(f,S[0].keys(),lineterminator="\n"); w.writeheader(); w.writerows(S)
for k in("medeni","tartismali"): print(k,[x["sure_no"]+" "+x["ad"] for x in S if x["yer"]==k])
# --- sina.kayma
p=R+"araclar/sina.py"; a=open(p,encoding="utf-8").read()
def d(x,y):
    global a
    assert a.count(x)==1,(a.count(x),x[:80]); a=a.replace(x,y)
i=a.index("def kayma_olc("); j=a.index("def komut_uyusma(")
a=a[:i]+'''def sure_birimleri(s, paylar):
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
    gozlenen, karisik, asan = spearman(konum, pay), list(pay), 0
    for _ in range(KARISTIRMA):
        rnd.shuffle(karisik)
        asan += abs(spearman(konum, karisik)) >= abs(gozlenen) - 1e-12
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
    sonuclar, ozgu = [], 0
    for soy in sorted(olcum):
        r, p, n = kayma_olc(olcum[soy], rnd)
        sonuclar.append((r, p))
        satir = f"{soy},{n},{r:+.2f},{olasilik(p)}"
        if soy in kontrol:
            kr, kp, _ = kayma_olc(kontrol[soy], rnd)
            alt, ust = fark_araligi(olcum[soy], kontrol[soy], rnd)
            ozgu += alt > 0 if r > 0 else ust < 0
            satir += f",{kr:+.2f},{olasilik(kp)},{alt:+.2f},{ust:+.2f}"
        print(satir)
    guclu = sum(p < 0.05 for _, p in sonuclar)
    ayni_yon = len({r > 0 for r, _ in sonuclar}) == 1
    if len(sonuclar) < 2:
        print("Sonuç: tek soyla karar verilemez.")
    elif not ayni_yon or guclu * 2 <= len(sonuclar):
        print(f"Sonuç: kayma gösterilemedi ({guclu}/{len(sonuclar)} soyda belirgin, yönler {'aynı' if ayni_yon else 'farklı'}).")
    elif ozgu * 2 <= len(sonuclar):
        print(f"Sonuç: kayma ayakta ({guclu}/{len(sonuclar)} soyda belirgin), ama bu peygambere özgü olduğu gösterilemedi ({ozgu}/{len(sonuclar)} soyda öteki peygamberlerden ayrılıyor).")
    else:
        print(f"Sonuç: kayma ayakta ({guclu}/{len(sonuclar)} soyda belirgin) ve öteki peygamberlerden ayrılıyor ({ozgu}/{len(sonuclar)} soyda).")


'''+a[j:]
d('''        if p and p["peygamber"] in peygamberler:
            boy''','''        if p and p["peygamber"] in peygamberler and (not YALNIZ_MEKKI or p["sure_no"] in mekki):
            boy''')
d('''    kodlanan = defaultdict(set)
''','''    mekki = {x["sure_no"] for x in veri["sureler"] if x.get("yer") == "mekki"}
    kodlanan = defaultdict(set)
''')
d('''HARIC = set()  #''','''YALNIZ_MEKKI = False  # --mekki ile kayma yalnız tartışmasız Mekkî surelerde ölçülür
HARIC = set()  #''')
d('''--haric=SOY bir soyu dışarıda bırakır: sonuç tek bir soya mı dayanıyor, böyle görülür.
''','''--haric=SOY bir soyu dışarıda bırakır: sonuç tek bir soya mı dayanıyor, böyle görülür.
--mekki kaymayı yalnız tartışmasız Mekkî surelerde ölçer: değişim Mekke içinde de var mı?
''')
d('''    HARIC.update(''','''    YALNIZ_MEKKI = "--mekki" in sys.argv
    HARIC.update(''')
open(p,"w",encoding="utf-8").write(a)
p=R+"araclar/test_sistem.py"; a=open(p,encoding="utf-8").read()
d('''self.assertIn("kayma ayakta", self''','''self.assertIn("öteki peygamberlerden ayrılıyor (3/3", self''')
d('''self.assertIn("özgü sayılamaz", self''','''self.assertIn("özgü olduğu gösterilemedi", self''')
open(p,"w",encoding="utf-8").write(a)
