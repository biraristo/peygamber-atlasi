import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from incele import Atlas, oylama, duz
from sistem import TanikDizini, Veri
from test_sistem import veri_kur, TABAN


class Inceleme(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.a = Atlas(Veri())

    def test_aktaran_kaynak_sayilmaz(self):
        t = [dict(x) for x in TABAN["taniklar"]]
        t[0].update(soz_kimin="adiyla-aktarim")
        t[1].update(soz_kimin="adsiz-aktarim", kok=t[0]["tanik_id"])
        self.assertFalse(TanikDizini(veri_kur(taniklar=t)).gecerli)

    def test_eser_asli_uzerinden_birlesir(self):
        t = [dict(x) for x in TABAN["taniklar"]]
        t[0].update(kaynak_id="suyuti")
        t[1].update(kaynak_id="sevkani")
        t.append(dict(t[0],tanik_id="T-x-0003",kaynak_id="taberi",
                      soz_kimin="adiyla-aktarim",kok=t[0]["tanik_id"]))
        d = TanikDizini(veri_kur(taniklar=t))
        self.assertEqual(len(d.kumeler([t[1]["tanik_id"],t[2]["tanik_id"]])),1)

    def test_hareke_ve_yazim(self):
        self.assertEqual(duz("وفي طىّ"),duz("وفِي طَيِّ"))

    def test_iki_oy_esitlik(self):
        karar,oy,d=oylama(dict(a=1,b=2,c=4),dict(a=2,b=3,c=4))
        self.assertEqual((karar,oy["c"],d),("ilk önce",0,{"a":"yetersiz","b":"yetersiz"}))

    def test_ayri_oy(self):
        self.assertEqual(oylama(dict(a=1,b=2,c=4),dict(a=2,b=3,c=1))[2],{"c":"ilk önce"})

    def test_ayni_sure(self):
        with self.assertRaises(ValueError):
            self.a.sira("5:41","5:45")

    def test_ayet_araliklari(self):
        self.assertEqual(self.a.yer("43:63-65"),(43,63,65))
        with self.assertRaises(ValueError):
            self.a.yer("1:8")

    def test_aktarim_zinciri(self):
        self.assertEqual(self.a.d.kok["T-kissa-0424"],"T-sistem-0132")
        self.assertEqual(self.a.d.kok["T-kissa-0425"],"T-okuma-0065")
        self.assertEqual(self.a.d.kok["T-okuma-0266"],"T-kissa-0871")
        self.assertEqual(len(self.a.etki(self.a.b["BG-isa-0090"])[0]),1)

    def test_kaynak_eksiltme(self):
        gr,_,say,kritik=self.a.etki(self.a.b["BG-isa-0097"])
        self.assertEqual(len(gr),2)
        self.assertEqual(say["zemahseri-kessaf"],1)
        self.assertIn("derveze-hadis",kritik)

    def test_metin_eslesmesi_hukum_degildir(self):
        self.assertFalse(self.a.etki(self.a.b["BG-musa-0075"])[3])

    def test_ortak_ayet(self):
        self.assertTrue(any(x[0:3]==(2,133,133) and "BG-ishak-0040" in x for x in self.a.ortak()))

    def test_yeniden_uret(self):
        self.assertEqual(list(self.a.ortak()), list(self.a.ortak()))
