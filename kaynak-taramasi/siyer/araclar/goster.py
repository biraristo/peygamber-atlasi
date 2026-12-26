"""olay olay: yazılmış kayıtlar + okunmamış eserlerin metni; aynı olayda daha önce gösterilmiş 6 kelimelik diziler … ile kısalır"""
import json,re,sys
from ara import *
from eserler import E as ES
T=yukle();K=json.load(open('kumeler.json'));O=json.load(open('/mnt/project-files/olay-kaynaklari/olaylar.json'))['olaylar']
N=6
def goster(i,pay=100,boy=1100):
    out=[f'=== {i}']
    L=O[i]
    for x in L:
        if x['okuma']!='eslesme': out.append(f"+{x['eser']}|{x['kok']}|{x['ne']}|{x['ayrilik']}")
    var={(r['k'],r['yer']):r for c in K.get(i,[]) for r in c};G=set()
    for x in L:
        if x['okuma']!='eslesme': continue
        r=var.get((x['eser'],x['yer']))
        if not r: out.append(f"?{x['eser']} yok");continue
        t=T[r['k']][0];a,b=r['x'],r['y']
        if b-a>boy: m=(a+b)//2;a,b=m-boy//2,m+boy//2
        a=max(0,a-pay);b+=pay
        s=t[a:b];s=re.sub(r'\[? *\(+[\d ]+\)+ *\]?|\[\d+\]|صلي الله عليه (?:واله )?وسلم|رضي الله (?:تعالي )?عن\w+|عليه السلام',' ',s)
        W=re.findall(r'[\u0621-\u064a]+|[\d/]+|[:.؟]',s);A=[re.sub('^و','',w) for w in W]
        sil=[0]*len(W)
        for j in range(len(W)-N+1):
            if tuple(A[j:j+N]) in G: sil[j:j+N]=[1]*N
        for j in range(len(W)-N+1): G.add(tuple(A[j:j+N]))
        o=[]
        for w,z in zip(W,sil):
            if z:
                if not o or o[-1]!='…': o.append('…')
            else: o.append(w)
        out.append(f"-{x['eser']} ={x['ayni']} [{x['kok']}] "+' '.join(o))
    return '\n'.join(out)
if __name__=='__main__':
    if sys.argv[1]=='boy':
        t={i:len(goster(i)) for i in O if any(x['okuma']=='eslesme' for x in O[i])};print(len(t),sum(t.values()),sorted(t.items(),key=lambda z:-z[1])[:10])
    else: print('\n'.join(goster(i) for i in sys.argv[1:]))
