import csv,glob,collections,sys,json
R=lambda t:[r for f in sorted(glob.glob(f"/root/kopya/veri/{t}.*.csv")) for r in csv.DictReader(open(f))]
P=[p for p in R("pasajlar") if p["peygamber"]==sys.argv[1]]; W=collections.defaultdict(list); RV={r["rivayet_id"]:r for r in R("rivayetler")}
for t in R("taniklar"): W[t["pasaj_id"]].append(t)
a,b=int(sys.argv[2]),int(sys.argv[3]); atla={"073-015-016-musa","087-018-019-musa","053-036-049-musa","054-041-042-musa","007-103-171-musa"}
for p in P:
    if not a<=int(p["sure_no"])<=b or p["pasaj_id"] in atla: continue
    print("\n##",p["pasaj_id"],"|",p["sahne"],"\n  ÇERÇEVE:",p["cerceve"])
    for t in W[p["pasaj_id"]]:
        k=t["kok"]; e=""
        if k in RV: r=RV[k]; e=f" [{k} {r['ilk_soyleyen']}|{r['sihhat']}|{r['kalip']}|siyak {r['siyak_uyumu']}|tarih {r['tarih_celiskisi']}]"
        elif k!="kendi": e=f" [kök {k}]"
        print(f"  {t['tanik_id'][2:]} {t['katman']}/{t['yon'][:4]}/{t['okuma'][:2]} {t['kaynak_id']} {t['yer'][:22]}: {t['turkce'][:210]}{e}{' ~~'+t['not'][:110] if t['not'] else ''}")
