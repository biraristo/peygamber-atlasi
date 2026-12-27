"""Site derleyicisinin yolları. Metin dosyaları metin/, depoda başka yeri olmayan küçük veriler girdi/ içindedir."""
import glob, hashlib, json, os, subprocess, sys, tarfile, urllib.request
from pathlib import Path

S = str(Path(__file__).resolve().parent) + '/'
K = str(Path(__file__).resolve().parent.parent) + '/'
C = S + 'cikti/'          # yayımlanan dosyalar
G = S + '.gecici/'        # indirilen ve ara dosyalar, git görmez
TARAMA = K + 'kaynak-taramasi/'

# Ayet metni ve meal depoya konmaz, derlenirken sabit sürümden indirilir.
KURAN = ('https://registry.npmjs.org/quran-json/-/quran-json-3.1.2.tgz', 'd1454352cae9c7506d28d160486b2eb62472d45e36e01cee192d8ade889a6d49')
MEAL = ('https://raw.githubusercontent.com/fawazahmed0/quran-api/93e6f64925ae76273520d636fcaaf061129f2316/editions/tur-muslimshahin.json', '32440f7ebb833d2892a63f684a07c3d50fb54372e2827f5765edb932ebafd6c0')


def indir(adres, ozet, ad):
    yol = Path(G + ad)
    if not yol.exists() or hashlib.sha256(yol.read_bytes()).hexdigest() != ozet:
        for deneme in range(3):
            try:
                veri = urllib.request.urlopen(adres, timeout=90).read()
                break
            except OSError:
                if deneme == 2:
                    raise
        if hashlib.sha256(veri).hexdigest() != ozet:
            raise SystemExit(f'{ad}: indirilen dosya beklenen sürüm değil')
        yol.write_bytes(veri)
    return str(yol)


def oku(yol):
    with open(yol, encoding='utf-8') as f:
        return json.load(f)


def kuran():
    with tarfile.open(indir(*KURAN, 'kuran.tgz')) as t:
        return json.load(t.extractfile('package/dist/quran.json'))


def meal():
    return oku(indir(*MEAL, 'meal.json'))['quran']
