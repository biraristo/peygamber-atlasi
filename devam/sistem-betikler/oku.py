import json,sys,re
k,s,a=sys.argv[1],sys.argv[2],[int(x) for x in sys.argv[3].split("-")]
d=json.load(open(f"/root/ham/tefsir/{k}-{s}.json") if False else open(__import__("os").path.expanduser(f"~/ham/tefsir/{k}-{s}.json")))
L=d if isinstance(d,list) else d.get("ayahs",d)
for x in L:
    if a[0]<=x["ayah"]<=a[-1]:
        t=re.sub(r"<[^>]+>","",x["text"]); n=int(sys.argv[4]) if len(sys.argv)>4 else 1500
        print(f"[{x['ayah']}] ({len(t)}) {t[:n]}\n")
