"""İki yardımcı dizin. Bir kayıt bir aralığa girince hüküm veya tarih kazanmaz."""
from collections import defaultdict
import json
from pathlib import Path
import arka_plan

D = Path(__file__).resolve().parents[2] / 'kaynak-taramasi/siyer'


def adresler(a, s, ilk, son):
    if not (1 <= ilk <= son and f'{s}:{son}' in a):
        raise ValueError(f'Geçersiz aralık {s}:{ilk}-{son}')
    return [f'{s}:{i}' for i in range(ilk, son+1)]


def baslik(s, ilk, son):
    return f'{s}:{ilk}' + (f'-{son}' if son != ilk else '')


class Karsilastirma:
    def __init__(self, a):
        veri = json.loads((D/'olaylar.json').read_bytes())
        self.eser = veri['eserler']
        # Yalnız arama çıktısındaki künye. Kaynak: siyer/araclar/eserler.py
        self.eser.setdefault('tabhalife', dict(yazar='Halîfe b. Hayyât', ad='et-Tabakāt'))
        self.okuma = defaultdict(list)
        self.eslesme = defaultdict(list)
        for olay, satirlar in veri['olaylar'].items():
            for r in satirlar:
                if r['eser'] not in self.eser or r['okuma'] not in ('kismi', 'eslesme'):
                    raise ValueError((olay,r))
                grup = self.okuma if r['okuma']=='kismi' else self.eslesme
                grup[olay].append(r)

        self.iz = json.loads((D/'baglar-siyer.json').read_bytes())['baglar']
        for olay, araliklar in self.iz.items():
            for aralik, yerler in araliklar.items():
                if not yerler or any(r['eser'] not in self.eser or
                                     type(r['indi']) is not bool for r in yerler):
                    raise ValueError((olay,aralik))
                (s, ilk, son), = arka_plan.ayet_araliklari(aralik)
                tur = 'İniş kalıbı adayı' if any(r['indi'] for r in yerler) else 'Ayet anımı adayı'
                if olay not in self.okuma:
                    tur += ' · okuma kaydı yok'
                for k in adresler(a,s,ilk,son):
                    a[k]['siyer_izi'].append(dict(olay=olay, kapsam=aralik, tur=tur))

        self.kunye, self.metin, kayitlar, bagli = arka_plan.derle()
        self.kayit = {}
        self.kaynak = defaultdict(list)
        for kimlik, _, no, aciklama in bagli:
            m = self.metin[no]
            if m['eser'] not in self.kunye:
                raise ValueError(no)
            self.kaynak[kimlik].append((m,aciklama))
        for r in kayitlar:
            i = r['arka_plan_id']
            if i in self.kayit or not r['ayetler'] or not self.kaynak[i]:
                raise ValueError(i)
            self.kayit[i] = dict(r, yazan=arka_plan.karsilastiranlar(r,self.metin,bagli))
            for ar in r['ayetler']:
                for k in adresler(a,*ar):
                    a[k]['arka_plan'].append(dict(kimlik=i,kapsam=baslik(*ar),konu=r['konu']))

    def ad(self, r):
        e = self.eser[r['eser']]
        return ' · '.join([e['yazar'],e['ad'],r['yer']])

    def aktar(self, yol, yaz):
        arka_plan.yaz(yol)
        for grup, dosya in [(self.okuma,'Siyer_okuma'),(self.eslesme,'Siyer_eslesme')]:
            # Son eşleşme de okunduğunda bile başlık kalsın. Bağlı kaynak
            # bilgisi her satırda bulunmadığından ilk satır şema olamaz.
            alanlar=['olay','kaynak','eser','yer','ne','ayrilik','okuma']
            alanlar+=['kok','bagli'] if dosya=='Siyer_okuma' else ['ayni','kok']
            yaz(yol/(dosya+'.csv'),[dict(olay=i,kaynak=self.ad(r),**r)
                for i,rows in grup.items() for r in rows],alanlar)
        yaz(yol/'Siyer_tarama.csv',[dict(olay=i,kapsam=ar,kaynak=self.ad(r),
            kismi_okuma_var=i in self.okuma,eser=r['eser'],yer=r['yer'],otomatik_inis_kalibi=r['indi'])
            for i,v in self.iz.items() for ar,rows in v.items() for r in rows])
