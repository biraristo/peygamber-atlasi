import re,os
import parti
from parti import P,S,goster
B=[];b=''
for i in S:
    g=goster(i,60,800)+'\n'
    while g:
        if len((b+g).encode())>29500:
            if b: B.append(b);b='';continue
            B.append(g[:15000]);g=g[15000:];continue
        b+=g;g=''
B.append(b)
os.system('rm -f /tmp/q*')
for n,p in enumerate(B,1): open(f'/tmp/q{n:02}','w').write(p)
print(len(B),sum(map(len,B)))
for n,p in enumerate(B,1): print(n,' '.join(re.findall('=== (\w+)',p)),end=' ; ')
