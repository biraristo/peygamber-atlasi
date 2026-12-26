import json,sys
R=sorted(json.load(open('/home/user/w/cikti/cevre2.json')),key=lambda r:(r[1],r[2],r[0]))
a,b=int(sys.argv[1]),int(sys.argv[2])
for i,r in enumerate(R[a:b],a): print(f'{i}·{r[0]} {r[1]}:{r[2]}·{r[5]}')
