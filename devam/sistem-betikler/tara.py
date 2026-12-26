"""Bir peygamberin pasajlarında amaç/muhatap bildiren cümleleri bütün tefsirlerden döker; kayıtlı tanık alıntılarını eler. tara.py ibrahim 0 10 [cerceve]"""
import json,re,sys,csv,glob,os
sys.path.insert(0,"/root/is"); from indir_ed import ED
V="/root/kopya/veri/"; H="/root/ham/tum/"
R=lambda f:list(csv.DictReader(open(f,encoding="utf-8",newline="")))
hz=lambda t:re.sub(r"\s+"," ",re.sub("[\u064b-\u065f\u06d6-\u06ed\u0640\u0670]","",re.sub("<[^>]+>"," ",t))).strip()
pe,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); cer=len(sys.argv)>4
C=r"تسلي|مسلا[ةه]|يسلي|تسلى|تأنيس|تأس[يٍّى]|[أإا]سوة|تعريض|يعرض ب|تهديد|تبكيت|توبيخ|تقريع|موعظة|لكفار|كفار قريش|لقريش|قريش|أهل مكة|لأهل مكة|مشركي|المشركين|للمشركين|بشارة للمؤمنين|تثبيت|والمقصود|والغرض|المقصود من|الغرض من|مناسبة|وجه اتصال|وجه المناسبة|الرد على|ردا على|ردا ل|إبطال|احتج|حجة على|تذكير|نزلت|نزل في|اليهود|النصارى|أهل الكتاب|الهجرة|هاجر|المؤمنين أن|المسلمين"
K=r"النبي|الرسول|رسول الله|محمد|قريش|مكة|المشركين|مشركي|العرب|المؤمنين|المسلمين|لنبيه|اليهود|النصارى|أهل الكتاب|كفار"
P=[p for p in R(V+"pasajlar.veri.csv") if p["peygamber"]==pe]
kay=[hz(t["asil_metin"])[:40] for f in glob.glob(V+"taniklar.*.csv") for t in R(f)]
n={int(r["sure_no"]):int(r["ayet_sayisi"]) for r in R(V+"sureler.sistem.csv")}
KIS={e:e.replace("ar-tafseer-","").replace("ar-tafsir-","").replace("tafsir-","").replace("al-","")[:9] for e in ED}
for i,p in enumerate(P):
    if not a<=i<b: continue
    s,x,y=int(p["sure_no"]),int(p["ayet_bas"]),int(p["ayet_son"]); print(f"\n######## {i} {p['pasaj_id']}")
    vs=list(range(x,y+1)); 
    if cer: vs=[v for v in {1,2,x-1,x-2,y+1,y+2,n[s]} if 1<=v<=n[s] and not x<=v<=y]
    gor=set()
    for v in sorted(vs):
        for e in ED:
            f=f"{H}{e}-{s}-{v}.json"
            if not os.path.exists(f): continue
            t=hz(json.load(open(f)).get("text") or "")
            for c in re.split(r"(?<=[.؛])\s|\[\[|\]\]",t):
                m=re.search(C,c)
                if not m or not re.search(K,c): continue
                k=c[:60]
                if (e,k) in gor: continue
                gor.add((e,k)); q=c if len(c)<420 else c[max(0,m.start()-200):m.end()+220]
                print(f"{s}:{v} {KIS[e]}{'*' if any(z and z in t and z[:25] in c for z in kay) else ''} • {q}")
