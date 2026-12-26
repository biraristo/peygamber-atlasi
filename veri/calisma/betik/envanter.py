import json,sys
W='/home/user/w'
Q=json.load(open(f'{W}/metin/simple.json'))['quran']; N={}
for x in Q: N[x['chapter']]=max(N.get(x['chapter'],0),x['verse'])
ad=json.load(open(f'{W}/cikti/ad.json'))
def oku():
    B=[]
    for f in ('envanter1.txt','envanter2.txt','envanter3.txt'):
        for i,l in enumerate(open(f'{W}/veri/{f}'),1):
            l=l.rstrip('\n')
            if not l or l[0]=='#': continue
            p=l.split('|')
            def ar(t): a=t.split('-'); return int(a[0]),int(a[-1])
            if p[0]=='B':
                s=int(p[1]);a,b=ar(p[2]); assert a<=b<=N[s],l
                pp=[]
                for q in p[3].split('+'):
                    n,_,r=q.partition('@'); c,d=ar(r) if r else (a,b); assert a<=c<=d<=b,l; pp.append((n,c,d))
                B.append(dict(sure=s,bas=a,son=b,pey=list(dict.fromkeys(n for n,_,_ in pp)),pp=pp,tur=p[4],konu=p[5],sahne=[]))
            else:
                a,b=ar(p[1]); x=B[-1]; assert x['bas']<=a<=b<=x['son'],(l,x); x['sahne'].append(dict(bas=a,son=b,sahne=p[2],kisi=p[3]))
    B.sort(key=lambda x:(x['sure'],x['bas'],x['son']))
    return B
if __name__=='__main__':
    B=oku(); from collections import Counter
    print('bölüm',len(B),'bölüm×peygamber',sum(len(x['pey']) for x in B),'sahne',sum(len(x['sahne']) for x in B),'sure',len({x['sure'] for x in B})); print(Counter(x['tur'] for x in B))
    # sıra, çakışma ve sahne boşluğu
    for x,y in zip(B,B[1:]):
        if (y['sure'],y['bas'])<=(x['sure'],x['son']) : print('ÇAKIŞMA/SIRA',x['sure'],x['bas'],x['son'],y['sure'],y['bas'],y['son'])
    for x in B:
        c=x['bas']
        for s in x['sahne']:
            if s['bas']!=c: print('sahne boşluğu',x['sure'],c,s['bas']-1)
            c=s['son']+1
        if x['sahne'] and c!=x['son']+1: print('sahne sonu eksik',x['sure'],c,x['son'])
    # ad geçişi kapsama denetimi
    for r in ad:
        if r[0]=='Muhammed': continue
        h=[x for x in B if x['sure']==r[2] and x['bas']<=r[4]<=x['son']]
        if not h: print('KAPSANMAYAN AD',r[:3],r[4])
        elif not any(n==r[0] and c<=r[4]<=d for x in h for n,c,d in x['pp']): print('PEYGAMBER EKSİK',r[0],r[2],r[4],h[0]['pey'])
