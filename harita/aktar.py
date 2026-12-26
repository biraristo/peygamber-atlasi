import ast, re,json
from pathlib import Path
src=Path('Mekke-main/site/dunya')
def lit(s):
 s=re.sub(r'''("(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*')|//[^\n]*|/\*.*?\*/''',lambda m:m[1] or ' ',s,flags=re.S)
 s=re.sub(r'''("(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*')|([a-zA-Z_]+\w*)\s*:|\b(true|false|null)\b''',lambda m:m[1] or (repr(m[2])+':' if m[2] else m[3].capitalize().replace('Null','None')),s)
 try:return ast.literal_eval(s.strip())
 except (SyntaxError,ValueError) as e:raise ValueError("Kaynakta veri dışı ifade") from e
def get(n):
 s=(src/f'icerik/{n}.js').read_text()
 return lit(s.split(' = {\n',1)[1].split('\n};')[0].join(['{\n','\n}']))
import math,sys,zipfile,gzip
BASE=Path(__file__).resolve().parent/'veri'
def save(name,obj):
 (BASE/(name+'.json')).write_text(json.dumps(obj,ensure_ascii=False,separators=(',',':')),encoding='utf-8')
def merkez():
 s=(src/'js/app.js').read_text().split('const P=!MK?',1)[1].split('\n];')[0]
 rows=[]
 for x in re.split(r'\n +(?=\{g:)',s)[1:]:
  i=re.search("id:'([^']+)'",x)[1]
  a=x.split(',x:')[0];b=x[x.index('text:'):].strip().rstrip(',')
  if ',x:RP(' in x or i=='cemreler':continue
  pos={'makam':[5.15/math.sqrt(2),-6.95/math.sqrt(2)],'zemzem':[22,4],'safa':[144,88],'merve':[51,-348],'nedve':[-35,-45],'hiramagara':[3457,-3874],'sevrmagara':[2382,4998]}
  if i not in pos:pos[i]=list(map(float,re.search(r',x:([.\d-]+),z:([.\d-]+)',x).groups()))
  r=lit(a+','+b);r['x'],r['z']=pos[i]
  rows.append(r)
 return rows
def mekke(z):
 global src
 import tempfile
 with tempfile.TemporaryDirectory() as td:
  src=Path(td)/'Mekke-main/site/dunya'
  for n in ['icerik/'+v+'.js' for v in ['bolgeler','atlas','medine','taif','bedir','hudeybiye','cirane']]+['js/app.js']:
   z.extract('Mekke-main/site/dunya/'+n,td)
  def dosya(n):return z.read('Mekke-main/site/dunya/'+n)
  def sayi(n):return json.JSONDecoder().raw_decode(dosya('data/'+n+'.js').decode().split('=',1)[1])[0]
  b=get('bolgeler');h=sayi('hicaz'); yer={}; harita={}
  def taban(i,n,bounds):
   (BASE/(i+'.jpg')).write_bytes(dosya('assets/harita/'+n+'.jpg'))
   harita[i]=bounds
  taban('hicaz','hicaz',h['harita'])
  for r in b['yerler']:
   k=r['id'];assert k not in yer
   yer[k]=dict(r,grup='hicaz')
  for n,g in b['bolgeler'].items():
   f='' if n=='mekke' else n+'/'
   hh=sayi(f+'dem')['harita']
   for mod in ('bolge','sehir'):
    taban(n+'-'+mod,f+mod,hh[mod])
   d={'yerler':merkez(),'atlas':get('atlas')} if n=='mekke' else get(n)
   for r in d['yerler']:
    k=n+'.'+r['id']
    yer[k]=dict(ad=r['name'],grup=n,x=r['x'],z=r['z'],tur=r['kind'],bilgi=' '.join(r['text']),kaynak=r.get('src',''),etiket='temsili' if 'temsil' in str(r['text']) or r['id'] in ['makam','secere','rumat','aris','antlasma'] else 'yaklasik')
   for r in d['atlas']['kayitlar']:
    k=n+'.'+r['id']
    if isinstance(r.get('xz'),dict):r.update(xz=r['xz'].get('yakin'),etiket='temsili')
    if not r.get('xz'): r['xz']=[None,None]
    notu=' · '.join(filter(None,[r.get('sahip'),r.get('yer'),r.get('bilgi')]))
    if k in yer:
     yer[k].update(ek=notu,etiket=r.get('etiket','yaklasik'),kaynak=yer[k]['kaynak']+' · '+r.get('kaynak',''))
    else:yer[k]=dict(r,grup=n,x=r['xz'][0],z=r['xz'][1],bilgi=notu)
   print(n,len(d['yerler']),len(d['atlas']['kayitlar']))
  for i,x in h['yollar'].items(): x['durak']=[k for k in b['yollar'][i]['nokta'] if isinstance(k,str)]
  save('mekke',dict(yer=yer,harita=harita,yol=h['yollar'],adlar=b['adlar'],nehir=b['nehirler'],kabile=get('atlas')['kabileler'],bolge=b['bolgeler']))

def vahiy(z):
 def al(n):
  p='Vahiy--main/site/data/'+n+'.json'
  if p not in z.NameToInfo:return {}
  return json.loads(z.read(p))
 def kisalt(x,alan):return {k:x.get(k) for k in alan.split()}
 adi={};ayet={};hadis={};yayin={};cc={};cilt={}
 konular=al('k1/konular')['konular']
 eser=al('k2/eserler')['eserler']
 kitap=al('x/kitaplar')['kitaplar']
 kod=z.read('Vahiy--main/site/app.js').decode()
 esb=tuple(ast.literal_eval(kod.split('const ESB_BOOKS = ',1)[1].split('];',1)[0]+']'))
 for s in range(1,115):
  getv=lambda ad:al(ad+'/'+str(s))
  temel=getv('k0/s');d=getv('k1')['ayetler'];t=getv('k2/i')['ayetler']
  h=getv('k4/he');c=getv('k6').get('ayetler',{});y=getv('k8')
  adi[s]=kisalt(temel['sure'],'tr tur tertip ayet')
  for a in temel['ayetler']:
   k=a['id']
   if k in ayet or k!=f"{s}:{a['a']}":raise ValueError(k)
   konu=d.get(k,{})
   esler=[[e['ifade'],e['ayetler']] for e in konu.get('ortak_ifade',[])]
   hk=h.get('ayet',{}).get(k,[])
   for i in hk:
    hx=h['hadis'][i]
    hadis[i]=dict(url=hx['url'],ad=(hx.get('tr') or hx['ar'])['title'])
   referans=[]
   for r in c.get(k,[]):
    if r['id'] not in cc:
     md=al('k6/m/'+str(r['id']))
     cc[r['id']]=kisalt(md,'baslik dil tarih yer madde_yazari cc')
    referans.append(r['id'])
   mak=y.get('ayet',{}).get(k,[])
   for i in mak:yayin[i]=kisalt(y['makale'][str(i)],'title authors year url')
   kok=list(dict.fromkeys(w['kok'] for w in a['kelimeler'] if w.get('kok')))
   x=json.loads(gzip.decompress(z.read(f"Vahiy--main/site/data/x/{s}/{a['a']}.json.gz")))
   tarih=[];say={}
   for tur,liste in x['k3'].items():
    say[tur]=sum(n for _,n,_ in liste)
    for no,n,izler in liste:
     if tur=='tarih' or kitap[str(no)]['ref'].startswith(esb):
      tarih.append([no,n,[row[:2] for row in izler]])
   ayet[k]=dict(tarih=tarih,say=say,nakil=len(x['k4']),ihtilaf=len(x['k7']['ihtilaf']),p=a['konum']['sayfa'],c=a['konum']['cuz'],r=kok,t=konu.get('konu',[]),o=esler,
    h=hk,y=mak,m=referans,f=t.get(k,[]))
 if len(ayet)!=6236:raise ValueError('Adres sayısı')
 save('vahiy',dict(kitap=kitap,adi=adi,ayet=ayet,hadis=hadis,cc=cc,yayin=yayin,konu=konular,
  eser={i:kisalt(x,'ad muellif donem kaynak') for i,x in eser.items()},
  sira=al('k0/siralamalar')['siralamalar'],gorus=al('k9/18')['ayetler'],ozet=al('k7/ozet')['ayetler']))
 print(len(ayet),len(hadis),len(yayin),len(cc),len(konular),len(eser))
if __name__=='__main__':
 BASE.mkdir(exist_ok=True)
 for f,rev,oku in zip(sys.argv[1:],['0ed489d8f600e87cc8503f75f8fdb071d0215243','05831121b3997d372c69f799fca2d85fa1f4761f'],[mekke,vahiy],strict=True):
  with zipfile.ZipFile(f) as z:
   if z.comment.decode()!=rev:raise ValueError('Sürüm farklı. Şema ve kaynakları inceleyin.')
   oku(z)
