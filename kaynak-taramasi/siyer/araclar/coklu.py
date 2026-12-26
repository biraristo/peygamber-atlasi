"""python3 coklu.py harf olay:eser,eser olay:eser ... : seçilen yerleri uzunca gösterir, metni bir kez yükler"""
import sys,json
from ara import *
T=yukle();K=json.load(open('kumeler.json'));n=int(sys.argv[1])
for a in sys.argv[2:]:
    i,es=a.split(':');print('==',i)
    for e in es.split(','):
        for c in K[i]:
            for r in c:
                if r['k']==e:
                    m=(r['x']+r['y'])//2;print(e,r['yer'],'::',T[e][0][max(0,m-n//2):m+n//2].replace('\n',' '))
