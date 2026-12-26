p="/mnt/project-files/sistem/araclar/sina.py"; a=open(p,encoding="utf-8").read()
def d(x,y):
    global a
    assert a.count(x)==1,(a.count(x),x[:80]); a=a.replace(x,y)
i=a.index("def komut_aralik("); j=a.index("def eksen_paylari(")
a=a[:i]+'''def araliklar(veri, s):
    """Birim -> (en_erken, en_gec, erken_cipasi, gec_cipasi, soylar).

    Bütün soylar X'i çıpadan önce koyuyorsa X çıpanın en geç tarihinden sonra inmemiştir; tersi de geçerli.
    """
    birimler = veri.sozluk("nuzul_birimleri")
    cipalar = []
    for t in veri["tarihler"]:
        if t["durum"] == "esas" and t["kilit_tarihi"] and t["kissa_icerigi_kullanildi"] == "hayir" and \\
                t["dayanak_turu"] in ("ayette-anilan-olay", "sebep-rivayeti", "tarih-rivayeti", "okunma-rivayeti"):
            b = birimler[t["birim_id"]]
            cipalar.append((t, s.soy_konumlari(int(b["sure_no"]), int(b["ayet_bas"]), int(b["ayet_son"]))))
    if not cipalar:
        sys.exit("Kilitlenmiş dış çıpa yok; önce tarihler tablosuna girilmeli.")
    sonuc = {}
    for b in veri["nuzul_birimleri"]:
        k = s.soy_konumlari(int(b["sure_no"]), int(b["ayet_bas"]), int(b["ayet_son"]))
        erken, gec = (610.0, "-"), (632.5, "-")
        for t, kc in cipalar:
            ortak = set(k) & set(kc)
            if len(ortak) < 2 or birimler[t["birim_id"]]["sure_no"] == b["sure_no"]:
                continue
            if all(k[x] < kc[x] for x in ortak) and float(t["en_gec"]) < gec[0]:
                gec = (float(t["en_gec"]), t["birim_id"])
            if all(k[x] > kc[x] for x in ortak) and t["dayanak_turu"] != "okunma-rivayeti" and float(t["en_erken"]) > erken[0]:
                erken = (float(t["en_erken"]), t["birim_id"])
        sonuc[b["birim_id"]] = (erken[0], gec[0], erken[1], gec[1], sorted(k))
    return sonuc


def komut_aralik(veri, arg, icerikli):
    print("birim_id,en_erken,en_gec,erken_cipasi,gec_cipasi,soy_sayisi,not")
    for birim, (erken, gec, ec, gc, soylar) in araliklar(veri, Sirala(veri, icerikli)).items():
        print(f"{birim},{erken:g},{gec:g},{ec},{gc},{len(soylar)},{'sınırlar çelişiyor; elle incelenmeli' if erken > gec else ''}")


def komut_tarih_yaz(veri, arg, icerikli):
    """Elle tarihlenmemiş surelere sıralamalardan aralık hesaplar ve tarihler.hesap.csv dosyasına yazar."""
    yazilacak = VERI / "tarihler.hesap.csv"
    veri.tablolar["tarihler"] = [t for t in veri["tarihler"] if not t["_yer"].startswith(yazilacak.name)]
    dolu = {t["birim_id"] for t in veri["tarihler"] if t["durum"] == "esas"}
    yerler = {x["sure_no"]: x["yer"] for x in veri["sureler"]}
    taban = {"mekki": (610, 622, "Mekke"), "medeni": (622, 632, "Medine"), "tartismali": (610, 632, "")}
    hesap, bugun, satirlar = araliklar(veri, Sirala(veri, icerikli)), date.today().isoformat(), []
    for b in veri["nuzul_birimleri"]:
        if b["bolunme"] != "butun-sure" or b["birim_id"] in dolu:
            continue
        yer = yerler[b["sure_no"]]
        erken, gec, ad = taban[yer]
        ce, cg, ec, gc, soylar = hesap[b["birim_id"]]
        dar = [f"{c} üzerinden {n}" for c, n in ((ec, "alt sınır"), (gc, "üst sınır")) if (ce > erken if n == "alt sınır" else cg < gec)]
        yeni = max(erken, ce), min(gec, cg)
        celiski = yeni[0] > yeni[1]
        if celiski:
            yeni, dar = (erken, gec), []
        gerekce = f"Dönem adı veren bütün soylar sureyi {ad} dönemine koyuyor." if ad else "Soylar surenin Mekkî mi Medenî mi olduğunda ayrılıyor."
        gerekce += f" Aralık daraltıldı: {'; '.join(dar)}." if dar else " Sınırı daraltacak bir çıpa yok."
        gerekce += " Çıpalar çelişti, daraltma uygulanmadı." if celiski else ""
        satirlar.append(dict(tarih_id=f"TR-{int(b['sure_no']):03}-h", birim_id=b["birim_id"], durum="esas", en_erken=f"{yeni[0]:g}", en_gec=f"{yeni[1]:g}",
                             dayanak_turu="cipa-yayilimi" if dar else "siralama-uzlasisi", kissa_icerigi_kullanildi="kismen", taniklar="",
                             destekleyen_soylar=";".join(soylar), karsi_soylar="", guven="orta" if ad and not celiski else "dusuk",
                             gerekce=gerekce, kilit_tarihi=bugun))
    with open(yazilacak, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, [x["ad"] for x in TABLOLAR["tarihler"]["sutunlar"]], lineterminator="\\n")
        w.writeheader()
        w.writerows(satirlar)
    print(f"Yazıldı: {yazilacak} ({len(satirlar)} sure, {sum(x['dayanak_turu'] == 'cipa-yayilimi' for x in satirlar)} tanesinin aralığı daraltıldı)")


'''+a[j:]
d('"aralik": komut_aralik,','"aralik": komut_aralik, "tarih-yaz": komut_tarih_yaz,')
d("from sistem import PASAJ_ID, Veri, parcala","from sistem import PASAJ_ID, TABLOLAR, VERI, Veri, parcala")
d("from collections import defaultdict\n","from collections import defaultdict\nfrom datetime import date\n")
d('''  python3 araclar/sina.py kayma musa''','''  python3 araclar/sina.py tarih-yaz            bu sınırları tarihler.hesap.csv dosyasına yazar
  python3 araclar/sina.py kayma musa''')
open(p,"w",encoding="utf-8").write(a)
p="/root/is/deneme.py"; a=open(p,encoding="utf-8").read()
d('''T("TR-007a-1"''','''T("TR-008-1","B-008","esas",624,625,"ayette-anilan-olay","hayir",[],"orta","41-44. ayetler iki topluluğun karşılaştığı günü, 7. ayet iki gruptan birinin vaat edilmesini anlatır; olay Bedir'dir. Alt sınır sağlam. Üst sınır, surenin savaşın hemen ardındaki ganimet sorusuyla başlamasına dayanır."),
T("TR-009-1","B-009","esas",630,632,"ayette-anilan-olay","hayir",[],"yuksek","25. ayet Huneyn gününü adıyla anar. Huneyn, Mekke'nin fethinden (Ocak 630) hemen sonradır. Sıra listeleri sureyi tek parça sayar; kimi bölümler daha erken olabilir."),
T("TR-030-1","B-030","esas",613,622,"ayette-anilan-olay","hayir",[],"orta","2-3. ayetler Bizans'ın 'yakın bir yerde' yenildiğini söyler; yenilgiler 611-619 arasındadır, Şam bölgesi 613-614'te düşer. Üst sınır surenin Mekkî sayılmasından gelir. Tersine okuyan zayıf bir kıraat de vardır."),
T("TR-048-1","B-048","esas",628,629,"ayette-anilan-olay","hayir",[],"yuksek","18. ayet ağaç altındaki biatı, 24. ayet Mekke'nin göbeğindeki karşılaşmayı anar; bu Hudeybiye'dir (Mart 628). 27. ayet Mescid-i Harâm'a girişi gelecekte olacak bir şey diye söyler, bu giriş 629'da oldu."),
T("TR-007a-1"''')
open(p,"w",encoding="utf-8").write(a)
