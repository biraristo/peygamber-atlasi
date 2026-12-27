"""Arayüzü birleştirir: index.html iskeletine stil.css, ana.js, yol.js, harita.js ve kapak görselini yerleştirir."""
import json, re
from ortam import C, S
import kapak


def metin(yol):
    with open(S + yol, encoding='utf-8') as f:
        return f.read()


harita = re.sub(r'^export ', '', metin('harita/harita.js'), flags=re.M).replace('SINIR = 90', 'SINIR = 24')
with open(C + 'kaynaklar.json', encoding='utf-8') as f:
    eser = sum(x['o'] != 'okunmadi' for x in json.load(f)['k'])
betik = metin('sayfa/ana.js').replace('//@@HARITA@@', harita).replace('//@@YOL@@', metin('sayfa/yol.js').replace('@@N@@', str(eser)))
sayfa = metin('sayfa/index.html').replace('@@STIL@@', metin('sayfa/stil.css')).replace('@@KAPAK@@', kapak.svg()).replace('@@BETIK@@', betik)
with open(C + 'index.html', 'w', encoding='utf-8') as f:
    f.write(sayfa)
