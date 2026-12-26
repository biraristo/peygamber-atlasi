import json,sys
q={s["id"]:{v["id"]:v for v in s["verses"]} for s in json.load(open("/root/ham/npm/x/package/dist/quran_tr.json"))}
for a in sys.argv[1:]:
    s,v=a.split(":"); v=[int(x) for x in v.split("-")]
    for i in range(v[0],v[-1]+1): print(f"{s}:{i}",q[int(s)][i].get("translation"))
