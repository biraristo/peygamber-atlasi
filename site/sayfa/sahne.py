"""Dönem manzaralarının ışık yollarını ve renklerini arayüze hazırlar. Görseller ve yollar sahne_ciz.py çıktısıdır."""
import glob, json, os, shutil
from ortam import C, S, oku

RENK = dict(once='#151836', baslangic='#332a57', baski='#4f1d21', kayip='#542a1d', medine1='#163326', medine2='#0e2a33')
isik = {}
os.makedirs(C + 'sahne', exist_ok=True)
for ad, renk in RENK.items():
    isik[ad] = {'renk': renk}
    for b in ('dik', 'yatay'):
        shutil.copy(f'{S}sayfa/sahne/{ad}-{b}.webp', C + 'sahne/')
        ham = oku(f'{S}sayfa/sahne/{ad}-{b}.json')
        bas = next(i for i, p in enumerate(ham) if p[2])
        n = []
        for x, y, _ in ham[bas:]:
            if y > 1000:
                break
            if n and y < n[-1][1] + 4:  # ışık hep aşağı iner, geri dönüp düğüm olmaz
                continue
            k = max(0, (y - 780) / 220)
            n.append((x + (500 - x) * k * k * (3 - 2 * k), y))
        n.append((500, 1000))
        h = round(n[0][1])
        # gökten inen ışık yolun başına yumuşakça bağlanır, dönemeçler eğriyle yuvarlanır
        d = f'M500 0V{max(0, h - 60)}Q500 {h - 14} {n[0][0]:.0f} {h}'
        for a, z in zip(n[1:], n[2:]):
            d += f'Q{a[0]:.0f} {a[1]:.0f} {(a[0] + z[0]) / 2:.0f} {(a[1] + z[1]) / 2:.0f}'
        isik[ad][b] = [h, d + 'L500 1000']
V = oku(C + 'veri.json')
V['isik'] = isik
with open(C + 'veri.json', 'w', encoding='utf-8') as f:
    json.dump(V, f, ensure_ascii=False, separators=(',', ':'))
