# kullanım: ara.py "KIT sure ayet desen [önce sonra adet]" ...
import sys,re; sys.path.insert(0,'betik')
from kayit import sadeblok
for a in sys.argv[1:]:
    p=a.split(' '); k,s,v=p[0],int(p[1]),int(p[2]); q=p[3].replace('_',' ')
    o,g,m=(list(map(int,p[4:]))+[100,400,1][len(p)-4:])[:3]
    n=0
    for x,y,t,d,h in sadeblok(k,s):
        if x<=v<=y:
            for r in re.finditer(q,d):
                if n>=m: break
                print(f'[{k} {s}:{v}]',d[max(0,r.start()-o):r.start()+g],'\n'); n+=1
    if not n: print(f'[{k} {s}:{v}] yok: {q}')
