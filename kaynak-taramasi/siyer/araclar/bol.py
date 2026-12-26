import re,sys
n=sys.argv[1];s=open(f'k{n}.out').read();s=re.sub(r'(== [^|]*\|[^|]*)\|.*',r'\1',s)
P=re.split(r'(?=^== )',s,flags=re.M);b='';j=1
for p in P:
    if len((b+p).encode())>28500: open(f'/tmp/k{n}_{j}','w').write(b);j+=1;b=''
    b+=p
open(f'/tmp/k{n}_{j}','w').write(b);print(j)
