"""Dönem başlarındaki manzaralar: gerçek arazinin (AWS Terrain Tiles) yerden görünüşü.

Kullanım: python3 sahne_ciz.py <sahne> <genişlik> <yükseklik> <çıktı.png>. Yalnız manzara değişince elle çalıştırılır.
Yanına ışık yolunun ekrandaki noktalarını .json olarak yazar. numba, scipy ve Pillow gerekir.
"""
import io, json, math, os, sys, urllib.request
import numpy as np
from numba import njit, prange
from PIL import Image
from scipy.ndimage import gaussian_filter, map_coordinates as mc, zoom

a = lambda *x: np.array(x, 'f4')
# hedef: enlem, boylam. yon: bakılan yön. uz: hedefe uzaklık (m). kat: yükseklik çarpanı. gok: ufuktan tepeye renkler
SAHNE = {
 'once': dict(h=(21.4275, 39.8330), yon=20, uz=3300, yuk=150, kat=1.7, fl=1.25, cy=.50, az=250, yk=20, ay=.5,
   gok=(a(.33, .30, .44), a(.17, .20, .40), a(.09, .11, .27), a(.055, .068, .17)), isik=a(.62, .72, 1), taban=a(.50, .47, .52), dolgu=a(.14, .17, .36), son=a(.082, .094, .212)),
 'baslangic': dict(h=(21.4575, 39.8592), yon=215, uz=2300, yuk=130, kat=1.35, fl=1.15, cy=.52, az=100, yk=18, ay=1.0,
   gok=(a(1, .74, .50), a(.82, .48, .50), a(.44, .34, .60), a(.22, .19, .42)), isik=a(1, .70, .48), taban=a(.58, .48, .52), dolgu=a(.27, .22, .43), son=a(.20, .165, .34)),
 'baski': dict(h=(21.4190, 39.8420), yon=140, uz=2600, yuk=120, kat=1.7, fl=1.2, cy=.50, az=60, yk=32, ay=1.15,
   gok=(a(.98, .72, .47), a(.88, .47, .34), a(.60, .25, .25), a(.36, .14, .17)), isik=a(1, .76, .52), taban=a(.66, .42, .33), dolgu=a(.36, .15, .17), son=a(.31, .115, .13)),
 'kayip': dict(h=(21.3550, 40.2700), yon=70, uz=9000, yuk=500, kat=1.15, fl=1.35, cy=.48, az=285, yk=14, ay=1.2,
   gok=(a(1, .80, .52), a(.95, .56, .32), a(.66, .33, .27), a(.38, .20, .22)), isik=a(1, .66, .36), taban=a(.60, .45, .36), dolgu=a(.36, .20, .20), son=a(.33, .165, .115)),
 'medine1': dict(h=(24.5100, 39.6130), yon=8, uz=5200, yuk=70, kat=1.35, fl=1.35, cy=.50, az=110, yk=22, ay=1.1,
   gok=(a(.98, .88, .66), a(.62, .74, .62), a(.27, .49, .46), a(.12, .30, .29)), isik=a(1, .87, .62), taban=a(.56, .46, .38), dolgu=a(.13, .29, .25), son=a(.085, .20, .15)),
 'medine2': dict(h=(21.3549, 39.9840), yon=65, uz=2900, yuk=60, kat=1.5, fl=1.2, cy=.50, az=300, yk=18, ay=.8,
   gok=(a(.93, .78, .66), a(.50, .58, .68), a(.18, .36, .48), a(.07, .19, .28)), isik=a(1, .82, .66), taban=a(.48, .47, .48), dolgu=a(.10, .24, .32), son=a(.055, .165, .20)),
}
ad, W, H, cik = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
P = SAHNE[ad]
en, boy = P['h']
Zk, ALAN = 13, 30000 if P['uz'] > 6000 else 18000
mpp = 156543.034 * math.cos(math.radians(en)) / 2 ** Zk
yari = int(ALAN / 2 / mpp)
fx = (boy + 180) / 360 * 2 ** Zk * 256
fy = (1 - math.asinh(math.tan(math.radians(en))) / math.pi) / 2 * 2 ** Zk * 256


def kare(x, y):
    d = f'/tmp/dem/{Zk}-{x}-{y}.png'
    if not os.path.exists(d):
        os.makedirs('/tmp/dem', exist_ok=True)
        g = f'{d}.{os.getpid()}'
        open(g, 'wb').write(urllib.request.urlopen(f'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{Zk}/{x}/{y}.png', timeout=60).read())
        os.replace(g, d)
    q = np.asarray(Image.open(d).convert('RGB')).astype('f4')
    return q[..., 0] * 256 + q[..., 1] + q[..., 2] / 256 - 32768


x0, y0 = int(fx) - yari, int(fy) - yari
tx, ty = range(x0 // 256, (x0 + 2 * yari) // 256 + 1), range(y0 // 256, (y0 + 2 * yari) // 256 + 1)
w = np.vstack([np.hstack([kare(x, y) for x in tx]) for y in ty])
w = w[y0 - ty[0] * 256:, x0 - tx[0] * 256:][:2 * yari, :2 * yari]
Z = 3 if ALAN > 20000 else 4
h = zoom(gaussian_filter(w, .7), Z, order=3).astype('f4') * P['kat']
px = py = mpp / Z
N = h.shape[0]
R = np.random.default_rng(4)


def gur(o):
    n = int(N / o) + 3
    return zoom(R.standard_normal((n, n)).astype('f4'), (N / n + .02,) * 2, order=1 if o < 3 else 3)[:N, :N]


gy, gx = np.gradient(gaussian_filter(h, 3), py, px)
eg = np.clip(np.hypot(gx, gy), 0, 1.3)
d = 0
for o, s in ((26, 11), (12, 7), (6, 4), (3, 2.4), (1.5, 1.2)):
    d = d + s * (1 - 2 * np.abs(np.tanh(gur(o) * .8)))
h = (h + d * np.clip(eg * 1.7, .1, 1.7)).astype('f4')


def yer(e, n):
    return N / 2 + e / px, N / 2 - n / py


@njit(fastmath=True)
def hh(h, x, y):
    n = h.shape[0]
    if x < 1 or y < 1 or x >= n - 2 or y >= n - 2: return -1e4
    i, j = int(y), int(x); a, b = y - i, x - j
    return (h[i, j] * (1 - b) + h[i, j + 1] * b) * (1 - a) + (h[i + 1, j] * (1 - b) + h[i + 1, j + 1] * b) * a


@njit(parallel=True, fastmath=True)
def izle(h, W, H, ex, ey, ez, F, Rr, U, fl, cx0, cy0, px, son):
    t = np.full((H, W), -1., np.float32)
    for r in prange(H):
        for c in range(W):
            u = (c - cx0) / fl; v = (cy0 - r) / fl
            dx = F[0] + Rr[0] * u + U[0] * v; dy = F[1] + Rr[1] * u + U[1] * v; dz = F[2] + U[2] * v
            s = 20.; o = 20.
            while s < son:
                k = ez + dz * s - hh(h, ex + dx * s / px, ey - dy * s / px)
                if k > 2500 and dz > 0: break
                if k < 0:
                    a, b = o, s
                    for _ in range(8):
                        m = (a + b) / 2
                        if ez + dz * m < hh(h, ex + dx * m / px, ey - dy * m / px): b = m
                        else: a = m
                    t[r, c] = b; break
                o = s; s += max(3., k * .35, s * .002)
    return t


@njit(parallel=True, fastmath=True)
def golge(h, X, Y, Zz, m, L, px):
    o = np.ones(X.shape, np.float32)
    for r in prange(X.shape[0]):
        for c in range(X.shape[1]):
            if not m[r, c]: continue
            s = 10.; q = 1.
            while s < 5000:
                k = Zz[r, c] + 2 + L[2] * s - hh(h, X[r, c] + L[0] * s / px, Y[r, c] - L[1] * s / px)
                if k < 0: q = 0.; break
                q = min(q, k * 14 / s); s += max(6., k * .4)
            o[r, c] = q
    return o


yon = math.radians(P['yon'])
e, n = -math.sin(yon) * P['uz'], -math.cos(yon) * P['uz']
ex, ey = yer(e, n)
hz = float(hh(h, N / 2, N / 2))
ez = hh(h, ex, ey) + P['yuk']
F = np.array([-e, -n, 0.]); F /= np.linalg.norm(F)
Rr = np.array([F[1], -F[0], 0.]); U = np.array([0., 0., 1.])
fl = P['fl'] * (W if W < H else H * 1.15)
cx0, cy0 = W / 2, H * P['cy']
t = izle(h, W, H, ex, ey, ez, F, Rr, U, fl, cx0, cy0, px, ALAN * .8)
m = t > 0
cc, rr = np.meshgrid(np.arange(W), np.arange(H))
D = F[None, None] + Rr[None, None] * ((cc - cx0) / fl)[..., None] + U[None, None] * ((cy0 - rr) / fl)[..., None]
X, Y, Zz = ex + D[..., 0] * t / px, ey - D[..., 1] * t / py, ez + D[..., 2] * t
gy, gx = np.gradient(h, py, px)
nx, ny = -mc(gx, [Y, X], order=1, mode='nearest'), mc(gy, [Y, X], order=1, mode='nearest')
q = np.sqrt(nx * nx + ny * ny + 1); nx, ny, nz = nx / q, ny / q, 1 / q
az, yk = math.radians(P['az']), math.radians(P['yk'])
L = np.array([math.sin(az) * math.cos(yk), math.cos(az) * math.cos(yk), math.sin(yk)])
S = gaussian_filter(golge(h, X.astype('f4'), Y.astype('f4'), Zz.astype('f4'), m, L, px), .6)
ay = np.clip(nx * L[0] + ny * L[1] + nz * L[2], 0, 1) * S
ao = .4 + .6 * mc(np.clip(.5 + (h - gaussian_filter(h, 14)) / 40, 0, 1), [Y, X], order=1, mode='nearest')
taban = P['taban'] * (.85 + .3 * mc(np.clip(gur(5) * .5 + .5, 0, 1), [Y, X], order=1)[..., None])
k0, k1, k2, k3 = P['gok']
I = taban * ((P['dolgu'] * 1.5 * (.45 + .55 * nz)[..., None] + k0 * .12) * ao[..., None] + P['isik'] * ay[..., None] * P['ay'])
yy = np.clip((cy0 - rr) / (H * P['cy']), 0, 1)[..., None]
sk = np.where(yy < .22, k0 + (k1 - k0) * (yy / .22), np.where(yy < .55, k1 + (k2 - k1) * ((yy - .22) / .33), k2 + (k3 - k2) * np.clip((yy - .55) / .45, 0, 1)))
sis = 1 - np.exp(-np.clip(t - P['uz'] * .5, 0, None) / (P['uz'] * 2.6))
I = I * (1 - sis[..., None]) + (k0 * .45 + k1 * .45) * sis[..., None]
I = np.where(m[..., None], I, sk)
alt = np.clip((rr / H - .72) / .28, 0, 1)[..., None] ** 1.1
I = I * (1 - alt) + P['son'] * alt
I = np.clip(I + R.normal(0, .004, I.shape), 0, 1)
Image.fromarray((I * 255).astype('u1')).save(cik)
Q = []
for i in range(160):  # ışık yolu: hedefin önünden bakana doğru kıvrılır
    f = i / 159
    s = P['uz'] * (.86 - .84 * f ** .55)
    yan = math.sin(f ** .8 * 9.5) * s * .10 * (1 - f) ** .35
    x, y = ex + (F[0] * s + Rr[0] * yan) / px, ey - (F[1] * s + Rr[1] * yan) / py
    z = float(hh(h, x, y)); c, r = cx0 + yan / s * fl, cy0 - (z - ez) / s * fl
    gor = r >= H or t[int(min(max(r, 0), H - 1)), int(min(max(c, 0), W - 1))] > s * .93
    Q.append([round(c / W * 1000, 1), round(r / H * 1000, 1), int(gor)])
json.dump(Q, open(cik.rsplit('.', 1)[0] + '.json', 'w'))
print(ad, 'göz', round(ez), 'hedef', round(hz), 'gökte pay', round(float((~m).mean()), 2), 'yol', sum(z[2] for z in Q))
