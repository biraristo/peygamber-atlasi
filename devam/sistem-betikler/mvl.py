import json,os,re,csv,statistics
q=json.load(open(os.path.expanduser("~/ham/npm/x/package/dist/quran.json")))
harf=lambda t:len(re.sub(r"[^\u0621-\u064a\u0671]","",t))
S={s["id"]:statistics.mean(harf(v["text"]) for v in s["verses"]) for s in q}
V="/mnt/project-files/sistem/veri/"
sir=sorted(S,key=S.get)
with open(V+"siralamalar.sistem.csv","w",newline="",encoding="utf-8") as f:
    w=csv.writer(f,lineterminator="\n")
    w.writerow("siralama_id,ad,sahibi,yil,tur,birim,turedigi,soy,soy_gerekcesi,kissa_icerigi_kullaniyor,asil_kaynak_id,asil_mi,eksik_sureler,not".split(","))
    w.writerow(["ortalama-ayet-uzunlugu","Ortalama ayet uzunluğu (bu projede ölçüldü)","Proje","2026","uslup-olcumu","sure","","ayet-uzunlugu","Yalnız metnin harf sayısından hesaplandı; siyer, rivayet ve konu kullanılmadı","hayir","quran-json","asil","","Kısa ayetli surenin eski olduğu varsayımına dayanır. Bölünmüş sureleri tek sayar. Sure içi eklemeleri görmez."])
with open(V+"sira_degerleri.sistem.csv","w",newline="",encoding="utf-8") as f:
    w=csv.writer(f,lineterminator="\n"); w.writerow("siralama_id,sure_no,ayet_bas,ayet_son,sira,donem,not".split(","))
    for i,s in enumerate(sir,1): w.writerow(["ortalama-ayet-uzunlugu",s,"","",i,"",f"ortalama {S[s]:.1f} harf"])
print([(s,round(S[s],1)) for s in sir][:12], {s:(sir.index(s)+1,round(S[s])) for s in (68,73,87,53,54,7,20,19,69,79,26,28,40,2,5,33)})
