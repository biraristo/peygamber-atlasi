"""Tek bir kayıt dosyasını var olan CSV'lerin sonuna ekler: python3 betik/csv_ekle.py veri/kayit/05-komsu.txt

kayit.py bütün dosyaları baştan üretir; özet dosyalarının ilk üretim sınırları kayıtlı olmadığı için
yeniden çalıştırılamıyor. Bu betik eski satırlara ve numaralara dokunmaz. Aynı dosya yeniden
verilirse önceki satırlarının yerine yenisini koyar. Yalnız uzun biçimli T ve R satırlarını okur.
"""
import csv, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kayit import KATMAN, KY, S, YON, bul

KIM = {'kendi': 'yazarin-kendi-sozu', 'adiyla': 'adiyla-aktarim', 'adsiz': 'adsiz-aktarim', 'rivayet': 'rivayet'}


def oku(ad):
    with open(f'{S}/{ad}.csv', newline='') as f:
        r = csv.reader(f)
        return next(r), list(r)


def yaz(ad, bas, satirlar):
    y = f'{S}/{ad}.csv'
    with open(y + '.tmp', 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(bas)
        w.writerows(satirlar)
    os.replace(y + '.tmp', y)


def yer_adi(sure, ar):
    return f'{sure}:{ar[0]} tefsiri' if ar[0] == ar[1] else f'{sure}:{ar[0]}-{ar[1]} tefsiri'


def ana(dosya):
    kol = os.path.basename(dosya).split('.')[0].split('-', 1)[1]
    pasajlar = {p[0] for p in oku('pasajlar.veri')[1]}
    T, R, hata = [], [], []
    for n, l in enumerate(open(dosya), 1):
        p = l.rstrip('\n').split('|')
        if not l.strip() or l[0] == '#':
            continue
        if p[0] == 'T' and len(p) == 11:
            _, pid, kat, kit, yer, kim, kok, yon, ali, tr, nt = p
            s, a = map(int, yer.split(':'))
            met, ar = bul(kit, s, a, ali)
            if not met: hata.append(f'{n}: alıntı kaynakta yok: {yer} {ali[:60]}')
            if pid not in pasajlar: hata.append(f'{n}: pasaj yok: {pid}')
            if kat not in KATMAN or yon not in YON: hata.append(f'{n}: seçenek: {kat} {yon}')
            if (kim == 'rivayet') != kok.startswith('R-'): hata.append(f'{n}: kök: {kim} {kok}')
            if met:
                T.append([f'T-{kol}-{len(T) + 1:04d}', pid, '', kat, KY[kit][0], yer_adi(s, ar), met, tr, KIM[kim], kok, yon, 'cumle-okundu', nt])
        elif p[0] == 'R' and len(p) == 14:
            _, rid, oz, asil, ilk, tab, isn, sih, huk, kal, ol, nt, sy, ce = p
            kit, yer, ali = asil.split('@', 2)
            s, a = map(int, yer.split(':'))
            met, _ = bul(kit, s, a, ali)
            if not met: hata.append(f'{n}: {rid} metni kaynakta yok: {ali[:60]}')
            if not rid.startswith(f'R-{kol}-'): hata.append(f'{n}: kimlik başka kolun: {rid}')
            olay = f'Olay: {ol}' if ol and ol != 'yok' else ''
            R.append([rid, oz, met, ilk, tab, isn, sih, huk, kal, '', sy, ce, '; '.join(x for x in (nt, olay) if x)])
        else:
            hata.append(f'{n}: biçim ({len(p)} alan)')
    if len({r[0] for r in R}) != len(R): hata.append('yinelenen rivayet kimliği')
    if hata:
        sys.exit('\n'.join(hata) + f'\n{len(hata)} hata, hiçbir dosya yazılmadı')

    for ad, onek, yeni in (('taniklar.veri', f'T-{kol}-', T), ('rivayetler.veri', f'R-{kol}-', R)):
        bas, eski = oku(ad)
        yaz(ad, bas, [r for r in eski if not re.match(onek, r[0])] + yeni)

    # tanığı olan 'bulunamadi' ya da 'metin-yok' satırı 'bulundu' olur, hiç satır yoksa eklenir
    bas, arama = oku('aramalar.veri')
    yerler = {}
    for t in T:
        yerler.setdefault((t[1], t[4], t[3]), t[5])
    donen = 0
    var = set()
    for a in arama:
        k = tuple(a[:3])
        var.add(k)
        if k in yerler and a[3] in ('bulunamadi', 'metin-yok'):
            a[3:] = ['bulundu', f'Bulunduğu yer: {yerler[k]}']
            donen += 1
    ek = [[*k, 'bulundu', f'Bulunduğu yer: {y}'] for k, y in yerler.items() if k not in var]
    yaz('aramalar.veri', bas, arama + ek)
    print(f'tanık {len(T)}, rivayet {len(R)}, dönen arama {donen}, eklenen arama {len(ek)}')


if __name__ == '__main__':
    ana(sys.argv[1])
