import json,re,csv,sys,os
sys.path.insert(0,'/home/user/w/betik')
from envanter import oku
W='/home/user/w'; S='/mnt/project-files/sistem/veri'; V='/mnt/project-files/veri'; os.makedirs(V,exist_ok=True)
B=oku(); ad=json.load(open(f'{W}/cikti/ad.json'))
K={'Âdem':'adem','İdrîs':'idris','Nûh':'nuh','Hûd':'hud','Sâlih':'salih','İbrâhîm':'ibrahim','Lût':'lut','İsmâîl':'ismail','İshâk':'ishak',"Ya'kûb":'yakub','Yûsuf':'yusuf','Eyyûb':'eyyub','Şuayb':'suayb','Mûsâ':'musa','Hârûn':'harun','Dâvûd':'davud','Süleymân':'suleyman','İlyâs':'ilyas',"Elyesa'":'elyesa','Zülkifl':'zulkifl','Yûnus':'yunus','Zekeriyyâ':'zekeriyya','Yahyâ':'yahya','Îsâ':'isa','Üzeyr':'uzeyr','Lokmân':'lokman','Zülkarneyn':'zulkarneyn','Hızır':'hizir','Üç elçi (adsız)':'yasin-elcileri','Samuel':'israil-peygamberi','Muhammed':'muhammed'}
NOT={'Adsız (Üzeyr denmiştir)':('uzeyr','Kişinin adı ayette yok; Üzeyir, Yeremya ve Hızır denmiştir'),
'Adsız (Hızkîl denmiştir)':('adsiz','Ayette elçi geçmiyor; bazı tefsirler Hızkîl ile ilişkilendirir'),
"Adsız (Bel'am ve başkaları denmiştir)":('adsiz',"Kişi peygamber olarak anılmıyor; Bel'am, Ümeyye b. Ebü's-Salt ve başkaları denmiştir"),
'Adsız (Nemrûd denmiştir)':('ibrahim','Bina yapan tuzakçı için Nemrûd denmiştir; ayette ad yok'),
'Adsız elçi (Hûd veya Sâlih denmiştir)':('adsiz','Hûd veya Sâlih denmiştir'),
"Tübba' kavmi":('adsiz',"Tübba' kavmine gelen elçi ayette anılmıyor"),
'Adsız':('adsiz',"Ress halkı, Tübba' kavmi veya terk edilmiş kuyu; elçinin adı verilmiyor"),
'Adsız kavimler':('adsiz','Topluluğun adı verilmiyor'),'Adsız elçiler':('adsiz','Elçinin adı verilmiyor')}
lakap={(2,253,'Mûsâ'),(21,91,'Îsâ'),(23,50,'Îsâ'),(66,12,'Îsâ'),(46,21,'Hûd'),(37,99,'İsmâîl'),(3,79,'Îsâ'),(17,56,'Îsâ'),(17,56,'Üzeyr'),(21,98,'Îsâ'),(21,98,'Üzeyr'),(95,1,'Îsâ'),(95,1,'Mûsâ'),(95,1,'İbrâhîm'),(90,3,'İbrâhîm'),(52,1,'Mûsâ'),(42,51,'Mûsâ')}
adsizel={(73,15,'Mûsâ'),(44,17,'Mûsâ'),(91,11,'Sâlih')}
P=[];G=[];SA=[]
for x in B:
    if x['tur']=='genel' or x['pey']==['Adsız kavimler'] and x['tur']!='adsız-tartışmalı':
        G.append([f"{x['sure']:03d}-{x['bas']:03d}-{x['son']:03d}",x['sure'],x['bas'],x['son'],x['pey'][0],x['konu']]); continue
    for n,a,b in x['pp']:
        k,nt=NOT.get(n,(K.get(n),'')); assert k,n
        g=[r for r in ad if r[0]==n and r[2]==x['sure'] and a<=r[4]<=b]
        if any(r[1]=='ad' for r in g) or n in('Lokmân','Zülkarneyn') or (n=='Üzeyr' and x['sure']==9): an='ad'
        elif g or (x['sure'],a,n) in lakap or n=='Âdem' or n in('Hızır','Adsız (Üzeyr denmiştir)'): an='lakap-ya-da-sifat'
        elif (x['sure'],a,n) in adsizel or n in('Samuel','Üç elçi (adsız)','Adsız elçi (Hûd veya Sâlih denmiştir)','Adsız elçiler'): an='adsiz-elci'
        else: an='yalniz-kavmi-ya-da-hasmi'
        u=b-a+1
        if x['tur']=='liste': h='liste-icinde'
        elif x['tur']=='hitap': h='yalniz-ad'
        elif x['tur']=='kıssa' and (a,b)==(x['bas'],x['son']): h='uzun-kissa' if u>=15 else 'sahne'
        elif x['tur']=='kıssa': h='sahne' if u>=4 else 'kisa-isaret'
        elif x['tur']=='kavim' and u>=3: h='sahne'
        else: h='kisa-isaret'
        gv={'kıssa':'yuksek','liste':'yuksek','değinme':'yuksek','kavim':'yuksek','hitap':'yuksek','adsız':'orta','yankı':'orta','adsız-tartışmalı':'dusuk'}[x['tur']]
        s=x['konu'] if (a,b)==(x['bas'],x['son']) else None
        if s is None:
            ss=[q['sahne'] for q in x['sahne'] if not(q['son']<a or q['bas']>b)]
            s=(' / '.join(ss) if ss and len(ss)<=3 else x['konu'])
        nots=[nt] if nt else []
        if x['tur']=='yankı': nots.append('Olay anlatımı değil; kavmine, kitabına ya da ahdine değinme')
        if x['tur']=='adsız-tartışmalı': nots.append('Bu peygambere işaret ettiği tefsirlerde tartışmalı')
        if (a,b)!=(x['bas'],x['son']): nots.append(f"Üst bölüm: {x['sure']}:{x['bas']}-{x['son']}")
        P.append(dict(pasaj_id=f"{x['sure']:03d}-{a:03d}-{b:03d}-{k}",sure_no=x['sure'],ayet_bas=a,ayet_son=b,peygamber=k,anilis=an,hacim=h,sahne=s,cerceve='',birim_id=f"B-{x['sure']:03d}",sinir_dayanagi='Ayet metninde kişi, hitap veya konu değişimi',sinir_guveni=gv,**{'not':'; '.join(nots)}))
    for q in x['sahne']: SA.append([f"{x['sure']:03d}-{x['bas']:03d}-{x['son']:03d}",x['sure'],q['bas'],q['son'],q['sahne'],q['kisi']])
# çerçeve
C={}
if os.path.exists(f'{W}/veri/cerceve.txt'):
    for l in open(f'{W}/veri/cerceve.txt'):
        if '|' in l: i,t=l.rstrip('\n').split('|',1); C[i]=t
if os.path.exists(f'{W}/cikti/cerceve2.json'): C2=json.load(open(f'{W}/cikti/cerceve2.json'))
else: C2={}
def ust(p):   # içinde bulunduğu bölümün çerçevesi
    for k,t in C2.items():
        s,a,b=map(int,k.split('-'))
        if s==p['sure_no'] and a<=p['ayet_bas'] and p['ayet_son']<=b: return t
    return ''
for p in P:
    p['cerceve']=C.get(p['pasaj_id'],'') or C.get(f"{p['sure_no']:03d}-{p['ayet_bas']:03d}-{p['ayet_son']:03d}",'') or ust(p)
ids=[p['pasaj_id'] for p in P]; assert len(ids)==len(set(ids)),[i for i in ids if ids.count(i)>1]
def yaz(y,kol,sat):
    g=y+'.tmp'
    with open(g,'w',newline='',encoding='utf-8') as f:
        w=csv.writer(f); w.writerow(kol); w.writerows(sat)
    os.replace(g,y)
kol=list(P[0]); yaz(f'{S}/pasajlar.veri.csv',kol,[[p[k] for k in kol] for p in P])
BR=[[f"B-{int(r['sure_no']):03d}",int(r['sure_no']),1,r['ayet_sayisi'],'butun-sure','',''] for r in csv.DictReader(open(f'{S}/sureler.sistem.csv',encoding='utf-8-sig'))]
AY={r[1]:int(r[3]) for r in BR}
for l in open(f'{W}/veri/birimler.txt'):
    if l.strip() and l[0]!='#':
        z=l.rstrip('\n').split('|'); assert len(z)==7,l; z[1:4]=map(int,z[1:4]); assert 1<=z[2]<=z[3]<=AY[z[1]],l; BR.append(z)
BR.sort(key=lambda r:(r[1],r[0]))
yaz(f'{S}/nuzul_birimleri.veri.csv',['birim_id','sure_no','ayet_bas','ayet_son','bolunme','dayanak','not'],BR)
yaz(f'{V}/genel-elci-ve-kavim-ayetleri.csv',['kimlik','sure_no','ayet_bas','ayet_son','anilan','konu'],G)
yaz(f'{V}/sahneler.csv',['ust_bolum','sure_no','ayet_bas','ayet_son','sahne','kisiler'],SA)
# ad geçişleri
H=re.compile('[\u064b-\u065f\u0670\u0640\u06d6-\u06ed]')
def duz(t): return re.sub('[إأآٱ]','ا',H.sub('',t)).replace('ى','ي')
Lt={x['pasaj_id']:x for x in P}
A=[]
for r in ad:
    if r[1]!='ad': continue
    k=K[r[0]]; ws=r[7].split(); hedef=r[6].split(); no=0
    h=[p for p in P if p['sure_no']==r[2] and p['peygamber']==k and p['ayet_bas']<=r[4]<=p['ayet_son']]
    pid=min(h,key=lambda p:p['ayet_son']-p['ayet_bas'])['pasaj_id'] if h else ''
    if k!='muhammed': assert pid,r
    i=0
    for w in hedef:
        j=ws.index(w,i); i=j+1; no+=1
        o=duz(ws[j-1]) if j else ''
        if re.fullmatch(r'[وفب]?(بني|بنو|ابني|ال|ذريه|ذرية|واال)',o) or o in('ال','وال','بال'): u='soy-ifadesi'
        elif re.fullmatch(r'[وفب]?(قوم|اخوان)',o): u='kavim-adi'
        elif o=='يا' or duz(w).startswith('يا'): u='hitap'
        elif h and Lt[pid]['hacim']=='liste-icinde': u='liste'
        elif h and Lt[pid]['hacim'] in('uzun-kissa','sahne'): u='kissa'
        else: u='anma'
        A.append([r[2],r[4],k,no,w,u,pid])
A.sort(key=lambda a:(a[0],a[1],a[2],a[3]))
yaz(f'{S}/ad_gecisleri.veri.csv',['sure_no','ayet','peygamber','gecis_no','yazim','kullanim','pasaj_id'],A)
import shutil; shutil.copyfile(f'{W}/cikti/ad-gecisleri.csv',f'{V}/ad-gecisleri.csv')
from collections import Counter
print('pasaj',len(P),'genel',len(G),'sahne',len(SA),'ad',len(A)); print(Counter(p['anilis'] for p in P),Counter(p['hacim'] for p in P),Counter(a[5] for a in A)); print('çerçevesi boş',sum(not p['cerceve'] for p in P))
