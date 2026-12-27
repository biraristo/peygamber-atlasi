import shutil
# harita: olayların ve peygamberlerin yerleri
# yeni olaylar için yer eşlemesi burada yeniden çıkarılır, harita kolunun dosyasına yazılmaz
import subprocess as sp_
os.makedirs(G_+'esle',exist_ok=True);shutil.copy(TARAMA+'siyer/olaylar.json',G_+'esle/olaylar.json')
_t=oku(TARAMA+'olaylar/hadis-tefsir-modern.json')
for _a in('hadis','tefsir'):json.dump(dict(eserler=_t['eserler'],olaylar={k:[r for r in v if r['tur']==_a] for k,v in _t['olaylar'].items()}),open(G_+f'esle/{_a}.json','w'),ensure_ascii=False)
_v=json.load(open(C_+'veri.json'))
for _o in _v['olay']:
    if _o['id'] in YO_:_o['yer']=_o['yer'].replace(' ve ',', ').replace('Bakî',"Bakī'")
_h=json.load(open(S_+'harita/harita-yerleri.json'))
for _a,_i,_k in(('Akīk','medine:akik','k'),('Evtâs','hicaz:evtas','y'),("Sel' dağı",'medine:sel','k'),('Dımaşk çevresi','hicaz:dimask','b')):_v['yer'].setdefault(_a,[_h[_i]['enlem'],_h[_i]['boylam'],_k,''])
json.dump(_v,open(G_+'esle/veri.json','w'),ensure_ascii=False)
print('YER',sp_.run(['python3',S_+'harita/esle.py',G_+'esle/veri.json',S_+'harita/harita-yerleri.json',G_+'esle',G_+'esle'],capture_output=True,text=True))
OY=json.load(open(G_+'esle/olay-yer.json'))['olaylar'];VJ=json.load(open(C_+'veri.json'));YR={}
for o in VJ['olay']:
    o.pop('yn',None)
    if o['tur']=='K' or o['id'] not in OY:continue
    o['yn']=[]
    for r in OY[o['id']]:
        k=r['yer'];e=YR.setdefault(k,[r['enlem'],r['boylam'],'y',aye(r['not']) if r['duzey']!='sehir' else ('Kaynak yalnız şehrin adını veriyor. Nokta şehrin tamamını gösterir.')])
        if r['kesinlik']=='kesin' and r['duzey']!='bolge':e[2]='k'
        if k not in o['yn']:o['yn'].append(k)
VJ['yer']=YR;json.dump(VJ,open(C_+'veri.json','w'),ensure_ascii=False,separators=(',',':'))
PYR={}
for r in json.load(open(S_+'harita/peygamber-yer.json')):
    PYR.setdefault(r['peygamber'],[]).append([aye(r['yer']),r['enlem'],r['boylam'],aye(r['ne']),r['kuran'],{'kesin':0,'yaklasik':1,'tartismali':2,'gelenek':3}[r['kesinlik']],aye(r['dayanak']),aye(r['itiraz']),1 if r['haritada'] else 0])
HJ=dict(p=PYR);json.dump(HJ,open(C_+'harita.json','w'),ensure_ascii=False,separators=(',',':'))
shutil.copy(G_+'esle/olay-yer.json',C_+'olay-yer.json');shutil.copy(S_+'harita/peygamber-yer.json',C_+'peygamber-yer.json')
OZT_={}  # olayların ortak anlatımı: henüz yazılmadı
json.dump(OZT_,open(C_+'olay-ozet.json','w'),ensure_ascii=False,separators=(',',':'))
print('özet',len(OZT_));print('harita',len(YR),'yer',sum(map(len,PYR.values())),'peygamber yeri')
