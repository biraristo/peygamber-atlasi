#!/usr/bin/env python3
"""Vahiy zaman çizgisi: veri denetim ve kurulum aracı.

Kullanım (sistem klasöründe):
  python3 araclar/sistem.py denetle            bütün veriyi kurallara göre denetler
  python3 araclar/sistem.py denetle pasajlar   yalnız bir tabloyu denetler
  python3 araclar/sistem.py durum              ne kadar dolduruldu, ne eksik
  python3 araclar/sistem.py tanik-say          her pasajda bağımsız tanık sayısı
  python3 araclar/sistem.py belge              sema.json'dan okunur belge üretir
  python3 araclar/sistem.py kur                bütün tabloları tek SQLite dosyasında toplar

Yalnız Python'un kendi kütüphanesini kullanır.
"""
import csv
import datetime
import json
import re
import sqlite3
import tempfile
from contextlib import closing
import sys
from collections import Counter, defaultdict
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent
VERI = KOK / "veri"
SEMA = json.loads((KOK / "sema" / "sema.json").read_text(encoding="utf-8"))
TABLOLAR = {t["tablo"]: t for t in SEMA["tablolar"]}

KISA_AD = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
PASAJ_ID = re.compile(r"^(\d{3})-(\d{3})-(\d{3})-([a-z0-9-]+)$")
GUVEN_SIRASI = {"bilinmiyor": 0, "dusuk": 1, "orta": 2, "yuksek": 3}
KURAN_BASLANGICI = 610  # ilk vahyin yaklaşık yılı


class Veri:
    """Tabloları yükler. Satır sözlüklerine nereden geldiği '_yer' ile eklenir."""

    def __init__(self, klasor=VERI):
        self.klasor = Path(klasor)
        self.tablolar = {}
        self.sorunlar = []
        for ad in TABLOLAR:
            self.tablolar[ad] = self._oku(ad)
        self._bilinmeyen_dosyalar()

    def _oku(self, ad):
        beklenen = [s["ad"] for s in TABLOLAR[ad]["sutunlar"]]
        satirlar = []
        for yol in sorted(self.klasor.glob(f"{ad}.*csv")):
            with yol.open(encoding="utf-8-sig", newline="") as f:
                okuyucu = csv.DictReader(f)
                sutunlar = okuyucu.fieldnames or []
                zorunlu = {s["ad"] for s in TABLOLAR[ad]["sutunlar"] if s["zorunlu"]}
                for eksik in [s for s in beklenen if s not in sutunlar]:
                    self.sorunlar.append(("hata" if eksik in zorunlu else "uyari", yol.name, f"'{eksik}' sütunu yok"))
                for fazla in [s for s in sutunlar if s not in beklenen]:
                    self.sorunlar.append(("uyari", yol.name, f"şemada olmayan sütun: '{fazla}'"))
                for satir in okuyucu:
                    if None in satir:
                        self.sorunlar.append(("hata", f"{yol.name}:{okuyucu.line_num}", "satırda fazladan değer var; virgüllü metin tırnak içine alınmalı"))
                    temiz = {s: (satir.get(s) or "").strip() for s in beklenen}
                    temiz["_yer"] = f"{yol.name}:{okuyucu.line_num}"
                    satirlar.append(temiz)
        return satirlar

    def _bilinmeyen_dosyalar(self):
        for yol in sorted(self.klasor.glob("*.csv")):
            if yol.name.split(".")[0] not in TABLOLAR:
                self.sorunlar.append(("uyari", yol.name, "adı hiçbir tabloyla eşleşmiyor, okunmadı"))

    def __getitem__(self, ad):
        return self.tablolar[ad]

    def sozluk(self, ad):
        anahtar = TABLOLAR[ad]["anahtar"]
        return {tuple(s[a] for a in anahtar) if len(anahtar) > 1 else s[anahtar[0]]: s for s in self[ad]}


def parcala(deger):
    return [p.strip() for p in deger.split(";") if p.strip()]


def sayi(deger):
    try:
        return float(deger)
    except ValueError:
        return None


# --- Şema denetimi -----------------------------------------------------------

def sutun_denetle(satir, sutun):
    ad, tip, deger = sutun["ad"], sutun["tip"], satir[sutun["ad"]]
    if not deger:
        return [f"'{ad}' boş bırakılamaz"] if sutun["zorunlu"] else []
    sonuc = []
    if tip == "tamsayi":
        if not re.fullmatch(r"-?\d+", deger):
            return [f"'{ad}' tam sayı olmalı: {deger}"]
        if "en_az" in sutun and int(deger) < sutun["en_az"] or "en_cok" in sutun and int(deger) > sutun["en_cok"]:
            sonuc.append(f"'{ad}' {sutun['en_az']}-{sutun['en_cok']} arasında olmalı: {deger}")
    elif tip == "ondalik" and sayi(deger) is None:
        sonuc.append(f"'{ad}' sayı olmalı: {deger}")
    elif tip == "secim" and deger not in sutun["secenekler"]:
        sonuc.append(f"'{ad}' şunlardan biri olmalı ({', '.join(sutun['secenekler'])}): {deger}")
    elif tip == "kisa_ad" and not KISA_AD.match(deger):
        sonuc.append(f"'{ad}' küçük harf, Türkçe karaktersiz ve tireli olmalı: {deger}")
    elif tip == "kisa_ad_listesi":
        sonuc += [f"'{ad}' içinde hatalı kısa ad: {p}" for p in parcala(deger) if not KISA_AD.match(p)]
    elif tip == "pasaj_id" and not PASAJ_ID.match(deger):
        sonuc.append(f"'{ad}' 068-048-050-yunus biçiminde olmalı: {deger}")
    elif tip == "tarih":
        try:
            datetime.date.fromisoformat(deger)
        except ValueError:
            sonuc.append(f"'{ad}' YYYY-AA-GG biçiminde olmalı: {deger}")
    if "desen" in sutun and not re.match(sutun["desen"], deger):
        sonuc.append(f"'{ad}' kimlik biçimine uymuyor: {deger}")
    return sonuc


def sema_denetle(veri, tablo):
    sema = TABLOLAR[tablo]
    gorulen = {}
    for satir in veri[tablo]:
        for sutun in sema["sutunlar"]:
            for ileti in sutun_denetle(satir, sutun):
                yield "hata", satir["_yer"], ileti
            if "baglanti" in sutun and satir[sutun["ad"]]:
                hedef_tablo, hedef_sutun = sutun["baglanti"].split(".")
                bilinen = {s[hedef_sutun] for s in veri[hedef_tablo]}
                liste = sutun["tip"].endswith("listesi")
                for parca in parcala(satir[sutun["ad"]]) if liste else [satir[sutun["ad"]]]:
                    if parca not in bilinen:
                        yield "hata", satir["_yer"], f"'{sutun['ad']}' {hedef_tablo} tablosunda yok: {parca}"
        kimlik = tuple(satir[a] for a in sema["anahtar"])
        if kimlik in gorulen:
            yield "hata", satir["_yer"], f"aynı kayıt iki kez var: {' / '.join(kimlik)} (ilki {gorulen[kimlik]})"
        gorulen.setdefault(kimlik, satir["_yer"])


# --- Tanıkların kökü ----------------------------------------------------------

def kok_bul(veri):
    """Her tanığı en eski sahibine götürür: bir rivayet ya da sözü kendisi söyleyen bir tanık."""
    taniklar = veri.sozluk("taniklar")
    kokler, donguler = {}, []
    for kimlik in taniklar:
        yol, simdiki = [], kimlik
        while True:
            if simdiki in yol:
                donguler.append(kimlik)
                break
            yol.append(simdiki)
            kok = taniklar[simdiki]["kok"]
            if kok == "kendi" or kok not in taniklar:
                if kok != "kendi":
                    simdiki = kok
                break
            simdiki = kok
        kokler[kimlik] = simdiki
    return kokler, donguler


def derleme_hukmu(t):
    # 3.4 kaynak taraması: sistem/ayetler/nispet.csv ve devam/nispet-34.md.
    # Eski fişi değiştirmeden derleme alıntısını ayrı bir yazar oyu sayma.
    # Gerçek köke bağlanmış bir aktarım, çözülmüş kökü üzerinden değerlendirilir.
    return t["kaynak_id"] == "mevsuat-mesur"


class TanikDizini:
    """Bir veri anında kökleri bir kez çöz. Veri değişirse dizini yeniden oluştur."""

    def __init__(self, veri):
        self.t = veri.sozluk("taniklar")
        self.kok, self.dongu = kok_bul(veri)
        self.r = veri.sozluk("rivayetler")
        self.bagli = {frozenset((b["alan_id"], b["veren_id"])) for b in veri["kaynak_baglari"]
                      if b["derece"] in ("metin-aktarimi", "surekli-basvuru", "gorus-takibi")}
        self.gecerli = {i for i, k in self.kok.items() if i not in self.dongu and
                        (k in self.r or (k in self.t and self.t[k]["soz_kimin"] == "yazarin-kendi-sozu"
                                        and self.t[k]["kok"] == "kendi"
                                        and not derleme_hukmu(self.t[k])))}

    def ayni(self, a, b):
        x, y = self.kok[a], self.kok[b]
        if x == y:
            return True
        if x in self.r or y in self.r:
            return False
        # Aktaranın değil asıl söz sahibinin eseri ve yönü karşılaştırılır.
        kaynaklar = frozenset((self.t[x]["kaynak_id"], self.t[y]["kaynak_id"]))
        return (self.t[x]["yon"] == self.t[y]["yon"] and
                (len(kaynaklar) == 1 or kaynaklar in self.bagli))

    def kumeler(self, idler):
        gruplar = []
        for i in sorted(self.gecerli.intersection(idler)):
            uyan = [g for g in gruplar if any(self.ayni(i, j) for j in g)]
            gruplar = [g for g in gruplar if g not in uyan] + [{i}.union(*uyan)]
        return sorted(gruplar, key=min)


def bagimsiz_kumeler(veri, tanik_idleri):
    return TanikDizini(veri).kumeler(tanik_idleri)


# --- Yöntem kuralları ---------------------------------------------------------

def kural_kaynaklar(veri):
    for s in veri["kaynaklar"]:
        if s["erisim"] in ("yalniz-ozet", "ikinci-elden", "ulasilamadi") and s["okuma"] == "tamami":
            yield "hata", s["_yer"], f"erişim '{s['erisim']}' iken okuma 'tamami' olamaz"
        if s["erisim"] == "ulasilamadi" and s["okuma"] != "okunmadi":
            yield "hata", s["_yer"], "ulaşılamayan eser okunmuş gösterilemez"


def kural_siralamalar(veri):
    soylar = {s["siralama_id"]: s["soy"] for s in veri["siralamalar"]}
    for s in veri["siralamalar"]:
        for ata in parcala(s["turedigi"]):
            if ata == s["siralama_id"]:
                yield "hata", s["_yer"], "sıralama kendisinden türemiş olamaz"
            elif ata in soylar and soylar[ata] != s["soy"]:
                yield "uyari", s["_yer"], f"'{ata}' listesinden türüyor ama soyu farklı ({s['soy']} / {soylar[ata]}); gerekçe yazılmalı"
    dolu = defaultdict(set)
    for s in veri["sira_degerleri"]:
        dolu[s["siralama_id"]].add(s["sure_no"])
    for s in veri["siralamalar"]:
        eksik = 114 - len(dolu[s["siralama_id"]])
        if eksik and not s["eksik_sureler"]:
            yield "uyari", s["_yer"], f"{eksik} surenin sırası yok, 'eksik_sureler' boş"


def aralik_denetle(s, sureler):
    if not (s["ayet_bas"].isdigit() and s["ayet_son"].isdigit()):
        return
    bas, son = int(s["ayet_bas"]), int(s["ayet_son"])
    if bas > son:
        yield f"başlangıç ayeti bitişten büyük: {bas}-{son}"
    sure = sureler.get(s["sure_no"])
    if sure and (bas < 1 or son > int(sure["ayet_sayisi"])):
        yield f"{sure['ad']} suresi {sure['ayet_sayisi']} ayet, yazılan {bas}-{son}"


def kural_pasajlar(veri):
    sureler = veri.sozluk("sureler")
    birimler = veri.sozluk("nuzul_birimleri")
    for s in veri["pasajlar"]:
        for ileti in aralik_denetle(s, sureler):
            yield "hata", s["_yer"], ileti
        m = PASAJ_ID.match(s["pasaj_id"])
        if m:
            kimlikten = [str(int(m[1])), str(int(m[2])), str(int(m[3])), m[4]]
            if kimlikten != [s["sure_no"], s["ayet_bas"], s["ayet_son"], s["peygamber"]]:
                yield "hata", s["_yer"], f"pasaj_id ile sütunlar farklı: {s['pasaj_id']}"
        b = birimler.get(s["birim_id"])
        if b and b["sure_no"] != s["sure_no"]:
            yield "hata", s["_yer"], f"birim başka surenin: {s['birim_id']}"
        elif b and s["ayet_bas"].isdigit() and s["ayet_son"].isdigit() and not (
                int(b["ayet_bas"]) <= int(s["ayet_bas"]) and int(s["ayet_son"]) <= int(b["ayet_son"])):
            yield "uyari", s["_yer"], f"pasaj {s['birim_id']} biriminin dışına taşıyor; iki birime ayrılması gerekebilir"


def kural_ad_gecisleri(veri):
    sureler = veri.sozluk("sureler")
    pasajlar = veri.sozluk("pasajlar")
    for s in veri["ad_gecisleri"]:
        sure = sureler.get(s["sure_no"])
        if sure and s["ayet"].isdigit() and not 1 <= int(s["ayet"]) <= int(sure["ayet_sayisi"]):
            yield "hata", s["_yer"], f"{sure['ad']} suresinde {s['ayet']}. ayet yok"
        p = pasajlar.get(s["pasaj_id"])
        if p and s["ayet"].isdigit():
            if p["sure_no"] != s["sure_no"] or not int(p["ayet_bas"]) <= int(s["ayet"]) <= int(p["ayet_son"]):
                yield "hata", s["_yer"], f"ad bu pasajın içinde değil: {s['pasaj_id']}"
            elif p["peygamber"] != s["peygamber"]:
                yield "hata", s["_yer"], f"pasaj başka peygamberin: {s['pasaj_id']}"
        elif not s["pasaj_id"] and s["kullanim"] not in ("soy-ifadesi", "kavim-adi", ""):
            yield "uyari", s["_yer"], "ad geçişi hiçbir pasaja bağlı değil"


def kural_nuzul_birimleri(veri):
    sureler = veri.sozluk("sureler")
    sureye_gore = defaultdict(list)
    for s in veri["nuzul_birimleri"]:
        for ileti in aralik_denetle(s, sureler):
            yield "hata", s["_yer"], ileti
        sureye_gore[s["sure_no"]].append(s)
        if s["bolunme"] != "butun-sure" and not s["dayanak"]:
            yield "hata", s["_yer"], "bölünmenin dayanağı yazılmalı"
    for sure_no, birimler in sureye_gore.items():
        kapsanan = Counter()
        for b in birimler:
            if b["ayet_bas"].isdigit() and b["ayet_son"].isdigit() and not (len(birimler) > 1 and b["bolunme"] == "butun-sure"):
                kapsanan.update(range(int(b["ayet_bas"]), int(b["ayet_son"]) + 1))
        sure = sureler.get(sure_no)
        if not sure or not kapsanan:
            continue
        eksik = [a for a in range(1, int(sure["ayet_sayisi"]) + 1) if a not in kapsanan]
        cift = [a for a, n in kapsanan.items() if n > 1]
        if eksik:
            yield "uyari", birimler[0]["_yer"], f"{sure['ad']}: birime girmeyen ayetler var ({eksik[0]} ve sonrası, toplam {len(eksik)})"
        if cift:
            yield "uyari", birimler[0]["_yer"], f"{sure['ad']}: {len(cift)} ayet birden çok birimde"


def kural_rivayetler(veri):
    for s in veri["rivayetler"]:
        if s["sihhat"] not in ("", "hukum-bulunamadi") and not s["hukmu_veren"]:
            yield "hata", s["_yer"], "sıhhat hükmü yazılmış ama hükmü veren yok"
        if s["tabaka"] == "olayin-tanigi-sahabi" and s["isnad"] in ("kesik", "zincirsiz"):
            yield "uyari", s["_yer"], "zincir kesik; söz sahabiye güvenle bağlanamaz"


def kural_taniklar(veri):
    rivayetler = veri.sozluk("rivayetler")
    taniklar = veri.sozluk("taniklar")
    for s in veri["taniklar"]:
        if not s["pasaj_id"] and not s["birim_id"]:
            yield "hata", s["_yer"], "pasaj_id ya da birim_id'den biri dolu olmalı"
        kok = s["kok"]
        if kok and kok != "kendi" and kok not in rivayetler and kok not in taniklar:
            yield "hata", s["_yer"], f"kök bulunamadı: {kok}"
        if s["soz_kimin"] == "rivayet" and kok not in rivayetler:
            yield "hata", s["_yer"], "rivayetin kökü bir rivayet_id olmalı"
        if s["soz_kimin"] == "yazarin-kendi-sozu" and kok not in ("kendi", ""):
            yield "hata", s["_yer"], "yazarın kendi sözünün kökü 'kendi' olmalı"
        if s["soz_kimin"] in ("adiyla-aktarim", "adsiz-aktarim") and kok == "kendi":
            yield "uyari", s["_yer"], "aktarılan sözün kökü henüz kaydedilmemiş; bağımsız sayılmaz"
    for kimlik in kok_bul(veri)[1]:
        yield "hata", taniklar[kimlik]["_yer"], "kök zinciri kendi üstüne dönüyor"


TARIH_TAVANI = {"ayette-anilan-olay": "yuksek", "sebep-rivayeti": "yuksek", "tarih-rivayeti": "yuksek", "okunma-rivayeti": "yuksek",
                "cipa-yayilimi": "orta", "siralama-uzlasisi": "orta", "uslup-olcumu": "orta",
                "yalniz-tek-liste": "dusuk", "icerik": "dusuk"}


def tavan_asimi(yazilan, tavan):
    return GUVEN_SIRASI.get(yazilan, 0) > GUVEN_SIRASI[tavan]


RIVAYET_KALIBI = {"sebep-rivayeti": "olay-uzerine-indi", "tarih-rivayeti": "tarih-bildirir", "okunma-rivayeti": "olayda-okundu"}


def saglam_rivayet_var(veri, tanik_idleri, kalip="olay-uzerine-indi"):
    kokler, _ = kok_bul(veri)
    rivayetler = veri.sozluk("rivayetler")
    return any(r and r["sihhat"] in ("sahih", "hasen") and r["kalip"] == kalip
               and r["siyak_uyumu"] == "uyumlu" and r["tarih_celiskisi"] == "yok"
               for r in (rivayetler.get(kokler.get(t)) for t in tanik_idleri))


def kelime_tanigi(veri, idler):
    taniklar = veri.sozluk("taniklar")
    return [i for i in idler if i in taniklar and taniklar[i]["okuma"] == "yalniz-kelime"]


def kural_tarihler(veri):
    esas = Counter(s["birim_id"] for s in veri["tarihler"] if s["durum"] == "esas")
    kullanan_soylar = {s["soy"] for s in veri["siralamalar"] if s["tur"] != "mushaf-tertibi"}
    for s in veri["tarihler"]:
        bas, son = sayi(s["en_erken"]), sayi(s["en_gec"])
        if bas is not None and son is not None:
            if bas > son:
                yield "hata", s["_yer"], "aralığın başı sonundan büyük"
            if bas < 609 or son > 633:
                yield "hata", s["_yer"], "tarih 610-632 aralığının dışında"
        if esas[s["birim_id"]] > 1:
            yield "hata", s["_yer"], f"{s['birim_id']} için birden çok esas tarih var"
        tavan = TARIH_TAVANI.get(s["dayanak_turu"], "yuksek")
        if s["kissa_icerigi_kullanildi"] in ("evet", "bilinmiyor") and tavan != "dusuk":
            tavan = "dusuk" if s["kissa_icerigi_kullanildi"] == "evet" else "orta"
        idler = parcala(s["taniklar"])
        kalip = RIVAYET_KALIBI.get(s["dayanak_turu"])
        if kalip and not saglam_rivayet_var(veri, idler, kalip):
            tavan = min(tavan, "orta", key=GUVEN_SIRASI.get)
        if s["dayanak_turu"] == "okunma-rivayeti" and bas is not None and bas > 610:
            yield "hata", s["_yer"], "okunma rivayeti alt sınır vermez; en erken 610 yazılmalı"
        if tavan_asimi(s["guven"], tavan):
            yield "hata", s["_yer"], f"bu dayanakla tarih güveni en çok '{tavan}' olabilir, yazılan '{s['guven']}'"
        destek, karsi = set(parcala(s["destekleyen_soylar"])), set(parcala(s["karsi_soylar"]))
        for soy in (destek | karsi) - kullanan_soylar:
            yield "hata", s["_yer"], f"tanımsız soy ya da tarih kanıtı olmayan mushaf tertibi: {soy}"
        if destek & karsi:
            yield "hata", s["_yer"], f"aynı soy hem destekliyor hem karşı: {', '.join(sorted(destek & karsi))}"
        if s["dayanak_turu"] in ("siralama-uzlasisi", "cipa-yayilimi") and len(destek) < 2:
            yield "hata", s["_yer"], "uzlaşı için en az iki ayrı soy gerekir"
        for i in kelime_tanigi(veri, idler):
            yield "hata", s["_yer"], f"yalnız kelime aramasıyla bulunan tanık kanıt olamaz: {i}"


DAYANAK_TAVANI = {"ayette-acik": "yuksek", "rivayet": "yuksek", "mufessir": "orta", "yorum": "dusuk"}
TUTMAYAN = ("gosterilemedi", "curudu")


def bag_tavani(veri, s, dizin=None):
    """Bir bağa verilebilecek en yüksek güveni ve nedenini döndürür."""
    tavan, neden = DAYANAK_TAVANI.get(s["dayanak"], "yuksek"), f"dayanak '{s['dayanak']}'"
    if s["dayanak"] == "rivayet" and not saglam_rivayet_var(veri, parcala(s["taniklar"])):
        tavan, neden = "orta", "sahih ya da hasen ve açık kalıplı rivayet yok"
    if s["dayanak"] == "mufessir" and len((dizin or TanikDizini(veri)).kumeler(parcala(s["taniklar"]))) < 2:
        tavan, neden = "dusuk", "müfessir dayanağında en çok tek bağımsız küme var"
    if s["dayanak"] in ("rivayet", "mufessir") and tavan == "yuksek":
        okumalar = {t["okuma"] for t in veri["taniklar"] if t["tanik_id"] in parcala(s["taniklar"])}
        if "bolum-okundu" not in okumalar:
            tavan, neden = "orta", "hiçbir tanığın bölümü baştan sona okunmadı"
    if s["sonuc"] in TUTMAYAN:
        tavan, neden = "dusuk", f"sonuç '{s['sonuc']}'"
    if s["duzey"] in ("donem", "olay"):
        t = veri.sozluk("tarihler").get(s["tarih_id"])
        if t and GUVEN_SIRASI.get(t["guven"], 0) < GUVEN_SIRASI[tavan]:
            tavan, neden = t["guven"], "tarih güveni"
    if s["sonuc"] == "sinanmadi" and GUVEN_SIRASI[tavan] > GUVEN_SIRASI["dusuk"] and s["duzey"] != "muhatap":
        tavan, neden = "dusuk", "bağ henüz sınanmadı"
    return tavan, neden


def kural_baglar(veri):
    dizin = TanikDizini(veri)
    tarihler = veri.sozluk("tarihler")
    kosullar = veri.sozluk("kosullar")
    olaylar = veri.sozluk("siyer_olaylari")
    pasajlar = veri.sozluk("pasajlar")
    for s in veri["baglar"]:
        yer, duzey = s["_yer"], s["duzey"]
        idler = parcala(s["taniklar"])
        if (duzey == "bag-bulunamadi") != (s["sonuc"] == "bag-bulunamadi"):
            yield "hata", yer, "düzey ve sonuç 'bag-bulunamadi' için birlikte değişmeli"
        if s["dayanak"] in ("rivayet", "mufessir") and duzey != "bag-bulunamadi" and not idler:
            yield "hata", yer, f"dayanak '{s['dayanak']}' ama tanık yok"
        for i in kelime_tanigi(veri, idler):
            yield "hata", yer, f"yalnız kelime aramasıyla bulunan tanık kanıt olamaz: {i}"
        p = pasajlar.get(s["pasaj_id"])
        bas, son = (int(s[k] or p[k]) if p else 0 for k in ("ayet_bas", "ayet_son"))
        if p and not int(p["ayet_bas"]) <= bas <= son <= int(p["ayet_son"]):
            yield "hata", yer, "bağın ayet aralığı pasajın dışında"
        if s["sonuc"] in TUTMAYAN:
            pass  # tutmayan bağ, nedeni görülsün diye kurallara uymasa da saklanır
        elif duzey in ("donem", "olay"):
            for alan in ("baska_donemler", "yanlis_olur", "rakip_aciklama", "ayirt_edici_oge", "tarih_id", "on_kayit"):
                if not s[alan]:
                    yield "hata", yer, f"{duzey} bağında '{alan}' boş bırakılamaz"
            if s["ayirt_edici_oge"].lower() == "yok":
                yield "hata", yer, "ayırt edici öge yoksa bağ en çok 'muhatap' düzeyinde yazılabilir"
            if duzey == "donem" and not s["kosul_id"] or duzey == "olay" and not s["olay_id"]:
                yield "hata", yer, f"{duzey} bağı neye bağlandığını göstermeli"
            t = tarihler.get(s["tarih_id"])
            if t:
                b = veri.sozluk("nuzul_birimleri").get(t["birim_id"])
                if p and b and not (b["sure_no"] == p["sure_no"] and int(b["ayet_bas"]) <= bas and son <= int(b["ayet_son"])):
                    yield "hata", yer, "tarih kaydının birimi bu ayetleri kapsamıyor"
                if not t["kilit_tarihi"]:
                    yield "hata", yer, "tarih kilitlenmeden dönem ya da olay bağı yazılamaz"
                elif s["on_kayit"] and s["on_kayit"] < t["kilit_tarihi"]:
                    yield "hata", yer, "bağ, tarih kilitlenmeden önce yazılmış"
                if t["kissa_icerigi_kullanildi"] == "evet":
                    yield "hata", yer, "döngü: tarih kıssanın içeriğinden çıkarılmış, bu bağa dayanak olamaz"
                hedef = kosullar.get(s["kosul_id"]) if duzey == "donem" else olaylar.get(s["olay_id"])
                if hedef:
                    kesisir = max(float(t["en_erken"]), float(hedef["en_erken"])) <= min(float(t["en_gec"]), float(hedef["en_gec"]))
                    if not kesisir:
                        yield "hata", yer, "tarih aralığı ile bağlanan dönem kesişmiyor"
            k = kosullar.get(s["kosul_id"])
            if k and k["yalniz_kurandan"] == "evet":
                yield "hata", yer, "döngü: bu koşul yalnız Kur'an'dan biliniyor, tek başına dayanak olamaz"
        tavan, neden = bag_tavani(veri, s, dizin)
        if tavan_asimi(s["guven"], tavan):
            yield "hata", yer, f"bağ güveni en çok '{tavan}' olabilir ({neden}), yazılan '{s['guven']}'"


RESIM_SONUCU = {"bagli": "ayakta", "gosterilemedi": "gosterilemedi", "curudu": "curudu"}


def kural_donem_resmi(veri):
    pasajlar, kosullar, olaylar = (veri.sozluk(t) for t in ("pasajlar", "kosullar", "siyer_olaylari"))
    esas = {t["birim_id"]: t for t in veri["tarihler"] if t["durum"] == "esas"}
    baglar = {(b["pasaj_id"], b["kosul_id"], b["olay_id"], b["sonuc"]) for b in veri["baglar"]}
    for s in veri["donem_resmi"]:
        yer = s["_yer"]
        if bool(s["kosul_id"]) == bool(s["olay_id"]):
            yield "hata", yer, "koşul ile olaydan yalnız biri dolu olmalı"
            continue
        sonuc = RESIM_SONUCU.get(s["iliski"])
        if sonuc and (s["pasaj_id"], s["kosul_id"], s["olay_id"], sonuc) not in baglar:
            yield "hata", yer, f"'{s['iliski']}' yazılmış ama aynı sonuçla bir bağ yok"
        if s["iliski"] == "sonraki-kullanim" and not s["taniklar"]:
            yield "hata", yer, "sonraki kullanım için tanık gerekir"
        p, hedef = pasajlar.get(s["pasaj_id"]), kosullar.get(s["kosul_id"]) or olaylar.get(s["olay_id"])
        t = esas.get(p["birim_id"]) if p else None
        if s["iliski"] == "arka-plan" and t and hedef:
            if max(float(t["en_erken"]), float(hedef["en_erken"])) > min(float(t["en_gec"]), float(hedef["en_gec"])):
                yield "hata", yer, "arka plandaki yıllar pasajın tarihiyle kesişmiyor"


def kural_ayet_motifleri(veri):
    pasajlar = veri.sozluk("pasajlar")
    for s in veri["ayet_motifleri"]:
        p = pasajlar.get(s["pasaj_id"])
        if p and s["ayet"].isdigit() and not int(p["ayet_bas"]) <= int(s["ayet"]) <= int(p["ayet_son"]):
            yield "hata", s["_yer"], f"ayet pasajın dışında: {s['ayet']}"


def kural_aramalar(veri):
    taniklar = {(t["pasaj_id"], t["kaynak_id"], t["katman"]) for t in veri["taniklar"]}
    for s in veri["aramalar"]:
        var = (s["pasaj_id"], s["kaynak_id"], s["katman"]) in taniklar
        if s["sonuc"] == "bulundu" and not var:
            yield "uyari", s["_yer"], "'bulundu' yazılmış ama tanık kaydı yok"
        if s["sonuc"] in ("bulunamadi", "metin-yok") and var:
            yield "hata", s["_yer"], f"'{s['sonuc']}' yazılmış ama tanık kaydı var"


def kural_onceki_eserler(veri):
    for s in veri["onceki_eserler"]:
        bas, son = sayi(s["yil_bas"]), sayi(s["yil_son"])
        if bas is not None and son is not None and bas > son:
            yield "hata", s["_yer"], f"yıl aralığı ters: {int(bas)}-{int(son)}"
        if s["kuran_oncesi"] == "evet" and bas is not None and bas > KURAN_BASLANGICI:
            yield "hata", s["_yer"], f"{int(bas)} yılında yazılan eser Kur'an'dan önce gösterilemez"


def kural_onceki_metinler(veri):
    for s in veri["onceki_metinler"]:
        if s["okuma"] == "acilmadi" and not s["aciklama"]:
            yield "hata", s["_yer"], "açılmayan metnin açıklaması boş"
        elif s["okuma"] != "acilmadi" and not s["adres"]:
            yield "uyari", s["_yer"], "okunan metnin adresi yok"


def kural_arka_planlar(veri):
    ayetli = {s["arka_plan_id"] for s in veri["arka_plan_ayetleri"]}
    metinler, eserler = veri.sozluk("onceki_metinler"), veri.sozluk("onceki_eserler")
    dayanak = defaultdict(list)
    for s in veri["arka_plan_metinleri"]:
        eser = eserler.get(metinler.get(s["metin_id"], {}).get("eser"), {})
        dayanak[s["arka_plan_id"]].append(eser.get("kuran_oncesi"))
    for s in veri["arka_planlar"]:
        kimlik = s["arka_plan_id"]
        if kimlik not in ayetli:
            yield "hata", s["_yer"], "kaydın ayeti yok"
        if not dayanak[kimlik]:
            yield "uyari", s["_yer"], "kaydın dayandığı metin yok"
        elif "evet" not in dayanak[kimlik] and not s["itiraz"]:
            yield "uyari", s["_yer"], "metinlerin hiçbiri Kur'an'dan kesin olarak önce değil; itiraz yazılmalı"


def kural_arka_plan_ayetleri(veri):
    sureler = veri.sozluk("sureler")
    for s in veri["arka_plan_ayetleri"]:
        for ileti in aralik_denetle(s, sureler):
            yield "hata", s["_yer"], ileti


KURALLAR = {ad[6:]: f for ad, f in list(globals().items()) if ad.startswith("kural_")}


def denetle(veri, tablolar=None):
    sorunlar = list(veri.sorunlar)
    for tablo in tablolar or TABLOLAR:
        sorunlar += sema_denetle(veri, tablo)
        if tablo in KURALLAR and not any(x[0] == "hata" and "sütunu yok" in x[2] and x[1].startswith(tablo + ".") for x in sorunlar):
            sorunlar += KURALLAR[tablo](veri)
    return sorunlar


# --- Komutlar -------------------------------------------------------------------

def komut_denetle(adlar):
    for ad in adlar:
        if ad not in TABLOLAR:
            sys.exit(f"Tablo yok: {ad}. Tablolar: {', '.join(TABLOLAR)}")
    veri = Veri()
    sorunlar = denetle(veri, adlar)
    for tur, yer, ileti in sorunlar:
        print(f"{'HATA ' if tur == 'hata' else 'uyarı'}  {yer}  {ileti}")
    sayac = Counter(x[0] for x in sorunlar)
    satir = sum(len(veri[t]) for t in adlar or TABLOLAR)
    print(f"\n{satir} kayıt denetlendi: {sayac['hata']} hata, {sayac['uyari']} uyarı.")
    return 1 if sayac["hata"] else 0


def komut_durum(_):
    veri = Veri()
    for ad, t in TABLOLAR.items():
        dosyalar = len(list(VERI.glob(f"{ad}.*csv")))
        print(f"{ad:18} {len(veri[ad]):6} kayıt  {dosyalar} dosya  sorumlu: {t['sorumlu']}")
    pasajlar = veri["pasajlar"]
    if pasajlar:
        taniklar = {t["pasaj_id"] for t in veri["taniklar"]}
        baglar = {b["pasaj_id"] for b in veri["baglar"]}
        tarihli = {t["birim_id"] for t in veri["tarihler"] if t["kilit_tarihi"]}
        print(f"\nPasaj: {len(pasajlar)}")
        print(f"  tanığı olan: {sum(p['pasaj_id'] in taniklar for p in pasajlar)}")
        print(f"  tarihi kilitli: {sum(p['birim_id'] in tarihli for p in pasajlar)}")
        print(f"  bağı yazılmış: {sum(p['pasaj_id'] in baglar for p in pasajlar)}")
    return 0


def komut_tanik_say(_):
    veri = Veri()
    gruplar = defaultdict(list)
    for t in veri["taniklar"]:
        if t["okuma"] != "yalniz-kelime":
            gruplar[(t["pasaj_id"] or t["birim_id"], t["katman"], t["yon"])].append(t["tanik_id"])
    dizin = TanikDizini(veri)
    print("yer,katman,yon,kaynak_sayisi,bagimsiz_kume_sayisi,tanik_sayisi,koku_belirsiz_tanik")
    for (yer, katman, yon), idler in sorted(gruplar.items()):
        eserler = {dizin.t[i]["kaynak_id"] for i in idler}
        print(f"{yer},{katman},{yon},{len(eserler)},{len(dizin.kumeler(idler))},"
              f"{len(idler)},{len(set(idler) - dizin.gecerli)}")
    return 0


def komut_belge(_):
    y = SEMA["yazim"]
    c = [f"# {SEMA['ad']}", "", f"Sürüm {SEMA['surum']}. Bu belge `sema.json` dosyasından üretilir; elle değiştirilmez.", "",
         "## Yazım kuralları", "",
         f"- **Biçim:** {y['bicim']}.", f"- **Dosya adı:** `{y['dosya_adi']}`. Her kol yalnız kendi dosyasına yazar, böylece kimse kimsenin verisini ezmez.",
         f"- **Klasör:** `{y['klasor']}`", f"- **Birden çok değer:** `{y['liste_ayraci']}` ile ayrılır.", f"- **Bilinmeyen:** {y['bos']}.", "",
         "## Tablolar", "", "| Tablo | Aşama | Dolduran kol | Ne tutar |", "|---|---|---|---|"]
    c += [f"| `{t['tablo']}` | {t['dalga']} | {t['sorumlu']} | {t['ozet']} |" for t in SEMA["tablolar"]]
    for t in SEMA["tablolar"]:
        c += ["", f"## {t['tablo']}", "", t["ozet"], "", f"Anahtar: {', '.join('`' + a + '`' for a in t['anahtar'])}", "",
              "| Sütun | Tür | Zorunlu | Açıklama |", "|---|---|---|---|"]
        for s in t["sutunlar"]:
            tur = "seçim: " + ", ".join(f"`{x}`" for x in s["secenekler"]) if s["tip"] == "secim" else SEMA["tipler"][s["tip"]]
            ack = s["aciklama"] + (f" (bağlantı: `{s['baglanti']}`)" if "baglanti" in s else "")
            c.append(f"| `{s['ad']}` | {tur} | {'evet' if s['zorunlu'] else ''} | {ack} |")
        if t["kurallar"]:
            c += ["", "Kurallar:", ""] + [f"- {k}" for k in t["kurallar"]]
    yol = KOK / "sema" / "sema.md"
    yol.write_text("\n".join(c) + "\n", encoding="utf-8")
    print(f"Yazıldı: {yol}")
    return 0


def komut_kur(_):
    veri = Veri()
    yol = KOK / "atlas.sqlite"
    hatalar = [s for s in denetle(veri) if s[0]=="hata"]
    if hatalar:
        sys.exit(f"{len(hatalar)} hata var. Önce denetle çalıştırın.")
    tipler = {"tamsayi": "INTEGER", "ondalik": "REAL"}
    with tempfile.TemporaryDirectory(dir=KOK) as klasor:
        gecici = Path(klasor) / "atlas.sqlite"
        with closing(sqlite3.connect(gecici)) as db, db:
            for ad, t in TABLOLAR.items():
                sutunlar = [s["ad"] for s in t["sutunlar"]]
                tanim = ", ".join(f'"{s["ad"]}" {tipler.get(s["tip"], "TEXT")}' for s in t["sutunlar"])
                db.execute(f'CREATE TABLE "{ad}" ({tanim})')
                db.executemany(f'INSERT INTO "{ad}" VALUES ({", ".join("?" * len(sutunlar))})',
                               [[s[k] or None for k in sutunlar] for s in veri[ad]])
            db.execute("CREATE INDEX bag_pasaj ON baglar(pasaj_id)")
            db.execute("CREATE INDEX tanik_pasaj ON taniklar(pasaj_id)")
            db.execute("CREATE INDEX pasaj_ayet ON pasajlar(sure_no,ayet_bas,ayet_son)")
            db.execute("CREATE TABLE kanit (bag_id TEXT, taraf TEXT, tanik_id TEXT, kok TEXT, kume INTEGER)")
            dizin = TanikDizini(veri)
            for bag in veri["baglar"]:
                for taraf in ("taniklar","karsi_taniklar"):
                    ids = parcala(bag[taraf])
                    gr = {i:no for no,g in enumerate(dizin.kumeler(ids),1) for i in g}
                    db.executemany("INSERT INTO kanit VALUES (?,?,?,?,?)",
                        [(bag["bag_id"],taraf,i,dizin.kok[i] if i in gr else None,gr.get(i)) for i in ids])
            db.execute("CREATE INDEX kanit_bag ON kanit(bag_id,taraf)")
            db.execute("CREATE INDEX kanit_kok ON kanit(kok)")
            db.execute("""CREATE VIEW kanit_izi AS
                SELECT b.bag_id, b.pasaj_id, b.iddia, b.sonuc, b.guven, k.taraf, k.tanik_id,
                       k.kok, k.kume, t.kaynak_id, t.yer, t.turkce, r.sihhat, r.kalip
                FROM baglar b LEFT JOIN kanit k ON b.bag_id=k.bag_id
                LEFT JOIN taniklar t ON t.tanik_id=k.tanik_id
                LEFT JOIN rivayetler r ON r.rivayet_id=k.kok""")
            if db.execute("PRAGMA integrity_check").fetchone()[0] != "ok":
                sys.exit("SQLite bütünlük denetimi başarısız.")
        gecici.replace(yol)
    print(f"Yazıldı: {yol} ({sum(len(veri[t]) for t in TABLOLAR)} kayıt)")
    return 0


KOMUTLAR = {"denetle": komut_denetle, "durum": komut_durum, "tanik-say": komut_tanik_say, "belge": komut_belge, "kur": komut_kur}

if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] not in KOMUTLAR:
        sys.exit(__doc__)
    sys.exit(KOMUTLAR[sys.argv[1]](sys.argv[2:]))
