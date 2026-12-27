"""Haritanın geniş (dünya) ve yakın (Hicaz ve öteki olay yerleri) arazi karelerini çizer.

Kullanım: python3 kare_ciz.py dunya | yakin. Yalnız harita görüntüsü değişince elle çalıştırılır, siteyi kurarken gerekmez.
Yükseklik: AWS Terrain Tiles. Renkler var olan karelerden (g0) ölçülür, böylece katmanlar birbirine benzer.
"""
import http.client, json, math, os, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import distance_transform_edt, gaussian_filter, map_coordinates

KARE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'kare/')
A = json.load(open(KARE + 'arazi.json'))
KX, T = A['kx'], 1024
ONBELLEK = '/tmp/dem/'


def kare(z, x, y):
    d = f'{ONBELLEK}{z}-{x}-{y}.png'
    if not os.path.exists(d):
        os.makedirs(ONBELLEK, exist_ok=True)
        for son in range(5):
            try:
                with urllib.request.urlopen(f'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png', timeout=60) as r:
                    veri = r.read()
                break
            except (OSError, http.client.HTTPException):
                if son == 4:
                    raise
                time.sleep(son + 1)
        with open(d + '.y', 'wb') as f:
            f.write(veri)
        os.replace(d + '.y', d)
    q = np.asarray(Image.open(d).convert('RGB')).astype('f4')
    return q[..., 0] * 256 + q[..., 1] + q[..., 2] / 256 - 32768


def yukseklik(z, lon0, lon1, lat0, lat1, res):
    """Boylam ve enlemi eşit aralıklı yükseklik ızgarası."""
    w, h = round((lon1 - lon0) * KX * res), round((lat1 - lat0) * res)
    n = 2 ** z * 256
    fx = (lon0 + (np.arange(w) + .5) / KX / res + 180) / 360 * n
    la = np.radians(lat1 - (np.arange(h) + .5) / res)
    fy = (1 - np.arcsinh(np.tan(la)) / math.pi) / 2 * n
    x0, x1, y0, y1 = int(fx[0] - 2) // 256, int(fx[-1] + 2) // 256, int(fy[0] - 2) // 256, int(fy[-1] + 2) // 256
    with ThreadPoolExecutor(16) as p:
        ks = list(p.map(lambda k: kare(z, *k), [(x, y) for y in range(y0, y1 + 1) for x in range(x0, x1 + 1)]))
    en = x1 - x0 + 1
    m = np.vstack([np.hstack(ks[i * en:(i + 1) * en]) for i in range(y1 - y0 + 1)])
    return np.vstack([map_coordinates(m, np.meshgrid(b - y0 * 256 - .5, fx - x0 * 256 - .5, indexing='ij'), order=1, output='f4') for b in np.array_split(fy, max(1, h // 500))])


def renk_olcegi():
    """g0 karelerinden yüksekliğe göre orta kara rengi."""
    g = Image.new('RGB', (A['genis'][0] // 4, A['genis'][1] // 4))
    for x in range(2):
        for y in range(2):
            g.paste(Image.open(f'{KARE}g0-{x}-{y}.webp').convert('RGB'), (x * A['t'], y * A['t']))
    im = np.asarray(g).astype('f4')
    e = yukseklik(6, A['lon0'], A['lon1'], A['lat0'], A['lat1'], 75)[:im.shape[0], :im.shape[1]]
    im = im[:e.shape[0], :e.shape[1]]
    s = np.array([-100, 50, 150, 300, 500, 700, 900, 1100, 1400, 1700, 2100, 2600, 3300, 4500])
    kara = im[..., 0] > im[..., 2] + 15
    r = [np.median(im[kara & (e >= a) & (e < b)], 0) for a, b in zip(s, s[1:])]
    return (s[1:] + s[:-1]) / 2, np.array(r), np.median(im[(e < -300) & ~kara], 0)


def boya(e, res, olcek, guc, z_kat):
    ort, r, deniz = olcek
    m = 111320 / res
    gy, gx = np.gradient(gaussian_filter(e, .6), m)
    gx, gy = gx * z_kat, gy * z_kat
    n = np.sqrt(1 + gx * gx + gy * gy)
    az, yk = math.radians(315), math.radians(45)
    isik = (-gx * math.sin(az) * math.cos(yk) + gy * math.cos(az) * math.cos(yk) + math.sin(yk)) / n
    c = np.stack([np.interp(e, ort, r[:, i]) for i in range(3)], -1)
    c *= (1 + guc * (isik - math.sin(yk)))[..., None].clip(.42, 1.28)
    return c, deniz


def deniz_boya(c, su, deniz, genislik):
    d = distance_transform_edt(su)
    k = np.exp(-d / genislik)[..., None]
    s = deniz * (1 - k) + np.array([134, 180, 192], 'f4') * k
    a = gaussian_filter(su.astype('f4'), .6)[..., None]
    return c * (1 - a) + s * a


def kaydet(c, ad, q):
    im = Image.fromarray(c.clip(0, 255).astype('u1'))
    top = 0
    for y in range(0, im.height, T):
        for x in range(0, im.width, T):
            d = f'{KARE}{ad}-{x // T}-{y // T}.webp'
            im.crop((x, y, min(im.width, x + T), min(im.height, y + T))).save(d, quality=q, method=6)
            top += os.path.getsize(d)
    print(ad, im.size, top // 1024, 'KB')
    return im


olcek = renk_olcegi()
if sys.argv[1] == 'dunya':
    lon0, lon1, lat0, lat1, res = -20, 120, -12, 62, 40
    e = yukseklik(6, lon0, lon1, lat0, lat1, res)
    maske = Image.new('L', (e.shape[1] * 2, e.shape[0] * 2), 1)
    for ad, deger in (('ne_50m_land', 0), ('ne_50m_lakes', 1)):  # kıyılar Natural Earth'ten: deniz 1, kara 0
        with urllib.request.urlopen(f'https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/{ad}.geojson', timeout=60) as r:
            for f in json.load(r)['features']:
                if deger and f['properties']['scalerank'] > 2:
                    continue
                g = f['geometry']
                for cok in g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]:
                    for k, halka in enumerate(cok):
                        ImageDraw.Draw(maske).polygon([((x - lon0) * KX * res * 2, (lat1 - y) * res * 2) for x, y, *_ in halka], fill=deger if not k else 1 - deger)
    su = np.asarray(maske.resize((e.shape[1], e.shape[0]), Image.NEAREST)) > 0
    c, d = boya(e, res, olcek, 1.0, 10)
    im = kaydet(deniz_boya(c, su, d, 3.5), 'w', 82)
    im.resize((im.width // 4, im.height // 4), Image.LANCZOS).save(KARE + 'dunya.webp', quality=82, method=6)
    A['dunya'] = dict(lon0=lon0, lat1=lat1, lon1=lon1, lat0=lat0, res=res, t=T, boy=list(im.size))
else:
    YAKIN = dict(yh=(38.4, 41.0, 20.7, 26.0), yk=(34.7, 36.1, 30.6, 32.4), yt=(36.0, 37.4, 27.8, 29.0), ys=(33.2, 34.6, 28.1, 29.6), yy=(43.6, 45.0, 14.8, 17.9))
    A['yakin'] = []
    for ad, (lon0, lon1, lat0, lat1) in YAKIN.items():
        res = 1500
        e = yukseklik(11, lon0, lon1, lat0, lat1, res)
        su = (e <= 0) & (ad != 'yk')
        if ad == 'yk':
            su = e < -425
        c, d = boya(e, res, olcek, 1.15, 2.2)
        im = kaydet(deniz_boya(c, su, d, 60) if su.any() else c, ad, 66)
        A['yakin'].append(dict(d=ad, lon0=lon0, lat1=lat1, res=res, t=T, boy=list(im.size)))
json.dump(A, open(KARE + 'arazi.json', 'w'))
