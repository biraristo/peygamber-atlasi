"""Hayatı sayfasının düzeni: her olayın hangi tarih başlığında duracağı, öne çıkanlar ve açılış cümlesi.

Tarih kuralı: iki yıla kadar belirsizlik ilk yılın altına yazılır. Daha geniş aralıklar vefattan sonra değil,
kendi şehrinin "yılı kesin bilinmeyen" başlığında durur. ChatGPT'nin sıra denetimi (devam/isler/metin/sira.csv) bunu değiştirebilir.
"""
import csv, glob, json, os, re
from ortam import C, K, S, oku

V = oku(C + 'veri.json')
olay = [x for x in V['olay'] if x['tur'] != 'K']
with open(S + 'metin/one-cikan.txt', encoding='utf-8') as f:
    ANA = {i for s in f if not s.startswith('#') for i in s.split()}
eksik = ANA - {x['id'] for x in olay}
if eksik:
    raise SystemExit(f'one-cikan.txt: böyle bir olay yok: {eksik}')
CUMLE = {}
if os.path.exists(S + 'metin/cumle.txt'):
    with open(S + 'metin/cumle.txt', encoding='utf-8') as f:
        CUMLE = dict(s.rstrip('\n').split(' | ', 1) for s in f if ' | ' in s)

# başlık kimliği: (bölüm, büyük yazı, küçük yazı)
GRUP = {
    'o1': ('once', 'Doğumundan önce', 'Mekke, Zemzem ve ailesi'), 'o2': ('once', '569-577', 'Doğumu ve çocukluğu'),
    'o3': ('once', '578-594', 'Gençliği'), 'o4': ('once', '595-609', 'Evliliği ve Hira’ya uzanan yıllar'),
    'v1': ('baslangic', '610', 'İlk vahiy'), 'v2': ('baslangic', '610-613', 'Çağrının gizli yılları'),
    'b1': ('baski', '613-616', 'Açık davet ve baskı'), 'b2': ('baski', '613-622', 'Mekke’de yılı kesin bilinmeyen olaylar'),
    'g1': ('kayip', '615-618', 'Habeşistan’a göç ve boykot'), 'g2': ('kayip', '619-621', 'Kayıplar ve yeni yurt arayışı'),
    'g3': ('kayip', '622', 'Hicret'), 'm': ('medine2', '622-632', 'Medine’de yılı kesin bilinmeyen olaylar'),
}
AD = {622: 'Medine’de ilk günler', 623: 'Yeni toplum ve ilk seferler', 624: 'Kıble ve Bedir', 625: 'Uhud ve sonrası', 626: 'Uzak seferler',
      627: 'Hendek yılı', 628: 'Hudeybiye ve Hayber', 629: 'Umre ve Mûte', 630: 'Mekke’nin fethi, Huneyn ve Tebük', 631: 'Heyetler yılı', 632: 'Vedâ ve vefat'}
for y, a in AD.items():
    GRUP[f'y{y}'] = ('medine1' if y < 628 else 'medine2', str(y), a)
SIRA = ['o1', 'o2', 'o3', 'o4', 'v1', 'v2', 'b1', 'b2', 'g1', 'g2', 'g3'] + [f'y{y}' for y in range(622, 632)] + ['m', 'y632']
SINIR = dict(once=[('putlarmekke', 'o1'), ('dogum', 'o2'), ('suriye', 'o3'), ('nestura', 'o4')], baslangic=[('tasselam', 'v1'), ('fetret', 'v2')])


def yillar(x):
    y = [int(i) for i in re.findall(r'(?<!\d)(?:5|6)\d\d(?!\d)', x['yil'])]
    return (min(y), max(y)) if y else None


son, grup = {}, {}
for x in olay:
    e, y, i = x['evre'], yillar(x), x['id']
    genis = y and y[1] - y[0] > 2
    if e in SINIR:
        for bas, g in SINIR[e]:
            if i == bas:
                son[e] = g
        g = 'b2' if e == 'baslangic' and y and y[1] > 616 else son[e]
    elif e == 'baski':
        g = 'b2' if i not in ANA and (not y or y[1] > 617) else 'b1'
    elif e == 'kayip':
        g = 'b2' if genis and i not in ANA else 'g1' if (y or (616,))[0] < 619 and i != 'buas' else 'g3' if y[0] == 622 else 'g2'
    elif e == 'belirsiz':
        g = 'b2' if 'Mekke' in x['yil'] else 'm'
    elif genis:
        g = son[e] if i in ANA else 'm'
    elif y and 'önce' not in x['yil']:
        g = son[e] = f'y{y[0]}'
    else:
        g = son[e]
    grup[i] = g

yol = K + 'devam/isler/metin/sira.csv'
if os.path.exists(yol):  # denetimde dönemi belli olan, yılı bilinmeyen olaylar
    D = {'once': 'o4', 'baslangic': 'v2', 'baski': 'b2', 'kayip': 'g2'}
    with open(yol, encoding='utf-8-sig', newline='') as f:
        for r in csv.DictReader(f):
            if grup.get(r['kimlik']) in ('m', 'b2') and r.get('donem') in D and r.get('kaynak'):
                grup[r['kimlik']] = D[r['donem']]

# Gemini'nin yazıp ChatGPT'nin denetlediği metinler
onay = 0
for yol in sorted(glob.glob(K + 'devam/isler/metin/[0-9]*.md')):
    with open(yol, encoding='utf-8') as f:
        for b in re.split(r'^## +', f.read(), flags=re.M)[1:]:
            i, _, g = b.partition('\n')
            a = {k: v.strip() for k, v in re.findall(r'^(CÜMLE|ANLATIM|KİŞİLER|KAYNAK|ŞÜPHE|DENETİM): *(.*?)(?=^[A-ZÇĞİÖŞÜ]{4,}:|\Z)', g, flags=re.M | re.S)}
            if not re.search(r'\b(uygun|düzeltildi)\b(?! değil)', a.get('DENETİM', '')) or i.strip() not in grup:
                continue
            x = next(x for x in olay if x['id'] == i.strip())
            onay += 1
            if a.get('CÜMLE'):
                CUMLE[x['id']] = a['CÜMLE']
            x['uz'] = [a.get('ANLATIM', ''), a.get('KAYNAK', ''), '' if a.get('ŞÜPHE', '').lower().startswith('yok') else a.get('ŞÜPHE', '')]

ilk = lambda s: re.match(r'.*?[.!?](?=\s+[A-ZÇĞİÖŞÜÂÎÛ“]|$)(?<!\bb\.)(?<!\bHz\.)', s + ' ', re.S)
for x in olay:
    x['g'] = grup[x['id']]
    if x['id'] in ANA:
        x['one'] = 1
    m = ilk(x['anl'])
    x['cm'] = CUMLE.get(x['id']) or (m.group(0).strip() if m else x['anl'])
V['grup'] = [[g, *GRUP[g]] for g in SIRA]
with open(C + 'veri.json', 'w', encoding='utf-8') as f:
    json.dump(V, f, ensure_ascii=False, separators=(',', ':'))
from collections import Counter
print('başlık', dict(Counter(grup.values())), 'öne çıkan', len(ANA), 'denetlenmiş metin', onay)
