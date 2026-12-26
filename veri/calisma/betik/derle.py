# Tefsir JSON'larini tek bicime getirir: kitap/sure -> [(bas, son, metin)]
import json,os,re,html,sys,pickle
from multiprocessing import Pool
T='/home/user/w/tefsir'; O='/home/user/w/duz'
def temiz(t):
    t=re.sub(r'<(sup|a)[^>]*footnote[^>]*>.*?</\1>','',t,flags=re.S)
    t=re.sub(r'</(p|div|h\d|li)>|<br ?/?>','\n',t); t=re.sub(r'<[^>]+>','',t)
    t=html.unescape(t).replace('\u200f','').replace('\u200e','').replace('\xa0',' ')
    t=re.sub(r'[ \t]+',' ',t); return re.sub(r'\s*\n\s*','\n',t).strip()
def isle(k):
    os.makedirs(f'{O}/{k}',exist_ok=True); n=b=0; bos=[]
    for s in range(1,115):
        p=f'{T}/{k}/{s}.json'
        if not os.path.exists(p): continue
        d=json.load(open(p)); d=d['ayahs'] if isinstance(d,dict) else d
        L=[]
        for x in sorted(d,key=lambda x:x['ayah']):
            t=temiz(x.get('text') or '')
            if not t: bos.append((s,x['ayah'])); continue
            if L and L[-1][2]==t and L[-1][1]==x['ayah']-1: L[-1][1]=x['ayah']
            else: L.append([x['ayah'],x['ayah'],t])
        n+=len(L); b+=sum(len(x[2]) for x in L)
        json.dump(L,open(f'{O}/{k}/{s}.json','w'),ensure_ascii=False)
    return k,n,b,len(bos)
if __name__=='__main__':
    ks=[x.strip() for x in open('/home/user/w/betik/kitaplar.txt') if x.strip()]
    with Pool(4) as p:
        for r in p.imap_unordered(isle,ks): print('%-42s blok %6d  harf %10d  bos ayet %d'%r)
