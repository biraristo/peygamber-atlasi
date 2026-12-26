"""Aralık, atıf ve teslim denetimleri."""
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile
import xml.etree.ElementTree as ET
from ayet import Atlas, aralik
from kitap import eser
from tara import tara


class Dizin(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d = Atlas()

    def test_ayetler(self):
        self.assertEqual(len(self.d.ayet),6236)
        self.assertEqual(len(self.d.sure),114)
        self.assertTrue(all(self.d.kapsam.values()))
        self.assertNotIn('96:20',self.d.a)
        self.assertTrue(all(self.d.a[k]['tarih'] for k in self.d.a))

    def test_kesik_aralik(self):
        for a in [44,45,47]:
            self.assertIn('M-083-1',[r['kayit'] for r in self.d.a['5:'+str(a)]['rivayet']])
        self.assertNotIn('M-083-1',[r['kayit'] for r in self.d.a['5:46']['rivayet']])
        with self.assertRaises(ValueError):
            aralik(dict(sure=5,bas=50,son=46),True)

    def test_ozgun_adres(self):
        for k,eski,yeni in [('M-119-1','9:109','9:108'),('M-171-1','49:18','49:17'),
                            ('M-097-1','6:161','6:160'),('M-196-1','93:5','93:4')]:
            self.assertEqual(self.d.derleme[k]['adresler'],eski)
            self.assertEqual(self.d.baslik[k]['dizin'],yeni)
        self.assertEqual(len(self.d.derleme),303)

    def test_ortak_baslik(self):
        a=self.d.a['5:46']
        self.assertFalse(any(r['kitap']=='460' for r in a['tek']))
        self.assertTrue(any(r['kitap']=='460' for r in a['ortak']))
        self.assertFalse(any(r['tur']=='açık atıf' for r in a['okuma']))

    def test_olaylar(self):
        self.assertEqual({b['bag_id'] for d in self.d.a.values() for b in d['bag']},set(self.d.bag))
        self.assertFalse(set(self.d.olaybag)-self.d.olay.keys())
        self.assertEqual({r['konu'] for r in self.d.a['3:121']['konular']},{'Bedir','Uhud'})

    def test_tarama(self):
        self.assertEqual(tara('أحد'),('',''))
        self.assertIn('Uhud',tara('يَوْمَ أُحُدٍ')[1])
        self.assertIn('nispet',tara('وَنَزَلَتْ فِي')[0])
        self.assertIn('ardından',tara('فَأَنْزَلَ اللَّهُ')[0])
        self.assertIn('itiraz ihtimali',tara('لم تنزل')[0])

    def test_kitap(self):
        with tempfile.TemporaryDirectory() as td:
            p=Path(td)/'atlas.epub'
            eser(self.d,p)
            with ZipFile(p) as f:
                self.assertEqual(f.namelist()[0],'mimetype')
                self.assertIsNone(f.testzip())
                kimlik,bag = {},[]
                for ad in f.namelist():
                    if ad.endswith(('xhtml','xml','opf')):
                        doc=ET.fromstring(f.read(ad))
                        ids=[e.get('id') for e in doc.iter() if e.get('id')]
                        self.assertEqual(len(set(ids)),len(ids))
                        kimlik[ad]=set(ids)
                        bag.extend(e.get('href') for e in doc.iter() if e.get('href'))
                self.assertEqual(sum(len(kimlik[f's{i}.xhtml']) for i in range(1,115)),6236)
                for hedef in bag:
                    if hedef.startswith('http'):
                        continue
                    dosya,_,i=hedef.partition('#')
                    self.assertIn(dosya,f.NameToInfo)
                    if i:
                        self.assertIn(i,kimlik[dosya])
