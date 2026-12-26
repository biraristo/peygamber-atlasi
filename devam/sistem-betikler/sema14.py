import json
p="/mnt/project-files/sistem/sema/sema.json"
s=json.load(open(p)); T={t["tablo"]:t for t in s["tablolar"]}
s["surum"]="1.4"; b=T["baglar"]
c=next(x for x in b["sutunlar"] if x["ad"]=="sonuc")
c["secenekler"]=["sinanmadi","ayakta","zayifladi","gosterilemedi","curudu","bag-bulunamadi"]
c["aciklama"]="Sınama sonucu. gosterilemedi: kanıt bu düzeyi taşımıyor ama aksi de gösterilmedi. curudu: aksini gösteren kanıt var. bag-bulunamadi: arandı, hiçbir düzeyde bağ yok"
if not any(x["ad"]=="ayet_bas" for x in b["sutunlar"]):
    b["sutunlar"][2:2]=[dict(ad="ayet_bas",tip="tamsayi",zorunlu=False,aciklama="Bağ pasajın yalnız bir bölümü içinse ilk ayet"),
                        dict(ad="ayet_son",tip="tamsayi",zorunlu=False,aciklama="Aynı durumda son ayet")]
b["kurallar"]=[k for k in b["kurallar"] if not k.startswith("Çürüyen")]+[
 "Tutmayan dönem ve olay bağları silinmez: 'gosterilemedi' ya da 'curudu' yazılır, güven 'dusuk' olur, gerekçede neden söylenir.",
 "Uzun kıssada muhatap bölümden bölüme değişebilir; o zaman her bölüm için ayrı bağ yazılır, ayet_bas ve ayet_son doldurulur."]
json.dump(s,open(p,"w"),ensure_ascii=False,indent=1)
p="/mnt/project-files/sistem/araclar/sistem.py"; a=open(p).read()
def d(x,y):
    global a
    assert a.count(x)==1,(a.count(x),x); a=a.replace(x,y)
d('''    if s["sonuc"] == "curudu":
        tavan, neden = "dusuk", "bağ çürüdü"
''','''    if s["sonuc"] in TUTMAYAN:
        tavan, neden = "dusuk", f"sonuç '{s['sonuc']}'"
''')
d('''        if s["sonuc"] == "curudu":
            pass  # çürüyen bağ, neden çürüdüğü görülsün diye kurallara uymasa da saklanır
''','''        p = pasajlar.get(s["pasaj_id"])
        bas, son = (int(s[k] or p[k]) if p else 0 for k in ("ayet_bas", "ayet_son"))
        if p and not int(p["ayet_bas"]) <= bas <= son <= int(p["ayet_son"]):
            yield "hata", yer, "bağın ayet aralığı pasajın dışında"
        if s["sonuc"] in TUTMAYAN:
            pass  # tutmayan bağ, nedeni görülsün diye kurallara uymasa da saklanır
''')
d('''                p = pasajlar.get(s["pasaj_id"])
                b = veri.sozluk("nuzul_birimleri").get(t["birim_id"])
                if p and b and not (b["sure_no"] == p["sure_no"] and int(b["ayet_bas"]) <= int(p["ayet_bas"])
                                    and int(p["ayet_son"]) <= int(b["ayet_son"])):
                    yield "hata", yer, "tarih kaydının birimi bu pasajı kapsamıyor"''','''                b = veri.sozluk("nuzul_birimleri").get(t["birim_id"])
                if p and b and not (b["sure_no"] == p["sure_no"] and int(b["ayet_bas"]) <= bas and son <= int(b["ayet_son"])):
                    yield "hata", yer, "tarih kaydının birimi bu ayetleri kapsamıyor"''')
d('''"yorum": "dusuk"}
''','''"yorum": "dusuk"}
TUTMAYAN = ("gosterilemedi", "curudu")
''')
d('''        if t["okuma"] == "bolum-okundu":
            gruplar''','''        if t["okuma"] != "yalniz-kelime":
            gruplar''')
open(p,"w").write(a)
p="/mnt/project-files/sistem/araclar/test_sistem.py"; a=open(p).read()
d('''    def test_okunma_rivayeti_alt''','''    def test_bag_araligi_pasaj_icinde(self):
        self.beklenir("pasajın dışında", **degistir("baglar", ayet_bas=5, ayet_son=20))

    def test_okunma_rivayeti_alt''')
open(p,"w").write(a)
