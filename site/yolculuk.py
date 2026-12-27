# kur.py sonunda exec edilir: peygamber yolculukları -> site/yol.json, dönüm noktaları -> V.olay[].an
import os
ANA=dict(l.rstrip('\n').split('|') for l in open('ana.txt') if '|' in l)
assert set(ANA)<={o['id'] for o in out},set(ANA)-{o['id'] for o in out}
for o in out:
    if o['id'] in ANA:o['an']=ANA[o['id']]
YG=dict(l.rstrip('\n').split('|') for l in open('yolcu.txt') if '|' in l)
sv=lambda u,d:{'yuksek':'a' if d=='ayette-acik' else 'g','orta':'o','dusuk':'z'}.get(u,'z')
duz=lambda t:t.replace('İbrâhîm','İbrâhim').replace('İshâk','İshak').replace('âyet','ayet').replace('Âyet','Ayet').replace(' / ','; ')
SF=K_+'devam/sure-donemleri/sureler.json'
SR=json.load(open(SF)) if os.path.exists(SF) else None
sno={x['no']:x for x in SR['sureler']} if SR else {}
def sr(s):
    if s in sno:return sno[s]['sira']
    k=K.get(str(s));return (k[0] if k else {2:1.1,3:1.2,33:1.3,4:1.35,57:1.38,22:1.4,5:1.6}.get(s,1.45))*100
MA={m['motif_id']:m['ad'] for m in R('motifler.sistem')};MP=collections.defaultdict(list)
for m in R('ayet_motifleri.sistem'):
    if m['motif_id'] not in MP[m['pasaj_id']]:MP[m['pasaj_id']].append(m['motif_id'])
TERS=collections.defaultdict(list)
for e_,ks in KIM.items():
    for k_ in ks:TERS[k_].append(e_)
MS={'peygamber':'p','karsi-cikanlar':'k','muminler':'m','ehl-i-kitap':'e','munafiklar':'i','birden-cok':'c','belirsiz':'b'}
YP=collections.defaultdict(lambda:collections.defaultdict(list))
for p in P.values():YP[p['peygamber']][int(p['sure_no'])].append(p)
BP=collections.defaultdict(list)
for b in B:
    if b['sonuc']=='ayakta':BP[b['pasaj_id']].append(b)
Y={}
for pe,su in YP.items():
    gor=set();st=[]
    for s in sorted(su,key=sr):
        ps=sorted(su[s],key=lambda p:int(p['ayet_bas']));kk=[];m=[];ev=[];ye=[]
        for p in ps:
            kk.append([int(p['ayet_bas']),int(p['ayet_son']),('' if p['hacim'] in('sahne','uzun-kissa') or 'Üst bölüm' not in p['not'] else 'Yalnız adı geçiyor. Bölümün konusu: ')+duz(p['sahne']),1 if p['hacim'] in('sahne','uzun-kissa') else 0])
            for b in BP[p['pasaj_id']]:
                if b['duzey']=='muhatap':m.append([MS[b['muhatap']],b['iddia'],sv(b['guven'],b['dayanak']),[[int(b['ayet_bas'] or p['ayet_bas']),int(b['ayet_son'] or p['ayet_son'])]]])
                elif b['olay_id']:
                    for e_ in TERS[b['olay_id']]:
                        if not any(x[0]==e_ for x in ev):ev.append([e_,sv(b['guven'],b['dayanak'])])
            for t in MP[p['pasaj_id']]:
                if t not in gor:gor.add(t);ye.append(MA[t])
        # aynı söz birden çok pasajda yinelenebilir
        q=[]
        for x in sorted(m,key=lambda x:('pkmeicb'.index(x[0]),'agoz'.index(x[2]))):
            z=next((y for y in q if y[:2]==x[:2]),None)
            if z:z[3]+=[r for r in x[3] if r not in z[3]]
            else:q.append(x)
        st.append(dict(s=s,k=kk,m=q,w=sum(z[1]-z[0]+1 for z in kk),mt=sorted({list(MA).index(t) for p in ps for t in MP[p['pasaj_id']]}),**({'ev':ev} if ev else {}),**({'y':ye} if ye else {}),**({'n':nn} if (nn:=ayrinot(s,[(z[0],z[1]) for z in kk])) else {})))
    Y[pe]=dict(g=YG[pe],st=st)
KD={s:SNR[s][1] for s in SNR}
KD.update({int(l.split('|')[0]):l.rstrip('\n').split('|')[1] for l in open('durum_ek.txt')})
EV5=['mekke-ilk','mekke-orta','mekke-son','medine-ilk','medine-son']
def ev5(s):
    if s in sno:return EV5.index(sno[s]['evre'])
    v=sr(s);return 0 if v<=35 else 1 if v<=62 else 2 if v<=100 else 3
use=sorted({s for v in YP.values() for s in v})
assert set(use)<=set(KD),set(use)-set(KD)
exec(open(S_+'tanik.py').read())
json.dump(dict(du=[l.rstrip('\n').split('|') for l in open('dunya.txt')],p=Y,d=KD,mo=list(MA.values()),r={s:sno[s]['sira'] for s in use},e={s:ev5(s) for s in use},t=[s for s in use if s in sno and sno[s]['uyum']=='ayrisik']),open(C_+'yol.json','w'),ensure_ascii=False,separators=(',',':'))
print('yolculuk',len(Y),sum(len(v['st']) for v in Y.values()),os.path.getsize(C_+'yol.json'),'sureler',len(sno))
