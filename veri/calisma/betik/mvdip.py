# kullanım: mvdip.py "sure ayet desen önce sonra adet" ... : Mevsûa'nın o ayet bloklarında dipnot da içinde ham metin araması (işaretsiz)
import sys,re; sys.path.insert(0,'betik')
from kayit import blok,norm
for a in sys.argv[1:]:
    p=a.split(' '); s,v=int(p[0]),int(p[1]); q=norm(p[2].replace('_',' ')); o,g,m=(list(map(int,p[3:]))+[150,500,2][len(p)-3:])[:3]; n=0
    for x,y,t in blok('MM',s):
        if x<=v<=y:
            d=norm(re.sub('[\u064b-\u0652\u0670\u0640]','',t))
            for r in re.finditer(q,d):
                if n>=m: break
                print(f'[{s}:{v}]',d[max(0,r.start()-o):r.start()+g],'\n'); n+=1
    if not n: print(f'[{s}:{v}] yok: {q}')
