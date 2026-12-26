import sys,re; sys.path.insert(0,'betik')
import kayit as K
from genis_tara import KIT
# yakin.py sure bas son "adlar" "desen" genişlik
s,a,b=map(int,sys.argv[1:4]); ad,des,g=sys.argv[4],sys.argv[5],int(sys.argv[6])
for k in KIT:
    for x,y,m,d,h in K.sadeblok(k,s):
        if (x,y)==(0,0) or y<a or x>b: continue
        son=-1
        for r in re.finditer(des,d):
            p,q=max(0,r.start()-g),min(len(d),r.end()+g)
            if p<son: continue
            if re.search(ad,d[p:q]): print(f'[{k} {x}] '+d[p:q]); son=q
