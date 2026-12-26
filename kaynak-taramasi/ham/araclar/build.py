import json,csv,glob,re
from pathlib import Path
HAM = Path(__file__).resolve().parents[1]
OUT = str(HAM.parent) + '/'
V = str(HAM.parent.parent / 'sistem' / 'veri') + '/'
def slug(s):
    s=s.lower()
    for a,b in zip('çğıöşüâîûéèêāīū','cgiosuaiueeeaiu'): s=s.replace(a,b)
    return re.sub(r'[^a-z0-9]+','-',s).strip('-')
recs={}
for f in sorted(glob.glob(str(HAM / 'notes*.jsonl')),key=lambda x:int(re.findall(r'(\d+)\.jsonl',x)[0])):
    for l in open(f):
        r=json.loads(l); recs[r['id']]={**recs.get(r['id'],{}),**r}
for i,o in json.load(open(HAM / 'overrides.json')).items():
    if i in recs: recs[i].update(o)
DUR={'tam':('tam-metin','ilgili-bolumler'),'tam-ham':('tam-metin','tamami'),'tam-bolum':('tam-metin','ilgili-bolumler'),'kismi':('kismi-metin','ilgili-bolumler'),'ozet':('yalniz-ozet','ozet'),
 'tanitim':('yalniz-ozet','ozet'),'icindekiler':('yalniz-ozet','ozet'),'okunacak':('tam-metin','okunmadi'),'ulasilamadi':('ulasilamadi','okunmadi')}
TUR={'kitap degerlendirmesi':'makale','kitap bolumu':'kitap'}
ks=[];ids=[]
for i,r in recs.items():
    k=r['kunye']; er,ok=DUR[r['durum']]
    yaz=r.get('yazar') or re.split(r', ["«\']|, [A-ZÇĞİÖŞÜ]',k)[0].strip()
    m=re.search(r'["«](.+?)["»](?:,| \(| üz| \d| \()',k); ad=r.get('ad') or (m.group(1) if m else k[len(yaz):].strip(' ,').split(',')[0])
    y=re.findall(r'\b(19\d\d|20[012]\d)\b',k); 
    n=[]
    if r['durum']=='tam-ham': n.append('Tamamı ham metinden okundu, sayfalar doğrulandı')
    if r['durum']=='tam': n.append('Tam metin araçla tarandı; notlar özetten, sayfalar yaklaşık, birebir alıntı henüz doğrulanmadı')
    if r.get('kapsam'): n.append('Okunan: '+r['kapsam'])
    if r.get('not'): n.append(r['not'])
    n.append('Künye: '+k)
    ks.append([i,ad,yaz,'',r.get('yil') or (y[-1] if y else ''),r['dil'],TUR.get(r['tur'],r['tur']),r['url'],er,ok,r.get('telif','telifli'),'. '.join(n)])
    for a in r['notlar']: ids.append([i,yaz]+a)
for l in csv.DictReader(open(HAM / 'platform.tsv'),delimiter='\t'):
    i='site-'+slug(l['ad'].split('(')[0])[:40].strip('-'); op='açıldı' in l['dogrulama'] or 'okundu' in l['dogrulama']
    ks.append([i,l['ad'],l['ad'].split('(')[0].strip(),'','','tr' if '.tr' in l['adres'] else 'en','site',l['adres'] if l['adres']!='-' else '','kismi-metin' if op else 'ikinci-elden','ozet' if op else 'okunmadi','belirsiz',f"{l['ne_sunar']}. Ücret: {l['ucret']}. Projede: {l['projede_isi']}. Doğrulama: {l['dogrulama']}"])
def w(p,h,rows):
    with open(p,'w',newline='',encoding='utf-8') as f: c=csv.writer(f); c.writerow(h); c.writerows(rows)
w(V+'kaynaklar.yayin.csv','kaynak_id,ad,yazar,vefat_hicri,yil,dil,tur,adres,erisim,okuma,telif,not'.split(','),ks)
w(OUT+'iddialar.csv',['kaynak_id','yazar','iddia','dayandigi_kanit','sure_ayet','peygamber','yer','proje_icin_anlami'],ids)
w(OUT+'platformlar.csv',['ad','adres','tur','ne_sunar','ucret','projede_isi','dogrulama'],[list(l.values()) for l in csv.DictReader(open(HAM / 'platform.tsv'),delimiter='\t')])
print(len(recs),'eser',len(ids),'iddia',len(ks),'kaynak satırı')
