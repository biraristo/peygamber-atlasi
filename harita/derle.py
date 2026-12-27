"""Peygamber Atlası • yerel ve bağımsız harita derleyicisi."""
import base64, gzip, json, sys
from pathlib import Path
H=Path(__file__).resolve().parent
sys.path.insert(0,str(H.parent/'sistem/araclar'))
from ayet import Atlas, aralik, parcala, oku, D as AYET
D=H/'veri'

def adresler(s):
    for parca in s.split():
        sure,no=parca.split(':')
        a,_,b=no.partition('-')
        if int(a)>int(b or a):raise ValueError(parca)
        for i in range(int(a),int(b or a)+1):yield f'{sure}:{i}'

def yukle():
    a=Atlas()
    m=json.loads((D/'mekke.json').read_bytes())
    v=json.loads((D/'vahiy.json').read_bytes())
    if v['ayet'].keys()!=a.ayet.keys():raise ValueError('Ayetler eşleşmiyor')
    for s,t in v['adi'].items():
        if t['ayet']!=int(a.sure[s]['ayet_sayisi']):raise ValueError(s)
    for k,r in v['ayet'].items():
        if any(x not in a.a for _,xs in r['o'] for x in xs):raise ValueError(k)
        if any(e not in v['eser'] for e,_ in r['f']):raise ValueError(k)
        if any(str(i) not in v[t] for f,t in [('m','cc'),('y','yayin'),('t','konu'),('h','hadis')] for i in r[f]):raise ValueError(k)
    yer=m['yer'];ek=a.ek
    for line in (H/'baglar.txt').read_text().splitlines():
        if not line or line.startswith('#'):continue
        i,ar,n,o,f=line.split('|')
        y=yer[i]
        if 'ay' in y:raise ValueError('Yinelenen yer '+i)
        y.update(ay=list(adresler(ar)),yorum=n,olay=['O-'+k for k in o.split()],fis=f.split())
        for fld,ref in [('ay',a.a),('olay',a.olay),('fis',ek.okuma)]:
            if set(y[fld])-ref.keys():raise ValueError((i,fld,set(y[fld])-ref.keys()))
    def sec(t,keys):return {k:{p:r[p] for p in keys.split()} for k,r in t.items()}
    def sade(x):return {k:v for k,v in x.items() if k!='_yer'}
    for p in a.ps.values():p['ay']=aralik(p)
    kaynak={r['kaynak_id']:{k:r[k] for k in ('ad','yazar','adres','okuma')} for r in a.v['kaynaklar']}
    kart={}
    bolum=list(oku(H/'yusuf.csv'))
    if [i for x in bolum for i in range(int(x['bas']),int(x['son'])+1)]!=list(range(1,112)):
        raise ValueError('Yûsuf sahne aralığı')
    konum={'O-'+r['olay']:r['aciklama'] for r in oku(H/'konum.csv')}
    isaretli={e for y in yer.values() for e in y.get('olay',[])}
    if not konum.keys()<=a.olay.keys() or konum.keys()|isaretli!=a.olay.keys():
        raise ValueError('Olayın konumu veya belirsizlik açıklaması eksik')
    nispet={}
    for row in oku(AYET/'nispet.csv'):
        if row['tanik_id'] not in a.tanik or row['adres'] not in a.a:raise ValueError(row)
        nispet.setdefault(row['adres'],[]).append(row)
    birlikte={}
    for r in oku(H/'birlikte.csv'):
        k=r['adres']
        xs=r['baglar'].split()
        if k in birlikte or k not in a.a or k in xs or set(xs)-a.a.keys():raise ValueError(r)
        birlikte[k]=xs
    for i in range(1,112):
        k='12:'+str(i)
        if not birlikte.get(k) or not a.a[k]['okuma']:raise ValueError(k)
    ikinci={r['pasaj_id'] for r in oku(H.parent/'devam/ikinci-tur-orneklem.csv')}
    from sistem import TanikDizini
    dizin=TanikDizini(a.v)
    denetim={}
    for b in a.bag.values():
        gruplar=dizin.kumeler(b['taniklar'].split(';')) if b['taniklar'] else []
        denetim[b['bag_id']]=len(gruplar)

    for k,r in a.a.items():
        kart[k]=dict(durum=a.durum(k), izler=[len(a.kapsam[k]),len(r['tek']),len(r['ortak'])],
                     metin=a.ayet[k],notlar=r['okuma'],riv=r['rivayet'],t=r['takvim'],ayri=r['istisna'],
                     p=[p['pasaj_id'] for p in r['pasaj']],b=[b['bag_id'] for b in r['bag']],
                     tarama=r['siyer_izi'],arka=r['arka_plan'])
    veri=dict(sahne=bolum,konum=konum,nispet=nispet,birlikte=birlikte,ikinci=sorted(ikinci),grup=denetim,m=m,v=v,ayet=kart,ps=sec(a.ps,'peygamber sahne cerceve ay birim_id'),
              b={k:sade(r) for k,r in a.bag.items()},olay={k:sade(r) for k,r in a.olay.items()},
              ad={x['peygamber']:x['ad'] for x in a.v['peygamberler']},
              tarih={r['birim_id']:sade(r) for r in a.v['tarihler'] if r['durum']=='esas'},
              tanik=sec(a.tanik,'kaynak_id turkce yer soz_kimin okuma'),kaynak=kaynak,
              siyer=ek.okuma,eser=ek.eser,iz=ek.iz,
              arka=sec(ek.kayit,'konu ortak fark guven ayetler'))
    return veri

def derle(yol):
    veri=yukle()
    dosya=lambda n:(H/n).read_text(encoding='utf8')
    bg='data:image/svg+xml;base64,'+base64.b64encode((H/'gece.svg').read_bytes()).decode()
    html=dosya('sayfa.html').replace('/*STIL*/',dosya('stil.css').replace('gece.svg',bg)).replace('/*KOD*/',dosya('atlas.js')+'\n'+dosya('ders.js'))
    img={p.stem:base64.b64encode(p.read_bytes()).decode() for p in sorted(D.glob('*.jpg'))}
    data=json.dumps(veri,ensure_ascii=False,separators=(',',':')).encode()
    payload=base64.b64encode(gzip.compress(data,compresslevel=6,mtime=0)).decode()
    yol.write_text(html.replace('/*RESIM*/',json.dumps(img)).replace('/*VERI*/',payload),encoding='utf-8')
    print(yol,yol.stat().st_size)

if __name__=='__main__':
    derle(Path(sys.argv[1]) if len(sys.argv)>1 else H/'index.html')
