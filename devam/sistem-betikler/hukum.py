"""hukum.py <peygamber> : pasaj ayetlerindeki iniş rivayetleri için Mevsûa'nın dipnotundaki senet hükümlerini dizer."""
from yol import *
import csv,json,re,sys
exec(open(f"{IS}/tam.py",encoding="utf-8").read().split("s,r=sys.argv")[0])
gor=set()
for p in csv.DictReader(open(VERI+"pasajlar.veri.csv",encoding="utf-8",newline="")):
    if p["peygamber"]!=sys.argv[1]: continue
    s,a,b=int(p["sure_no"]),int(p["ayet_bas"]),int(p["ayet_son"])
    for v in range(max(1,a-1),b+2):
        try: t=hz(json.load(open(f"{H}{KS['mevsuat']}-{s}-{v}.json")).get("text") or "")
        except FileNotFoundError: continue
        for m in re.finditer(r"- نزول الآي(?:ات|تين|ة)",t):
            q=re.split(r"- (?:تفسير|قراءات|النسخ|آثار)",t[m.end():])[0]
            for x in re.split(r"(?=[٠-٩]{4,6}- )",q):
                h=re.search(r"(إسناد[^.؛]{0,60}|رجاله[^.]{0,40}|صحيح[^.]{0,40}|ضعيف[^.]{0,40}|حسن[^.]{0,30})",x)
                if len(x)>60 and h and x[:60] not in gor:
                    gor.add(x[:60]); print(f"## {p['pasaj_id']} {s}:{v} {x[:230]} … [[{h.group(1)[:90]}]]")
