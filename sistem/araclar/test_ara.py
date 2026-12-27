"""Ara kaydı yalnızca geçici bir Git deposunda sınar."""
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'devam'))
import ara


class AraKayit(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.kok=Path(tmp.name).resolve()
        self.notlar=self.kok/'DEVAM.md'
        self.dosya=self.kok/'ders.csv'
        p=patch.multiple(ara.devir,KOK=self.kok,NOT=self.notlar)
        p.start()
        self.addCleanup(p.stop)
        ara.git('init','-q')
        ara.git('config','user.email','test@localhost')
        ara.git('config','user.name','Test')
        self.notlar.write_text('''<!-- atlas-devir -->
- Sıra = 2
- Durum = çalışılıyor
- Yazan = ChatGPT
- İş = MUSA-01
- Son kayıt = İlk ayet
- Sıradaki adım = İkinci ayet
- Dayanak = ders.csv
<!-- atlas-devir -->''')
        self.dosya.write_text('ilk')
        ara.git('add','DEVAM.md','ders.csv')
        sha=ara.git('commit-tree',ara.git('write-tree'),'-m','taban')
        ara.git('update-ref','HEAD',sha)
        self.bas=ara.oturum('ChatGPT')

    def test_kesinti(self):
        self.dosya.write_text('ikinci')
        diger=self.kok/'diger.md'
        diger.write_text('ayrı iş')
        ara.git('add','diger.md')
        index=ara.git('write-tree')
        a=ara.kaydet(self.bas,['ders.csv'])
        self.assertEqual(ara.git('show',a+':ders.csv'),'ikinci')
        self.assertNotIn('diger.md',ara.git('ls-tree','--name-only',a))
        self.assertIsNone(ara.kaydet(self.bas,['ders.csv']))
        self.dosya.write_text('üçüncü')
        b=ara.kaydet(self.bas,['ders.csv'])
        self.assertEqual(ara.git('rev-parse',b+'^'),a)
        self.assertEqual(ara.git('rev-parse','HEAD'),self.bas[0])
        self.assertEqual(ara.git('write-tree'),index)

    def test_sira_ve_yazar(self):
        with self.assertRaises(ValueError):
            ara.oturum('Claude')
        self.notlar.write_text(self.notlar.read_text().replace('Sıra = 2','Sıra = 3'))
        with self.assertRaises(ValueError):
            ara.kaydet(self.bas,['ders.csv'])

    def test_secim(self):
        (self.kok/'bag.md').symlink_to(self.dosya)
        for ad in ['.env','ham-metin/kitap.txt','../disari.md','bag.md','.git/config','.',str(self.dosya)]:
            with self.subTest(ad=ad),self.assertRaises(ValueError):
                ara.kaydet(self.bas,[ad])
