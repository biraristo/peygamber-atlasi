#!/usr/bin/env python3
"""Atlasın olaylarını İrem'in haritasındaki yerlere bağlar.

Kullanım: python3 esle.py <veri.json> <harita-yerleri.json> <çıktı klasörü> [kaynak klasörü]
Kaynak klasörü siyer, hadis ve tefsir kollarının okumalarıdır (olaylar.json, hadis.json, tefsir.json);
verilirse kurallar o notlarda da aranır ve sayfada kaynağı yazmayan olayın dayanağı oradan alınır.
Olay eklendikçe, silindikçe ya da yeri değiştikçe yeniden çalıştırılır.
Kural tutmazsa olay kendi yerine düşer ve rapora yazılır; hiçbir şey sessizce atılmaz.
"""
import csv, json, os, re, sys
from pathlib import Path

BURASI = Path(__file__).resolve().parent
SIRA = {'kesin': 0, 'yaklasik': 1, 'tartismali': 2}
BAG = {'acik': 'kesin', 'cikarim': 'yaklasik', 'tartismali': 'tartismali'}
HARF = {'k': 'kesin', 'y': 'yaklasik', 'b': 'yaklasik'}


def tablo(ad):
    with open(BURASI / ad, encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter=';'))


def zayif(a, b):
    return a if SIRA[a] >= SIRA[b] else b


def yerleri_kur(harita):
    yerler = {}
    for s in tablo('yerler.csv'):
        if s['yer'] in yerler:
            raise SystemExit(f"yerler.csv: {s['yer']} iki kez yazılmış")
        if s['kesinlik'] not in SIRA:
            raise SystemExit(f"yerler.csv: {s['yer']} kesinliği geçersiz: {s['kesinlik']}")
        if s['harita_id']:
            if s['harita_id'] not in harita:
                raise SystemExit(f"yerler.csv: {s['harita_id']} haritada yok")
            n = harita[s['harita_id']]
            enlem, boylam = n['enlem'], n['boylam']
        else:
            enlem, boylam = float(s['enlem']), float(s['boylam'])
        yerler[s['yer']] = {'enlem': enlem, 'boylam': boylam, 'tur': s['tur'], 'duzey': s['duzey'],
                            'kesinlik': s['kesinlik'], 'dayanak': s['dayanak'], 'not': s['not'] or '',
                            'harita_id': s['harita_id'] or ''}
    return yerler


def kaynaklari_oku(klasor):
    """{olay: [okuma]}; okunmamış ("eslesme") kayıtlar alınmaz. Siyer önce, sonra hadis, sonra tefsir."""
    out = {}
    for ad in ('olaylar', 'hadis', 'tefsir'):
        yol = Path(klasor) / f'{ad}.json'
        if not yol.exists():
            continue
        d = json.load(open(yol, encoding='utf-8'))
        for olay, okumalar in d['olaylar'].items():
            for x in okumalar:
                if x.get('okuma') != 'eslesme':
                    e = d['eserler'][x['eser']]
                    out.setdefault(olay, []).append((f"{e['yazar']}, {x['yer']}", x.get('ne') or ''))
    return out


def olay_dayanagi(o, okumalar):
    """Olayı anlatan eserler (konumun kaynağı ayrı alandadır). En çok üç eser yazılır."""
    ks = [f'{k[0]}, {k[1]}' if k[1] else k[0] for k in o.get('ks', [])] or list(o.get('kay', []))
    ks = ks or [a for a, _ in okumalar] or [h[0] for h in o.get('h', [])]
    return '; '.join(list(dict.fromkeys(ks))[:3])


def main(veri_yolu, harita_yolu, cikti, kaynak=None):
    okuma = kaynaklari_oku(kaynak) if kaynak else {}
    dayanaksiz = []
    veri = json.load(open(veri_yolu, encoding='utf-8'))
    harita = json.load(open(harita_yolu, encoding='utf-8'))
    yerler, rapor = yerleri_kur(harita), []
    kurallar = {}
    for k in tablo('kurallar.csv'):
        if k['olay'] in kurallar:
            raise SystemExit(f"kurallar.csv: {k['olay']} iki kez yazılmış")
        kurallar[k['olay']] = k

    def yer_bul(ad):
        """Sayfanın yer adını noktaya çevirir. Tanınmayan yer sayfanın kendi noktasıyla girer."""
        if ad == 'Hicr':            # sayfada Hicr, Semûd'un yurdudur; Kâbe'deki Hicr değil
            ad = 'Hicr (Semûd)'
        if ad in yerler:
            return [ad]
        kayit = veri['yer'].get(ad, 'yok')
        if kayit == 'yok':
            rapor.append(f'YENİ YER, noktası yok: {ad}')
            return []
        if not kayit:
            return []
        if isinstance(kayit[0], str):
            return [y for u in kayit for y in yer_bul(u)]
        rapor.append(f'YENİ YER, sayfanın kendi noktası kullanıldı: {ad}')
        yerler[ad] = {'enlem': kayit[0], 'boylam': kayit[1], 'tur': 'olay',
                      'duzey': 'bolge' if kayit[2] == 'b' else 'nokta', 'kesinlik': HARF[kayit[2]],
                      'dayanak': 'Atlas sayfasının kendi noktası', 'not': kayit[3], 'harita_id': ''}
        return [ad]

    olaylar, noktasiz, gorulen = {}, [], set()
    for o in veri['olay']:
        if o.get('tur') == 'K':     # sure açıklamaları yer taşımaz
            continue
        gorulen.add(o['id'])
        k, adlar, bag, not_ = kurallar.get(o['id']), None, 'acik', ''
        if k:
            metin = ' '.join(str(o.get(a, '')) for a in ('ad', 'anl', 'dt'))
            metin += ' ' + ' '.join(ne for _, ne in okuma.get(o['id'], []))
            if o['yer'] != k['beklenen_yer']:
                rapor.append(f"KURAL ATLANDI, olayın yeri değişmiş: {o['id']} ({k['beklenen_yer']} → {o['yer']})")
            elif not re.search(k['anahtar'], metin):
                rapor.append(f"KURAL ATLANDI, metinde “{k['anahtar']}” yok: {o['id']}")
            else:
                adlar, bag, not_ = k['yerler'].split('+'), k['bag'], k['not']
                for a in adlar:
                    if a not in yerler:
                        raise SystemExit(f"kurallar.csv: {o['id']} için {a} yerler.csv'de yok")
        if adlar is None:
            adlar = list(dict.fromkeys(y for p in o['yer'].split(', ') for y in yer_bul(p.strip())))
        if not adlar:
            noktasiz.append(o['id'])
            continue
        dayanak = olay_dayanagi(o, okuma.get(o['id'], []))
        if not dayanak:
            dayanaksiz.append(o['id'])
            dayanak = 'Atlasın kendi metni; eser adı henüz yazılmadı'
        olaylar[o['id']] = [{'yer': a, 'enlem': yerler[a]['enlem'], 'boylam': yerler[a]['boylam'],
                             'duzey': yerler[a]['duzey'], 'kesinlik': zayif(yerler[a]['kesinlik'], BAG[bag]),
                             'dayanak': dayanak, 'konum_kaynagi': yerler[a]['dayanak'],
                             'not': ' '.join(x for x in (not_, yerler[a]['not']) if x)} for a in adlar]
    if dayanaksiz:
        rapor.append(f"KAYNAK ADI YOK ({len(dayanaksiz)}): {', '.join(dayanaksiz)}")
    for i in kurallar.keys() - gorulen:
        rapor.append(f'KURAL BOŞTA, olay silinmiş ya da adı değişmiş: {i}')

    kullanilan = {y['yer'] for l in olaylar.values() for y in l}
    cikti = Path(cikti)
    gecici = cikti / 'olay-yer.json.gecici'
    gecici.write_text(json.dumps({'olaylar': olaylar, 'noktasiz': noktasiz,
                                  'yerler': {a: y for a, y in yerler.items() if a in kullanilan}},
                                 ensure_ascii=False, indent=1), encoding='utf-8')
    os.replace(gecici, cikti / 'olay-yer.json')
    from collections import Counter
    say = Counter(min((y['duzey'] for y in l), key=['nokta', 'sehir', 'bolge'].index) for l in olaylar.values())
    print(f"{len(gorulen)} olay: {say['nokta']} noktaya, {say['sehir']} şehre, {say['bolge']} bölgeye bağlandı; "
          f"{len(noktasiz)} olayın yeri bilinmiyor ({', '.join(noktasiz)}).")
    print('\n'.join(sorted(set(rapor))) or 'Rapor temiz.')


if __name__ == '__main__':
    if len(sys.argv) not in (4, 5):
        raise SystemExit(__doc__)
    main(*sys.argv[1:])
