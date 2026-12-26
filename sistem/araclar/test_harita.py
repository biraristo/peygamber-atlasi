"""Yer, metin ve iddia katmanlarını ayrı denetle."""
import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'harita'))
from derle import yukle, D, adresler


class Harita(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d=yukle()
        cls.m=cls.d['m']
        cls.v=cls.d['v']
        cls.y=cls.m['yer']

    def test_olcek(self):
        self.assertEqual(len(self.m['harita']),13)
        for i in self.m['harita']:
            self.assertEqual((D/(i+'.jpg')).read_bytes()[:2],b'\xff\xd8')
        self.assertEqual(len(self.y),224)
        self.assertEqual({i for i,x in self.y.items() if x.get('x',0) is None},
                         {'mekke.bezr','mekke.kuda','mekke.ukaz','mekke.mecenne'})
        for i,x in self.y.items():
            if x['grup']=='hicaz':
                h=self.m['harita']['hicaz']
                self.assertTrue(h['lat0']<=x['lat']<=h['lat1'] and h['lon0']<=x['lon']<=h['lon1'],i)
            elif x['x'] is not None:
                h=self.m['harita'][x['grup']+'-bolge']
                self.assertTrue(0<=x['x']-h['x0']<=h['w'] and 0<=x['z']-h['z0']<=h['h'],i)

    def test_yollar(self):
        self.assertEqual(len(self.m['yol']),9)
        self.assertTrue(self.m['yol']['hicret']['temsili'])
        for r in self.m['yol'].values():
            self.assertGreater(len(r['pts']),1)
            self.assertFalse(set(r['durak'])-self.y.keys())

    def test_kissa_siyer(self):
        self.assertEqual(len(self.d['ps']),439)
        self.assertEqual(len(self.d['b']),1204)
        self.assertEqual(len(self.d['olay']),56)
        for p in self.d['ps'].values():
            self.assertIn(p['birim_id'],self.d['tarih'])
        self.assertEqual(len({k for r in self.y.values() for k in r.get('ay',[])}),361)
        self.assertEqual(len({k for r in self.y.values() for k in r.get('olay',[])}),42)
        self.assertIn('17:59',self.y['mekke.safa']['ay'])
        self.assertIn('17:59',self.y['hicr']['ay'])
        self.assertEqual(self.d['b']['BG-salih-0019']['guven'],'orta')
        self.assertEqual(self.d['b']['BG-salih-0020']['sonuc'],'gosterilemedi')
        self.assertNotIn('3:123',self.y['uhud']['ay'])
        self.assertIn('3:123',self.y['bedir']['ay'])
        with self.assertRaises(ValueError):
            list(adresler('2:5-3'))

    def test_vahiy(self):
        self.assertEqual(len(self.v['ayet']),6236)
        self.assertEqual(len(self.v['konu']),4574)
        self.assertEqual(len(self.v['cc']),713)
        self.assertEqual(len(self.v['hadis']),485)
        self.assertEqual(len(self.v['eser']),173)
        self.assertEqual(len(self.v['yayin']),550)
        for x in self.v['konu'].values():
            self.assertFalse(set(x['ayetler'])-self.d['ayet'].keys())
        for a in self.v['ayet'].values():
            self.assertTrue(all(str(i) in self.v['kitap'] for i,_,_ in a['tarih']))
        self.assertEqual(sum(sum(x['say'].values()) for x in self.v['ayet'].values()),6195664)
