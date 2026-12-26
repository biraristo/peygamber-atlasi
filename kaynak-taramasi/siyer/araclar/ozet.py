"""olaylar.json + baglar.json -> ayrisan-yerler.md, baglar-siyer.json, siyerde-gorulmeyenler.md"""
import json
from eserler import E as ES
P='/mnt/project-files/olay-kaynaklari/'
J=json.load(open(P+'olaylar.json'));O=J['olaylar'];B=json.load(open('baglar.json'))
v=[o for o in json.load(open('/mnt/project-files/tasarim/zaman-tuneli/v2/veri.json'))['olay'] if o['tur']!='K']
AD=lambda e:f'{ES[e][1]}, {ES[e][0]}'
L=['# Siyer ve tarih eserlerinin ayrıldığı yerler','','Bu dosya `olaylar.json` içindeki okunmuş kayıtlardan üretilir. Yalnız bir eserin ötekilerden ayrıldığı ya da tartışmayı açıkça andığı yerler vardır. Eserlerin ölüm yılına göre dizilir.','']
n=0
for o in v:
    X=[x for x in O.get(o['id'],[]) if x['ayrilik'] and x['okuma']!='eslesme']
    if not X: continue
    n+=1;L+=[f"## {o['ad']} ({o['yil']})",'']+[f"- **{AD(x['eser'])}, {x['yer']}:** {x['ayrilik']}" for x in X]+['']
open(P+'ayrisan-yerler.md','w').write('\n'.join(L))
R={}
for i,d in B.items():
    for a,l in d.items():
        R.setdefault(i,{})[a]=[dict(eser=z['eser'],yer=z['yer'],indi=z['indi']) for z in sorted(l,key=lambda z:ES[z['eser']][2])]
json.dump({'aciklama':'Olayın atlasta bağlandığı ayet, siyer ve tarih eserlerinde olayın anlatıldığı yerde geçiyor mu? Bilgisayar taramasıdır, okuma değildir. "indi": ayetten hemen önce bir iniş sözü (nezele, enzele) var. "indi": false olan yer iniş kanıtı değildir, ayet orada yalnız anılıyor. Listede olmayan bağ yok demek değildir, taranan yerde görülmedi demektir. Birbirinden aktaran eserler ayrı tanık sayılmaz.','eserler':{e:ES[e][0] for d in R.values() for l in d.values() for z in l for e in [z['eser']]},'baglar':R},open(P+'baglar-siyer.json','w'),ensure_ascii=False,indent=0)
yok=[o for o in v if not any(x['okuma']!='eslesme' for x in O.get(o['id'],[]))]
open(P+'siyerde-gorulmeyenler.md','w').write('# Taranan siyer ve tarih eserlerinde görülmeyen olaylar\n\nBu olaylar için okunmuş kayıt yok. Bu, haberin uydurma olduğunu göstermez. Çoğu ayetlerin iniş nedenini anlatan tefsir haberleridir ve dayanakları o eserlerdedir. Aramada ayetin sözleri ve olayın kişileri kullanıldı.\n\n'+'\n'.join('- '+o['ad'] for o in yok)+'\n')
say=[sum(x['okuma']!='eslesme' for x in O.get(o['id'],[])) for o in v]
print('ayrılan olay',n,'görülmeyen',[o['id'] for o in yok],'tek eser',sum(s==1 for s in say),'≥3',sum(s>=3 for s in say),'olay',len(v))
