"""Hayatı ve kıssalar sitesini depodaki verilerden kurar.  Kullanım: python3 site/derle.py  →  site/cikti/

Yalnız Python 3 gerekir. Cloudflare her güncellemede bunu kendisi çalıştırır (wrangler.jsonc).
"""
import hashlib, json, os, runpy, shutil, subprocess, sys
from ortam import C, G, K, S, oku

# Hatalı kayıt siteye çıkmaz: denetim geçmezse kurulum durur, yayındaki site olduğu gibi kalır
if subprocess.run([sys.executable, K + 'sistem/araclar/sistem.py', 'denetle'], stdout=subprocess.DEVNULL).returncode:
    sys.exit('Veri denetimi hatalı. Ayrıntı: python3 sistem/araclar/sistem.py denetle')
os.makedirs(G, exist_ok=True)
shutil.rmtree(C, ignore_errors=True)
for d in ('ayet', 'eser', 'tanik', 'harita', 'kayit', 'asil'):
    os.makedirs(C + d)
subprocess.run([sys.executable, K + 'sistem/araclar/arka_plan.py', 'site', G + 'arka-plan.json'], check=True)
os.chdir(S + 'metin')
sys.path[:0] = [S, S + 'sayfa']
runpy.run_path(S + 'kur.py')
runpy.run_path(S + 'kronoloji.py')
runpy.run_path(S + 'ek.py')
runpy.run_path(S + 'kayit.py')
runpy.run_path(S + 'sayfa/sahne.py')
runpy.run_path(S + 'sayfa/arayuz.py')
for f in os.listdir(S + 'harita/kare'):
    shutil.copy(S + 'harita/kare/' + f, C + 'harita/' + f)
for f in ('dik', 'yatay'):
    shutil.copy(f'{S}sayfa/{f}.webp', f'{C}kapak-{f}.webp')
for no, ad in (('12', 'gece'), ('28', 'vadi')):
    shutil.copy(f'{K}harita/{ad}.svg', f'{C}ders-{no}.svg')
olay = [o for o in oku(C + 'veri.json')['olay'] if o['tur'] != 'K']
# Açık sayfalar bu özete bakıp yeni sürümü haber verir
ozet = hashlib.sha256()
for d, _, adlar in sorted(os.walk(C)):
    for ad in sorted(adlar):
        with open(os.path.join(d, ad), 'rb') as f:
            ozet.update(ad.encode() + f.read())
with open(C + 'surum.json', 'w') as f:
    json.dump(ozet.hexdigest()[:16], f)
print(f"Site hazır: {len(olay)} olay, {sum(len(x) for _, _, x in os.walk(C))} dosya")
