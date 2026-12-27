import csv,collections
from yap import *
from kaynak import *
Q=kuran()
AR=lambda s,a:Q[s-1]['verses'][a-1]['text'].replace('\u06de','').strip().translate({0x657:0x8f0,0x65e:0x8f1,0x656:0x8f2})
TR={(x['chapter'],x['verse']):x['text'] for x in meal()}
R=lambda f:list(csv.DictReader(open(K_+f'sistem/veri/{f}.csv')))
P={p['pasaj_id']:p for p in R('pasajlar.veri')};B=R('baglar.sistem')
sys.path.insert(0,K_+'harita');import derle as ATLAS_
A35=ATLAS_.yukle()  # ChatGPT'nin atlası: ayet notları, dersler, yerler ve atıflar
S={int(r['sure_no']):r for r in R('sureler.veri')} if os.path.exists(K_+'sistem/veri/sureler.veri.csv') else {}
SA={int(k):v for k,v in oku(S_+'girdi/adlar.json')['sure'].items()}
AD=json.load(open(S_+'girdi/adlar.json'))['peygamber'];AD.update({'ilyas':'İlyâs','elyesa':'Elyesa','yasin-elcileri':"Yâsîn'deki elçiler"})
OLAY='''vahiy O-ilk-vahiy KS-gorev-basi|acikdavet O-acik-davet|alay KS-alay|bilal O-bilal-azat|iskence KS-iskence|yoksul KS-yoksullar O-yoksullari-kovma|leheb KS-akraba-dusmanligi|safa O-safa-istegi|zibara O-ibnuz-zibara|yol KS-yol-kesme|utbe O-utbe|boguldu O-kabe-saldirisi|sikayet O-ebu-talib-basvuru KS-himaye|sadanne O-sad-annesi|kissaistegi O-kissa-istegi|yesrib O-yesrib-sorusu|tavaf KS-ciplak-tavaf|habes1 O-habes-1 KS-habes KS-goc|habes2 O-habes-2|omer O-omer KS-guclenme|hamza O-hamza|boykot O-boykot KS-boykot|ebutalibolum O-huzun-yili KS-himayesiz|taif O-taif|nahle O-nahle|isra O-isra|akabe2 O-akabe|kabileler KS-yurt-arayisi|cikis O-hicret|plan KS-oldurme-plani|yahudi KS-yahudi-tartisma O-yahudi-konusmalari KS-medine-kurulus|kible O-kible|bedir O-bedir|kaynuka O-kaynuka-uyari|izin KS-savas|uhud O-uhud KS-uhud|nadirplan O-nadir-girisimi|onder O-yahudi-kureys|zeyneb O-zeyneb|hendek O-hendek KS-kusatma|ifk O-ifk|hudeybiye O-hudeybiye KS-baris|hayber O-hayber|hatib O-hatib-mektubu|fetih O-fetih KS-fetih|tebuk O-tebuk|munafik KS-ic-gerilim|ila O-es-kirginligi|necran KS-hristiyan-tartisma O-necran KS-hristiyan O-necran-sorusu|veda O-veda O-hac-sorusu|vefat O-vefat|istigfar O-istigfar-sorusu|makam O-omer-makam|dava O-yahudi-davasi|sevgili O-en-sevgili-is|nadr O-nadr-oykuleri|kitlik O-kitlik|minber O-minber-sorulari|heyet O-heyetler|habesheyet O-mekke-hristiyan|aliyanina O-ali-duasi'''
KIM={x.split()[0]:x.split()[1:] for x in OLAY.split('|')};ids={e['id'] for e in EV};assert set(KIM)<=ids,set(KIM)-ids
kul=set(sum(KIM.values(),[]));print('eşlenmeyen',{b['olay_id'] or b['kosul_id'] for b in B if b['duzey']!='muhatap'}-kul)
G={'yuksek':3,'orta':2,'dusuk':1,'':0}
tem=lambda t:re.sub(r'\s*\((?:T|TR|BG|O|KS)-[^)]*\)','',t)
def bag(b,kisa=False):
    p=P[b['pasaj_id']];x=dict(n=int(p['sure_no']),b=int(b['ayet_bas'] or p['ayet_bas']),e=int(b['ayet_son'] or p['ayet_son']),i=b['iddia'],u=b['guven'],d=b['dayanak'],t=b['duzey'],c=b['sonuc'],h=b['muhatap'])
    if not kisa:x['g']=tem(b['gerekce'])
    return x
def grupla(L):
    D=collections.OrderedDict()
    for b in L: D.setdefault(P[b['pasaj_id']]['peygamber'],[]).append(bag(b))
    return sorted(([p,sorted(v,key=lambda x:-G[x['u']])] for p,v in D.items()),key=lambda z:(-G[z[1][0]['u']],-len(z[1])))
BG={};cur=None
for f in('bag1.txt','bag2.txt'):
    for l in filter(None,map(str.strip,open(f))):
        if l[0]=='#': cur=l[1:];continue
        rf,c,t=l.split(' ',2);s_,a_=rf.split(':');a_,b_=(a_.split('-')*2)[:2];BG[cur,int(s_),int(a_),int(b_)]=(c,t)
HD=collections.defaultdict(list)
for l in open('hadis.txt'):
    e_,n_,_,t=l.rstrip('\n').split('|');no,_,al=n_[1:].partition('.')
    HD[e_].append([('Buhârî ' if n_[0]=='B' else 'Müslim ')+no,('bukhari:' if n_[0]=='B' else 'muslim:')+no+(chr(96+int(al)) if al else ''),t])
ZC={l.split('|')[0]:l.rstrip('\n').split('|')[1:] for l in open('zincir.txt')}
assert set(HD)|set(ZC)<=ids
dg=json.load(open(S_+'girdi/tefsir-izi.json'));kay={};L2=[]
for e in EV:
    A=[];X=[]
    for s,a,b,k in e['ayet']:
        v=dg.get(f"{e['id']}|{s}:{a}-{b}",dict(ok={},gor={}))
        if k=='R' and not v['ok']: k='T'
        c,t=BG[e['id'],s,a,b]
        if c=='X': X.append([s,a,b,t]);continue
        A.append([s,a,b,k,len(v['ok']) if k=='R' else len(v['gor']),c,t])
    bl=[b for b in B if b['duzey']!='muhatap' and (b['olay_id'] or b['kosul_id']) in KIM.get(e['id'],[])]
    if e['id']=='cikis': bl=[b for b in bl if b['bag_id']!='BG-musa-0178']
    if e['id']=='selam': bl=[b for b in B if b['bag_id']=='BG-musa-0178']
    if e['id']=='alay': bl+=[b for b in B if b['bag_id'] in('BG-yunus-0012','BG-nuh-0075','BG-musa-0187','BG-davud-0021','BG-eyyub-0009')]
    var=grupla([b for b in bl if b['sonuc']=='ayakta']);yok=grupla([b for b in bl if b['sonuc']!='ayakta'])
    # peygamber bağının ayeti olayın ayet listesinde yoksa ekle
    for p,v in var:
        for x in v:
            if not any(s==x['n'] and a<=x['b'] and b>=x['e'] for s,a,b,*_ in A):
                if not any(q[:3]==[x['n'],x['b'],x['e']] for q in A): A.append([x['n'],x['b'],x['e'],'K',0,'K',x['i']])
    A.sort(key=lambda x:'DKVY'.index(x[5]))
    L2.append(dict(id=e['id'],tur='P' if var else 'A' if A else 'Y',ad=e['ad'],yil=e['yil'],evre=e['evre'],yer=e['yer'],anl=e['anl'],kay=[*([f"İbn Hişâm, {IHC[e['id']]}. cilt"] if e['id'] in IHC else []),*(['Vâkıdî (sefer listesi)'] if e['id'] in VK else [])],**({'tn':TN[e['id']]} if e['id'] in TN else {}),ay=A,var=var,yok=yok,**({'bs':X} if X else {}),**({'h':HD[e['id']]} if e['id'] in HD else {})))
# önceki ve sonraki olay
for i,o in enumerate(L2):
    if o['id'] in ZC: o['zi']=ZC[o['id']]
    elif o['evre'] not in('baski','belirsiz'): 
        q=lambda j:L2[j]['id'] if 0<=j<len(L2) and L2[j]['evre'] not in('baski','belirsiz') else ''
        if q(i-1) or q(i+1): o['zi']=[q(i-1),q(i+1),'']
# kıssa kartları
K=json.load(open(S_+'girdi/konum2.json'));SNR={}
_S=json.load(open(K_+'devam/sure-donemleri/sureler.json'));sno={x['no']:x for x in _S['sureler']};json.dump(_S,open(C_+'sureler.json','w'),ensure_ascii=False,separators=(',',':'))
def ayrinot(s,ar):
    q=[]
    for b in sno[s]['bolumler']:
        if b['tur']!='ayri' or not any(b['bas']<=e and b['son']>=a for a,e in ar):continue
        r=f"{s}:{b['bas']}"+(f"-{b['son']}" if b['son']>b['bas'] else '');yy={'yolda':'yolda',"Mekke":"Mekke'de",'Medine':"hicretten sonra"}[b['yer']]
        q.append((f"{r}. {b['ne']}" if b['yer']==sno[s]['yer'] else f"{r} için “{yy} indi” diyenler var. Kaynak: {b['dayanak']}.")+(' '+b['itiraz'] if b['itiraz'] else ''))
    return q
for l in open('kissa.txt'):
    p=(l.rstrip('\n')+'||').split('|')[:5];SNR[int(p[0])]=p[1:]
psu={int(p['sure_no']) for p in P.values()};print('mesajsız sure',psu-set(SNR))
def kart(s):
    bas,dur,mes,nt=SNR[s];bl=[b for b in B if b['duzey']=='muhatap' and b['sonuc']=='ayakta' and int(P[b['pasaj_id']]['sure_no'])==s]
    D=collections.OrderedDict()
    for b in sorted(bl,key=lambda b:(b['muhatap']!='peygamber',-G[b['guven']])): D.setdefault(P[b['pasaj_id']]['peygamber'],[]).append(bag(b,1))
    ps=sorted([p for p in P.values() if int(p['sure_no'])==s],key=lambda p:int(p['ayet_bas']));gec=[]
    for p in ps:
        x=[s,int(p['ayet_bas']),int(p['ayet_son'])]
        if gec and x[1]<=gec[-1][2]: gec[-1][2]=max(gec[-1][2],x[2])
        else: gec.append(x)
    pb=[b for b in bl if b['muhatap']=='peygamber'];en=max(pb,key=lambda b:(G[b['guven']],b['dayanak']=='ayette-acik')) if pb else None
    if bool(bas)!=bool(pb): print('UYUŞMAZ',s,bool(bas),len(pb))
    k=K.get(str(s));sir='Medine' if s<6 or s in(22,33,57) else 'Mekke'
    yil='Medine yılları' if sir=='Medine' else {'mekke-ilk':'İlk','mekke-orta':'Orta','mekke-son':'Son'}[sno[s]['evre']]+' Mekke yılları'
    ad=bas or f"{SA[s]} suresinde "+('erkek ve dişinin yaratılışı' if s==92 else {87:"İbrâhim'in ve Mûsâ'nın sayfaları",95:'üç kutsal yere yemin'}.get(s) or 'eski kavimler ve elçiler' if s not in(30,35,39,31) else {30:'topraktan yaratılış',35:'topraktan yaratılış',39:'tek candan yaratılış',31:"Lokmân'ın öğüdü"}[s])
    order=sorted(D.items(),key=lambda kv:min(x['b'] for x in kv[1]))
    return dict(id=f'k{s}',tur='K',ad=ad,yil=yil,evre='',yer=f"{SA[s]} suresi",anl=dur,mes=mes,nt=nt,gu=(en['guven'],en['dayanak']) if en else None,tart=sno[s]['uyum']=='ayrisik',bl=ayrinot(s,[(x[1],x[2]) for x in gec]),ay=[x+['K',0] for x in gec],var=[[p,v] for p,v in order],yok=[]),sno[s]['sira']
KR=[(s,)+kart(s) for s in SNR]
out=[]
def seri(ev,lo): 
    r=[]
    for s,k,o in sorted(KR,key=lambda x:x[2]):
        if s>5 and s not in(22,33,57) and sno[s]['evre']==lo: k['evre']=ev;r.append(k)
    return r
son={'baslangic':seri('baslangic','mekke-ilk'),'baski':seri('baski','mekke-orta'),'kayip':seri('kayip','mekke-son')}
med={2:'yahudi',22:'izin',4:'yetimmal',57:'hurma',33:'saad',3:'hariskab',5:'ucler'}
for i,e in enumerate(L2):
    out.append(e)
    for s,h in med.items():
        if e['id']==h: k=next(x[1] for x in KR if x[0]==s);k['evre']=e['evre'];out.append(k)
    if i+1==len(L2) or L2[i+1]['evre']!=e['evre']: out+=son.get(e['evre'],[])
assert len({o['id'] for o in out})==len(out)
# ayrıntılı anlatım, kişiler, neden burada
DN=dict(l.rstrip('\n').split('|') for l in open('denet.txt') if '|' in l)
# aynı adlı başka kişiler
OZEL={('kasim','Abdullah'):'Abdullah (oğlu)',('ebter','Abdullah'):'Abdullah (oğlu)',('akabe0','Câbir b. Abdullah'):'Câbir b. Abdullah b. Riâb'}
DT={};PEY={'İbrâhim','Mûsâ','Sâlih','Süleymân'};AL={"Ebû Râfi' Sellâm":"Sellâm b. Ebü'l-Hukayk"}
for i in range(1,9):
    for l in open(f'ayr/a{i}.txt'):
        a,t,k=l.rstrip('\n').split('|');DT[a]=(t,[OZEL.get((a,x.strip()),AL.get(x.strip(),x.strip())) for x in k.split(';') if x.strip() and x.strip() not in PEY])
NB=dict(l.rstrip('\n').split('|') for l in open('neden.txt'));AY=re.compile('Ocak|Şubat|Mart|Nisan|Mayıs|Haziran|Temmuz|Ağustos|Eylül|Ekim|Kasım|Aralık|Ramazan')
def neden(o):
    if o['id'] in NB: return NB[o['id']]
    if o['tur']=='K': return 'Bu surenin yılı bilinmiyor. İniş sıralamalarının gösterdiği dönemin sonuna kondu.' if o['yil']!='Medine yılları' else 'Medine yıllarında indi. İçinde anlatılan olaylara yakın bir yere kondu.'
    if o['evre']=='belirsiz': return 'Kaynaklar yıl vermiyor. Tahminle bir yere koymamak için bu bölümde tuttuk.'
    if AY.search(o['yil']): return 'Kaynaklar ayını veriyor. Tarihine ve bağlı olduğu olaylara göre sıralandı.'
    if o['evre']=='once': return 'Kaynaklar yaklaşık yaşını ya da yılını veriyor. Sırası buna göre.' if o['id'] not in('hums','hanifler') else 'Yılı bilinmiyor. Peygamberlikten önceki Mekke\'yi anlattığı için bu bölümün sonuna kondu.'
    if o['evre']=='baski' and re.search(r'\d-|ya da|önce',o['yil']): return 'Yılı bilinmiyor. Konusu yakın olan olayların yanına kondu, buradaki sıra tarih göstermez.'
    if re.search(r'\d-\d|ya da|önce',o['yil']): return f"Kesin tarihi yok, kaynaklardan ancak bu aralık çıkıyor: {o['yil']}. Bağlı olduğu olayların yanına kondu."
    return 'Yılı biliniyor ama ayı kesin değil. Bağlı olduğu olayların yanına kondu.'
for o in out:
    o['nb']=neden(o)
    if o['id'] in DT: o['dt'],o['ki']=DT[o['id']]
    if o['id'] in DN: o['dn']=DN[o['id']]
assert {o['id'] for o in out if o['tur']!='K'}==set(DT),set(DT)^{o['id'] for o in out if o['tur']!='K'}
# sonradan bulunan olaylar: `sira` alanındaki yerlerine girer
YN_=json.load(open(K_+'kaynak-taramasi/siyer/yeni-olaylar/olaylar-yeni.json'));YO_={o['id']:o for o in YN_['olaylar']};SR_=YN_['sira']
assert {o['id'] for o in out if o['tur']!='K'}|set(YO_)==set(SR_)
# yeni olayların ayet bağları: D doğrudan, V tartışmalı, Y olayı anlatmayan (yalnız okunan ya da anılan) ayet
BAG_={('necranates','85:4-8'):'V',('hasimticaret','106:1-2'):'Y',('hisammektup','39:53-55'):'D',('harissuveyd','3:86'):'D',('herakleios','3:64'):'Y',('uyuyakalma','20:14'):'Y',('zatuenvat','7:138'):'Y',('suikast','9:74'):'V',('esedheyet','49:17'):'D',('cibril','31:34'):'Y',('zekathirsizi','2:255'):'Y',('mudarli','4:1'):'Y',('mudarli','59:18'):'Y'}
BAG_={k:('',1,c) for k,c in BAG_.items()}
TEK_=lambda o:(lambda k:"İbn Sa'd" if 'ibnsad' in k and set(k)<={'ibnsad','zad'} else list(k.values())[0] if len(k)==1 and not o['h'] else o['h'][0][0].rsplit(' ',1)[0] if not k and len({h[0].rsplit(' ',1)[0] for h in o['h']})==1 else '')({x['eser']:x['ad'] for x in o['kaynak']})
for i,x in enumerate(SR_):
    if x not in YO_:continue
    e={k:v for k,v in YO_[x].items() if k not in('kaynak','sonra','belge','ayet_baglari') and not(k=='h' and not v)};b_=YO_[x]['belge']
    if b_ in('zayif','tartismali'):e['bz']=b_
    if b_=='tek':e['bz']=b_;e['bk']=TEK_(YO_[x])
    for z in YO_[x].get('ayet_baglari') or []:
        s_,r_=z['ayet'].split(':');r_=r_.split('-');e['ay'].append([int(s_),int(r_[0]),int(r_[-1]),*BAG_[x,z['ayet']],z['aciklama']]);e['tur']='A'
    if e['evre']=='belirsiz':e['nb']='Kaynaklar yıl vermiyor. Tahminle bir yere koymamak için bu bölümde tuttuk.';e.pop('zi')
    j=next((n for n,o in enumerate(out) if i and o['id']==SR_[i-1]),-1);out.insert(j+1,e)
assert [o['id'] for o in out if o['tur']!='K']==SR_
OI_={o['id']:o for o in out}
# hadis ve tefsirde aranmayan (1) ve aranıp görülmeyen (2) olaylar: kaynak-taramasi/olaylar/OKU.md
for x in json.load(open('taranmayan.json')):OI_[x]['hy']=1
for x in('asma','ebuafek','fadale','bahran','hariskab'):OI_[x]['hy']=2
# yeni olayların komşuları: yılı bilinmeyenler atlanır, eski komşular da yeni olaya bağlanır; açıklaması yazılmış bağlara dokunulmaz
for x,e in YO_.items():
    if 'zi' not in OI_[x]:continue
    z_=[]
    for a in(0,1):
        k=e['zi'][a]
        while k in YO_ and 'zi' not in OI_[k]:k=YO_[k]['zi'][a]
        z_.append(k)
    OI_[x]['zi']=[*z_,e['zi'][2]]
    for a,b in((0,1),(1,0)):
        k=OI_.get(z_[a])
        if k and k['id'] not in YO_ and k.get('zi') and not k['zi'][2]:k['zi'][b]=x
KISI={l.split('|')[0]:l.rstrip('\n').split('|')[1:] for l in open('kisi.txt')}
YER={}
for l in open('yer.txt'):
    p=l.rstrip('\n').split('|');YER[p[0]]=p[1][1:].split(', ') if p[1][0]=='=' else 0 if p[1]=='-' else [float(p[1]),float(p[2]),p[3],p[4] if len(p)>4 else '']
need=collections.defaultdict(set)
for o in out:
    for s,a,b,*_ in o['ay']+[[x['n'],x['b'],x['e']] for _,v in o['yok']+o['var'] for x in v]: need[s]|=set(range(a,b+1))
for s_ in range(1,115): need[s_]|=set(range(1,len(Q[s_-1]['verses'])+1))
for p in P.values(): need[int(p['sure_no'])]|=set(range(int(p['ayet_bas']),int(p['ayet_son'])+1))
exec(open(S_+'yolculuk.py').read())
for f in glob.glob(C_+'ayet/*.json'): os.remove(f)
for s,A in need.items(): json.dump({a:[AR(s,a),TR[s,a]] for a in sorted(A)},open(C_+f'ayet/{s}.json','w'),ensure_ascii=False,indent=0)
assert set(IHC)|set(VK)|set(TN)<=ids,(set(IHC)|set(VK)|set(TN))-ids
gz={p:AD[p] for p in AD if p in Y or any(p==q for o in out for q,_ in o['var']+o['yok'])};print({q for o in out for q,_ in o['var']+o['yok']}-set(AD))
d=dict(kisi=KISI,yer=YER,ad=gz,sure=SA,olay=out)
open(C_+'veri.json','w').write('{"kisi":'+json.dumps(KISI,ensure_ascii=False)+',\n"yer":'+json.dumps(YER,ensure_ascii=False)+',\n"ad":'+json.dumps(gz,ensure_ascii=False)+',\n"sure":'+json.dumps(d['sure'],ensure_ascii=False)+',\n"olay":[\n'+',\n'.join(json.dumps(o,ensure_ascii=False,separators=(',',':')) for o in out)+'\n]}\n')
print(len(out),collections.Counter(o['tur'] for o in out),'ayet',sum(map(len,need.values())),'dosya',len(need),os.path.getsize(C_+'veri.json'))
print('sınıf',collections.Counter(a[3] for o in out if o['tur']!='K' for a in o['ay']))
# ayet metinlerini on parçada topla
SIN=[2,3,4,5,6,7,9,11,14,16,18,20,22,25,28,33,38,43,57,114];par=[{} for _ in SIN]
for s in need: par[next(i for i,x in enumerate(SIN) if s<=x)][s]=json.load(open(C_+f'ayet/{s}.json'))
for f in glob.glob(C_+'ayet/*.json'): os.remove(f)
for i,p in enumerate(par): open(C_+f'ayet/{i+1}.json','w').write('{'+',\n'.join(f'"{s}":'+json.dumps(p[s],ensure_ascii=False,indent=0) for s in sorted(p))+'}')
print([os.path.getsize(C_+f'ayet/{i+1}.json')//1024 for i in range(len(SIN))])
print('kaynaklı',sum(bool(o.get('kay')) for o in out),'ayetli kaynaksız',sum(o['tur']!='K' and not o.get('kay') and any(a[3] in 'AR' and a[4] for a in o['ay']) for o in out),'dayanaksız',[o['id'] for o in out if o['tur']!='K' and not o.get('kay') and not any(a[3] in 'AR' and a[4] for a in o['ay'])])
exec(open(S_+'harita_yer.py').read())
