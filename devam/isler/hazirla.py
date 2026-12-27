"""Olayların kaynak kayıtlarını paketler hâlinde kurulmuş siteden üretir: python3 site/derle.py && python3 devam/isler/hazirla.py

Paket numaraları sabittir: yeni olaylar yeni paketlere gider, eski paketlerin olayları yer değiştirmez.
"""
import json, re
from pathlib import Path

D = Path(__file__).parent
C = D.parent.parent / 'site/cikti'
ANA_BOY, BOY = 10, 20
oku = lambda y: json.loads((C / y).read_text(encoding='utf-8'))
V = oku('veri.json')
olay = [x for x in V['olay'] if x['tur'] != 'K']
eser = {}
for e in {x['evre'] for x in olay}:
    eser.update(oku(f'eser/{e}.json'))
var = {}
for p in sorted((D / 'paket').glob('*.md')):
    var[p.stem] = re.findall(r'^## (\S+)$', p.read_text(encoding='utf-8'), re.M)
eski = {i for l in var.values() for i in l}
for ana, boy in ((True, ANA_BOY), (False, BOY)):  # önce dönüm noktaları, küçük paketlerle
    yeni = [x['id'] for x in olay if ('an' in x) == ana and x['id'] not in eski]
    for i in range(0, len(yeni), boy):
        var[f'{len(var) + 1:02}'] = yeni[i:i + boy]
O = {x['id']: x for x in olay}
for no, idler in var.items():
    s = [f'# Paket {no}\n\nOlayların eldeki kaynak kayıtları. Yazma sırası ve kurallar GEMINI.md içinde.\n']
    for i in idler:
        x = O[i]
        s.append(f"## {i}\n\nAd: {x['ad']}\nTarih: {x['yil'] or 'bilinmiyor'}\nYer: {x['yer']}\nŞimdiki özet: {x['anl']}\nŞimdiki anlatım: {x.get('dt', '')}")
        if x['ay']:
            s.append('Ayetler: ' + '; '.join(f"{a[0]}:{a[1]}" + (f'-{a[2]}' if a[2] > a[1] else '') + (f' ({a[6]})' if len(a) > 6 and a[6] else '') for a in x['ay']))
        k = [f"- {r[0]}, {r[1]}: {r[2]}" + (f' [Ayrılık: {r[4]}]' if len(r) > 4 and r[4] else '') for r in eser.get(i, [[]])[0] if r[2]]
        k += [f'- {h[0]}: {h[2]}' for h in x.get('h', [])]
        s.append('Kaynak kayıtları:\n' + ('\n'.join(dict.fromkeys(k)) or '- Kayıt yok.') + '\n')
    (D / 'paket' / f'{no}.md').write_text('\n'.join(s), encoding='utf-8')
(D / 'olaylar.md').write_text('# Atlastaki olaylar\n\n' + '\n'.join(f"- {x['id']} | {x['ad']} | {x['yil']} | {x['yer']}" for x in olay) + '\n', encoding='utf-8')
print(len(var), 'paket', len(olay), 'olay')
