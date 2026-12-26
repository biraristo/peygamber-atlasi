# dz_oku.py sure:bas [sure:bas ...] : bölümü harekesiz yazar; uzun ayet alıntıları "‹ilk sözcükler … ›" olarak kısalır
import sys,re,json
W='/home/user/w'
HR='[\u064b-\u0652\u0670]'
sd=lambda t: re.sub('[\u064b-\u065f\u0670\u0640\u06d6-\u06ed\u08f0-\u08f2\u200c-\u200f]','',t)
def kis(t):
    o=[]
    for sat in t.split('\n'):
        w=sat.split(' '); f=[len(re.findall(HR,x))>=max(1,len(sd(x))*.4) or not re.search('[\u0621-\u064a]',x) for x in w]; i=0; r=[]
        while i<len(w):
            if f[i] and re.search('[\u0621-\u064a]',w[i]):
                j=i; bos=0; son=i
                while j<len(w) and bos<3:
                    if f[j]: son=j; bos=0
                    else: bos+=1
                    j+=1
                n=son-i+1
                if n>12:
                    ns=re.findall(r'\(([٠-٩]+)\)',' '.join(w[i:son+1])); r.append('‹'+sd(' '.join(w[i:i+5]))+' …'+(ns[-1] if ns else '')+'›'); i=son+1; continue
                r+=w[i:son+1]; i=son+1; continue
            r.append(w[i]); i+=1
        s=' '.join(r).strip()
        s=sd(s)
        if re.match(r'^(⟦[^⟧]*⟧ )?\. ?\(١\)|^(⟦[^⟧]*⟧ )?\([٠-٩]+\) .{2,60}:',s) and len(s)<260: s=s[:260]
        if re.match(r'^\([٠-٩]+\) (التاج|المصدر|انظر (المصدر|تفسير))',s) and len(s)<120: continue
        if s: o.append(s)
    return '\n'.join(o)
for q in sys.argv[1:]:
    s,a=q.split(':')
    if s=='0':
        continue
    for x,b,p,t in json.load(open(f'{W}/derveze_duz/{s}.json')):
        if x==int(a): print(f'## {s}:{x}-{b}',kis(t))
