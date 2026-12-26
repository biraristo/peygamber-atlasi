# pasajların önündeki 2, ardındaki 3 ayette Mevsûa'nın 'نزول الآية' bölümündeki rivayetler; kendi tanıklarımda o ayet için sebep kaydı yoksa gösterir
import csv,re,sys; sys.path.insert(0,'betik')
from kayit import blok
P=list(csv.DictReader(open('/mnt/project-files/sistem/veri/pasajlar.veri.csv',encoding='utf-8')))
kap={}
for p in P:
    for v in range(int(p['ayet_bas']),int(p['ayet_son'])+1): kap.setdefault((int(p['sure_no']),v),p['pasaj_id'])
gor={}
for p in P:
    s,a,b=int(p['sure_no']),int(p['ayet_bas']),int(p['ayet_son'])
    for v in [*range(max(1,a-2),a),*range(b+1,b+4)]:
        if (s,v) in kap: continue
        gor.setdefault((s,v),[]).append(p['pasaj_id'])
B={}
for (s,v),ps in sorted(gor.items()):
    if s not in B: B[s]=blok('MM',s)
    for x,y,t in B[s]:
        if x!=v: continue
        for m in re.finditer(r'- نزول الآي(?:ات|تين|ة)(?: وتفسيرها)?',t):
            q=re.split(r'- (?:تفسير|قراءات|النسخ|آثار)',t[m.end():])[0]
            q=re.sub('[\u064b-\u0652\u0670\u0640]','',re.sub(r'\[\[.*?\]\]','',q,flags=re.S))
            print(f"## {s}:{v} ← {','.join(ps)} [{len(q)}] {' '.join(q.split())[:330]}")
