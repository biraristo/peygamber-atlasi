import json,re,glob,sys,collections
z=lambda t:re.sub(r"\s+"," ",re.sub("[\u064b-\u065f\u06d6-\u06ed\u0640]","",re.sub("<[^>]+>"," ",t)))
C=r"تسلي|مسلاة|تأنيس|مؤنس|تأس[يٍّ]|أسوة|تعريض|تهديد|كفار قريش|لقريش|لكفار مكة|أهل مكة|مشركي مكة|مشركي العرب|بشارة للمؤمنين|تثبيت"
A=r"النبيء|النبي|الرسول|رسول الله|محمد|قريش|مكة|المشركين|المؤمنين|لنبيه"
sec=[tuple(map(int,x.replace(":","-").split("-"))) for x in sys.argv[1:]]; gor=set()
for s,a,b in sec:
    print(f"\n===== {s}:{a}-{b}")
    for v in range(a,b+1):
        for f in sorted(glob.glob(f"*-{s}-{v}.json")):
            if not re.search(rf"-{s}-{v}\.json$",f): continue
            try: t=z(json.load(open(f))["text"])
            except Exception: continue
            for c in re.split(r"(?<=[.؛])\s",t):
                if re.search(C,c) and re.search(A,c) and (f[:12],c[:80]) not in gor:
                    gor.add((f[:12],c[:80])); m=re.search(C,c); print(f"{s}:{v} {f.rsplit('-',2)[0][:22]} • {c[max(0,m.start()-170):m.end()+170]}")
