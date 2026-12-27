"""Çevrimdışı araştırma dökümü. İlk tur kararlarını veya ikinci tur kodlarını değiştirmez."""
from collections import defaultdict
from pathlib import Path
import sys
from derle import yukle
from ayet import yaz

def tablolar(d):
    pbag,obag,konum,yer=(defaultdict(list) for i in range(4))
    for i,b in d['b'].items():
        pbag[b['pasaj_id']].append(i)
        if b['olay_id']:obag[b['olay_id']].append(i)
    for i,y in d['m']['yer'].items():
        for o in y.get('olay',[]):konum[o].append(i)
        for k in y.get('ay',[]):yer[k].append(i)
    def bir(xs):return ' | '.join(dict.fromkeys(xs))
    def ozet(ids):
        bs=d['b']
        return dict(iddia=len(ids),destek=bir(i for i in ids if bs[i]['sonuc']=='ayakta'),
                    gosterilemedi=bir(i for i in ids if bs[i]['sonuc']=='gosterilemedi'),
                    curudu=bir(i for i in ids if bs[i]['sonuc']=='curudu'),
                    karsi_tanikli=bir(i for i in ids if bs[i]['karsi_taniklar']),
                    iki_kumeli_yorum=bir(i for i in ids if bs[i]['dayanak']=='mufessir' and d['grup'][i]==2))
    ayet=[]
    for k,a in d['ayet'].items():
        toplam,tek,ortak=a['izler']
        ayet.append(dict(adres=k,sure=d['v']['adi'][k.split(':')[0]]['tr'],durum=a['durum'],
            konu=bir(t['konu'] for t in a['notlar']),notlar=bir(t['inceleme'] for t in a['notlar']),
            birlikte=bir(d['birlikte'].get(k,[])),yerler=bir(yer[k]),eser_basligi=toplam,
            tek_ayet_izi=tek,ortak_baslik_izi=ortak,rivayet=len(a['riv']),takvim=len(a['t']),
            alternatif_tarih=len(a['ayri']),pasaj=bir(a['p']),**ozet(a['b'])))
    pasaj=[]
    for i,p in d['ps'].items():
        t=d['tarih'][p['birim_id']]
        pasaj.append(dict(pasaj=i,kisi=d['ad'][p['peygamber']],sahne=p['sahne'],
            ilk=p['ay'][0],son=p['ay'][-1],baslangic=t['en_erken'],bitis=t['en_gec'],
            ikinci_tur='örneklem' if i in d['ikinci'] else 'bekliyor',
            notlu_ayet=sum(bool(d['ayet'][k]['notlar']) for k in p['ay']),
            yerler=bir(y for k in p['ay'] for y in yer[k]),**ozet(pbag[i])))
    olay=[]
    for i,r in d['olay'].items():
        olay.append(dict(olay=i,ad=r['ad'],en_erken=r['en_erken'],en_gec=r['en_gec'],
            tarih_guveni=r['guven'],kaynaklar=r['kaynaklar'],konum=bir(konum[i]),
            aciklama=d['konum'].get(i,''),**ozet(obag[i])))
    ek=[dict(kimlik=i,ad=x['ad'],zaman=x['yil'],yer=x['yer'],isaret=bir(x['harita']),
             belge=x['belge'],kaynak=bir(x['kay']),ayet=bir(b['ayet'] for b in x.get('ayet_baglari',[])))
        for i,x in d['ekOlay'].items()]
    inis=[dict(adres=k,aktaran=t['kok'],kaynak=d['inis']['eserler'][t['eser']]['ad'],
               yer=t['yer'],okuma=t['okuma'],ozet=t['ne'],hukum=t['sihhat'],aciklama=t['sihhat_notu'],
               eslesme=t['dogrulama'],rivayet=t['rivayet']) for k,rows in d['inis']['ayetler'].items() for t in rows]
    kaynak=[dict(olay=i,tur=t['tur'],eser=d['ekKaynak']['eserler'][t['eser']]['ad'],
                 yer=t['yer'],okuma=t['okuma'],ozet=t['ne'],fark=t['ayrilik'])
            for i,rows in d['ekKaynak']['olaylar'].items() for t in rows]
    return {'Ayetler':ayet,'Pasajlar':pasaj,'Olaylar':olay,'EkOlaylar':ek,
            'InisRivayetleri':inis,'OlayKaynaklari':kaynak}

if __name__=='__main__':
    yol=Path(sys.argv[1])
    yol.mkdir(parents=True,exist_ok=True)
    for ad,rows in tablolar(yukle()).items():
        yaz(yol/(ad+'.csv'),rows)
        print(ad,len(rows))
