import unittest
from collections import Counter
from ayet import Atlas
from karsilastir import adresler


class EkDizin(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.a = Atlas()
        cls.e = cls.a.ek

    def test_sinir(self):
        for ar in [(114,1,7),(115,1,1),(11,31,27),(11,0,1)]:
            with self.assertRaises(ValueError):
                adresler(self.a.a,*ar)

    def test_olay_ve_eslesme(self):
        self.assertEqual(len(self.e.okuma),403)
        self.assertEqual(Counter(r['okuma'] for v in self.e.okuma.values() for r in v),{'kismi':2916})
        self.assertFalse(self.e.eslesme)
        self.assertEqual(len({r['eser'] for v in self.e.okuma.values() for r in v}),61)
        self.assertIn('tabhalife',self.e.eser)

    def test_siyer_aktarimi(self):
        from pathlib import Path
        from tempfile import TemporaryDirectory
        from ayet import oku, yaz
        with TemporaryDirectory() as tmp:
            yol=Path(tmp)
            self.e.aktar(yol,yaz)
            kayit=list(oku(yol/'Siyer_okuma.csv'))
            self.assertEqual(len(kayit),2916)
            self.assertEqual([r['bagli'] for r in kayit],
                             [r.get('bagli','') for rows in self.e.okuma.values() for r in rows])
            bos=yol/'Siyer_eslesme.csv'
            self.assertIn('olay,kaynak,eser,yer',bos.read_text(encoding='utf-8-sig'))
            self.assertEqual(list(oku(bos)),[])

    def test_izler(self):
        v=[s for ar in self.e.iz.values() for s in ar.values()]
        self.assertEqual((len(v),sum(map(len,v)),sum(any(r['indi'] for r in s) for s in v)),
                         (255,1351,216))
        self.assertEqual(self.e.iz.keys()-self.e.okuma.keys(),{'bedevisart'})
        self.assertTrue(any('okuma kaydı yok' in r['tur'] for r in self.a.a['22:11']['siyer_izi']))
        self.assertEqual(sum(bool(v['siyer_izi']) for v in self.a.a.values()),696)

    def test_metinler(self):
        self.assertEqual(len(self.e.kayit),436)
        self.assertEqual(sum(len(v['ayetler']) for v in self.e.kayit.values()),2424)
        self.assertEqual(sum(bool(v['arka_plan']) for v in self.a.a.values()),3517)
        self.assertEqual(sum(map(len,self.e.kaynak.values())),1140)
        self.assertTrue(any(m['okuma']=='acilmadi' for v in self.e.kaynak.values() for m,_ in v))

    def test_nuh(self):
        for k in ['6:51','6:52','6:53','6:54','18:28','11:29','26:114']:
            d = self.a.a[k]
            self.assertEqual(any(r['olay']=='yoksul' for r in d['siyer_izi']),k in ('6:52','6:53'))
            self.assertEqual(any(r['tur']=='açık atıf' for r in d['okuma']),k=='6:52')
        for kod in ['BG-nuh-0021','BG-nuh-0049']:
            self.assertEqual(self.a.bag[kod]['sonuc'],'gosterilemedi')

    def test_nispet(self):
        from ayet import D, oku
        from sistem import TanikDizini
        d = TanikDizini(self.a.v)
        rows = list(oku(D/'nispet.csv'))
        ids = {r['tanik_id'] for r in rows}
        self.assertEqual(len(ids),len(rows))
        self.assertEqual(Counter(r['kontrol'] for r in rows),{'metin':26,'nakil':1,'soru':1,'derleme':1,'dipnot':1})
        self.assertTrue(all(r['adres'] in self.a.a and
                            (not r['kitap'] or r['kitap'] in self.a.kitap) for r in rows))
        self.assertFalse(d.gecerli & ids)
        for no in ['BG-salih-0026','BG-suleyman-0002']:
            self.assertEqual(len(d.kumeler(self.a.bag[no]['taniklar'].split(';'))),2)
