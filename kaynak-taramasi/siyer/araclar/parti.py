import json,sys
from goster import *
ON="fil oksuz ebutalib coban hilf ficar kabe varaka hira vahiy fetret ilkler safa yakinlar acikdavet dag omer hamza habes1 habes2 boykot haticeolum ebutalibolum taif nahle akabe1 akabe2 medinegoc plan cikis magara ummumabed kuba mescit ezan kible bedir bedirmucadele kaynuka okculat hamzaolum sehitler hamraulesed reci maune nadir hendek nuaym kurayza saad hudeybiye ridvan ebucendel hayber fedek mute fetih ebusufyan ezanfetih putlar uzza huneyn taifkus ensarkirgin ucler heyet hac9 veda gadir hastalik kirtas imamet vefat sakife".split()
S=[i for i in ON if i in O]+[i for i in O if i not in ON]
S=[i for i in S if any(x['okuma']=='eslesme' for x in O[i])]
P=[];b='';ad=[]
for i in S:
    g=goster(i)
    if len(b)+len(g)>29000: P.append(b);b=''
    b+=g+'\n'
P.append(b)
for n,p in enumerate(P,1): open(f'/tmp/p{n}','w').write(p)
print(len(P),[len(p) for p in P])
