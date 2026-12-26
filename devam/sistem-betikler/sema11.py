import json
p="/mnt/project-files/sistem/sema/sema.json"
s=json.load(open(p)); T={t["tablo"]:t for t in s["tablolar"]}
s["surum"]="1.1"
def ekle(tablo,sutun,once=None):
    L=T[tablo]["sutunlar"]
    if any(x["ad"]==sutun["ad"] for x in L): return
    i=next((i for i,x in enumerate(L) if x["ad"]==once),len(L)); L.insert(i,sutun)
ekle("rivayetler",{"ad":"siyak_uyumu","tip":"secim","zorunlu":False,"aciklama":"Rivayet, ayetin önü ve ardıyla uyuşuyor mu","secenekler":["uyumlu","uyumsuz","tartismali","bakilmadi"]},"not")
ekle("rivayetler",{"ad":"tarih_celiskisi","tip":"secim","zorunlu":False,"aciklama":"Rivayette zaman bakımından imkânsız bir öge var mı (örnek: Mekke ayetine Medineli muhatap)","secenekler":["yok","var","tartismali","bakilmadi"]},"not")
R=T["rivayetler"]
R["kurallar"]=["'hakkinda-indi' kalıbı çoğu zaman tarih değil yorum bildirir; tek başına tarih kanıtı olamaz.",
"'olay-uzerine-indi' kalıbı daha güçlüdür ama kesin değildir: müfessirler bu kalıbı yorum için de kullanmıştır. siyak_uyumu ve tarih_celiskisi doldurulmadan yüksek güven verilmez.",
"'olayda-okundu' ayetin o gün indiğini göstermez; yalnız o olaydan daha geç inmediğini gösterir.",
"sihhat doluysa ve hukum-bulunamadi değilse hukmu_veren zorunludur."]
for c in T["tarihler"]["sutunlar"]:
    if c["ad"]=="dayanak_turu": c["secenekler"]=["ayette-anilan-olay","sebep-rivayeti","okunma-rivayeti","cipa-yayilimi","siralama-uzlasisi","uslup-olcumu","icerik","yalniz-tek-liste"]
T["tarihler"]["kurallar"]=["kissa_icerigi_kullanildi evet ise bu tarih hiçbir dönem ya da olay bağına dayanak olamaz.",
"okunma-rivayeti yalnız en geç tarihi belirler, en erken tarihi değil.",
"cipa-yayilimi: tarihi bilinen surelere göre bütün bağımsız soyların aynı yana koyduğu sureye sınır aktarılması. sina.py aralik komutu hesaplar.",
"Her birimin en çok bir 'esas' tarihi olur, ötekiler 'rakip' yazılır ve silinmez."]
if "uzman_kontrolu" not in T:
    s["tablolar"].append({"tablo":"uzman_kontrolu","dalga":3,"sorumlu":"uzman","ozet":"Bir uzmanın kayıtlar hakkındaki hükmü. Kayıt değişse de hüküm silinmez.","anahtar":["kayit_id","uzman","tarih"],"sutunlar":[
     {"ad":"kayit_id","tip":"metin","zorunlu":True,"aciklama":"Tanık, tarih ya da bağ kimliği"},
     {"ad":"uzman","tip":"metin","zorunlu":True,"aciklama":"Ad ve alan"},
     {"ad":"tarih","tip":"tarih","zorunlu":True,"aciklama":"Kontrol günü"},
     {"ad":"hukum","tip":"secim","zorunlu":True,"aciklama":"Uzmanın hükmü","secenekler":["dogru","duzeltilmeli","yanlis","karar-verilemez"]},
     {"ad":"aciklama","tip":"metin","zorunlu":True,"aciklama":"Gerekçe ve düzeltme"}],"kurallar":[]})
json.dump(s,open(p,"w"),ensure_ascii=False,indent=1)

p="/mnt/project-files/sistem/araclar/sistem.py"; a=open(p).read()
def d(x,y):
    global a
    assert a.count(x)==1,(a.count(x),x); a=a.replace(x,y)
d('''                for eksik in [s for s in beklenen if s not in sutunlar]:
                    self.sorunlar.append(("hata", yol.name, f"'{eksik}' sütunu yok"))''','''                zorunlu = {s["ad"] for s in TABLOLAR[ad]["sutunlar"] if s["zorunlu"]}
                for eksik in [s for s in beklenen if s not in sutunlar]:
                    self.sorunlar.append(("hata" if eksik in zorunlu else "uyari", yol.name, f"'{eksik}' sütunu yok"))''')
d('''TARIH_TAVANI = {"ayette-anilan-olay": "yuksek", "sebep-rivayeti": "yuksek", "siralama-uzlasisi": "orta",
                "uslup-olcumu": "orta", "yalniz-tek-liste": "dusuk", "icerik": "dusuk"}''','''TARIH_TAVANI = {"ayette-anilan-olay": "yuksek", "sebep-rivayeti": "yuksek", "okunma-rivayeti": "orta",
                "cipa-yayilimi": "orta", "siralama-uzlasisi": "orta", "uslup-olcumu": "orta",
                "yalniz-tek-liste": "dusuk", "icerik": "dusuk"}''')
d('''    return any(r and r["sihhat"] in ("sahih", "hasen") and r["kalip"] == "olay-uzerine-indi"
               for r in''','''    return any(r and r["sihhat"] in ("sahih", "hasen") and r["kalip"] == "olay-uzerine-indi"
               and r["siyak_uyumu"] == "uyumlu" and r["tarih_celiskisi"] == "yok"
               for r in''')
d('''        if s["dayanak_turu"] == "siralama-uzlasisi" and len(destek) < 2:''','''        if s["dayanak_turu"] in ("siralama-uzlasisi", "cipa-yayilimi") and len(destek) < 2:''')
open(p,"w").write(a)
