import json,re,glob,csv
from ortam import *
S_,G_,C_,K_=S,G,C,K
D=S_+'metin/'
EV=[];ev=None
for f in('olay1.txt','olay2.txt'):
    for l in open(D+f):
        l=l.rstrip('\n')
        if l.startswith('#'): ev=l[1:];continue
        p=l.split('|',6);id,yil,yer,ad,anl,ay=p[:6];rx=p[6] if len(p)>6 else ''
        A=[]
        for a in filter(None,ay.split(';')):
            m=re.match(r'(\d+):(\d+)(?:-(\d+))? ([ART])$',a.strip());assert m,(id,a)
            A.append((int(m[1]),int(m[2]),int(m[3] or m[2]),m[4]))
        EV.append(dict(id=id,evre=ev,yil=yil,yer=yer,ad=ad,anl=anl,ayet=A,rx=rx))
for l in [*open(D+'olay3.txt'),*open(D+'olay4.txt')]:
    p=l.rstrip('\n').split('|',6);son,id=p[0].split('>');A=[]
    for a in filter(None,p[5].split(';')):
        m=re.match(r'(\d+):(\d+)(?:-(\d+))? ([ART])$',a.strip());assert m,(id,a)
        A.append((int(m[1]),int(m[2]),int(m[3] or m[2]),m[4]))
    i=next((i for i,e in enumerate(EV) if e['id']==son),None);assert i is not None,son
    while i+1<len(EV) and EV[i+1].get('son')==son:i+=1
    EV.insert(i+1,dict(id=id,evre=EV[i]['evre'],yil=p[1],yer=p[2],ad=p[3],anl=p[4],ayet=A,rx=p[6] if len(p)>6 else '',son=son))
assert len({e['id'] for e in EV})==len(EV)
for l in open(D+'sira.txt'):
    if l[0]=='#' or '>' not in l: continue
    x,y=l.strip().split('>');j=next(i for i,e in enumerate(EV) if e['id']==x);e=EV.pop(j);i=next(i for i,q in enumerate(EV) if q['id']==y);assert EV[i]['evre']==e['evre'],l;EV.insert(i+1,e)
