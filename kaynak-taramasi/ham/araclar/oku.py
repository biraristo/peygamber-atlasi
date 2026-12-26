import sys,re
# Ham metni okunur hâle getirir. Dipnotlar varsayılan olarak ayrılır; "dip" verilirse kalır.
p,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); dip=len(sys.argv)>4
t=open(p,encoding='utf-8',errors='replace').read()
out=[]
for n,pg in enumerate(t.split('\f')):
    L=[re.sub(r'\s+',' ',x).strip() for x in pg.split('\n')]; L=[x for x in L if x]
    if not dip:
        nums=[(i,int(m.group(1))) for i,x in enumerate(L) if (m:=re.match(r'^\[?(\d{1,3})\]?\.?(?=\s*[A-ZÇĞİÖŞÜa-z“"‘\'‫(]|$)',x))]
        cut=None
        for k,(i,v) in enumerate(nums):
            if i<3: continue
            seq=v; ok=1
            for j,w in nums[k+1:]:
                if w==seq+1: seq=w; ok+=1
            # zincir sayfa sonuna yakın bitmeli
            if (ok>=2 or i>len(L)*0.7) and i>len(L)*0.25: cut=i; break
        if cut: L=L[:cut]
    s='\n'.join(L); s=re.sub(r'-\n(?=[a-zçğıöşü])','',s); s=re.sub(r'(?<=[a-zçğıöşüâîû,;’\'”])\n(?=\S)',' ',s)
    out.append(f'[{n+1}] '+s)
s='\n'.join(out); print(len(s)); print(s[a:b])
