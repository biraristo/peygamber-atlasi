"""z*.txt'teki okumaları ve yeniden yazılan ayrılık notlarını olaylar.json'a işler. '+eser|not' var olan kaydın notunu değiştirir."""
import json,glob,re
P='/mnt/project-files/olay-kaynaklari/olaylar.json'
J=json.load(open(P));O=J['olaylar'];h=[];yeni=not_=0
for f in sorted(glob.glob('z[0-9]*.txt'),key=lambda x:int(re.findall(r'\d+',x)[0])):
    for l in open(f):
        l=l.rstrip('\n')
        if not l: continue
        if l[0]=='@': i=l[1:];continue
        if i not in O: h.append((i,'olay yok'));continue
        p=l.split('|')
        if l[0]=='+':
            r=[x for x in O[i] if x['eser']==p[0][1:] and x['okuma']!='eslesme']
            if not r or len(p)!=2: h.append((i,l[:60]));continue
            for x in ([y for y in r if y['ayrilik']] or r)[:1]: x['ayrilik']=p[1]
            not_+=1;continue
        r=[x for x in O[i] if x['eser']==p[0]]
        if not r or len(p) not in(2,3): h.append((i,l[:60]));continue
        x=next((x for x in r if x['okuma']=='eslesme'),None)
        if x is None:
            if not any(z['ne']==p[1] for z in r): h.append((i,p[0],'zaten okunmuş'))
            continue
        if p[1]=='X': O[i].remove(x);continue
        x.update(ne=p[1],ayrilik=p[2] if len(p)>2 else '',okuma='kismi',bagli=x.pop('ayni'));yeni+=1
k=sum(x['okuma']=='eslesme' for L in O.values() for x in L)
J['aciklama']['bagli']='bu eserin metni, adı verilen eserle ortak cümleler taşır; ayrı bir tanık sayılmaz'
if not k: J['aciklama']['okuma'].pop('eslesme',None)
json.dump(J,open(P,'w'),ensure_ascii=False,indent=0)
print('yeni',yeni,'not',not_,'kalan',k);print(h)
