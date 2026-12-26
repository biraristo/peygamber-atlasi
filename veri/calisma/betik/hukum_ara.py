# hukum-bulunamadi yazan rivayetler için Mevsûa'da (ayet, önündeki 1, ardındaki 2) senet hükmü taşıyan rivayetleri dizer
import csv,re,sys; sys.path.insert(0,'betik')
from kayit import blok,norm
R=list(csv.DictReader(open('/mnt/project-files/sistem/veri/rivayetler.veri.csv',encoding='utf-8')))
K={}
for l in open('veri/kayit/01-musa.txt'),open('veri/kayit/02-kissa.txt'),open('veri/kayit/03-tarih.txt'),open('veri/kayit/04-okuma.txt'):
    for x in l:
        if x.startswith('R|'): f=x.split('|'); K[f[1]]=(f[3].split('@')[1],f)
H=r'([^.\n]{0,90}(?:إسناده|إسناد |سنده|بسند|مرسل|معضل|منقطع|صحيح|حسن|ضعيف|منكر|لا يعرف|متروك|موضوع|البخاري|ومسلم)[^.\n]{0,110})'
bitti={}
for r in R:
    if r['sihhat']!='hukum-bulunamadi': continue
    s,v=map(int,K[r['rivayet_id']][0].split(':'))
    print(f"\n### {r['rivayet_id']} {s}:{v} | {r['ozet'][:150]} | {r['ilk_soyleyen'][:60]}")
    n=0
    for x,y,t in blok('MM',s):
        if y<v-1 or x>v+2: continue
        t=re.sub('[\u064b-\u0652\u0670\u0640]','',t)
        for m in re.split(r'(?=[٠-٩]{3,6}- )',t):
            if not re.search('نزل|أنزل|فأنزل',m): continue
            D=' '.join(re.findall(r'\[\[(.*?)\]\]',m,re.S)); h=re.findall(H,D)
            if not h: continue
            g=re.sub(r'\[\[.*?\]\]','',m)[:130].replace('\n',' '); key=g[:50]
            if key in bitti: print('   = bk.',bitti[key],g[6:60]); continue
            bitti[key]=r['rivayet_id']; n+=1
            if n<=6: print('  •',g,'⟦',' / '.join(z.strip() for z in h)[:260],'⟧')
