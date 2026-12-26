#!/bin/bash
python3 betik/yaz_ozet.py $1 $2 | python3 -c "
import sys,re
for l in sys.stdin:
    l=l.rstrip('\n')
    if l.startswith(('ÖN','ARD')):
        t=re.split(r'(?=\(\d+\) )',l[3:].strip()); g=[]; 
        for x in t:
            x=x.strip()
            if not x: continue
            b=re.sub(r'^\(\d+\) ','',x)
            if any(re.sub(r'^\(\d+\) ','',y)[:60]==b[:60] for y in g): g[-1]=x; continue
            g.append(x)
        print(l[:3].strip(),' '.join(x[:170] for x in g))
    else: print(l[:340])
"
