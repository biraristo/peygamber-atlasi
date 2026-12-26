import re,json,urllib.request,os
exec(open("/root/is/tam.py",encoding="utf-8").read().split("s,r=sys.argv")[0])
def al(s,v):
    p=f"{H}{KS['mevsuat']}-{s}-{v}.json"
    if not os.path.exists(p):
        open(p,"wb").write(urllib.request.urlopen(f"https://raw.githubusercontent.com/spa5k/tafsir_api/main/tafsir/{KS['mevsuat']}/{s}/{v}.json",timeout=40).read())
    return hz(json.load(open(p)).get("text") or "")
def goster(s,v,rx,n=6,W=260):
    t=al(s,v); k=0
    for x in re.split(r"(?=[٠-٩]{4,6}- )",t):
        if re.search(rx,x) and re.search("نزل|أنزل|فنزلت|سورة",x):
            f=" ‖ ".join(re.findall(r"\[\[(.*?)\]\]",x)); k+=1
            print(f"[{s}:{v}] {re.sub(r'\[\[.*?\]\]','',x)[:W]} … DİPNOT: {f[-620:]}\n")
            if k>=n: break
for a in [(61,1,"أحب الأعمال|عبد الله بن سلام"),(61,2,"أحب الأعمال|عبد الله بن سلام"),(2,108,"قريش|جهرة|كفارات"),(2,109,"ابن إسحاق بسنده"),(4,47,"ابن إسحاق"),(4,163,"ابن إسحاق"),(5,68,"ابن إسحاق"),(5,19,"ابن إسحاق"),(2,89,"ابن إسحاق"),(2,135,"صوريا"),(4,54,"تسع|العوفي"),(4,51,"ابن إسحاق|عكرمة"),(3,65,"ابن إسحاق")]:
    goster(*a,n=3)
