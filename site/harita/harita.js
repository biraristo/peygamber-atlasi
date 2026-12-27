/*
 * Atlas haritası: İrem'in gerçek arazi haritası üstünde siyer olayları ve peygamberlerin yerleri.
 *
 *   import {haritaKur, olaylariHazirla} from './harita.js'
 *   const h = await haritaKur(kap, {olaylar, peygamberYerleri, adlar, donem, secili, olaySec, peygamberSec, kok})
 *   h.guncelle({donem, secili}); h.kapat();
 *
 * olaylar           olaylariHazirla(veri.olay, olayYerJson) sonucu
 * peygamberYerleri  peygamber-yer.json; adlar: veri.ad (anahtar → görünen ad)
 * donem             '' (hepsi) ya da once | baslangic | baski | kayip | medine1 | medine2 | belirsiz
 * secili            {olay: id} | {peygamber: anahtar} | null
 * kok               görüntü klasörü, sonunda "/" ile (varsayılan 'harita/')
 *
 * Dışarıdan hiçbir şey yüklenmez. Yalnız ekranda görünen kareler istenir.
 */
const RENK = {once: '#171b38', baslangic: '#4a3f75', baski: '#8a3b3a', kayip: '#9c4f24', medine1: '#2c6446', medine2: '#1c5560', belirsiz: '#4b4a55'};
const SOZ = {kesin: 'Yeri kesin', yaklasik: 'Yeri yaklaşık', tartismali: 'Yeri tartışmalı', gelenek: 'Gelenekte gösterilen yer'};
const DERECE = ['kesin', 'yaklasik', 'gelenek', 'tartismali'];
const HAZIR = {
  dunya: ['Dünya', -11.9, 61.9, 5, 75], hepsi: ['Hepsi', 10.6, 42.4, 25, 59.5], hicaz: ['Hicaz', 20.6, 28.6, 36.2, 42.4],
  mekke: ['Mekke', 21.4125, 21.4345, 39.813, 39.837], medine: ['Medine', 24.425, 24.512, 39.565, 39.655],
};
const NS = 'http://www.w3.org/2000/svg';
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'}[c]));
const sinirla = (v, a, b) => Math.min(b, Math.max(a, v));

/** veri.json'daki olaylarla olay-yer.json'u birleştirir. Yeri bilinmeyen olaylar "yerler: []" ile kalır. */
export function olaylariHazirla(olay, olayYer) {
  return olay.filter(o => o.tur !== 'K').map(o => ({id: o.id, ad: o.ad, yil: o.yil || '', evre: o.evre, yerler: olayYer.olaylar[o.id] || []}));
}

const STIL = `
.mh{position:relative;overflow:hidden;background:#4a6e85;color:#2b2822;font:inherit;touch-action:none;user-select:none;-webkit-user-select:none;isolation:isolate;min-height:320px;height:100%}
.mh *{box-sizing:border-box}
.mh canvas{position:absolute;inset:0;width:100%;height:100%;outline-offset:-4px;cursor:grab}
.mh canvas:active{cursor:grabbing}
.mh :focus-visible{outline:3px solid #ffd166;outline-offset:2px}
.mh canvas:focus-visible{outline-offset:-4px}
.mh button{font:inherit;color:inherit;margin:0;cursor:pointer}
.mh-im{position:absolute;inset:0;pointer-events:none;overflow:hidden}
.mh-i{position:absolute;left:0;top:0;width:44px;height:44px;margin:-22px 0 0 -22px!important;padding:0;border:0;background:none;pointer-events:auto;display:grid;place-items:center}
.mh-i svg{display:block;overflow:visible;filter:drop-shadow(0 1px 2px rgba(30,20,10,.45))}
.mh-i text,.mh-g text{font-weight:600;fill:#2b2822;text-anchor:middle;dominant-baseline:central}
.mh-i.sec{z-index:3}
.mh-i.sec svg{filter:drop-shadow(0 0 5px #ffd166) drop-shadow(0 0 2px #ffd166)}
.mh-ad{position:absolute;top:50%;left:calc(50% + var(--r) + 4px);transform:translateY(-50%);white-space:nowrap;font-size:13px;line-height:1.15;font-weight:600;color:#2b2010;pointer-events:none;
 text-shadow:0 0 3px #fdf3dc,0 0 3px #fdf3dc,0 0 5px #fdf3dc,0 0 7px #fdf3dc}
.mh-ad.sol{left:auto;right:calc(50% + var(--r) + 4px)}
.mh-ad[hidden]{display:none}
.mh-ust{position:absolute;left:8px;right:8px;top:8px;display:flex;flex-wrap:wrap;gap:6px;pointer-events:none}
.mh-ust>div{display:flex;border-radius:22px;overflow:hidden;background:#fffdf8;box-shadow:0 1px 5px rgba(30,20,10,.3);pointer-events:auto}
.mh-ust button,.mh-sag button{min-width:44px;min-height:44px;border:0;background:#fffdf8;padding:0 13px;font-size:14px}
.mh-ust button[aria-pressed=true]{background:#171b38;color:#fffdf8}
.mh-ust button:focus-visible,.mh-sag button:focus-visible{outline-offset:-4px}
.mh-sag{position:absolute;right:8px;bottom:30px;display:grid;border-radius:14px;overflow:hidden;box-shadow:0 1px 5px rgba(30,20,10,.3)}
.mh-sag button{font-size:22px;line-height:1;padding:0;width:44px}
.mh-sag button+button{border-top:1px solid #ddd4c2}
.mh-sag button:disabled{color:#a59d8f}
.mh-alt{position:absolute;left:8px;bottom:6px;font-size:11px;color:#2b2010;pointer-events:none;text-shadow:0 0 3px #fdf3dc,0 0 4px #fdf3dc,0 0 6px #fdf3dc}
.mh-alt i{display:block;height:5px;border:1.5px solid #2b2010;border-top:0;margin-bottom:2px;box-shadow:0 1px 3px #fdf3dc}
.mh-p{position:absolute;z-index:5;left:8px;bottom:8px;width:min(380px,calc(100% - 16px));max-height:min(62%,460px);overflow:auto;overscroll-behavior:contain;background:#fffdf8;border-radius:16px;
 padding:14px 16px 12px;box-shadow:0 4px 18px rgba(30,20,10,.4);touch-action:pan-y;user-select:text;-webkit-user-select:text}
.mh-p[hidden]{display:none}
.mh-p h3{margin:0 44px 2px 0;font-size:18px;line-height:1.25}
.mh-p p{margin:4px 0 8px;font-size:14px;line-height:1.45}
.mh-p .kk{display:inline-block;font-size:13px;font-weight:600;border-radius:12px;padding:2px 9px;border:1.5px solid #6b6355;margin:2px 0 4px}
.mh-p .kk.tartismali{border-style:dashed}.mh-p .kk.yaklasik,.mh-p .kk.gelenek{border-style:dotted}
.mh-p .x{position:absolute;right:6px;top:6px;width:44px;height:44px;border:0;background:none;font-size:24px;line-height:1}
.mh-p ul{list-style:none;margin:8px 0 0;padding:0}
.mh-p li{border-top:1px solid #e6dfcf}
.mh-p li>button{display:block;width:100%;min-height:44px;padding:9px 2px 9px 18px;border:0;background:none;text-align:left;font-size:15px;line-height:1.3;position:relative}
.mh-p li>button::before{content:"";position:absolute;left:0;top:15px;width:10px;height:10px;border-radius:50%;background:var(--c)}
.mh-p li>button.pb::before{border-radius:0;transform:rotate(45deg);background:#ffd166;outline:1.5px solid #171b38}
.mh-p li small{display:block;font-size:13px;color:#5d5648;line-height:1.4}
.mh-p li>small{padding:0 0 9px 18px}
.mh-p summary{min-height:44px;display:flex;align-items:center;cursor:pointer;font-size:14px;font-weight:600}
.mh-g{display:grid;grid-template-columns:44px 1fr;gap:9px 8px;margin:10px 0 12px;align-items:center;font-size:14px}
.mh-g svg{justify-self:center;overflow:visible}
@media (max-width:480px){.mh-ust button{padding:0 11px;font-size:13px}}
`;

/** Yer işareti. Olay: yuvarlak, peygamber: baklava. Kenar çizgisi yerin ne kadar bilindiğini söyler. */
function isaret({tur, derece, pay, sayi, r}) {
  const kenar = {kesin: '', yaklasik: '3 3', gelenek: '1 3', tartismali: '6 4'}[derece];
  const kalin = 2.4, s = `width="${2 * r + 4}" height="${2 * r + 4}" viewBox="${-r - 2} ${-r - 2} ${2 * r + 4} ${2 * r + 4}" aria-hidden="true"`;
  const yazi = sayi > 1 ? sayi : derece === 'tartismali' ? '?' : '';
  if (tur === 'p') {
    const q = r * .98;
    return `<svg ${s}><path d="M0 ${-q}L${q} 0 0 ${q} ${-q} 0Z" fill="${derece === 'kesin' ? '#ffd166' : '#fff3d0'}" stroke="#171b38" stroke-width="${kalin}" ${kenar && `stroke-dasharray="${kenar}"`}/>${yazi ? `<text font-size="12">${yazi}</text>` : ''}</svg>`;
  }
  const R = r - 2, C = 2 * Math.PI * R;
  let a = 0, h = '';
  const parca = Object.entries(pay);
  if (kenar || parca.length === 1) {
    const renk = parca.sort((x, y) => y[1] - x[1])[0][0];
    h = `<circle r="${R}" fill="none" stroke="${RENK[renk]}" stroke-width="${kalin + 1.2}" ${kenar && `stroke-dasharray="${kenar}"`}/>`;
  } else {
    const top = parca.reduce((t, x) => t + x[1], 0);
    for (const k of Object.keys(RENK)) if (pay[k]) {
      const u = pay[k] / top * C;
      h += `<circle r="${R}" fill="none" stroke="${RENK[k]}" stroke-width="4" stroke-dasharray="${u} ${C - u}" stroke-dashoffset="${-a}" transform="rotate(-90)"/>`;
      a += u;
    }
  }
  const dolu = !yazi && parca.length === 1 && derece === 'kesin';
  return `<svg ${s}><circle r="${R}" fill="${dolu ? RENK[parca[0][0]] : '#fffdf8'}"/>${h}${yazi ? `<text font-size="${sayi > 99 ? 12 : 13}">${yazi}</text>` : ''}</svg>`;
}

export async function haritaKur(kap, secenek = {}) {
  const {olaylar = [], peygamberYerleri = [], adlar = {}, olaySec = () => {}, peygamberSec = () => {}, kok = 'harita/'} = secenek;
  let donem = secenek.donem || '', secili = secenek.secili || null;
  const al = async d => {const y = await fetch(kok + d); if (!y.ok) throw new Error(`Harita dosyası okunamadı: ${d} (${y.status})`); return y.json()};
  const [A, C] = await Promise.all([al('arazi.json'), al('cizgi.json')]);
  if (!kap.isConnected && !kap.ownerDocument) throw new Error('Harita için kutu bulunamadı');

  // ---- ölçek: 1 birim = derecenin 300'de biri; x boylam, y güneye doğru
  const X = lo => (lo - A.lon0) * A.kx * A.res, Y = la => (A.lat1 - la) * A.res;
  const [GW, GH] = A.genis;
  const kok_ = document.createElement('div');
  kok_.className = 'mh';
  kok_.setAttribute('role', 'region');
  kok_.setAttribute('aria-label', 'Harita');
  kok_.innerHTML = `<style>${STIL}</style><canvas tabindex="0" role="application" aria-label="Harita. Ok tuşlarıyla kaydırın, artı ve eksiyle yakınlaştırın."></canvas>
<div class="mh-im"></div>
<div class="mh-ust"><div role="group" aria-label="Gösterilenler"><button data-k="o" aria-pressed="true">Siyer</button><button data-k="p" aria-pressed="true">Peygamberler</button></div>
<div role="group" aria-label="Bölgeye git">${Object.entries(HAZIR).map(([k, v]) => `<button data-g="${k}">${v[0]}</button>`).join('')}</div></div>
<div class="mh-alt"><i></i><span></span></div>
<div class="mh-sag"><button data-b="bilgi" aria-label="İşaretler ne anlama geliyor" style="font-size:17px;font-weight:600">i</button><button data-b="+" aria-label="Yakınlaştır">+</button><button data-b="-" aria-label="Uzaklaştır">−</button></div>
<div class="mh-p" role="dialog" aria-live="polite" hidden></div>`;
  kap.append(kok_);
  const tuval = kok_.querySelector('canvas'), cx = tuval.getContext('2d'), im = kok_.querySelector('.mh-im'), panel = kok_.querySelector('.mh-p');
  const olcekC = kok_.querySelector('.mh-alt i'), olcekY = kok_.querySelector('.mh-alt span');
  const acik = {o: true, p: true};
  let W = 0, H = 0, D = 1, b = {x: GW / 2, y: GH / 2, s: .1}, bitti = false, istek = 0, ucus = 0;
  const EN = 170;
  // haritanın bütünü: Avrupa'dan Çin'e, Afrika'dan Rusya'ya. Ayrıntılı kareler Arap yarımadası ve çevresindedir
  const U = A.dunya, D0 = X(U.lon0), D1 = X(U.lon1), D2 = Y(U.lat1), D3 = Y(U.lat0);
  const enAz = () => Math.max(W / (D1 - D0), H / (D3 - D2));
  const kis = () => {b.s = sinirla(b.s, enAz(), EN); const w = W / 2 / b.s, h = H / 2 / b.s; b.x = sinirla(b.x, D0 + w, D1 - w); b.y = sinirla(b.y, D2 + h, D3 - h)};
  const ekran = (x, y) => [(x - b.x) * b.s + W / 2, (y - b.y) * b.s + H / 2];
  const kutu = (k, g, ba, d, pay = .06) => {const x0 = X(ba), x1 = X(d), y0 = Y(k), y1 = Y(g), us = 60;
    const s = Math.min(W * (1 - pay * 2) / Math.max(x1 - x0, 1e-3), (H - us) * (1 - pay * 2) / Math.max(y1 - y0, 1e-3));
    return {x: (x0 + x1) / 2, y: (y0 + y1) / 2 - us / 2 / sinirla(s, enAz(), EN), s}};

  // ---- görüntü kareleri
  const G = new Map(), SINIR = 90;
  const goruntu = ad => {
    let g = G.get(ad);
    if (g) {G.delete(ad); G.set(ad, g); return g.tamam ? g.i : null}
    g = {i: new Image(), tamam: false};
    g.i.decoding = 'async';
    g.i.onload = () => {g.tamam = true; ciz()};
    g.i.onerror = () => {g.hata = true};
    g.i.src = kok + ad;
    G.set(ad, g);
    if (G.size > SINIR) for (const k of G.keys()) {if (G.size <= SINIR) break; if (k !== 'genel.webp' && k !== 'dunya.webp') {G.get(k).i.src = ''; G.delete(k)}}
    return null;
  };
  const koy = (ad, x, y, w, h) => {
    const [sx, sy] = ekran(x, y), sw = w * b.s, sh = h * b.s;
    if (sx > W || sy > H || sx + sw < 0 || sy + sh < 0) return;
    const g = goruntu(ad);
    if (g) cx.drawImage(g, sx, sy, sw + .5, sh + .5);
  };
  const kareler = (ad, x0, y0, birim, gw, gh, t = A.t) => {   // birim: bir pikselin harita birimi karşılığı
    const u = t * birim, a0 = Math.max(0, Math.floor((b.x - W / 2 / b.s - x0) / u)), a1 = Math.min(Math.ceil(gw / t) - 1, Math.floor((b.x + W / 2 / b.s - x0) / u));
    const c0 = Math.max(0, Math.floor((b.y - H / 2 / b.s - y0) / u)), c1 = Math.min(Math.ceil(gh / t) - 1, Math.floor((b.y + H / 2 / b.s - y0) / u));
    for (let y = c0; y <= c1; y++) for (let x = a0; x <= a1; x++)
      koy(`${ad}-${x}-${y}.webp`, x0 + x * u, y0 + y * u, Math.min(t, gw - x * t) * birim, Math.min(t, gh - y * t) * birim);
  };
  const HZ = A.hicaz, hb = A.res / HZ.res;
  const zemin = () => {
    const p = b.s * D;
    koy('dunya.webp', D0, D2, D1 - D0, D3 - D2);
    if (p > .035 && b.s < .5) kareler('w', D0, D2, A.res / U.res, ...U.boy, U.t);
    if (p > .1) {
      koy('genel.webp', 0, 0, GW, GH);
      const z = p > .62 ? 2 : p > .31 ? 1 : 0, k = 2 ** (2 - z);
      kareler('g' + z, 0, 0, k, GW >> (2 - z), GH >> (2 - z));
    }
    if (p > 1.2) kareler('h', X(HZ.lon0), Y(HZ.lat1), hb, ...HZ.boy);
    if (p > 2.6) for (const y of A.yakin) kareler(y.d, X(y.lon0), Y(y.lat1), A.res / y.res, ...y.boy, y.t);
    if (p > 5) for (const r of A.bolgeler) if (!r.d.includes('sehir') || p > 14) koy(r.d, X(r.b), Y(r.k), X(r.do) - X(r.b), Y(r.g) - Y(r.k));
  };

  // ---- çizgiler ve yazılar
  const onbellek = l => l.map(o => {const p = o.p.map(q => [X(q[1]), Y(q[0])]); let a = 1e9, c = 1e9, d = -1e9, e = -1e9; for (const [x, y] of p) {a = Math.min(a, x); c = Math.min(c, y); d = Math.max(d, x); e = Math.max(e, y)} return {...o, p, k: [a, c, d, e]}});
  const yol = onbellek(C.yol), irmak = onbellek(C.irmak), mahalle = onbellek(C.mahalle);
  const gorunur = o => {const [x0, y0] = ekran(o.k[0], o.k[1]), [x1, y1] = ekran(o.k[2], o.k[3]); return x1 > 0 && y1 > 0 && x0 < W && y0 < H};
  const hat = o => {cx.beginPath(); let px = 1e9, py = 1e9; o.p.forEach((q, i) => {const [x, y] = ekran(...q); if (i && i < o.p.length - 1 && Math.abs(x - px) + Math.abs(y - py) < 1.5) return; i ? cx.lineTo(x, y) : cx.moveTo(x, y); px = x; py = y})};
  let yazilar = [];
  const carpar = (r, l) => l.some(q => r[0] < q[2] && r[2] > q[0] && r[1] < q[3] && r[3] > q[1]);
  const yaz = (t, x, y, {boy = 13, renk = '#3a2c18', hale = 'rgba(253,243,220,.85)', egik = false, aralik = 0, kalin = 500, orta = true} = {}, engel) => {
    cx.font = `${egik ? 'italic ' : ''}${kalin} ${boy}px ${yaziTipi}`;
    if ('letterSpacing' in cx) cx.letterSpacing = aralik + 'px';
    const w = cx.measureText(t).width, x0 = orta ? x - w / 2 : x, r = [x0 - 3, y - boy * .7, x0 + w + 3, y + boy * .7];
    if (r[0] < 2 || r[2] > W - 2 || r[1] < 2 || r[3] > H - 2 || carpar(r, engel)) return false;
    engel.push(r);
    cx.lineJoin = 'round'; cx.lineWidth = 3; cx.strokeStyle = hale; cx.textBaseline = 'middle';
    cx.strokeText(t, x0, y); cx.fillStyle = renk; cx.fillText(t, x0, y);
    return true;
  };
  let yaziTipi = 'sans-serif';
  const cizgiler = () => {
    cx.lineJoin = cx.lineCap = 'round';
    cx.setLineDash([]);
    if (b.s < 14) for (const o of irmak) if (gorunur(o)) {hat(o); cx.strokeStyle = 'rgba(74,110,133,.9)'; cx.lineWidth = sinirla(b.s * 2.2, .8, 2.6); cx.stroke()}
    if (b.s > 7) for (const o of mahalle) if (gorunur(o)) {
      if (b.s < 25) continue;
      hat(o); cx.closePath(); cx.globalAlpha = .16; cx.fillStyle = o.renk; cx.fill(); cx.globalAlpha = .75; cx.strokeStyle = o.renk; cx.lineWidth = 1.4; cx.setLineDash([5, 4]); cx.stroke(); cx.globalAlpha = 1; cx.setLineDash([]);
    }
    if (b.s > .22) for (const o of yol) {
      if (o.y ? b.s < 7 : b.s > 22 || !gorunur(o)) continue;
      if (!gorunur(o)) continue;
      hat(o); cx.setLineDash([]); cx.strokeStyle = 'rgba(253,243,220,.75)'; cx.lineWidth = 3.4; cx.stroke();
      cx.setLineDash(o.t ? [2, 5] : [7, 4]); cx.strokeStyle = '#7a4a21'; cx.lineWidth = 1.7; cx.stroke();
    }
    cx.setLineDash([]);
  };
  // uzaktan bakınca o çağın büyük ülkeleri ve denizleri
  const UZAK = [['Bizans', 39.5, 31], ['Sâsânîler', 33.5, 55], ['Habeşistan', 11, 38.5], ['Arabistan', 23.5, 45.5], ['Mısır', 26.5, 29.5], ['Hindistan', 22, 79], ['Çin', 33, 111], ['Türk boyları', 46, 72], ['Avrupa', 49, 11], ['Afrika', 10, 14],
    ['Akdeniz', 34.6, 18.5, 1], ['Hint Okyanusu', 3, 68, 1], ['Karadeniz', 43.2, 34.5, 1], ['Hazar denizi', 41.5, 50.8, 1]];
  const etiketler = engel => {
    if (b.s < .11) for (const [ad, la, lo, su] of UZAK) yaz(ad, ...ekran(X(lo), Y(la)), {boy: su ? 13 : 15, kalin: su ? 500 : 600, egik: !!su, aralik: .6, renk: su ? '#eef5f7' : '#3a2c18', hale: su ? 'rgba(40,70,90,.55)' : undefined}, engel);
    for (const [ad, tur, la, lo, o] of C.etiket) {
      if (b.s < [.11, .22, .5, 1.1][o] || b.s > [.9, 2.2, 4, 7][o]) continue;
      const [x, y] = ekran(X(lo), Y(la));
      const su = tur === 'deniz';
      yaz(ad, x, y, {boy: sinirla(17 - o * 2, 12, 17), egik: su, aralik: su || o < 2 ? 1.2 : 0, renk: su ? '#eef5f7' : tur === 'dag' ? '#5b3f22' : '#4a3a22', hale: su ? 'rgba(40,70,90,.55)' : undefined}, engel);
    }
    if (b.s > 2.2) for (const [ad, tur, la, lo, yakin] of C.nokta) {
      if (yakin && b.s < 9) continue;
      const [x, y] = ekran(X(lo), Y(la));
      if (x < 0 || y < 0 || x > W || y > H || carpar([x - 5, y - 5, x + 5, y + 5], engel)) continue;
      cx.beginPath();
      if (tur === 'dağ') {cx.moveTo(x, y - 5); cx.lineTo(x + 5.5, y + 4); cx.lineTo(x - 5.5, y + 4); cx.closePath(); cx.fillStyle = '#5b3f22'} else {cx.arc(x, y, 3.2, 0, 7); cx.fillStyle = tur === 'kuyu' ? '#2f6f93' : '#8a7242'}
      cx.fill(); cx.lineWidth = 1.2; cx.strokeStyle = '#fdf3dc'; cx.stroke();
      yaz(ad, x + 8, y, {boy: 12, orta: false, renk: tur === 'kuyu' ? '#1d5474' : '#4a3a22'}, engel);
    }
    if (b.s > 38) for (const o of mahalle) {const [x, y] = ekran((o.k[0] + o.k[2]) / 2, (o.k[1] + o.k[3]) / 2); yaz(o.ad, x, y, {boy: 12, kalin: 600, renk: o.renk}, engel)}
  };

  // ---- yer işaretleri: aynı yerdeki kayıtlar tek nokta olur
  let noktalar = [];
  const topla = () => {
    const m = new Map();
    const at = (tur, y, ekle) => {
      const genel = y.duzey === 'sehir', k = `${tur}|${genel ? 'g' : ''}|${y.enlem.toFixed(4)}|${y.boylam.toFixed(4)}`;
      let n = m.get(k);
      if (!n) m.set(k, n = {k, tur, genel, bolge: y.duzey === 'bolge', x: X(y.boylam), y: Y(y.enlem), ad: y.yer, adlar: {}, yer: y, l: []});
      if (!n.l.some(q => q.id === ekle.id)) n.l.push(ekle);
      n.adlar[y.yer] = (n.adlar[y.yer] || 0) + 1;
    };
    const so = secili?.olay, sp = secili?.peygamber;
    if (acik.o || so) for (const o of olaylar) {
      if (o.id !== so && (!acik.o || (donem && o.evre !== donem))) continue;
      for (const y of o.yerler) at('o', y, {id: o.id, ad: o.ad, yil: o.yil, evre: o.evre, kesinlik: y.kesinlik, not: y.not, dayanak: y.dayanak, konum: y.konum_kaynagi});
    }
    if (acik.p || sp) for (const y of peygamberYerleri) {
      if (!y.haritada || (y.peygamber !== sp && !acik.p)) continue;
      at('p', y, {id: y.peygamber, ad: adlar[y.peygamber] || y.peygamber, kesinlik: y.kesinlik, yer: y.yer, ne: y.ne, kuran: y.kuran, dayanak: y.dayanak, itiraz: y.itiraz});
    }
    noktalar = [...m.values()];
    for (const n of noktalar) {
      n.pay = {};
      n.ad = Object.entries(n.adlar).sort((p, q) => q[1] - p[1])[0][0];     // Yesrib ile Medine aynı noktadadır, çok geçen ad yazılır
      if (n.tur === 'o') for (const q of n.l) n.pay[q.evre] = (n.pay[q.evre] || 0) + 1;
      // Yerin işareti, orada en iyi bilinen kaydın derecesini taşır; ayrıntı listede her kaydın yanında yazar.
      n.derece = DERECE[Math.min(...n.l.map(q => DERECE.indexOf(q.kesinlik)))];
      n.sec = n.l.some(q => n.tur === 'o' ? q.id === so : q.id === sp);
    }
  };
  const cap = n => n.tur === 'p' ? (n.l.length > 1 ? 15 : 13) : n.l.length > 60 ? 20 : n.l.length > 9 ? 17 : n.l.length > 1 ? 15 : n.derece === 'kesin' ? 9 : 11;
  const D_ = new Map();
  const isaretle = engel => {
    const kume = [];
    const sira = noktalar.map(n => {
      let [x, y] = ekran(n.x, n.y);
      if (n.genel) y += 46 * sinirla((b.s - 6) / 20, 0, 1);          // "yalnız şehri bilinen" olaylar yakında Kâbe'nin ve mescidin üstünü örtmesin
      return {n, x, y};
    }).filter(q => q.x > -30 && q.y > -30 && q.x < W + 30 && q.y < H + 30).sort((p, q) => q.n.sec - p.n.sec || q.n.l.length - p.n.l.length);
    for (const q of sira) {
      const r = cap(q.n);
      const k = kume.find(c => !(q.n.sec && !c.sec) && c.tur === q.n.tur && Math.hypot(c.x - q.x, c.y - q.y) < Math.max(24, (c.r + r) * .95));
      if (k) {k.u.push(q.n); continue}
      // farklı türler üst üste binince biri yana kayar, ikisine de dokunulabilsin
      const o = kume.find(c => c.tur !== q.n.tur && Math.hypot(c.x - q.x, c.y - q.y) < c.r + r);
      let {x, y} = q;
      if (o) {x = o.x + (q.n.tur === 'p' ? -.8 : .8) * (o.r + r); y = o.y - .62 * (o.r + r)}
      kume.push({tur: q.n.tur, x, y, r, u: [q.n], sec: q.n.sec});
    }
    const var_ = new Set();
    for (const c of kume) engel.push([c.x - c.r - 2, c.y - c.r - 2, c.x + c.r + 2, c.y + c.r + 2]);
    for (const c of kume) {
      const l = new Map(), pay = {};
      for (const n of c.u) for (const q of n.l) l.set(q.id, q);
      if (c.tur === 'o') for (const q of l.values()) pay[q.evre] = (pay[q.evre] || 0) + 1;
      const derece = DERECE[Math.min(...c.u.map(n => DERECE.indexOf(n.derece)))], tek = c.u.length === 1, k = c.u[0].k;
      const bas = c.u.reduce((a, n) => n.l.length > a.l.length ? n : a), ad = tek || bas.l.length > l.size * .6 ? bas.ad + (bas.genel && b.s > 6 ? ' geneli' : '') : '';
      const e = c.tur === 'p' && l.size === 1 ? [...l.values()][0].ad : ad;
      const imza = [k, c.u.length, l.size, derece, JSON.stringify(pay), c.sec, e, b.s > 6].join();
      let d = D_.get(k);
      if (!d) {
        const el = document.createElement('button');
        el.type = 'button';
        d = {el};
        el.onclick = () => dokun(d.c);
        im.append(el);
        D_.set(k, d);
      }
      if (d.imza !== imza) {
        d.imza = imza;
        d.el.className = 'mh-i' + (c.sec ? ' sec' : '');
        const r = c.sec ? Math.max(c.r, 13) : c.r;
        d.el.style.setProperty('--r', r + 'px');
        d.el.innerHTML = isaret({tur: c.tur, derece, pay, sayi: l.size, r}) + (e ? `<span class="mh-ad">${esc(e)}</span>` : '');
        const ne = c.tur === 'o' ? `${l.size} olay` : `${l.size} peygamber`;
        d.el.setAttribute('aria-label', (tek ? `${ad}: ${c.tur === 'p' ? [...l.values()].map(q => q.ad).join(', ') : ne}. ${c.u[0].genel ? 'Yalnız şehri biliniyor' : SOZ[derece]}` : `${c.u.map(n => n.ad).slice(0, 4).join(', ')}${c.u.length > 4 ? ' ve başka yerler' : ''}: ${ne}`));
      }
      d.c = c;
      d.el.style.transform = `translate(${c.x.toFixed(1)}px,${c.y.toFixed(1)}px)`;
      const s = d.el.querySelector('.mh-ad');
      if (s) {
        s.hidden = false;
        d.w ??= {}; const w = d.w[e] ??= s.offsetWidth || e.length * 7;
        const sag = [c.x + c.r + 3, c.y - 9, c.x + c.r + 6 + w, c.y + 9], sol = [c.x - c.r - 6 - w, c.y - 9, c.x - c.r - 3, c.y + 9];
        const uy = r => r[0] > 0 && r[2] < W && !carpar(r, engel);
        if (uy(sag)) {engel.push(sag); s.classList.remove('sol')} else if (uy(sol)) {engel.push(sol); s.classList.add('sol')} else s.hidden = true;
      }
      var_.add(k);
    }
    for (const [k, d] of D_) if (!var_.has(k)) {d.el.remove(); D_.delete(k)}
  };

  // ---- çizim
  const olcekCiz = () => {
    const km = 110.574 / A.res / b.s;      // piksel başına km
    let u = 10 ** Math.floor(Math.log10(km * 100)); if (u * 5 <= km * 100) u *= 5; else if (u * 2 <= km * 100) u *= 2;
    olcekC.style.width = u / km + 'px';
    olcekY.textContent = u >= 1 ? `${u} km` : `${Math.round(u * 1000)} m`;
    kok_.querySelector('[data-b="+"]').disabled = b.s >= EN * .999;
    kok_.querySelector('[data-b="-"]').disabled = b.s <= enAz() * 1.001;
  };
  const cizHemen = () => {
    istek = 0;
    if (bitti || !W) return;
    cx.setTransform(D, 0, 0, D, 0, 0);
    cx.fillStyle = '#4a6e85'; cx.fillRect(0, 0, W, H);
    cx.imageSmoothingQuality = 'high';
    zemin(); cizgiler();
    // yazılar düğmelerin altında kalmasın
    const r0 = kok_.getBoundingClientRect();
    const engel = [...kok_.querySelectorAll('.mh-ust>div,.mh-sag,.mh-alt')].map(e => {const r = e.getBoundingClientRect(); return [r.left - r0.left, r.top - r0.top, r.right - r0.left, r.bottom - r0.top]});
    isaretle(engel); etiketler(engel); olcekCiz();
  };
  const ciz = () => {if (!istek && !bitti) istek = requestAnimationFrame(cizHemen)};
  const sakin = () => matchMedia('(prefers-reduced-motion:reduce)').matches;
  const git = (h, sure = 650) => {
    cancelAnimationFrame(ucus);
    h = {...h, s: sinirla(h.s, enAz(), EN)};
    if (sakin() || !sure) {b = h; kis(); return ciz()}
    const a = {...b}, t0 = performance.now(), oran = Math.log(h.s / a.s);
    const ad = t => {
      const k = Math.min(1, Math.max(0, (t - t0) / sure)), e = k < .5 ? 2 * k * k : 1 - (2 - 2 * k) ** 2 / 2, s = a.s * Math.exp(oran * e);
      const f = Math.abs(oran) < 1e-3 ? e : (1 / a.s - 1 / s) / (1 / a.s - 1 / h.s);   // yakınlaşırken hedef ekranda sabit kalır
      b = {x: a.x + (h.x - a.x) * f, y: a.y + (h.y - a.y) * f, s}; kis(); ciz();
      if (k < 1 && !bitti) ucus = requestAnimationFrame(ad);
    };
    ucus = requestAnimationFrame(ad);
  };
  const yakinlas = (k, mx = W / 2, my = H / 2, sure = 0) => {
    const s = sinirla(b.s * k, enAz(), EN), wx = b.x + (mx - W / 2) / b.s, wy = b.y + (my - H / 2) / b.s;
    const h = {x: wx - (mx - W / 2) / s, y: wy - (my - H / 2) / s, s};
    if (sure) git(h, sure); else {cancelAnimationFrame(ucus); b = h; kis(); ciz()}
  };

  // ---- panel
  let geriOdak = null;
  const panelAc = (h, odak = true) => {
    if (panel.hidden) geriOdak = document.activeElement;
    panel.innerHTML = `<button class="x" type="button" aria-label="Kapat">×</button>` + h;
    panel.hidden = false; panel.scrollTop = 0;
    if (odak) panel.querySelector('.x').focus({preventScroll: true});
  };
  const panelKapat = () => {if (panel.hidden) return; const ic = panel.contains(document.activeElement); panel.hidden = true; if (ic) (geriOdak?.isConnected ? geriOdak : tuval).focus({preventScroll: true})};
  const sirali = Object.keys(RENK);
  const olayListe = l => `<ul>${[...l].sort((p, q) => sirali.indexOf(p.evre) - sirali.indexOf(q.evre)).map(q => `<li><button type="button" data-o="${esc(q.id)}" style="--c:${RENK[q.evre]}">${esc(q.ad)}<small>${esc([q.yil, q.kesinlik !== 'kesin' && SOZ[q.kesinlik]].filter(Boolean).join(' · '))}</small></button></li>`).join('')}</ul>`;
  const peyListe = l => `<ul>${l.map(q => `<li><button type="button" class="pb" data-p="${esc(q.id)}">${esc(q.ad)}<small>${esc(q.ne)}</small></button><small>${esc(SOZ[q.kesinlik])}. ${q.kuran ? `Kur'an'da adı geçer: ${esc(q.kuran)}. ` : ''}${esc(q.itiraz)}<br>Dayanak: ${esc(q.dayanak)}</small></li>`).join('')}</ul>`;
  const yerPaneli = n => {
    const y = n.yer;
    if (n.tur === 'p') return panelAc(`<h3>${esc(n.ad)}</h3>${peyListe(n.l)}`);
    const not = n.genel ? `Kaynaklar bu olaylar için yalnız “${esc(n.ad)}” der, şehrin neresi olduğunu söylemez.` : n.bolge ? 'Nokta bir bölgeyi gösterir, tam yer değildir.' : '';
    const t = n.derece;
    panelAc(`<h3>${esc(n.ad)}</h3><span class="kk ${t}">${n.genel ? 'Yalnız şehri biliniyor' : SOZ[t]}</span>${not ? `<p>${not}</p>` : ''}${n.l.length === 1 && n.l[0].not && !n.genel ? `<p>${esc(n.l[0].not)}</p>` : ''}${y.konum_kaynagi && !n.genel ? `<p>Konumun kaynağı: ${esc(y.konum_kaynagi)}</p>` : ''}${olayListe(n.l)}`);
  };
  const dokun = c => {
    if (c.u.length === 1) return yerPaneli(c.u[0]);
    const xs = c.u.map(n => n.x), ys = c.u.map(n => n.y), g = Math.max(...xs) - Math.min(...xs), h = Math.max(...ys) - Math.min(...ys);
    const s = Math.min((W - 120) / Math.max(g, 1e-6), (H - 200) / Math.max(h, 1e-6), Math.max(b.s * 5, 1));
    if (b.s < EN * .98 && s > b.s * 1.15) {panelKapat(); return git({x: (Math.max(...xs) + Math.min(...xs)) / 2, y: (Math.max(...ys) + Math.min(...ys)) / 2, s})}
    panelAc(c.u.map(n => `<h3>${esc(n.ad)}</h3>${n.tur === 'p' ? peyListe(n.l) : olayListe(n.l)}`).join(''));
  };
  const goster = () => {
    if (!secili) return;
    const l = secili.olay ? olaylar.find(o => o.id === secili.olay)?.yerler || [] : peygamberYerleri.filter(y => y.peygamber === secili.peygamber && y.haritada);
    if (!l.length) return;
    const la = l.map(y => y.enlem), lo = l.map(y => y.boylam), nokta = l.length === 1;
    const h = kutu(Math.max(...la), Math.min(...la), Math.min(...lo), Math.max(...lo), .16);
    const sinir = l.some(y => y.duzey === 'bolge') ? .9 : /\bMekke\b|\bMedine\b|Kâbe/.test(l[0].yer) || l[0].duzey === 'nokta' ? 30 : 3;
    git({...h, s: Math.min(h.s, nokta ? sinir : EN * .5)});
  };
  const bilgi = () => {
    const s = (o, t) => `${isaret(o)}<span>${t}</span>`, o = {tur: 'o', pay: {medine1: 1}, sayi: 1, r: 11};
    panelAc(`<h3>İşaretler</h3><div class="mh-g">${s({...o, derece: 'kesin', r: 9}, 'Olay, yeri kesin')}${s({...o, derece: 'yaklasik'}, 'Olay, yeri yaklaşık')}${s({...o, derece: 'tartismali'}, 'Olay, yeri tartışmalı')}
${s({tur: 'o', derece: 'kesin', pay: {baski: 3, medine1: 4, medine2: 2}, sayi: 9, r: 15}, 'Birden çok olay. Renkler dönemleri gösterir.')}
${s({tur: 'p', derece: 'kesin', sayi: 1, r: 13}, 'Peygamberin yeri, kesin')}${s({tur: 'p', derece: 'gelenek', sayi: 1, r: 13}, 'Yalnız gelenekte gösterilen yer')}${s({tur: 'p', derece: 'tartismali', sayi: 1, r: 13}, 'Tartışmalı yer. Bütün adaylar haritadadır.')}</div>
<p>Kesik çizgiler yollardır. Mekke'ye yaklaşınca Kureyş'in mahalleleri, kuyular ve dağ adları görünür. Mahallelerin sınırları yaklaşıktır.</p>
<details><summary>Haritanın kaynağı</summary><p>Mekke, Medine ve Hicaz: Rıhle++ haritası (Copernicus uydu yüksekliği). Öteki yerler: AWS Terrain Tiles (SRTM, GMTED2010, ETOPO1). Kıyılar, göller ve ırmaklar: Natural Earth. Kıyılar ve ırmak yatakları bugünküdür, o çağda farklı olabilir. Baraj gölleri çizilmedi.</p><p>Contains modified Copernicus data. © DLR e.V. 2010–2014, © Airbus Defence and Space GmbH 2014–2018, provided under COPERNICUS by the European Union and ESA.</p></details>`);
  };

  // ---- etkileşim
  const P = new Map();
  let kay = null, hiz = null;
  const yerel = e => {const r = kok_.getBoundingClientRect(); return [e.clientX - r.left, e.clientY - r.top]};
  const basla = e => {if (e.pointerType === 'mouse' && e.button) return; cancelAnimationFrame(ucus); tuval.setPointerCapture(e.pointerId); P.set(e.pointerId, yerel(e)); kay = {d: 0}; hiz = null};
  const oyna = e => {
    const o = P.get(e.pointerId); if (!o) return;
    const n = yerel(e);
    if (P.size === 1) {b.x -= (n[0] - o[0]) / b.s; b.y -= (n[1] - o[1]) / b.s; kay.d += Math.abs(n[0] - o[0]) + Math.abs(n[1] - o[1]); const t = e.timeStamp, dt = Math.max(1, t - (hiz?.t ?? t - 16)); hiz = {t, x: (n[0] - o[0]) / dt, y: (n[1] - o[1]) / dt}; kis(); ciz()}
    else if (P.size === 2) {
      const d = [...P].find(([k]) => k !== e.pointerId)[1], u0 = Math.hypot(o[0] - d[0], o[1] - d[1]), u1 = Math.hypot(n[0] - d[0], n[1] - d[1]);
      const m0 = [(o[0] + d[0]) / 2, (o[1] + d[1]) / 2], m1 = [(n[0] + d[0]) / 2, (n[1] + d[1]) / 2];
      b.x -= (m1[0] - m0[0]) / b.s; b.y -= (m1[1] - m0[1]) / b.s;
      if (u0 > 5) yakinlas(u1 / u0, ...m1);
      kay.d += 99; hiz = null; kis(); ciz();
    }
    P.set(e.pointerId, n);
  };
  const birak = e => {
    if (!P.delete(e.pointerId) || P.size) return;
    if (kay.d < 6) panelKapat();
    else if (hiz && e.timeStamp - hiz.t < 60 && !sakin() && Math.hypot(hiz.x, hiz.y) > .25) {let {x, y} = hiz, t = performance.now(); const f = n => {const dt = Math.min(40, n - t); t = n; b.x -= x * dt / b.s; b.y -= y * dt / b.s; x *= .93; y *= .93; kis(); ciz(); if (Math.hypot(x, y) > .02 && !bitti) ucus = requestAnimationFrame(f)}; ucus = requestAnimationFrame(f)}
  };
  tuval.addEventListener('pointerdown', basla); tuval.addEventListener('pointermove', oyna); tuval.addEventListener('pointerup', birak); tuval.addEventListener('pointercancel', birak);
  tuval.addEventListener('dblclick', e => yakinlas(2.4, ...yerel(e), 300));
  const teker = e => {if (panel.contains(e.target)) return; e.preventDefault(); yakinlas(Math.exp(-sinirla(e.deltaY * (e.deltaMode ? 30 : 1), -240, 240) * (e.ctrlKey ? .009 : .0028)), ...yerel(e))};
  kok_.addEventListener('wheel', teker, {passive: false});
  tuval.addEventListener('keydown', e => {
    const y = {ArrowLeft: [-1, 0], ArrowRight: [1, 0], ArrowUp: [0, -1], ArrowDown: [0, 1]}[e.key];
    if (y) git({x: b.x + y[0] * W * .25 / b.s, y: b.y + y[1] * H * .25 / b.s, s: b.s}, 200);
    else if (e.key === '+' || e.key === '=') yakinlas(1.8, undefined, undefined, 200); else if (e.key === '-') yakinlas(1 / 1.8, undefined, undefined, 200); else return;
    e.preventDefault();
  });
  kok_.addEventListener('keydown', e => {if (e.key === 'Escape' && !panel.hidden) {e.stopPropagation(); panelKapat()}});
  kok_.addEventListener('focusin', e => {const d = e.target.closest?.('.mh-i'); if (d) {im.scrollTop = im.scrollLeft = kok_.scrollTop = kok_.scrollLeft = 0}});
  kok_.addEventListener('click', e => {
    const t = e.target.closest('button'); if (!t) return;
    const d = t.dataset;
    if (d.k) {acik[d.k] = !acik[d.k]; t.setAttribute('aria-pressed', acik[d.k]); panelKapat(); topla(); ciz()}
    else if (d.g) {const [, g, k, bt, dg] = HAZIR[d.g]; panelKapat(); git(kutu(k, g, bt, dg, .02))}
    else if (d.b === 'bilgi') panel.hidden || !panel.querySelector('.mh-g') ? bilgi() : panelKapat();
    else if (d.b) yakinlas(d.b === '+' ? 2 : .5, undefined, undefined, 250);
    else if (t.classList.contains('x')) panelKapat();
    else if (d.o) olaySec(d.o);
    else if (d.p) peygamberSec(d.p);
  });

  let ilk = true;
  const boyut = () => {
    const w = kok_.clientWidth, h = kok_.clientHeight, d = Math.min(devicePixelRatio || 1, 2.5);
    if (!w || !h || (w === W && h === H && d === D)) return;
    W = w; H = h; D = d; tuval.width = Math.round(W * D); tuval.height = Math.round(H * D);
    yaziTipi = getComputedStyle(kok_).fontFamily || 'sans-serif';
    if (ilk) {ilk = false; const [, g, k, bt, dg] = HAZIR.hicaz; b = kutu(k, g, bt, dg, .02); kis(); if (secili) goster()}
    kis(); cizHemen();
  };
  const goz = new ResizeObserver(boyut);
  goz.observe(kok_);
  topla(); boyut();
  document.fonts?.ready.then(() => {for (const d of D_.values()) d.w = null; ciz()});

  return {
    guncelle(y = {}) {
      if ('donem' in y) donem = y.donem || '';
      const degisti = 'secili' in y && JSON.stringify(y.secili || null) !== JSON.stringify(secili);
      if ('secili' in y) secili = y.secili || null;
      panelKapat(); topla(); ciz();
      if (degisti && W) goster();
    },
    git(ad) {const v = HAZIR[ad]; if (v) git(kutu(v[2], v[1], v[3], v[4], .02))},
    kapat() {bitti = true; cancelAnimationFrame(istek); cancelAnimationFrame(ucus); goz.disconnect(); for (const g of G.values()) {g.i.onload = null; g.i.src = ''} G.clear(); kok_.remove()},
  };
}
