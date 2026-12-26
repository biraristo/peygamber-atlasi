p="/mnt/project-files/sistem/araclar/sina.py"; a=open(p,encoding="utf-8").read()
def d(x,y):
    global a
    assert a.count(x)==1,(a.count(x),x[:80]); a=a.replace(x,y)
d('"once": komut_once, "aralik"','"once": komut_once, "katman": komut_katman, "aralik"')
d('''    argumanlar = [a for a in sys.argv[1:] if a != "--icerikli"]
''','''    argumanlar = [a for a in sys.argv[1:] if not a.startswith("--")]
    HARIC.update(a.split("=", 1)[1] for a in sys.argv if a.startswith("--haric="))
''')
open(p,"w",encoding="utf-8").write(a)
p="/mnt/project-files/sistem/araclar/test_sistem.py"; a=open(p,encoding="utf-8").read()
d('''    def test_tau(self):''','''    def test_kismi_liste_olcege_oturur(self):
        veri = self.sirali_veri(lambda n: 0)
        veri["siralamalar"].append({**veri["siralamalar"][0], "siralama_id": "a3"})
        veri["sira_degerleri"].extend({**veri["sira_degerleri"][0], "siralama_id": "a3", "sure_no": str(n), "sira": str(n)} for n in range(1, 31))
        self.assertLess(sina.Sirala(veri).konum("a3", 30), 0.3)  # 30 surelik listenin sonu, 114'ün sonu değildir

    def test_parcali_liste_siralamayi_korur(self):
        veri = self.sirali_veri(lambda n: 0)
        satirlar = [x for x in veri["sira_degerleri"] if x["siralama_id"] == "c1" and x["sure_no"] == "50"]
        satirlar[0].update(ayet_bas="1", ayet_son="10")
        veri["sira_degerleri"].append({**satirlar[0], "ayet_bas": "11", "ayet_son": "20", "sira": "100"})
        s = sina.Sirala(veri)
        self.assertLess(s.konum("c1", 50, 1, 10), s.konum("c1", 50, 11, 20))

    def test_katman_sirasi(self):
        cikti = self.calistir(sina.komut_katman, self.sirali_veri(lambda n: 0), "musa")
        self.assertLess(cikti.index("005-001-010-musa"), cikti.index("110-001-010-musa"))

    def test_tau(self):''')
open(p,"w",encoding="utf-8").write(a)
