# kullanım: mvnuz.py "sure ayet anahtar [uzunluk]" : Mevsûa'nın o ayet bloğunda anahtarı içeren numaralı rivayeti dipnotuyla basar
import sys,re; sys.path.insert(0,'betik')
from kayit import blok,norm
for a in sys.argv[1:]:
    p=a.split(' '); s,v=int(p[0]),int(p[1]); q=norm(p[2].replace('_',' ')); L=int(p[3]) if len(p)>3 else 900; k=0
    for x,y,t in blok('MM',s):
        if x<=v<=y:
            t=re.sub('[\u064b-\u0652\u0670\u0640]','',t)
            for r in re.split(r'(?=[٠-٩]{2,6}- )',t):
                if q in norm(re.sub(r'\[\[.*?\]\]','',r)):
                    D=re.findall(r'\[\[(.*?)\]\]',r,re.S)
                    print(f'[{s}:{v}]',re.sub(r'\[\[.*?\]\]','',r)[:260].replace('\n',' '),'\n   DİPNOT:',' ## '.join(D)[:L],'\n'); k+=1
                    if k>=4: break
    if not k: print(f'[{s}:{v}] yok {q}')
