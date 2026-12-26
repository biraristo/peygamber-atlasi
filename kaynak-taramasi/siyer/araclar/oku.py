"""python3 oku.py olay eser harf : eserdeki yeri uzun gösterir"""
import sys,json
from ara import *
T=yukle();K=json.load(open('kumeler.json'));i,e,n=sys.argv[1],sys.argv[2],int(sys.argv[3])
for c in K[i]:
    for r in c:
        if r['k']==e: print(r['yer'],T[e][0][max(0,(r['x']+r['y'])//2-n//2):(r['x']+r['y'])//2+n//2])
