"""olaylar-1.txt gibi elle yazılan olayları olaylar-yeni.json dosyasına çevirir ve denetler.

Kullanım: python3 cevir.py VERI_JSON [OLAY_KAYNAKLARI_JSON]
VERI_JSON zaman tünelinin veri.json dosyasıdır, sıra ve ad denetimi için gerekir.
"""
import json, re, sys
from pathlib import Path

BURA = Path(__file__).resolve().parent
EVRE = {'once', 'baslangic', 'baski', 'kayip', 'medine1', 'medine2', 'belirsiz'}
BELGE = {'coklu', 'tek', 'zayif', 'tartismali'}
NB = {
    'once': 'Kaynaklar yaklaşık bir zaman veriyor. Sırası buna göre.',
    'yil': 'Yılı siyer eserlerindeki sıraya göre verildi.',
    'diger': 'Kesin tarihi yok. Yılı yaklaşık, konusu yakın olan olayların yanına kondu.',
}


def oku(yol):
    olaylar, e = [], None
    for no, satir in enumerate(yol.read_text(encoding='utf-8').splitlines(), 1):
        if not satir.strip():
            continue
        if satir[0] == '@':
            a = satir[1:].split('|')
            e = dict(id=a[0], tur='Y', ad=a[1], yil=a[2], evre=a[3], yer=a[4], anl='', dt='',
                     kay=[], ki=[], yn=[], ay=[], var=[], yok=[], h=[], zi=['', '', ''],
                     nb=NB['yil'] if re.fullmatch(r'\d{3}', a[2]) else NB.get(a[3], NB['diger']), sonra=a[5], belge=a[6], kaynak=[])
            if len(a) > 7:
                e['ust'] = a[7]
            olaylar.append(e)
            continue
        kod, govde = satir[0], satir[2:].strip()
        a = govde.split('|')
        if kod == 'A':
            e['anl'] = govde
        elif kod == 'D':
            e['dt'] = govde
        elif kod == 'P':
            e['ki'] = [] if govde == '-' else [x.strip() for x in govde.split(';')]
        elif kod == 'K':
            eser, yer = a[0].split()
            e['kaynak'].append(dict(eser=eser, yer=yer, ne=a[1], ayrilik=a[2] if len(a) > 2 else '',
                                    okuma='kismi'))
        elif kod == 'H':
            e['h'].append(a[:3])
        elif kod == 'N':
            e['nb'] = govde
        elif kod == 'V':
            e['ayet_baglari'] = e.get('ayet_baglari', []) + [dict(ayet=a[0], aciklama=a[1])]
        else:
            raise SystemExit(f'{yol.name}:{no} bilinmeyen satır')
    return olaylar


def sirala(eski, yeni):
    """Yeni olayları eski sıranın içine yerleştirir."""
    sira = list(eski)
    son = {}
    for e in yeni:
        hedef = e['sonra']
        if hedef.startswith('<'):
            sira.insert(sira.index(hedef[1:]), e['id'])
        else:
            i = sira.index(son.get(hedef, hedef))
            sira.insert(i + 1, e['id'])
            son[hedef] = e['id']
    for e in yeni:
        i = sira.index(e['id'])
        e['zi'] = [sira[i - 1] if i else '', sira[i + 1] if i + 1 < len(sira) else '', '']
    return sira


def main():
    veri = json.loads(Path(sys.argv[1]).read_text(encoding='utf-8'))
    yeni = [e for y in sorted(BURA.glob('olaylar-*.txt')) for e in oku(y)]
    # Site bu olayları almış olabilir, eski listeden çıkar ki betik yeniden çalışabilsin.
    bizim = {(e['id'], e['ad']) for e in yeni}
    veri['olay'] = [x for x in veri['olay'] if (x['id'], x['ad']) not in bizim]
    eski = [x['id'] for x in veri['olay'] if x['tur'] != 'K']
    hata = []
    kimlik = [e['id'] for e in yeni]
    adlar = {x['ad'].lower() for x in veri['olay']}
    eserler = {}
    if len(sys.argv) > 2:
        eserler = json.loads(Path(sys.argv[2]).read_text(encoding='utf-8'))['eserler']
    for e in yeni:
        i = e['id']
        if i in {x['id'] for x in veri['olay']} or kimlik.count(i) > 1:
            hata.append(f'{i}: kimlik çakışıyor')
        if e['ad'].lower() in adlar:
            hata.append(f'{i}: ad çakışıyor')
        if e['evre'] not in EVRE or e['belge'] not in BELGE:
            hata.append(f'{i}: evre ya da belge değeri yanlış')
        if e['sonra'].lstrip('<') not in eski + kimlik or e.get('ust', eski[0]) not in eski + kimlik:
            hata.append(f'{i}: sonra ya da ust hedefi yok')
        if not (e['anl'] and e['dt'] and (e['kaynak'] or e['h'])):
            hata.append(f'{i}: eksik alan')
        if e['belge'] == 'coklu' and len(e['kaynak']) + len(e['h']) < 2:
            hata.append(f'{i}: çok kaynaklı denmiş, tek kaynak var')
        for k in e['kaynak']:
            if eserler and k['eser'] not in eserler:
                hata.append(f"{i}: eser yok {k['eser']}")
            if not re.fullmatch(r'\d+/\d+', k['yer']):
                hata.append(f"{i}: sayfa biçimi {k['yer']}")
            k['ad'] = eserler.get(k['eser'], {}).get('yazar', k['eser'])
        e['kay'] = [f"{k['ad']}, {k['yer'].split('/')[0]}. cilt" for k in e['kaynak'][:2]] or [h[0] for h in e['h'][:2]]
        e['yn'] = [y for y in e['yer'].split(', ') if y in veri['yer']]
        e['dn'] = ' ve '.join(dict.fromkeys([h[0].rsplit(' ', 1)[0] for h in e['h']])) or e['kaynak'][0]['ad']
    if hata:
        raise SystemExit('\n'.join(hata))
    sira = sirala(eski, yeni)
    cikti = dict(aciklama='Atlasta bulunmayan siyer olayları. Kaynakların yalnız ilgili parçası okundu.',
                 yeni_kisiler=sorted({k for e in yeni for k in e['ki']} - set(veri['kisi'])),
                 sira=sira, olaylar=yeni)
    (BURA / 'olaylar-yeni.json').write_text(json.dumps(cikti, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print(len(yeni), 'olay,', sum(len(e['kaynak']) for e in yeni), 'eser kaydı,',
          sum(len(e['h']) for e in yeni), 'hadis; kayıtsız kişi', len(cikti['yeni_kisiler']))


if __name__ == '__main__':
    main()
