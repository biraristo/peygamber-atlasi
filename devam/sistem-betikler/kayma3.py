p="/mnt/project-files/sistem/araclar/sina.py"; a=open(p,encoding="utf-8").read()
def d(x,y):
    global a
    assert a.count(x)==1,(a.count(x),x[:80]); a=a.replace(x,y)
d('''    def konum(self, kimlik''','''    def yontem(self, soy):
        """Soy geleneğe mi (rivayet, derleme) yoksa metne mi (üslup, ayet uzunluğu, siyer eşlemesi) dayanıyor?

        Metne bakan soylar ortak bir varsayım taşır: kısa ayetli sure eskidir. Üçünün uyuşması üç ayrı kanıt sayılmaz.
        """
        turler = [b["tur"].startswith("nuzul-") for b in self.bilgi.values() if b["soy"] == soy]
        return "gelenek" if sum(turler) * 2 > len(turler) else "metin"

    def konum(self, kimlik''')
d('''        sonuclar.append((r, p))
''','''        sonuclar.append((r, p))
        guclu_yontem[s.yontem(soy)].append(p < 0.05)
''')
d('''    sonuclar, ozgu = [], 0
''','''    sonuclar, ozgu, guclu_yontem = [], 0, defaultdict(list)
''')
d('''    ayni_yon = len({r > 0 for r, _ in sonuclar}) == 1
''','''    ayni_yon = len({r > 0 for r, _ in sonuclar}) == 1
    zayif = [y for y, g in guclu_yontem.items() if sum(g) * 2 <= len(g)]
''')
d('''    elif ozgu * 2 <= len(sonuclar):''','''    elif zayif:
        print(f"Sonuç: tartışmalı; yön aynı ama {' ve '.join(zayif)} soylarında belirgin değil, yalnız ötekilere dayanıyor.")
    elif ozgu * 2 <= len(sonuclar):''')
open(p,"w",encoding="utf-8").write(a)
p="/mnt/project-files/sistem/araclar/test_sistem.py"; a=open(p,encoding="utf-8").read()
d('''    def test_soy_tek_oy(self):''','''    def test_yalniz_metin_soylarina_dayanan_kayma_tartismalidir(self):
        veri = self.sirali_veri(lambda n: n / 114)
        for x in veri["siralamalar"]:
            x["tur"] = "nuzul-rivayet" if x["soy"] == "a" else "uslup-olcumu"
        rnd = random.Random(3)
        yeni = {n: n + rnd.uniform(-90, 90) for n in range(1, 115)}
        for x in veri["sira_degerleri"]:
            if x["siralama_id"] in ("a1", "a2"):
                x["sira"] = str(yeni[int(x["sure_no"])])
        self.assertIn("tartışmalı", self.calistir(sina.komut_kayma, veri, "musa", "elci-kavmi"))

    def test_soy_tek_oy(self):''')
open(p,"w",encoding="utf-8").write(a)
