"""Listeler arası Kendall tau"""
import os,sys
BURASI=os.path.dirname(os.path.abspath(__file__)); KOK=os.path.dirname(os.path.dirname(BURASI)); sys.path.insert(0,BURASI)
import csv,sys,collections
V=collections.defaultdict(lambda:collections.defaultdict(list))
N={int(r['sure_no']):int(r['ayet_sayisi']) for r in csv.DictReader(open(KOK+'/sistem/veri/sureler.sistem.csv'))}
for r in csv.DictReader(open(KOK+'/sistem/veri/sira_degerleri.siralama.csv')):
    if r['sira']!='':
        s=int(r['sure_no']);a=int(r['ayet_bas'] or 1);b=int(r['ayet_son'] or N[s]); V[r['siralama_id']][s].append((float(r['sira']),b-a+1))
P={k:{s:sum(x*w for x,w in l)/sum(w for _,w in l) for s,l in d.items()} for k,d in V.items()}
def tau(a,b):
    c=[s for s in P[a] if s in P[b]];u=d=ta=tb=0
    for i,x in enumerate(c):
        for y in c[i+1:]:
            p=P[a][x]-P[a][y];q=P[b][x]-P[b][y]
            if p*q>0:u+=1
            elif p*q<0:d+=1
            elif p==0 and q!=0: ta+=1
            elif q==0 and p!=0: tb+=1
    return (u-d)/((u+d+ta)*(u+d+tb))**.5
for a in ['weil-1844','grimme-1895','hirschfeld-1902','muir-bell','muhammed-ali-1917','mevdudi']:
    print(a,{b:round(tau(a,b),2) for b in ['ibn-abbas-ata','noldeke-schwally','muir-1878','bazergan','mevdudi','dogrul-1934','derveze','hirschfeld-1902','muhammed-ali-1917'] if b!=a})
print('--- Doğrul', {b:round(tau('dogrul-1934',b),2) for b in ['ibn-abbas-ata','misir-1924','noldeke-schwally','rodwell-1861','grimme-1895','muir-1878','bazergan','mevdudi','muhammed-ali-1917']})
S=[s for s,_ in sorted(P['dogrul-1934'].items(),key=lambda a:a[1])]
print([(s,P['muhammed-ali-1917'].get(s)) for s in S])
