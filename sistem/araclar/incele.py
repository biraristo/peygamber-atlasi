"""Peygamber Atlası. Kaynak, nüzul sırası ve paralel kayıt incelemesi.
Komutlar yalnızca okur. Rapor ve CSV çıktıları standart çıktıya yazılır.
"""
import argparse
import csv
import itertools
import sys
import unicodedata
from collections import Counter, defaultdict
import re

from sistem import Veri, TanikDizini, parcala, denetle
from sina import Sirala, coz

HEDEF = {"karsi-cikanlar":"Karşı çıkanlar", "peygamber":"Peygamber", "muminler":"Müminler",
         "ehl-i-kitap":"Kitap ehli", "munafiklar":"Münafıklar"}


def duz(metin):
    """Hareke ve yazım farkı aday bulmaya yarar. Metni veya atfı değiştirmez."""
    return "".join(h for h in unicodedata.normalize("NFKD", metin).casefold()
                   if h.isalnum() and h != "ـ").replace("ى", "ي")


def oylama(a, b):
    oylar = {k: (1 if a[k] < b[k] else -1 if a[k] > b[k] else 0)
             for k in sorted(a.keys() & b.keys())}
    def karar(oy):
        etkin = [x for x in oy if x]
        if len(etkin) < 2:
            return "yetersiz"
        if min(etkin) != max(etkin):
            return "tartışmalı"
        return "ilk önce" if etkin[0] == 1 else "ikinci önce"
    sonuc = karar(oylar.values())
    degisen = {k: karar(v for j, v in oylar.items() if j != k) for k in oylar}
    return sonuc, oylar, {k: v for k, v in degisen.items() if v != sonuc}


def aralik(b, p):
    return tuple(int(b[k] or p[k]) for k in ("ayet_bas", "ayet_son"))


def belge_yolu(t, i):
    """Tanık zincirinde başvurulan bütün eserler. Geçersiz döngüde de sonlanır."""
    yol = []
    while i in t and i not in yol:
        yol.append(i)
        i = t[i]["kok"]
    if i.startswith("R-"):
        yol.append(i)
    return yol


def ayni_hedef(b):
    return b["olay_id"] or b["kosul_id"] or (b["muhatap"] if b["duzey"] == "muhatap" else "")


class Atlas:
    def __init__(self, veri):
        self.v = veri
        self.d = TanikDizini(veri)
        self.t = self.d.t
        self.p = veri.sozluk("pasajlar")
        self.b = veri.sozluk("baglar")
        self.tr = veri.sozluk("tarihler")
        self.kaynak = veri.sozluk("kaynaklar")
        self.yol = {i: belge_yolu(self.t, i) for i in self.t}
        self.eser = {i: {self.t[j]["kaynak_id"] for j in yol if j in self.t} for i, yol in self.yol.items()}
        self.s = Sirala(veri)

    def etki(self, b):
        """Tek eseri ve ona dayanan aktarımları birlikte çıkar, kümeleri yeniden kur."""
        ids = set(parcala(b["taniklar"]))
        gr = self.d.kumeler(ids)
        eksik = sorted(ids - self.d.gecerli)
        say = {}
        for k in sorted({k for i in ids for k in self.eser[i]}):
            kalan = [i for i in ids if k not in self.eser[i]]
            say[k] = len(self.d.kumeler(kalan))
        kritik = [k for k, n in say.items() if n < 2] if (
            b["dayanak"] == "mufessir" and b["guven"] == "orta"
            and b["sonuc"] == "ayakta" and len(gr) >= 2) else []
        return gr, eksik, say, kritik

    def ortak(self):
        gruplar = defaultdict(list)
        for b in self.b.values():
            p = self.p[b["pasaj_id"]]
            hedef = ayni_hedef(b)
            if hedef:
                gruplar[int(p["sure_no"]), b["duzey"], hedef].append(b)
        for (s, tur, hedef), grup in sorted(gruplar.items()):
            for a,b in itertools.combinations(sorted(grup,key=lambda r:r["bag_id"]),2):
                pa, pb = (self.p[r["pasaj_id"]] for r in (a,b))
                if pa["peygamber"] == pb["peygamber"]:
                    continue
                x,y = aralik(a, pa)
                z,w = aralik(b, pb)
                if max(x,z) <= min(y,w):
                    fark = [k for k in ("sonuc","guven") if a[k] != b[k]]
                    yield s, max(x,z), min(y,w), tur, hedef, a["bag_id"], b["bag_id"], "+".join(fark)

    def kok_adaylari(self):
        dizin = defaultdict(list)
        for i, t in self.t.items():
            if i in self.d.gecerli and t["pasaj_id"] and t["soz_kimin"] in ("yazarin-kendi-sozu","rivayet"):
                dizin[t["pasaj_id"][:3]].append((i, duz(t["asil_metin"])))
        for i in sorted(set(self.t) - self.d.gecerli):
            t = self.t[i]
            x = duz(t["asil_metin"])
            if len(x) >= 24 and t["pasaj_id"]:
                for j, y in dizin[t["pasaj_id"][:3]]:
                    if x in y:
                        yield i, j, t["kaynak_id"], self.t[j]["kaynak_id"]

    def yer(self, ifade):
        m = re.fullmatch(r"(\d+):(\d+)(?:-(\d+))?", ifade)
        if not m:
            if ifade.isdigit() or ifade in self.p:
                return coz(ifade)
            raise ValueError("Sure, sure:ayet, sure:ilk-son veya geçerli pasaj kimliği girin.")
        s,x,y = int(m[1]), int(m[2]), int(m[3] or m[2])
        sure = self.v.sozluk("sureler").get(str(s))
        if not sure or not 1 <= x <= y <= int(sure["ayet_sayisi"]):
            raise ValueError("Geçersiz ayet aralığı.")
        return s,x,y

    def sira(self, ilk, son):
        a, b = self.yer(ilk), self.yer(son)
        if a[0] == b[0]:
            raise ValueError("Aynı sure içinden önce-sonra hükmü çıkarılmıyor.")
        return oylama(self.s.soy_konumlari(*a), self.s.soy_konumlari(*b))

    def ciftler(self):
        # Her peygamberde yalnız farklı surelerden pasajlar karşılaştırılır.
        oy = {i:self.s.soy_konumlari(int(p["sure_no"]),int(p["ayet_bas"]),int(p["ayet_son"]))
              for i,p in self.p.items()}
        adlar = defaultdict(list)
        for i,p in sorted(self.p.items()):
            adlar[p["peygamber"]].append(i)
        for ad, liste in sorted(adlar.items()):
            for i,j in itertools.combinations(liste,2):
                if self.p[i]["sure_no"] == self.p[j]["sure_no"]:
                    continue
                sonuc, oylar, degisen = oylama(oy[i],oy[j])
                yield ad,i,j,sonuc,oylar,degisen

    def dosya(self, i):
        b = self.b[i]
        p = self.p[b["pasaj_id"]]
        bas, son = aralik(b,p)
        ad = self.v.sozluk("peygamberler")[p["peygamber"]]["ad"]
        sure = self.v.sozluk("sureler")[p["sure_no"]]["ad"]
        ayet = str(bas) if bas == son else f"{bas}–{son}"
        print(f"# {ad} · {sure} {ayet} · {i}\n")
        print(b["iddia"],"\n")
        terim = {"dusuk":"düşük", "yuksek":"yüksek", "mufessir":"müfessir", "ayette-acik":"ayette açık",
                 "gosterilemedi":"gösterilemedi", "curudu":"çürüdü", "sinanmadi":"sınanmadı"}
        print("**Hüküm**", " · ".join(terim.get(b[k], b[k]) for k in ("sonuc","guven","dayanak")), "\n")
        print(b["gerekce"],"\n")
        for ad,k in [("Rakip açıklama","rakip_aciklama"),("Yanlışlama koşulu","yanlis_olur")]:
            if b[k]:
                print(f"**{ad}**",b[k],"\n")
        if b["tarih_id"]:
            t = self.tr[b["tarih_id"]]
            print("**Tarih**",t["tarih_id"],t["en_erken"]+"–"+t["en_gec"],"·",t["guven"],"·",t["dayanak_turu"],"\n")
            print(t["gerekce"],"\n")
            for r in self.tr.values():
                if r["birim_id"] == t["birim_id"] and r["tarih_id"] != t["tarih_id"]:
                    print("Diğer tarihlendirme",r["tarih_id"],r["en_erken"],r["en_gec"],r["gerekce"],"\n")
        else:
            print("Bu muhatap bağında tarih bir kanıt olarak kullanılmıyor.\n")
        for baslik,alan in [("Dayanaklar","taniklar"),("Karşı görüşler","karsi_taniklar")]:
            print("##",baslik,"\n")
            ids = parcala(b[alan])
            if not ids:
                print("Bu alana kayıt bağlanmamış.\n")
            for j in ids:
                t = self.t[j]
                k = self.kaynak[t["kaynak_id"]]
                print("-", " → ".join(self.yol[j]),"·",k["yazar"],"·",k["ad"],"·",t["yer"],"·",t["okuma"])
                print(" ",t["turkce"])
                if t["not"]:
                    print(" ",t["not"])
                r = self.d.r.get(self.d.kok[j])
                if r:
                    print(" ",r["sihhat"],r["hukmu_veren"],"·",r["kalip"],"·",r["siyak_uyumu"])
                if j not in self.d.gecerli:
                    print("  Kök doğrulanmadı. Bağımsız kümeye girmedi.")
            print()
        gr, eksik, say, kritik = self.etki(b)
        print("## Kaynak duyarlılığı\n")
        print("Destek kümeleri", " / ".join(", ".join(sorted(g)) for g in gr) or "yok","\n")
        for k, n in say.items():
            print("-",k,"çıkarılırsa",n,"küme kalır.", "İki küme eşiği kaybolur." if k in kritik else "")
        print("\nBu deney ayetin açık ifadesini veya rivayetin sıhhatini puanlamaz.\n")

    def rapor(self):
        sonuc = list(self.ortak())
        fark = [r for r in sonuc if r[-1]]
        dagilim = Counter()
        kritik = Counter()
        belirsiz = set()
        for b in self.b.values():
            gr, eksik, say, gereken = self.etki(b)
            if b["sonuc"] != "ayakta":
                continue
            belirsiz.update(eksik)
            if b["dayanak"] == "mufessir" and b["guven"] == "orta":
                dagilim[len(gr)] += 1
                kritik.update(gereken)
        c = Counter()
        for ad, i,j,sonuc_s,oy,degisen in self.ciftler():
            c["toplam"] += 1
            if sonuc_s in ("ilk önce","ikinci önce"):
                c["oybirliği"] += 1
                if not degisen:
                    c["korunan"] += 1
            elif sonuc_s == "tartışmalı":
                c["tartışmalı"] += 1
                if any(v in ("ilk önce","ikinci önce") for v in degisen.values()):
                    c["itiraz"] += 1
            else:
                c["yetersiz"] += 1
        print("# Araştırma denetimi\n")
        print(f"{len(self.p)} bölüm · {len(self.b)} bağ · {len(self.t)} tanık · {len(self.d.r)} rivayet\n")
        print("## Hangi bağlar tek bir esere duyarlı?\n")
        print(f"Ayakta ve orta güvenli {sum(dagilim.values())} müfessir bağından {dagilim[2]} tanesinde tam iki bağımsız küme bulunuyor.")
        print(f"{sum(bool(self.etki(b)[3]) for b in self.b.values())} bağ en az bir eser çıkarılınca iki küme eşiğini kaybediyor. Bu bir yeniden okuma önceliğidir.\n")
        print("| Dışarıda bırakılan eser | Eşiğin altında kalan bağ |\n|---|---:|")
        for k,n in sorted(kritik.items(),key=lambda x:(-x[1],x[0]))[:10]:
            print(f"| {self.kaynak[k]['ad']} | {n} |")
        print("\nBir bağ birden fazla satırda yer alabilir. Eserin sayısı, doğruluğuna veya üstünlüğüne ilişkin bir ölçü vermez.\n")
        print(f"Kökü çözülmemiş {len(set(self.t)-self.d.gecerli)} tanık var. Bunların {len(belirsiz)} tanesi ayakta kalan bağların destek listelerinde geçiyor. Bağımsız küme sayısına katılmadılar.\n")
        print("## Aynı ayet ve hedef, farklı değerlendirme\n")
        print(f"Farklı peygamberler altında ayet aralığı örtüşen ve hedefi aynı olan {len(sonuc)} bağ çifti karşılaştırıldı. {len(fark)} çiftte güven veya sonuç farklı. Birden çok çift aynı yere ait olabilir. Ayrı iddialar meşru biçimde farklı sonuçlanabilir.\n")
        print("| Yer | Hedef | İki kayıt | Fark |\n|---|---|---|---|")
        for s,x,y,t,h,i,j,f in sorted(fark,key=lambda r:("sonuc" not in r[-1],r))[:12]:
            yer = f"{s}:{x}" if x == y else f"{s}:{x}–{y}"
            print(f"| {yer} | {HEDEF.get(h,h)} | {i}, {j} | {f.replace('guven','güven').replace('sonuc','sonuç')} |")
        print("\n## Öncelik sırası ne kadar dayanıklı?\n")
        print(f"Aynı peygamberin farklı surelerdeki {c['toplam']} pasaj çifti karşılaştırıldı. {c['oybirliği']} çiftte en az iki soy aynı yönde ve karşı oy yok. Bunların {c['korunan']} tanesinde hangi tek soy çıkarılırsa çıkarılsın bu koşul korunuyor.\n")
        print(f"{c['tartışmalı']} çiftte karşı oy var. {c['itiraz']} tanesinde tek bir soy dışarıda bırakıldığında uyuşmazlık ortadan kalkıyor ve en az iki oy kalıyor. {c['yetersiz']} çiftte oy yetersiz. Eşit sıralar çekimser, mushaf tertipleri ve kıssa içeriğini doğrudan kullanan listeler kapsam dışı.\n")
        print("Pasaj çiftleri bağımsız örnekler değildir. Sayılar, kayıtlı soy tanımları altında bir duyarlılık incelemesidir. İniş yılı veya olay bağı üretmez.\n")
        print("Tüm listeler için [kullanım ve yöntem](../sistem/yontem/inceleme.md).")


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    sub=ap.add_subparsers(dest="komut",required=True)
    for n in ("rapor","etki","ortak","aday","ciftler","koksuz"):
        sub.add_parser(n)
    sub.add_parser("bag").add_argument("kimlik")
    sub.add_parser("ayet").add_argument("yer")
    sub.add_parser("sira").add_argument("yer",nargs=2)
    a=ap.parse_args()
    v=Veri()
    hatalar=[x for x in denetle(v) if x[0]=="hata"]
    if hatalar:
        ap.error(f"Önce sistem.py denetle çalıştırın. {len(hatalar)} hata var.")
    atlas=Atlas(v)
    out=csv.writer(sys.stdout,lineterminator="\n")
    if a.komut=="rapor":
        atlas.rapor()
    elif a.komut=="bag":
        if a.kimlik not in atlas.b:
            ap.error("Bağ bulunamadı.")
        atlas.dosya(a.kimlik)
    elif a.komut=="ortak":
        out.writerow(["sure","ilk","son","duzey","hedef","bag_a","bag_b","fark"])
        out.writerows(r for r in atlas.ortak() if r[-1])
    elif a.komut=="etki":
        out.writerow(["bag","kumeler","koku_belirsiz","esere_gore_kalan_kume","kritik_eserler"])
        for i,b in sorted(atlas.b.items()):
            gr,es,say,kr=atlas.etki(b)
            out.writerow([i,len(gr),";".join(es),";".join(f"{k}={v}" for k,v in say.items()),";".join(kr)])
    elif a.komut=="aday":
        out.writerow(["tanik","olasi_kok","kaynak","olasi_asil_eser"])
        out.writerows(atlas.kok_adaylari())
    elif a.komut=="koksuz":
        out.writerow(["tanik","pasaj","kaynak","yer","destek","karsi"])
        for i in sorted(set(atlas.t)-atlas.d.gecerli):
            t=atlas.t[i]
            out.writerow([i,t["pasaj_id"],t["kaynak_id"],t["yer"]]+
                         [";".join(b["bag_id"] for b in atlas.b.values() if i in parcala(b[k]))
                          for k in ("taniklar","karsi_taniklar")])
    elif a.komut=="ciftler":
        out.writerow(["peygamber","ilk","ikinci","karar","oylar","soy_cikarilirsa_degisim"])
        for ad,i,j,s,o,d in atlas.ciftler():
            out.writerow([ad,i,j,s,";".join(f"{k}={v}" for k,v in o.items()),";".join(f"{k}={v}" for k,v in d.items())])
    elif a.komut=="sira":
        try:
            kar,o,d=atlas.sira(*a.yer)
        except ValueError as e:
            ap.error(str(e))
        print("Karar",kar)
        for k,v in o.items():
            print(k, {1:a.yer[0],-1:a.yer[1],0:"eşit"}[v], "· çıkarılınca",d.get(k,kar))
    elif a.komut=="ayet":
        try:
            s,x,y=atlas.yer(a.yer)
        except ValueError as e:
            ap.error(str(e))
        if not x:
            ap.error("Sure ve ayet girin. Örnek 66:11")
        for i,b in sorted(atlas.b.items()):
            p=atlas.p[b["pasaj_id"]]
            u,w=aralik(b,p)
            if int(p["sure_no"])==s and u<=y and x<=w:
                print(i,b["duzey"],b["guven"],b["sonuc"],"·",b["iddia"])

if __name__=="__main__":
    main()
