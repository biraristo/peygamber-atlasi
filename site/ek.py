"""Dersler ve ayetlerin ek kayıtları: ChatGPT'nin atlasındaki (harita/) veriler siteye buradan girer.

Yeni bir ders harita/derle.py içindeki listeye eklenince kendiliğinden gelir. Başlığı DERS_ADI içinde yoksa sure adı kullanılır.
"""
import csv, json, sys
from datetime import datetime
from ortam import C, K, oku

sys.path.insert(0, K + 'harita')
import derle as atlas

# ad, alt başlık, peygamber, izlenecek ayrıntı ve ayetleri, siyer notu, siyer bağları
DERS_ADI = {
    '12': ['Yûsuf', 'Rüyadan kavuşmaya', 'yusuf',
           ['Gömleğin izini sürün', [[18, 'Kan'], [25, 'Yırtık'], [93, 'Müjde']]],
           'Sa‘d b. Ebû Vakkās’a dayandırılan bir haberde, dinleyenlerin Peygamber’den bir kıssa istedikleri anlatılır. '
           'Derveze bu açıklamaya itiraz eder. Rivayet neden Yûsuf’un seçildiğini açıklamaz.', ['BG-yusuf-0008']],
    '28': ['Mûsâ', 'Medyen’den Kārûn’a', 'musa',
           ['Suyun izini sürün', [[7, 'Bebek'], [23, 'Medyen'], [40, 'Firavun']]],
           'Mûsâ’nın şehirden çıkışı ile Peygamber’in yurduna dönüşü arasında nasıl bir bağ kurulabilir? 7. ve 85. ayetlerdeki '
           'geri dönüş vaadini karşılaştırın. Bikāî iki anlatı arasında bağ kurar. Hicret yolculuğu hakkındaki rivayet ise '
           '85. ayete ilişkindir. İlk 46 ayetin bu olay üzerine indiği gösterilemedi. 47–88 arasında Mekkelilerin Mûsâ hakkındaki itirazı ile Kārûn örneği öne çıkar. İbn Âşûr Kārûn’u Mekke’nin varlıklı önderlerine örnek sayar.',
           ['BG-musa-0141', 'BG-musa-0142', 'BG-musa-0143',
            'BG-musa-0144', 'BG-musa-0145', 'BG-musa-0146']],
}
SONUC = {'ayakta': 'Dayanağı bulundu', 'gosterilemedi': 'Dayanağı gösterilemedi'}
GUVEN = {'yuksek': 'güçlü', 'orta': 'orta', 'dusuk': 'zayıf'}
A = atlas.yukle()


def yaz(ad, veri):
    with open(C + ad, 'w', encoding='utf-8') as f:
        json.dump(veri, f, ensure_ascii=False, separators=(',', ':'))


dersler = {}
for sure, sahneler in A['dersler'].items():
    son = int(sahneler[-1]['son'])
    notlar = {}
    for i in range(1, son + 1):
        k = f'{sure}:{i}'
        n = next(x for x in A['ayet'][k]['notlar'] if x['tur'] == 'yakın okuma')
        notlar[i] = [n['konu'], n['inceleme'], n['dayanak'], A['birlikte'].get(k, [])]
    ad = DERS_ADI.get(sure) or [A['v']['adi'][sure]['tr'], 'Ayet ayet okuma', '', None, '', []]
    bag = []
    for i in ad[5]:
        b = A['b'][i]
        durum = SONUC.get(b['sonuc'], b['sonuc'])
        if b['sonuc'] == 'ayakta':
            durum += ', güveni ' + GUVEN.get(b['guven'], b['guven'])
        bag.append([b['iddia'], b['gerekce'].replace('; kendim sayarak doğruladım', ''), b['rakip_aciklama'], durum])
    dersler[sure] = dict(ad=ad[0], alt=ad[1], p=ad[2], iz=ad[3], sy=ad[4], b=bag, son=son, n=notlar,
                         s=[[int(x['bas']), int(x['son']), x['ad'], x['soru']] for x in sahneler])
yaz('dersler.json', dersler)

v = A['v']
def kisa(s, n=150):
    s = ' '.join(s.replace('\u00ad', '').split())
    return s if len(s) <= n else s[:n].rsplit(' ', 1)[0] + '…'


hadis = {i: [kisa(x['ad']), x['url']] for i, x in v['hadis'].items() if x['url'].startswith('https://')}
yayin = {i: [kisa(x['title'], 260), kisa(x['authors'] or '', 120), x['year'], x['url']] for i, x in v['yayin'].items() if x['url'].startswith('https://')}
ayet = {}
for k, r in v['ayet'].items():
    h, y = [str(i) for i in r['h'] if str(i) in hadis], [str(i) for i in r['y'] if str(i) in yayin]
    if h or y:
        ayet[k] = [h, y]
yaz('ek.json', dict(h=hadis, y=yayin, a=ayet))
# Son gelişmeler: iki asistan da her adımda devam/gelismeler.csv dosyasına bir satır ekler
with open(K + 'devam/gelismeler.csv', encoding='utf-8', newline='') as f:
    gelisme = list(csv.DictReader(f))
for x in gelisme:
    datetime.strptime(x['zaman'], '%Y-%m-%d %H:%M')
    if None in x or not all((x[a] or '').strip() for a in ('yapan', 'baslik', 'aciklama')):
        raise SystemExit('devam/gelismeler.csv: eksik ya da fazla sütun: ' + str(x))
gelisme.sort(key=lambda x: x['zaman'], reverse=True)
yaz('gelisme.json', [[x['zaman'], x['yapan'], x['baslik'], x['aciklama'], x['adres'] or ''] for x in gelisme])
print('ders', {k: x['son'] for k, x in dersler.items()}, 'ek kayıtlı ayet', len(ayet))
