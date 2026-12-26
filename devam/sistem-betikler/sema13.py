import json
p="/mnt/project-files/sistem/sema/sema.json"
s=json.load(open(p)); T={t["tablo"]:t for t in s["tablolar"]}
s["surum"]="1.3"
c=next(x for x in T["taniklar"]["sutunlar"] if x["ad"]=="okuma")
c["secenekler"]=["bolum-okundu","cumle-okundu","yalniz-kelime"]
c["aciklama"]="Bölüm baştan sona mı, arananla ilgili cümleler bütün hâlinde mi okundu, yoksa yalnız kelime mi arandı"
k="'cumle-okundu' kanıt sayılır; ama müfessir ya da rivayete dayanan bir bağın yüksek güven alması için en az bir tanığı 'bolum-okundu' olmalıdır."
if k not in T["taniklar"]["kurallar"]: T["taniklar"]["kurallar"].append(k)
json.dump(s,open(p,"w"),ensure_ascii=False,indent=1)
p="/mnt/project-files/sistem/araclar/sistem.py"; a=open(p).read()
def d(x,y):
    global a
    assert a.count(x)==1,(a.count(x),x); a=a.replace(x,y)
d('''    if s["sonuc"] == "curudu":
        tavan, neden = "dusuk", "bağ çürüdü"
''','''    if s["dayanak"] in ("rivayet", "mufessir") and tavan == "yuksek":
        okumalar = {t["okuma"] for t in veri["taniklar"] if t["tanik_id"] in parcala(s["taniklar"])}
        if "bolum-okundu" not in okumalar:
            tavan, neden = "orta", "hiçbir tanığın bölümü baştan sona okunmadı"
    if s["sonuc"] == "curudu":
        tavan, neden = "dusuk", "bağ çürüdü"
''')
open(p,"w").write(a)
p="/mnt/project-files/sistem/araclar/sina.py"; a=open(p).read()
d('''def komut_uyusma(veri, arg, icerikli):
    pasajlar = veri.sozluk("pasajlar")
    kodlar = defaultdict(lambda: defaultdict(set))
    for a in veri["ayet_motifleri"]:
        kodlar[a["kodlayan"]][a["pasaj_id"]].add((a["ayet"], a["motif_id"]))
    motifler = [m["motif_id"] for m in veri["motifler"]]
''','''def komut_uyusma(veri, arg, icerikli):
    """İki kodlama turu ne kadar uyuşuyor? 'eksen' yazılırsa motif yerine eksen düzeyinde ölçer;
    kayma sınaması eksenle yapıldığı için asıl önemli olan odur."""
    pasajlar = veri.sozluk("pasajlar")
    eksenler = {m["motif_id"]: m["eksen"] for m in veri["motifler"]}
    kodlar = defaultdict(lambda: defaultdict(set))
    for a in veri["ayet_motifleri"]:
        ad = eksenler[a["motif_id"]] if arg == ["eksen"] else a["motif_id"]
        kodlar[a["kodlayan"]][a["pasaj_id"]].add((a["ayet"], ad))
    motifler = list(dict.fromkeys(eksenler.values() if arg == ["eksen"] else eksenler))
''')
open(p,"w").write(a)
