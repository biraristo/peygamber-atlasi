"""Bölüm denetiminin kayıtları, sure sure: sınanan bağlar, rivayet hükümleri, tarih sözleri ve iniş listeleri."""
import csv, json, re
from collections import defaultdict
from ortam import C, K


def tablo(ad):
    with open(f'{K}sistem/veri/{ad}.csv', encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def tablolar(ad, *kollar):
    return [x for kol in kollar for x in tablo(f'{ad}.{kol}')]


SONUC = {'ayakta': 'Dayanağı bulundu', 'gosterilemedi': 'Dayanağı gösterilemedi', 'curudu': 'Çürütüldü'}
GUVEN = {'yuksek': 'güçlü', 'orta': 'orta', 'dusuk': 'zayıf'}
SIHHAT = {'sahih': 'Sahih', 'hasen': 'Hasen', 'zayif': 'Zayıf', 'ihtilafli': 'Hükmü tartışmalı', 'hukum-bulunamadi': 'Hüküm bulunamadı'}
ZINCIR = {'kesintisiz': 'zinciri kesintisiz', 'kesik': 'zinciri kopuk', 'zincirsiz': 'zinciri verilmemiş'}

pasaj = {x['pasaj_id']: x for x in tablo('pasajlar.veri')}
birim = {x['birim_id']: x for x in tablo('nuzul_birimleri.veri')}
dil = {x['kaynak_id']: x['dil'] for x in tablolar('kaynaklar', 'veri', 'sistem', 'yayin', 'siralama')}
eser = {x['kaynak_id']: ', '.join(filter(None, (x['yazar'], x['ad']))) for x in tablolar('kaynaklar', 'veri', 'sistem', 'yayin', 'siralama')}
tanik = tablolar('taniklar', 'veri', 'sistem', 'yayin')
sureler = {n: dict(b=[], r=[], t=[], s=[], l=[]) for n in range(1, 115)}


# Tanığı olmayan rivayetlerden yalnız suresi ya da ayeti kaydında açıkça yazanlar
YER = {'R-musa-0007': (87, 1, 19), 'R-musa-0010': (87, 14, 15), 'R-musa-0015': (54, 45, 45), 'R-sistem-0018': (6, 52, 52)}
asil = defaultdict(dict)


def ekle(n, tur, satir, x, d):
    """Satırın sonuna aslının dilini yazar. Aslı ayrı dosyadadır, yalnız istenince iner."""
    if x['asil_metin'] and x['asil_metin'] != x.get('turkce'):
        asil[n][f"{tur}.{len(sureler[n][tur])}"] = x['asil_metin']
        satir.append(d)
    sureler[n][tur].append(satir)


def yer(x):
    y = pasaj.get(x['pasaj_id']) or birim[x['birim_id']]
    return int(y['sure_no']), int(y['ayet_bas']), int(y['ayet_son'])


for x in tablo('baglar.sistem'):
    n, b, e = yer(x)
    if x['ayet_bas']:
        b, e = int(x['ayet_bas']), int(x['ayet_son'] or x['ayet_bas'])
    durum = SONUC[x['sonuc']]
    if x['sonuc'] == 'ayakta':
        durum += ', güveni ' + GUVEN.get(x['guven'], x['guven'])
    sureler[n]['b'].append([b, e, x['iddia'], durum, x['gerekce'].replace('; kendim sayarak doğruladım', ''), x['rakip_aciklama']])

rivayet = {x['rivayet_id']: x for x in tablolar('rivayetler', 'veri', 'sistem')}
konum = defaultdict(set)
for x in tanik:
    if x['kok'] in rivayet:
        konum[x['kok']].add(yer(x))
    if x['katman'] == 'tarih' or not x['pasaj_id']:
        n, b, e = yer(x)
        ekle(n, 't' if x['katman'] == 'tarih' else 's', [b, e, eser[x['kaynak_id']], x['yer'], x['turkce']], x, dil[x['kaynak_id']])
for i, y in YER.items():
    konum[i].add(y)
for i, x in rivayet.items():
    hukum = ', '.join(filter(None, (SIHHAT[x['sihhat']], ZINCIR.get(x['isnad']))))
    for n, b, e in sorted(konum[i]):
        ekle(n, 'r', [b, e, x['ozet'], x['ilk_soyleyen'], hukum, x['hukmu_veren']], x, 'ar')

liste = {x['siralama_id']: x for x in tablo('siralamalar.siralama')}
sira = defaultdict(list)
for x in tablo('sira_degerleri.siralama'):
    if x['sira']:
        sira[int(x['sure_no']), x['siralama_id']].append((float(x['sira']), x['sira']))
for (n, i), l in sira.items():
    sureler[n]['l'].append([liste[i]['ad'], liste[i]['sahibi'], liste[i]['yil'], ', '.join(dict.fromkeys(s for _, s in sorted(l))) + ('. sıra, mushaf tertibi' if liste[i]['tur'] == 'mushaf-tertibi' else '. sıra')])

for n, x in sureler.items():
    x['l'].sort(key=lambda z: z[2])
    with open(f'{C}kayit/{n}.json', 'w', encoding='utf-8') as f:
        json.dump(x, f, ensure_ascii=False, separators=(',', ':'))
for n, x in asil.items():
    with open(f'{C}asil/k{n}.json', 'w', encoding='utf-8') as f:
        json.dump(x, f, ensure_ascii=False, separators=(',', ':'))
print('kayıt:', {k: sum(len(x[k]) for x in sureler.values()) for k in 'brtsl'}, 'yeri bulunmayan rivayet', [i for i in rivayet if not konum[i]])

# Sureler sayfası: her sıralama listesinin sureleri kendi sırasıyla dizilir
dizi, donemler = {}, defaultdict(set)
for x in tablo('sira_degerleri.siralama'):
    donemler[x['siralama_id']].add('Medine' if 'Medin' in x['donem'] else 'Mekke' if 'Mekke' in x['donem'] else '')


def yeri(x):
    """0 Mekke, 1 Medine, 2 listede yazmıyor. Yalnız Medine'yi adıyla ayıran listede öteki adlı dönemler Mekke'dir."""
    d = x['donem']
    if 'Medin' in d or 'Mekke' in d:
        return int('Medin' in d)
    if y := re.fullmatch(r'(6\d\d)-(6\d\d)', d):
        return 0 if int(y[2]) <= 622 else 1 if int(y[1]) >= 622 else 2
    return 0 if d and d != 'belirsiz' and donemler[x['siralama_id']] == {'Medine', ''} else 2


for x in tablo('sira_degerleri.siralama'):
    if x['sira']:
        dizi.setdefault(x['siralama_id'], []).append((float(x['sira']), int(x['sure_no']), yeri(x)))
tertip = []
for i, l in dizi.items():
    x, gor, cikti = liste[i], set(), []
    for _, n, d in sorted(l, key=lambda z: z[0]):
        if n not in gor:
            gor.add(n)
            cikti.append([n, d])
    if len(cikti) > 40:
        tertip.append({'id': i, 'ad': x['ad'], 'sahip': x['sahibi'], 'yil': int(x['yil']), 'tur': 'mushaf' if x['tur'] == 'mushaf-tertibi' else 'eski' if int(x['yil']) < 1800 else 'yeni', 'd': cikti,
                       'p': len(l) > len(gor), 'e': len({z[0] for z in l}) < len(gor) * .7})
tertip.sort(key=lambda t: t['yil'])
with open(C + 'tertip.json', 'w', encoding='utf-8') as f:
    json.dump(tertip, f, ensure_ascii=False, separators=(',', ':'))
print('sıralama', len(tertip), 'az sureli olduğu için dışarıda', len(dizi) - len(tertip))
