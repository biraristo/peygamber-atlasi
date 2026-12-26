# Kıssa çevresindeki (sure girişi, sonu, kıssadan sonraki) ayetlerde bağ sözleri: var olan bağ tanıklarında geçmeyen yerler
import sys,re,csv,json; sys.path.insert(0,'betik')
from kayit import sadeblok,KY
D='/mnt/project-files/sistem/veri/'
P=[p for p in csv.DictReader(open(D+'pasajlar.veri.csv')) if not p['pasaj_id'].endswith('-musa')]
S={int(s['sure_no']):int(s['ayet_sayisi']) for s in csv.DictReader(open(D+'sureler.sistem.csv'))} if 0 else None
DES=re.compile(r'تسلي|يتسلي|تسل |تعريض|اسوة|تاسي|تثبيت|توطئ|تهديدا? ل|وعيد لقريش|كفار مكة|مشركي مكة|كفار قريش|مشركي قريش|لمشركي')
KIS=re.compile(r'قص|انبياء|الرسل|رسل|الامم|نوح|ابراهيم|لوط|هود|صالح|شعيب|يوسف|يونس|ايوب|داود|سليمان|زكري|يحيي|عيسي|مريم|ادم|ابليس|عاد|ثمود|اسحاق|يعقوب|اسماعيل|ادريس')
gor={}
for t in csv.DictReader(open(D+'taniklar.veri.csv')):
    if t['katman']=='bag': gor.setdefault((t['pasaj_id'][:3],t['kaynak_id']),set()).add(t['yer'].split(' ')[0])
sur=sorted({int(p['sure_no']) for p in P}); O=[]
for s in sur:
    pp=[(int(p['ayet_bas']),int(p['ayet_son'])) for p in P if int(p['sure_no'])==s]
    ic={v for a,b in pp for v in range(a,b+1)}
    for k in KY:
        if k=='MK': continue
        try: B=list(sadeblok(k,s))
        except Exception: continue
        son=max((y for x,y,*_ in B),default=0)
        hed={0,1,2,3,son,son-1,son-2}|{v for a,b in pp for v in list(range(a-2,a))+list(range(b+1,b+6))}
        for x,y,t,d,h in B:
            if not any(v in hed and v not in ic for v in range(x,min(y,x+8)+1)): continue
            if any(v in ic for v in range(x,y+1)): continue
            for r in DES.finditer(d):
                a=max(0,r.start()-170); b=r.end()+170
                if KIS.search(d[a:b]): O.append([k,s,x,y,r.start(),d[a:b]])
# birbirine yakın isabetleri birleştir
R=[]
for o in O:
    if R and R[-1][:4]==o[:4] and o[4]-R[-1][4]<260: continue
    R.append(o)
json.dump(R,open('cikti/cevre.json','w'),ensure_ascii=False)
from collections import Counter
print(len(R),Counter(r[0] for r in R)); print(Counter(r[1] for r in R))
