import json,re,glob,sys,os
z=lambda t:re.sub(r"\s+"," ",re.sub("[\u064b-\u065f\u06d6-\u06ed\u0640]","",re.sub("<[^>]+>"," ",t)))
sec=sys.argv[1:]
M="موسى|فرعون"; H="تسل|تأس|أسوة|إسوة|التثبيت|تثبيت|تعريض|قريش|مكة|الهجرة|هجرت|مهاجر|المشركين|لنبيه|النبيء|النبي|الرسول|رسول الله|محمد"
for f in sorted(glob.glob("*.json"),key=lambda f:f.split("-")[-2:]):
    s,v=f[:-5].split("-")[-2:]
    if sec and f"{s}/{v}" not in sec: continue
    try: t=z(json.load(open(f))["text"])
    except Exception: continue
    cum=re.split(r"(?<=[.؛:])\s",t); out=[]
    for i,c in enumerate(cum):
        k=" ".join(cum[max(0,i-1):i+2])
        if re.search(M,c) and re.search(H,k): out.append(c[:420])
    if out: print(f"## {s}:{v} {f.rsplit('-',2)[0]}"); [print("   •",o) for o in out[:4]]
