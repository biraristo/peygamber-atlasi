import json
p="/mnt/project-files/sistem/sema/sema.json"
s=json.load(open(p)); T={t["tablo"]:t for t in s["tablolar"]}
s["surum"]="1.2"
S=lambda t,c: next(x for x in T[t]["sutunlar"] if x["ad"]==c)
S("rivayetler","kalip")["secenekler"]=["olay-uzerine-indi","hakkinda-indi","olayda-okundu","tarih-bildirir","dogrudan-soz-yok"]
k="'tarih-bildirir': sebep anlatmaz, doğrudan zaman ya da yer söyler ('Mekke'de, ben çocukken indi')."
if k not in T["rivayetler"]["kurallar"]: T["rivayetler"]["kurallar"].insert(3,k)
S("tarihler","dayanak_turu")["secenekler"]=["ayette-anilan-olay","sebep-rivayeti","tarih-rivayeti","okunma-rivayeti","cipa-yayilimi","siralama-uzlasisi","uslup-olcumu","icerik","yalniz-tek-liste"]
S("tarihler","guven")["aciklama"]="Yazılan aralığın güveni. Geniş aralık yüksek, aynı surenin dar aralığı düşük olabilir"
T["tarihler"]["kurallar"][1]="okunma-rivayeti yalnız en geç tarihi belirler; en erken 610 yazılır."
for k in ["dayanak mufessir ise orta güven için en az iki bağımsız tanık kümesi gerekir.","Çürüyen bağ silinmez: sonuc 'curudu', guven 'dusuk' yazılır ve gerekçede neyin çürüttüğü söylenir."]:
    if k not in T["baglar"]["kurallar"]: T["baglar"]["kurallar"].append(k)
json.dump(s,open(p,"w"),ensure_ascii=False,indent=1)
p="/mnt/project-files/sistem/araclar/sistem.py"; a=open(p).read()
def d(x,y):
    global a
    assert a.count(x)==1,(a.count(x),x); a=a.replace(x,y)
d('''    Aynı köke gidenler tek kümedir. Kendi sözü sayılan iki tanıktan biri, eserini öbüründen
    aktaran ya da görüşünü izleyen bir kaynaksa ve aynı yönde konuşuyorsa onlar da birleşir.
    Birleştirme''','''    Aynı köke gidenler tek kümedir. İki yazarın kendi sözü, biri eserini öbüründen aktarıyor ya da
    görüşünü izliyorsa ve aynı yönde konuşuyorlarsa birleşir. Kökü rivayet olan tanıklar yalnız
    köke göre ayrılır: bir derlemenin verdiği iki ayrı rivayet iki ayrı köktür.
    Birleştirme''')
d('''                ayni_yon = taniklar[kimlik]["yon"] == taniklar[diger]["yon"]
''','''                ayni_yon = taniklar[kimlik]["yon"] == taniklar[diger]["yon"] and \\
                    kokler[kimlik] in taniklar and kokler[diger] in taniklar
''')
d('''"sebep-rivayeti": "yuksek", "okunma-rivayeti": "orta",''','''"sebep-rivayeti": "yuksek", "tarih-rivayeti": "yuksek", "okunma-rivayeti": "yuksek",''')
d('''def saglam_rivayet_var(veri, tanik_idleri):
    kokler, _ = kok_bul(veri)
    rivayetler = veri.sozluk("rivayetler")
    return any(r and r["sihhat"] in ("sahih", "hasen") and r["kalip"] == "olay-uzerine-indi"
''','''RIVAYET_KALIBI = {"sebep-rivayeti": "olay-uzerine-indi", "tarih-rivayeti": "tarih-bildirir", "okunma-rivayeti": "olayda-okundu"}


def saglam_rivayet_var(veri, tanik_idleri, kalip="olay-uzerine-indi"):
    kokler, _ = kok_bul(veri)
    rivayetler = veri.sozluk("rivayetler")
    return any(r and r["sihhat"] in ("sahih", "hasen") and r["kalip"] == kalip
''')
d('''        if s["dayanak_turu"] == "sebep-rivayeti" and not saglam_rivayet_var(veri, idler):
            tavan = min(tavan, "orta", key=GUVEN_SIRASI.get)''','''        kalip = RIVAYET_KALIBI.get(s["dayanak_turu"])
        if kalip and not saglam_rivayet_var(veri, idler, kalip):
            tavan = min(tavan, "orta", key=GUVEN_SIRASI.get)
        if s["dayanak_turu"] == "okunma-rivayeti" and bas is not None and bas > 610:
            yield "hata", s["_yer"], "okunma rivayeti alt sınır vermez; en erken 610 yazılmalı"''')
d('''    if s["duzey"] in ("donem", "olay"):
        t = veri''','''    if s["dayanak"] == "mufessir" and len(bagimsiz_kumeler(veri, parcala(s["taniklar"]))) < 2:
        tavan, neden = "dusuk", "müfessir dayanağında tek bağımsız küme var"
    if s["sonuc"] == "curudu":
        tavan, neden = "dusuk", "bağ çürüdü"
    if s["duzey"] in ("donem", "olay"):
        t = veri''')
d('''        if duzey in ("donem", "olay"):
            for alan''','''        if s["sonuc"] == "curudu":
            pass  # çürüyen bağ, neden çürüdüğü görülsün diye kurallara uymasa da saklanır
        elif duzey in ("donem", "olay"):
            for alan''')
d('''                if p and p["birim_id"] and p["birim_id"] != t["birim_id"]:
                    yield "hata", yer, "tarih kaydı bu pasajın birimine ait değil"''','''                b = veri.sozluk("nuzul_birimleri").get(t["birim_id"])
                if p and b and not (b["sure_no"] == p["sure_no"] and int(b["ayet_bas"]) <= int(p["ayet_bas"])
                                    and int(p["ayet_son"]) <= int(b["ayet_son"])):
                    yield "hata", yer, "tarih kaydının birimi bu pasajı kapsamıyor"''')
# bolunmus birimler: ayni surede butun-sure satiri varken kapsama yalniz parcalardan hesaplanir (var olan davranis)
open(p,"w").write(a)

p="/mnt/project-files/sistem/araclar/test_sistem.py"; a=open(p).read()
d('''    "taniklar": [dict(tanik_id="T-x-0001",''','''    "taniklar": [dict(tanik_id="T-x-0002", pasaj_id="020-009-098-musa", katman="bag", kaynak_id="razi", yer="20:9", asil_metin="m",
                      turkce="t", soz_kimin="yazarin-kendi-sozu", kok="kendi", yon="destekler", okuma="bolum-okundu"),
                 dict(tanik_id="T-x-0001",''')
d('''                    taniklar="T-x-0001", tarih_id''','''                    taniklar="T-x-0001;T-x-0002", tarih_id''')
d('''    def test_kelime_aramasi''','''    def test_mufessir_bagi_iki_kume_ister(self):
        self.beklenir("tek bağımsız küme", **degistir("baglar", taniklar="T-x-0001"))

    def test_curuyen_bag_saklanir(self):
        veri = veri_kur(**degistir("baglar", sonuc="curudu", guven="dusuk", kosul_id="", ayirt_edici_oge="yok"))
        self.assertEqual(self.hatalar(veri), [])

    def test_okunma_rivayeti_alt_sinir_vermez(self):
        self.beklenir("alt sınır vermez", **degistir("tarihler", en_erken=613, dayanak_turu="okunma-rivayeti"))

    def test_kelime_aramasi''')
d('''durum="esas", en_erken=613,''','''durum="esas", en_erken=610,''')
d('''    def test_kok_zinciri''','''    def test_ayni_derlemedeki_iki_rivayet_ayri_kok(self):
        ikinci = {**TABAN["rivayetler"][0], "rivayet_id": "R-x-0002"}
        taniklar = [self.tanik(1, "suyuti", "R-x-0001", "rivayet"), self.tanik(2, "suyuti", "R-x-0002", "rivayet")]
        veri = veri_kur(taniklar=taniklar, rivayetler=TABAN["rivayetler"] + [ikinci])
        self.assertEqual(len(sistem.bagimsiz_kumeler(veri, ["T-x-0001", "T-x-0002"])), 2)

    def test_kok_zinciri''')
open(p,"w").write(a)
