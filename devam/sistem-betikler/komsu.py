"""komsu.py <peygamber> [genişlik] : pasajların önündeki 2 ve ardındaki 3 ayette iniş rivayeti ('نزول الآية' bölümü) var mı?

Pasaj sınırının dışında kaldığı için taramada kaçan rivayetler böyle bulunur (örnek: 3:11 için 3:12)."""
import csv,json,re,sys
exec(open("/root/is/tam.py",encoding="utf-8").read().split("s,r=sys.argv")[0])
V="/root/kopya/veri/"; W=int(sys.argv[2]) if len(sys.argv)>2 else 330
gor=set()
for p in csv.DictReader(open(V+"pasajlar.veri.csv",encoding="utf-8",newline="")):
    if p["peygamber"]!=sys.argv[1]: continue
    s,a,b=int(p["sure_no"]),int(p["ayet_bas"]),int(p["ayet_son"])
    for v in [*range(max(1,a-2),a),*range(b+1,b+4)]:
        try: t=hz(json.load(open(f"{H}{KS['mevsuat']}-{s}-{v}.json")).get("text") or "")
        except FileNotFoundError: continue
        for m in re.finditer(r"- نزول الآي(?:ات|تين|ة)",t):
            q=t[m.end():]; q=re.split(r"- (?:تفسير|قراءات|تفسير الآية|النسخ|آثار)",q)[0]
            q=re.sub(r"\[\[.*?\]\]","",q)
            if (s,q[:80]) in gor: continue
            gor.add((s,q[:80])); print(f"## {p['pasaj_id']} ← {s}:{v} [{len(q)}] {q[:W]}")
