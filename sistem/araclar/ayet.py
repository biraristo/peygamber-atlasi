"""Ayet, olay ve kaynak dizini. Ana araştırma kararlarını değiştirmez."""
from pathlib import Path
from collections import Counter, defaultdict
import argparse
import csv
import json

from karsilastir import Karsilastirma
from sistem import Veri, parcala

KOK = Path(__file__).resolve().parents[2]
D = KOK / 'sistem/ayetler'


def oku(yol):
    with yol.open(encoding='utf-8-sig',newline='') as f:
        for r in csv.DictReader(f):
            if None in r or None in r.values():
                raise ValueError(f'{yol} sütun sayısı yanlış: {r}')
            yield r


def aralik(r, kisa=False):
    s,b,e = ('sure','bas','son') if kisa else ('sure_no','ayet_bas','ayet_son')
    ilk,son = int(r[b]),int(r[e])
    if not 1 <= ilk <= son:
        raise ValueError(r)
    return [f'{r[s]}:{i}' for i in range(ilk,son+1)]


def sinir(r,kisa=False):
    a = aralik(r,kisa)
    return a[0]+('–'+a[-1].split(':')[1] if len(a)>1 else '')


def benzersiz(rows,k):
    d = {}
    for r in rows:
        if r[k] in d or not r[k]:
            raise ValueError(f'Çift veya boş {k}: {r[k]}')
        d[r[k]] = r
    return d


def yaz(p, rows, alanlar=None):
    with p.open('w',encoding='utf-8-sig',newline='') as f:
        w = csv.DictWriter(f,fieldnames=alanlar or list(rows[0]),lineterminator='\n')
        w.writeheader()
        for r in rows:
            w.writerow({k:("'"+v if isinstance(v,str) and v.startswith(('=','+','-','@')) else v)
                        for k,v in r.items()})


class Atlas:
    def __init__(self):
        self.v = v = Veri()
        self.sure = v.sozluk('sureler')
        self.ayet = {}
        for a in json.loads((KOK/'veri/calisma/metin/simple.json').read_bytes())['quran']:
            k = f"{a['chapter']}:{a['verse']}"
            if k in self.ayet or not a['text'].strip():
                raise ValueError(k)
            self.ayet[k] = a['text']
        beklenen = [f'{i}:{j}' for i in range(1,115)
                    for j in range(1,int(self.sure[str(i)]['ayet_sayisi'])+1)]
        if list(self.ayet)!=beklenen or len(beklenen)!=6236:
            raise ValueError('Mushaf adresleri tutarsız')
        self.a = {k:defaultdict(list) for k in self.ayet}
        self.kitap = benzersiz(oku(D/'arsiv.csv'),'kitap')
        self.ps = v.sozluk('pasajlar')
        self.olay = v.sozluk('siyer_olaylari')
        self.bag = v.sozluk('baglar')
        self.tanik = v.sozluk('taniklar')
        self.olaybag = defaultdict(list)
        self.birim = v.sozluk('nuzul_birimleri')
        self.z = list(oku(KOK/'devam/sure-donemleri/olaylar.csv'))
        self.istisna = []
        for line in (KOK/'devam/sure-donemleri/bolumler.txt').read_text(encoding='utf8').splitlines():
            if not line or line.startswith('#'):
                continue
            r = dict(zip('sure bas son soz yer ilk son_yil ne dayanak guven itiraz'.split(),line.split('|'),strict=True))
            self.istisna.append(r)
        for r in self.z + self.istisna:
            for k in aralik(r,True):
                self.a[k]['takvim' if 'sinif' in r else 'istisna'].append(r)
        for r in v['tarihler']:
            for k in aralik(self.birim[r['birim_id']]):
                self.a[k]['tarih'].append(r)
        for r in self.ps.values():
            for k in aralik(r):
                self.a[k]['pasaj'].append(r)
        for r in self.bag.values():
            p = self.ps[r['pasaj_id']]
            kapsam = p if not r['ayet_bas'] else dict(p,ayet_bas=r['ayet_bas'],ayet_son=r['ayet_son'])
            r['kapsam'] = sinir(kapsam)
            for k in aralik(kapsam):
                if p not in self.a[k]['pasaj']:
                    raise ValueError(r['bag_id'])
                self.a[k]['bag'].append(r)
            if r['olay_id']:
                self.olaybag[r['olay_id']].append(r)
        for r in v['ayet_motifleri']:
            k = self.ps[r['pasaj_id']]['sure_no']+':'+r['ayet']
            self.a[k]['motif'].append(r)
        for tablo in ['konular','okuma']:
            for r in oku(D/(tablo+'.csv')):
                self.a[r['adres']][tablo].append(r)
        self.baslik = benzersiz(oku(D/'basliklar.csv'),'kayit')
        self.derleme = benzersiz(oku(D/'derleme.csv'),'kayit')
        if self.derleme.keys()!=self.baslik.keys():
            raise ValueError('Derleme ile başlıklar farklı')
        for i,r in self.baslik.items():
            eski = self.derleme[i]
            if (r['parca']!=eski['parca'] or not r['baslik'] or not r['dizin']
                or (eski['adresler']!=r['dizin'] and not r['aciklama'])):
                raise ValueError(i)
            for k in parcala(r['dizin']):
                self.a[k]['rivayet'].append(r)
        self.kapsam = {}
        for r in oku(D/'kapsam.csv'):
            k = r['sure']+':'+r['ayet']
            ids = parcala(r['kitaplar'])
            if k in self.kapsam or len(set(ids))!=len(ids) or set(ids)-self.kitap.keys():
                raise ValueError(k)
            self.kapsam[k] = set(ids)
        if self.ayet.keys()!=self.kapsam.keys():
            raise ValueError('Eksik veya fazla başlık')
        self.iz = list(oku(D/'izler.csv'))
        for r in self.iz:
            no = r['kitap']
            for k in parcala(r['adresler']):
                if no not in self.kapsam[k]:
                    raise ValueError(f'{k} Q{no}')
                self.a[k]['ortak' if ';' in r['adresler'] else 'tek'].append(r)
        izler = Counter(r['kitap'] for r in self.iz)
        kitaplar = Counter(q for ids in self.kapsam.values() for q in ids)
        for no,r in self.kitap.items():
            if (int(r['iz']),int(r['baslik']))!=(izler[no],kitaplar[no]):
                raise ValueError('Arşiv sayıları Q'+no)

        self.ek = Karsilastirma(self.a)

    def durum(self,k):
        d = self.a[k]
        if d['okuma']:
            return 'İnceleme notu var'
        if d['rivayet'] or any(i in self.kapsam[k] for i in ('460','2919')):
            return 'Rivayet başlığını incele'
        if d['takvim'] or d['konular'] or any(b['duzey']=='olay' for b in d['bag']):
            return 'Olay kapsamını incele'
        if d['tek']:
            return 'Tek başlıkta arama izi'
        if d['ortak']:
            return 'Yalnız ortak başlıkta iz'
        return 'Ek kaynak ara'

    def rapor(self):
        print('Ayet sayısı',len(self.a),'· Sûre',len(self.sure))
        print('Arşiv dosyası',len(self.kitap),'· Metin parçası',sum(int(r['parca']) for r in self.kitap.values()),'· Dizin izi',len(self.iz))
        print('Derleme',len(self.baslik),'· Alternatif adresleme',sum(r['dizin']!=self.derleme[i]['adresler'] for i,r in self.baslik.items()))
        print('Siyer',len(self.olay),'· Takvim',len(self.z),'· Ayrı dönem önerisi',len(self.istisna))
        for t in ['okuma','rivayet','takvim','konular','istisna','pasaj','bag','siyer_izi','arka_plan','tek','ortak']:
            print(t, sum(bool(a[t]) for a in self.a.values()),'ayette')
        print('Tek başlıkta nüzûl kalıbı',sum(any(set(parcala(r['kalip']))-{'itiraz ihtimali'} for r in d['tek']) for d in self.a.values()))
        for k,v in Counter(self.durum(k) for k in self.a).items():
            print(k,v)

    def goster(self,k,iz=False):
        d = self.a[k]
        print(k,self.sure[k.split(':')[0]]['ad'],'·',self.durum(k))
        print(self.ayet[k])
        for ad in ('okuma','rivayet','takvim','konular','istisna','pasaj','tarih','bag','motif','siyer_izi','arka_plan'):
            for r in d[ad]:
                print(ad,' | '.join(v for i,v in r.items() if v and i!='_yer'))
        if iz:
            for r in d['siyer_izi']:
                for yer in self.ek.iz[r['olay']][r['kapsam']]:
                    print(self.ek.ad(yer), '· Otomatik iniş kalıbı', 'var' if yer['indi'] else 'saptanmadı')
            for r in d['arka_plan']:
                bilgi = self.ek.kayit[r['kimlik']]
                print('Ortak',bilgi['ortak'],'Fark',bilgi['fark'],bilgi.get('itiraz',''))
        for ad in ('tek','ortak'):
            print(ad,len(d[ad]),'dizin izi. Kanıt sayısı değildir.')
            if iz:
                for r in d[ad]:
                    print('Q'+r['kitap'],self.kitap[r['kitap']]['eser'],r['cilt'],r['sayfa'],r['kalip'],r['konu'],r['adresler'])

    def cikti(self,yol):
        yol.mkdir(parents=True,exist_ok=True)
        satirlar = []
        for k,d in self.a.items():
            s,a = k.split(':')
            satirlar.append(dict(sure=s,ad=self.sure[s]['ad'],ayet=a,durum=self.durum(k),
                metin=self.ayet[k],inceleme=' | '.join(r['inceleme'] for r in d['okuma']),
                derleme=' | '.join(r['kayit']+' '+r['baslik'] for r in d['rivayet']),
                takvim=' | '.join(sinir(r,True)+' '+r['olay_adi'] for r in d['takvim']),
                konu=' | '.join(dict.fromkeys(r['konu'] for r in d['konular'])),
                siyer_tarama=';'.join(r['olay']+' '+r['kapsam'] for r in d['siyer_izi']),
                arka_plan=';'.join(r['kimlik']+' '+r['kapsam'] for r in d['arka_plan']),
                pasaj=';'.join(r['pasaj_id'] for r in d['pasaj']),
                bag=';'.join(r['bag_id'] for r in d['bag']),
                tarihler=';'.join(r['tarih_id'] for r in d['tarih']),
                baslik_dosyasi=len(self.kapsam[k]),tek_iz=len(d['tek']),ortak_iz=len(d['ortak'])))
        self.ek.aktar(yol,yaz)
        yaz(yol/'Nispet.csv',list(oku(D/'nispet.csv')))
        yaz(yol/'Ayetler.csv',satirlar)
        yaz(yol/'Inceleme.csv',list(oku(D/'okuma.csv')))
        yaz(yol/'Takvim.csv',self.z)
        yaz(yol/'Ayrik_donem.csv',self.istisna)
        yaz(yol/'Derleme.csv',[dict(**r,orijinal=self.derleme[i]['adresler']) for i,r in self.baslik.items()])
        yaz(yol/'Siyer.csv',[dict(r,baglar=';'.join(b['bag_id'] for b in self.olaybag[i])) for i,r in self.olay.items()])
        for tablo,ad in [('baglar','Baglar'),('kaynaklar','Kaynaklar'),('rivayetler','Rivayetler'),('taniklar','Taniklar'),('pasajlar','Kissalar'),('tarihler','Tarihler')]:
            yaz(yol/(ad+'.csv'),[{k:v for k,v in r.items() if k!='asil_metin'} for r in self.v[tablo]])
        for ad in ['arsiv','izler','konular','kapsam']:
            yaz(yol/(ad+'.csv'),list(oku(D/(ad+'.csv'))))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('islem',help='rapor, 5:42, O-bedir, kalan veya aktar')
    p.add_argument('klasor',nargs='?',type=Path)
    p.add_argument('--iz',action='store_true')
    x = p.parse_args()
    a = Atlas()
    k = x.islem
    if k=='rapor':
        a.rapor()
    elif k=='aktar' and x.klasor:
        a.cikti(x.klasor)
    elif k=='kalan':
        for i in a.a:
            if not a.a[i]['okuma']:
                print(i,a.durum(i),sep='\t')
    elif k in a.ayet:
        a.goster(k,x.iz)
    elif k in a.olay:
        print(' | '.join(a.olay[k].values()))
        for b in a.olaybag[k]:
            print(b['bag_id'],b['kapsam'],b['iddia'],b['sonuc'],b['guven'],b['gerekce'])
    else:
        p.error('Geçersiz adres, olay veya eksik çıktı klasörü.')

if __name__=='__main__':
    main()
