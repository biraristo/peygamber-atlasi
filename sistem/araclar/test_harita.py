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
        self.assertEqual(len(self.d['b']),1226)
        self.assertEqual(len(self.d['olay']),56)
        for p in self.d['ps'].values():
            self.assertIn(p['birim_id'],self.d['tarih'])
        self.assertEqual(len({k for r in self.y.values() for k in r.get('ay',[])}),371)
        self.assertEqual(len({k for r in self.y.values() for k in r.get('olay',[])}),48)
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

    def test_yusuf(self):
        rows=self.d['dersler']['12']
        self.assertEqual(len(rows),12)
        self.assertEqual([i for r in rows for i in range(int(r['bas']),int(r['son'])+1)],list(range(1,112)))
        notes=[]
        for i in range(1,112):
            k='12:'+str(i)
            t=[r for r in self.d['ayet'][k]['notlar'] if r['tur']=='yakın okuma']
            self.assertEqual(len(t),1)
            notes.append(t[0]['inceleme'])
            self.assertTrue(self.d['birlikte'][k])
            self.assertTrue(all(kk.startswith('12:') for kk in self.d['birlikte'][k]))
        self.assertEqual(len(set(notes)),111)
        self.assertIn('12:93',self.d['birlikte']['12:18'])

    def test_dokum(self):
        from denetle import tablolar
        r=tablolar(self.d)
        self.assertEqual([len(x) for x in r.values()],[6236,439,56,256,1343,2387])
        self.assertGreaterEqual(sum(bool(a['notlar']) for a in r['Ayetler']),239)
        self.assertEqual(sum(p['ikinci_tur']=='bekliyor' for p in r['Pasajlar']),439-len(self.d['ikinci']))
        self.assertEqual(sum(p['iddia'] for p in r['Pasajlar']),1226)
        self.assertEqual(sum(not o['konum'] for o in r['Olaylar']),8)
        self.assertTrue(all(o['konum'] or o['aciklama'] for o in r['Olaylar']))
        self.assertEqual(self.d['grup']['BG-salih-0026'],2)
        self.assertEqual(self.d['grup']['BG-suleyman-0002'],2)
        self.assertNotIn('O-kissa-istegi',self.y['mekke']['olay'])
        self.assertEqual(self.y['suayba']['olay'],['O-habes-1'])

    def test_editor(self):
        d=self.d['nispet']
        self.assertEqual(sum(map(len,d.values())),30)
        self.assertEqual(d['20:32'][0]['kontrol'],'dipnot')
        self.assertEqual(d['71:23'][0]['kontrol'],'derleme')
        self.assertEqual({r['kontrol'] for r in d['2:102']},{'metin','soru'})

    def test_kasas(self):
        rows=self.d['dersler']['28']
        self.assertEqual(len(rows),23)
        self.assertEqual([n for x in rows for n in range(int(x['bas']),int(x['son'])+1)],list(range(1,89)))
        metin=set()
        for n in range(1,89):
            k='28:'+str(n)
            t=[x for x in self.d['ayet'][k]['notlar'] if x['tur']=='yakın okuma']
            self.assertEqual(len(t),1)
            metin.add(t[0]['inceleme'])
            self.assertEqual(k in self.d['inis']['ayetler'],n in (55,83,86,88))
            self.assertTrue(self.d['birlikte'][k])
        self.assertEqual(len(metin),88)
        self.assertIn('12:21',self.d['birlikte']['28:9'])
        self.assertIn('28:23',self.y['medyen']['ay'])
        self.assertIn('28:29',self.y['tur']['ay'])
        self.assertEqual(self.d['b']['BG-musa-0141']['sonuc'],'ayakta')
        self.assertEqual(self.d['b']['BG-musa-0143']['sonuc'],'gosterilemedi')

    def test_ek_olaylar(self):
        ek=self.d['ekOlay']
        self.assertEqual(len(ek),256)
        self.assertEqual(sum(bool(r['harita']) for r in ek.values()),202)
        self.assertFalse(set(ek)&self.d['siyer'].keys())
        self.assertEqual({(i,k) for i,r in ek.items() for k in r['harita']},
                         {(i,k) for k,y in self.y.items() for i in y.get('ekOlay',[])})
        self.assertFalse(ek['necranates']['harita'])
        self.assertEqual(ek['necranates']['ayet_baglari'][0]['adres'],['85:'+str(n) for n in range(4,9)])
        self.assertEqual(sum(len(r.get('ayet_baglari',[])) for r in ek.values()),13)

    def test_rivayet_dizini(self):
        x=self.d['inis']
        self.assertEqual(len(x['ayetler']),748)
        self.assertEqual(len(x['eksik']),16)
        self.assertFalse(set(x['eksik'])&x['ayetler'].keys())
        rows=[r for grup in x['ayetler'].values() for r in grup]
        self.assertEqual(len(rows),1343)
        self.assertTrue(all(r['okuma']=='ikincil' for r in rows))
        self.assertTrue(all(b['eser'] in x['eserler'] for r in rows for b in r['kitaplar']))
        self.assertTrue(any(not r['sihhat'] for r in rows))
        self.assertTrue(any(r['sihhat']=='zayıf' for r in rows))

    def test_olay_kaynaklari(self):
        d=self.d['ekKaynak']
        self.assertEqual(len(d['eserler']),235)
        self.assertEqual(len(d['olaylar']),635)
        rows=[r for grup in d['olaylar'].values() for r in grup]
        self.assertEqual(len(rows),2387)
        self.assertEqual(sum(r['okuma']=='ikincil' for r in rows),6)
        self.assertEqual(sum(r['tur']=='hadis' for r in rows),1020)
