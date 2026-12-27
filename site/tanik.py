# denetimin gösterilmemesini istediği kayıtlar (olay, eser, yer)
GIZLI_ESER=set()
GIZLI={('ubeyolum','kivam','2/727')}
# kur.py sonunda exec edilir: kıssa tanıkları -> site/tanik/<peygamber>.json, eserler -> site/kaynaklar.json, olay kaynakları -> V.olay[].ks
import os,re,unicodedata
KF=[('siralama','İniş sıralamaları'),('sistem','Sistem'),('veri','Tefsir'),('yayin','Yayın')]
KY={k['kaynak_id']:k for f,_ in KF for k in R('kaynaklar.'+f)}
TA=[t for f in('sistem','veri','yayin') for t in R('taniklar.'+f)]
NT=collections.Counter(t['kaynak_id'] for t in TA)
sayi=lambda v:int(re.search(r'\d+',v or '0').group() if re.search(r'\d+',v or '') else 0)
EK=[('buhari','el-Câmiu\'s-sahîh (olay hadisleri)','Buhârî',256,'hadis'),('muslim','el-Câmiu\'s-sahîh','Müslim',261,'hadis'),('ibnhisam','es-Sîretü\'n-nebeviyye','İbn Hişâm (İbn İshak\'tan)',218,'siyer'),('vakidi','Kitâbü\'l-Meğâzî','Vâkıdî',207,'siyer'),('ibnsad','et-Tabakātü\'l-kübrâ, 2. cilt','İbn Sa\'d',230,'tarih-tabakat')]
os.makedirs(C_+'tanik',exist_ok=True)
for f in glob.glob(C_+'tanik/*.json'):os.remove(f)
SK={'bag':0,'sebep':1,'kosul':2,'yenilik':3,'metin':4,'tarih':5};YO={'destekler':'d','bilgi-verir':'b','farkli-gorus':'f','karsi-cikar':'k'}
ey=lambda y:re.sub(r',? ?Şâmile sayfası \d+|\(Şâmile sayfası \d+\)','',y).replace('()','').strip()
kokle=lambda t:t['tanik_id'] if t['kok'] in('kendi','') else t['kok']
NS_={x['tanik_id']:f". Asıl yeri: {x['karsilik']} {x['yer']}" for l in A35['nispet'].values() for x in l if x.get('karsilik') and x.get('yer')}
TP=collections.defaultdict(lambda:collections.defaultdict(list));EI=list(dict.fromkeys(t['kaynak_id'] for t in TA if t['pasaj_id']))
for t in TA:
    if t['pasaj_id']:p=P[t['pasaj_id']];TP[p['peygamber']][int(p['sure_no'])].append(t)
OZ={}
for pe,su in TP.items():
    D={};AS_={}  # sözlerin asılları ayrı dosyada durur, yalnız istenince iner
    for s,l in su.items():
        g=set();r=[]
        for t in sorted(l,key=lambda t:SK[t['katman']]):
            a=(t['kaynak_id'],t['turkce'])
            if a in g:continue
            g.add(a);r.append([EI.index(t['kaynak_id']),ey(t['yer'])+NS_.get(t['tanik_id'],''),duz(t['turkce']),YO[t['yon']],SK[t['katman']]])
            if t['asil_metin'] and t['asil_metin']!=t['turkce']:AS_[f'{s}.{len(r)-1}']=t['asil_metin'];r[-1].append(KY[t['kaynak_id']]['dil'])
        D[s]=r;OZ[pe,s]=(len({t['kaynak_id'] for t in l}),len({kokle(t) for t in l}),len(r))
    json.dump(AS_,open(C_+f'asil/{pe}.json','w'),ensure_ascii=False,separators=(',',':'))
    json.dump(D,open(C_+f'tanik/{pe}.json','w'),ensure_ascii=False,separators=(',',':'))
def yuzyil(k):
    h=sayi(k['vefat_hicri'])
    return int(h*0.970224+621.57)//100+1 if h else (sayi(k['yil'])-1)//100+1 if 600<sayi(k['yil'])<2100 else 0
KL_=[dict(i=i,ad=k['ad'],yz=k['yazar'],h=sayi(k['vefat_hicri']),y=k['yil'],c=yuzyil(k),d=k['dil'],t=k['tur'],a=k['adres'] if k['adres'].startswith('http') else '',o=k['okuma'],n=NT[i]) for i,k in KY.items() if i!='buhari-sahih']
KL_+=[dict(i=i,ad=a,yz=y,h=h,y='',c=int(h*0.970224+621.57)//100+1,d='ar',t=t,a='',o='ilgili-bolumler',n=0) for i,a,y,h,t in EK]
OK_=dict(eserler={},olaylar=collections.defaultdict(list))
for f_ in('siyer/olaylar','olaylar/hadis-tefsir-modern'):
    f_=TARAMA+f_+'.json'
    if os.path.exists(f_):
        z_=json.load(open(f_));OK_['eserler'].update({k:v for k,v in z_['eserler'].items() if k not in OK_['eserler']})
        for k,v in z_['olaylar'].items():OK_['olaylar'][k]+=[x for x in v if (k,x['eser']) not in GIZLI_ESER]
for k_,v_ in YO_.items():OK_['olaylar'][k_]+=v_['kaynak']
MOD_=('modern','eski Batı araştırması')
RV=json.load(open(S_+'girdi/rivayetler.json'));yab=(set(OK_['olaylar'])|set(RV['olaylar']))-{o['id'] for o in out}
if yab:print('YABANCI OLAY',yab)
sd=lambda t:re.sub('[^a-z]','',unicodedata.normalize('NFD',t.lower().replace('ı','i')).encode('ascii','ignore').decode())
var_={(sd(k['yz'])[:9],sd(k['ad'])[-9:]) for k in KL_};ns=collections.Counter(x['eser'] for v in OK_['olaylar'].values() for x in v if x['okuma']!='eslesme')
OZ_={x['eser'] for v in OK_['olaylar'].values() for x in v if x['okuma']=='ikincil'}-{x['eser'] for v in OK_['olaylar'].values() for x in v if x['okuma']!='ikincil'}
TM_={x['eser'] for v in OK_['olaylar'].values() for x in v if x['okuma'] not in('kismi','ikincil','eslesme')}
for i,e in OK_['eserler'].items():
    if ns[i] and (sd(e['yazar'])[:9],sd(e['ad'])[-9:]) not in var_:
        KL_.append(dict(i='o-'+i,ad=e['ad'],yz=e['yazar'],h=0,y=str(e['yil']) if e.get('yil') else f"ö. {e['vefat']}" if e.get('vefat') else '',c=(sayi(str(e.get('yil') or e.get('vefat') or 1))-1)//100+1 if e.get('yil') or e.get('vefat') else 0,d={'Arapça':'ar','Türkçe':'tr','İngilizce':'en','Almanca':'de','Fransızca':'fr','Farsça':'fa','İtalyanca':'it'}.get(e['dil'],e['dil']),t='tarih-tabakat' if e['tur']=='tarih' else 'makale' if e['tur'] in MOD_ else e['tur'],a=e.get('adres') or '',o='ozet' if i in OZ_ else 'ilgili-bolumler' if i in TM_ else 'cevre',n=0,m=ns[i]))
json.dump(dict(e=[[KY[i]['ad'],KY[i]['yazar'],sayi(KY[i]['vefat_hicri']),KY[i]['yil'],KY[i]['tur']] for i in EI],k=KL_),open(C_+'kaynaklar.json','w'),ensure_ascii=False,separators=(',',':'))
# kaç tanık: yolculuk adımına ve kıssa kartına
for pe,v in Y.items():
    for z in v['st']:
        if (pe,z['s']) in OZ:z['t']=OZ[pe,z['s']]
for o in out:
    if o['tur']=='K':
        l=[t for pe,su in TP.items() for t in su.get(int(o['id'][1:]),[])];o['es']=len({t['kaynak_id'] for t in l});o['pp']=[pe for pe,su in TP.items() if int(o['id'][1:]) in su]
# olay kaynakları
MDK=lambda e:', '.join(filter(None,[e.get('yayin'),(e.get('cilt') or '')+('/' if e.get('cilt') and e.get('sayi') else '')+(e.get('sayi') or ''),str(e.get('yil') or '')]))
_b=json.load(open(TARAMA+'siyer/baglar-siyer.json'));BS_=_b['baglar'];BSE=_b['eserler']
TFA=dict(mevsua="Mevsûatü't-tefsîri'l-me'sûr",kesir='İbn Kesîr tefsiri',cevzi="İbnü'l-Cevzî tefsiri",durr="Süyûtî, ed-Dürrü'l-mensûr",begavi='Begavî tefsiri')
for o in out:
    if o['tur']=='K':continue
    ks=[]
    for a in o['ay']:
        v=dg.get(f"{o['id']}|{a[0]}:{a[1]}-{a[2]}")
        if a[3]=='R' and v:
            a+= [None]*(7-len(a));a.append([TFA[x] for x in v['ok']])
            for x in v['ok']:
                q=next((k for k in ks if k[0]==TFA[x]),None)
                if not q:q=[TFA[x],[],''];ks.append(q)
                q[1].append(f'{a[0]}:{a[1]}')
    ks=[[k[0],', '.join(k[1])+' tefsirinde iniş rivayeti',''] for k in ks]
    hs=collections.OrderedDict()
    for x in o.get('h',[]):hs.setdefault(x[0].split()[0],[]).append(x[0].split()[1])
    ks=[[k,'hadis '+', '.join(v),''] for k,v in hs.items()]+[[*(x.split(', ',1) if ', ' in x else ('Vâkıdî','sefer listesi') if 'Vâkıdî' in x else (x,'')),''] for x in o['kay']]+ks
    for d_ in re.split(r' ve |; |, ',o.get('dn','') or ''):
        d_=d_.strip()
        if d_ and d_ not in('Buhârî','Müslim') and not any(d_.split()[0] in k[0] for k in ks):ks.append([d_,'anlatımı bu metinle karşılaştırıldı',''])
    # yeni taranan eserler: bağımsız anlatımlar ayrı, aynı metni tekrar edenler onun altında
    L=[x for x in OK_['olaylar'].get(o['id'],[]) if x['okuma']!='eslesme' and (o['id'],x['eser'],x['yer']) not in GIZLI and (x['okuma']!='eslesme' or any(y['eser']==x.get('ayni') and y['okuma']!='eslesme' for y in OK_['olaylar'][o['id']]))];tam=lambda e:', '.join(filter(None,[OK_['eserler'][e]['yazar'],OK_['eserler'][e]['ad']]))
    if L:
        an={}
        for x in sorted(L,key=lambda x:OK_['eserler'][x['eser']].get('vefat') or 3000):
            if x['okuma']=='eslesme' and x.get('ayni'):continue
            an.setdefault(x['eser'],[]).append([tam(x['eser']),x['yer'],x['ne'],x.get('kok',''),x.get('ayrilik',''),[OK_['eserler'][x['bagli']]['yazar']] if x.get('bagli') in OK_['eserler'] else [],OK_['eserler'][x['eser']].get('vefat') or 0,OK_['eserler'][x['eser']]['tur']]+([[MDK(OK_['eserler'][x['eser']]),OK_['eserler'][x['eser']].get('adres') or '',1 if x['okuma']=='ikincil' else 0,duz(re.sub(r'^Eski Batı araştırması\.? *','',OK_['eserler'][x['eser']].get('not') or ''))]] if OK_['eserler'][x['eser']]['tur'] in MOD_ else []))
        for x in L:
            if x['okuma']=='eslesme' and x.get('ayni'):
                k=next((k for k in an.get(x['ayni'],[]) if k[2]==x['ne']),None) or (an.get(x['ayni']) or [None])[0]
                if k:k[5].append([tam(x['eser']),x['yer']])
                else:an.setdefault(x['eser'],[]).append([tam(x['eser']),x['yer'],x['ne'],x.get('kok',''),'',[],0])
        yeni=[k for v in an.values() for k in v];tef=lambda t:t=='tefsir';adl={q:' '.join(OK_['eserler'][x['eser']]['yazar'] for x in L if tef(OK_['eserler'][x['eser']]['tur'])==q) for q in(True,False)}
        ks=[k for k in ks if not k[0].split(' (')[0].split(',')[0].replace(' tefsiri','') in adl['tefsir' in k[0]+k[1]]]+yeni
    o['en']=len({OK_['eserler'][x['eser']]['yazar']+OK_['eserler'][x['eser']]['ad'] for x in L if x['okuma']!='eslesme' and OK_['eserler'][x['eser']]['tur'] not in MOD_})+sum(1 for k in ks if len(k)<6)
    o['ks']=ks
    if n_:=sum(len(k)>8 for k in ks):o['mn']=n_
    if o['id'] in BS_:o['bg']=[[r,[[BSE[x['eser']],x['yer'],1 if x['indi'] else 0] for x in l]] for r,l in BS_[o['id']].items()]
    ra=lambda e:', '.join(filter(None,[RV['eserler'][e]['yazar'],RV['eserler'][e]['ad']]))
    o['rv']=[[x['kok'],x['ne'],ra(x['eser'])+(' '+x['yer'] if x['yer'] else ''),len({k['eser'] for k in x['kitaplar']})-1,1 if x['ayrilik'] else 0] for x in RV['olaylar'].get(o['id'],[])]
SU=[lambda o:any(a[3]=='A' for a in o['ay'])]+[(lambda r:lambda o:any(re.search(r,k[0]) and 'tefsir' not in k[0]+k[1] and (len(k)<8 or k[7]!='tefsir') for k in o['ks']))(r) for r in('Buhârî','Müslim','Ahmed b|Ebû Dâvûd|Tirmizî|Nesâî|İbn Mâce|Hâkim|Dârimî|İbn Ebû Şeybe|Abdürrezzâk','İbn İshak|İbn Hişâm','Vâkıdî',"İbn Sa'd",'Belâzürî','Taberî','Beyhakî','İbn Kesîr')]+[lambda o:any('tefsir' in k[0]+k[1] or len(k)>7 and k[7]=='tefsir' for k in o['ks'])]
os.makedirs(C_+'eser',exist_ok=True);EP=collections.defaultdict(dict)
for o in out:
    if o['tur']=='K':continue
    o['tb']=[i for i,f in enumerate(SU) if f(o)];EP[o['evre']][o['id']]=[o.pop('ks'),o.pop('rv')]
for k,v in EP.items():json.dump(v,open(C_+f'eser/{k}.json','w'),ensure_ascii=False,separators=(',',':'))
print('eser dosyaları',{k:os.path.getsize(C_+f'eser/{k}.json')//1024 for k in EP},'söz',sum(len(k)>5 for v in EP.values() for z in v.values() for k in z[0]),'rivayet',sum(len(z[1]) for v in EP.values() for z in v.values()),'az kaynaklı',sum(o['en']<2 for o in out if o['tur']!='K'))

# kıssayı açıklayan tefsirler -> site/eser/kissa.json
KT=json.load(open(S_+'girdi/kissa-tefsir.json'));AKT={'فتح القدير':"Şevkânî'nin tefsirinden",'تفسير الرازي':"Râzî'nin tefsirinden"};KTS={}
for o in out:
    if o['tur']!='K':continue
    l=[x for x in KT['olaylar'].get(o['id'],[]) if x['kapsam']=='kissa']
    md=[[', '.join([OK_['eserler'][x['eser']]['yazar'],OK_['eserler'][x['eser']]['ad']]),x['yer'],x['ne'],'',x.get('ayrilik',''),[],0,OK_['eserler'][x['eser']]['tur'],[MDK(OK_['eserler'][x['eser']]),OK_['eserler'][x['eser']].get('adres') or '',1 if x['okuma']=='ikincil' else 0,duz(re.sub(r'^Eski Batı araştırması\.? *','',OK_['eserler'][x['eser']].get('not') or ''))]] for x in OK_['olaylar'].get(o['id'],[]) if OK_['eserler'][x['eser']]['tur'] in MOD_]
    if md:o['mn']=len(md)
    if l or md:
        KTS[o['id']]=[[[KT['eserler'][x['eser']]['yazar'],KT['eserler'][x['eser']]['ad'],KT['eserler'][x['eser']].get('vefat') or 0,x['yer'],x['ayet'],x['ne'],x['ayrilik'],AKT[x['aktarma']] if x['aktarma'] else ''] for x in sorted(l,key=lambda x:KT['eserler'][x['eser']].get('vefat') or 3000)],md];o['kt']=len(l)+len(md)
json.dump(KTS,open(C_+'eser/kissa.json','w'),ensure_ascii=False,separators=(',',':'))
print('kıssa tefsiri',len(KTS),sum(len(v[0]) for v in KTS.values()),'modern',sum(o.get('mn',0) for o in out),sum('mn' in o for o in out),'bağ',sum('bg' in o for o in out))
# önceki dinlerin arka planı -> site/arka.json (kayıt bir kez, âyet yerleri ayrı)
AP=json.load(open(G_+'arka-plan.json'));AK={};AY_=collections.defaultdict(list);AE={}
aye=lambda t:duz(t or '')
for k in AP['kissalar']:
    if k['id'] not in AK:
        AK[k['id']]=dict(p=k['peygamberler'],k=aye(k['konu']),t=k['tur'],o=aye(k['onceki']),q=aye(k['kuran']),b=aye(k['ortak']),f=aye(k['fark']),kn=aye(k['bilinirlik']),kk=aye(k['karsilastiran']),g={'yuksek':'g','orta':'o','dusuk':'z'}[k['guven']],i=aye(k['itiraz']),s=[[z['eser'],z['yer'],aye(z['ne']),1 if z['okuma']=='metin' else 0,z['adres'] if (z['adres'] or '').startswith('https') else ''] for z in k['kaynak']])
        for z in k['kaynak']:
            e=AP['eserler'][z['eser']];AE[z['eser']]=[e['ad'],e['tarih'],{'evet':0,'tartismali':1,'hayir':2}[e['kuran_oncesi']]]
    y=[k['bas'],k['son'],k['id']]
    if y not in AY_[k['sure']]:AY_[k['sure']].append(y)
AN_=collections.defaultdict(list);AR_=collections.defaultdict(list)
for x in(n for z in A35['ayet'].values() for n in z['notlar'] if n['tur']!='yakın okuma'):AN_[x['adres']].append([aye(x[k]) for k in('konu','inceleme','dayanak','sinir')])
for x in A35['m']['yer'].values():
    for a in x.get('ay',[]) if x.get('yorum') else []:AR_[a].append([aye(x['ad']),aye(x['yorum'])])
for x in oku(S_+'girdi/olay-yer-farki.json'):
    o_=next(o for o in out if o['id']==x['olay']);o_.setdefault('yf',[]).append(x['ad_35'])
json.dump(dict(n=AN_,r=AR_,e=AE,p={p:[aye(v['ozet']),[aye(x) for x in v['benzer']],[aye(x) for x in v['farkli']]] for p,v in AP['peygamberler'].items()},k=AK,y=AY_),open(C_+'arka.json','w'),ensure_ascii=False,separators=(',',':'))
print('arka plan',len(AK),os.path.getsize(C_+'arka.json')//1024)


# siyer olayına bağlanmamış ayetlerin iniş rivayetleri -> site/inis.json
AI_=json.load(open(TARAMA+'ayet-inis/ayet-inis.json'));eA_=lambda i:', '.join(filter(None,[AI_['eserler'][i]['yazar'],AI_['eserler'][i]['ad']]))
json.dump({a:[[x['kok'],x['ne'],eA_(x['eser'])+(' '+x['yer'] if x['yer'] else ''),len({k['eser'] for k in x['kitaplar']}-{x['eser']}),x['sihhat'],x['sihhat_notu']] for x in l] for a,l in AI_['ayetler'].items()},open(C_+'inis.json','w'),ensure_ascii=False,separators=(',',':'))
print('ayet inişi',len(AI_['ayetler']),os.path.getsize(C_+'inis.json')//1024)
