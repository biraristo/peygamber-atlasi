"""Mûsâ bağlarının kalanını yazar. İlk 12 bağ ve ilk 12 tarih kaydına dokunmaz."""
import csv,sys
sys.dont_write_bytecode=True; sys.path.insert(0,"/root/is")
from musa_bag1 import MU; from musa_bag2 import DO; from tanik_ek import tanik
V=sys.argv[1]; G="2026-12-26"
def oku(ad):
    with open(f"{V}/{ad}",encoding="utf-8",newline="") as f: r=csv.DictReader(f); return r.fieldnames,list(r)
def yaz(ad,s,rows):
    with open(f"{V}/{ad}","w",encoding="utf-8",newline="") as f:
        w=csv.DictWriter(f,s,lineterminator="\n"); w.writeheader(); w.writerows(rows)
def ekle(ad,anahtar,yeni,sablon=None):
    try: s,r=oku(ad)
    except FileNotFoundError: s,r=oku(sablon)[0],[]
    k={y[anahtar] for y in yeni}
    yaz(ad,s,[x for x in r if x[anahtar] not in k]+[{**dict.fromkeys(s,""),**y} for y in yeni])
def tan(t): return ";".join(("T-okuma-%04d"%int(x[1:]) if x[0]=="o" else "T-sistem-%04d"%int(x[1:]) if x[0]=="s" else "T-kissa-%04d"%int(x)) for x in t.split())
ekle("kaynaklar.sistem.csv","kaynak_id",[
 dict(kaynak_id="tdv-zeyneb-bint-cahs",ad="Zeyneb bint Cahş",yazar="TDV İslâm Ansiklopedisi",dil="tr",tur="ansiklopedi",adres="https://islamansiklopedisi.org.tr/zeyneb-bint-cahs",erisim="tam-metin",okuma="ilgili-bolumler",telif="telifli"),
 dict(kaynak_id="tdv-tahrim-suresi",ad="Tahrîm sûresi",yazar="Bekir Topaloğlu",dil="tr",tur="ansiklopedi",adres="https://islamansiklopedisi.org.tr/tahrim-suresi",erisim="tam-metin",okuma="ilgili-bolumler",telif="telifli"),
 dict(kaynak_id="buhari-sahih",ad="el-Câmiu's-sahîh",yazar="Buhârî",vefat_hicri="256",yil="870",dil="ar",tur="hadis",adres="https://sunnah.com/bukhari",erisim="kismi-metin",okuma="ilgili-bolumler",telif="kamu-mali",**{"not":"3952 ve 4609 numaralı hadislere bakıldı"})])
ekle("siyer_olaylari.sistem.csv","olay_id",[
 dict(olay_id="O-yahudi-davasi",ad="Yahudi zina davası",en_erken="622",en_gec="632",anlatim="Buhârî ve Müslim'de anlatılır. Bakılan kaynaklar yıl vermiyor; aralık bütün Medine dönemidir.",tarih_dayanagi="bilinmiyor",kaynaklar="kurtubi-tefsir",guven="bilinmiyor"),
 dict(olay_id="O-zeyneb",ad="Zeyneb bint Cahş ile evlilik",en_erken="625",en_gec="627",anlatim="Katâde ile Vâkıdî 5. yılı (627), Ma'mer b. Müsennâ 3. yılı (625) verir.",tarih_dayanagi="karisik",kaynaklar="tdv-zeyneb-bint-cahs",guven="orta"),
 dict(olay_id="O-es-kirginligi",ad="Peygamber'in eşlerinden bir ay ayrı durması",en_erken="627",en_gec="632",anlatim="Tahrîm'in başındaki olay. TDV sureyi Medine döneminin ikinci yarısına koyar, kesin yıl vermez.",tarih_dayanagi="karisik",kaynaklar="tdv-tahrim-suresi",guven="dusuk"),
 dict(olay_id="O-nahle",ad="Nahle'de Kur'an okunması",en_erken="610",en_gec="620",anlatim="Cinlerin dinlemesi anlatısı. Kimi rivayet Ukâz yoluna, kimi Tâif dönüşüne koyar; ikisi farklı yıl verir.",tarih_dayanagi="karisik",kaynaklar="suyuti-durr",guven="dusuk"),
 dict(olay_id="O-kabe-saldirisi",ad="Kâbe'de Peygamber'e saldırı",en_erken="613",en_gec="622",anlatim="Buhârî'de anlatılır; rivayet yıl vermez. Aralık açık davet ile hicret arasıdır.",tarih_dayanagi="bilinmiyor",kaynaklar="sevkani-feth",guven="bilinmiyor"),
 dict(olay_id="O-yesrib-sorusu",ad="Mekkelilerin Medine Yahudilerine Peygamber'i sordurması",en_erken="613",en_gec="622",anlatim="26:197, 28:48 ve Kehf için anlatılır. Zinciri sağlam bir yol bulunamadı, yıl verilmez.",tarih_dayanagi="karisik",kaynaklar="razi-tefsir;ebu-hayyan-bahr",guven="dusuk")])
ekle("rivayetler.sistem.csv","rivayet_id",[dict(rivayet_id="R-sistem-0001",ozet="Mikdâd, Bedir günü Peygamber'e 'Mûsâ'nın kavminin dediği gibi, sen ve Rabbin gidin savaşın demeyiz; seninle birlikteyiz' dedi",asil_metin="اذْهَبْ أَنْتَ وَرَبُّكَ فَقَاتِلاَ",ilk_soyleyen="Abdullah b. Mes'ûd",tabaka="olayin-tanigi-sahabi",isnad="kesintisiz",sihhat="sahih",hukmu_veren="Buhârî, 3952 ve 4609",kalip="dogrudan-soz-yok",olay_id="O-bedir",siyak_uyumu="uyumlu",tarih_celiskisi="yok",**{"not":"Kıssanın 624'te bilindiğini gösterir. Bu söz Kur'an'da yalnız 5:24'te geçer, Mâide ise geç sayılır: ya bu bölüm surenin geri kalanından eskidir, ya kıssa başka yoldan biliniyordu, ya da rivayetin sözü sonradan ayete göre biçimlendi"})],"rivayetler.veri.csv")
ekle("taniklar.sistem.csv","tanik_id",[dict(tanik_id="T-sistem-0001",pasaj_id="005-020-026-musa",katman="tarih",kaynak_id="buhari-sahih",yer="3952 ve 4609 (5:24 başlığı)",asil_metin="اذْهَبْ أَنْتَ وَرَبُّكَ فَقَاتِلاَ",turkce="Sen ve Rabbin gidin, savaşın",soz_kimin="rivayet",kok="R-sistem-0001",yon="bilgi-verir",okuma="bolum-okundu",**{"not":"Mikdâd'ın Bedir günü, Mûsâ'nın kavminin sözü olarak andığı cümle"})],"taniklar.veri.csv")
ekle("taniklar.sistem.csv","tanik_id",tanik())
ekle("rivayetler.sistem.csv","rivayet_id",[
 dict(rivayet_id="R-sistem-0002",ozet="Peygamber hicret yolunda Cuhfe'ye varınca Mekke'yi özledi, 28:85 indi",asil_metin="لما خرج النبي ﷺ من مكة، فبلغ الجحفة، اشتاق إلى مكة",ilk_soyleyen="Dahhâk (Süddî, Mukātil ve Yahyâ b. Sellâm da aktarır)",tabaka="tabii",isnad="kesik",sihhat="hukum-bulunamadi",kalip="olay-uzerine-indi",olay_id="O-hicret",siyak_uyumu="uyumlu",tarih_celiskisi="tartismali",**{"not":"Sa'lebî sözü İbn Abbas'a da bağlar, aynı yoldan (Mukātil, Dahhâk). Sure Mekkî sayılır; rivayet doğruysa 85. ayet surenin geri kalanından biraz sonradır"}),
 dict(rivayet_id="R-sistem-0004",ozet="Müminler en sevilen işi öğrenmek istedi; savaş buyruğu gelince kimine ağır geldi, 61:2 indi",asil_metin="فلما نزل الجهاد كره ذلك ناس من المؤمنين وشق عليهم",ilk_soyleyen="İbn Abbas (Ali b. Ebû Talha yoluyla)",tabaka="tanik-olmayan-sahabi",isnad="kesik",sihhat="hukum-bulunamadi",kalip="olay-uzerine-indi",siyak_uyumu="uyumlu",tarih_celiskisi="yok",**{"not":"Hadisçiler Ali b. Ebû Talha'nın İbn Abbas'ı doğrudan dinlemediğini söyler. İbn Âşûr aktarır ve en uygun açıklama sayar"}),
 dict(rivayet_id="R-sistem-0005",ozet="Müminler en sevilen işi sordu, savaş gösterildi; Uhud günü kaçınca 61:2 indi",asil_metin="فابتلوا يوم أحد بذلك فولوا مدبرين فأنزل الله",ilk_soyleyen="Mukātil b. Hayyân",tabaka="daha-sonraki",isnad="zincirsiz",sihhat="hukum-bulunamadi",kalip="olay-uzerine-indi",olay_id="O-uhud",siyak_uyumu="uyumlu",tarih_celiskisi="yok",**{"not":"Kelbî de benzerini söyler. Buna göre 2. ayet, 4. ayetten sonra inmiş olur"}),
 dict(rivayet_id="R-sistem-0003",ozet="İbn Abbas 28:85'teki 'dönülecek yer'i Mekke diye açıkladı",asil_metin="لرادك إلى معاد قال إلى مكة",ilk_soyleyen="İbn Abbas",tabaka="tanik-olmayan-sahabi",isnad="kesintisiz",sihhat="sahih",hukmu_veren="Buhârî, 4773",kalip="dogrudan-soz-yok",siyak_uyumu="uyumlu",tarih_celiskisi="yok",**{"not":"Ayetin anlamını söyler, ne zaman indiğini söylemez. Ahiret, cennet ve ölüm diyen başka sözler de vardır"})])
def T(i,b,d,e,g,tur,t,gv,ger): return dict(tarih_id=i,birim_id=b,durum=d,en_erken=e,en_gec=g,dayanak_turu=tur,kissa_icerigi_kullanildi="hayir",taniklar=tan(t),guven=gv,gerekce=ger,kilit_tarihi=G)
ekle("tarihler.sistem.csv","tarih_id",[
 T("TR-003a-1","B-003-a","esas",624,629,"ayette-anilan-olay","","orta","13. ayet 'karşılaşan iki toplulukta sizin için bir ibret vardı' diye Bedir'i geçmişte kalmış bir olay olarak anar; bu alt sınırı verir. Üst sınır, bütün soyların sureyi Hudeybiye'yi anlatan Fetih'ten önceye koymasından gelir. Bölümün Necran heyetiyle (631) indiği görüşü bununla uyuşmaz."),
 T("TR-022c-1","B-022-c","esas",622,629,"ayette-anilan-olay","","dusuk","39-40. ayetler savaş açılanlara izin verildiğini ve yurtlarından çıkarıldıklarını söyler; bu hicretten sonradır. Surenin bütünlüğü çok tartışmalı olduğu için bölümün bütün ayetleri aynı zamana ait olmayabilir."),
 T("TR-057c-1","B-057-c","esas",613,618,"tarih-rivayeti","414","orta","İbn Mes'ûd, Müslüman oluşlarıyla bu ayetle azarlanmaları arasında yalnız dört yıl olduğunu söyler (Müslim). İlk Müslümanlardandır, bu yüzden dört yıl sonrası 614-617 dolaylarıdır. Bütün sureyi Medine'ye koyan listelerle çelişir; ayet surenin geri kalanından eski olabilir."),
 T("TR-057c-2","B-057-c","rakip",622,624,"sebep-rivayeti","415 417","dusuk","İki anlatı ayeti hicretten sonraya koyar. Biri zincirsizdir, öteki Kelbî ile Mukātil'in sözüdür; ikisi de İbn Mes'ûd'un sahih sözüyle çelişir.")])
s,ilk=oku("baglar.sistem.csv"); ilk=[r for r in ilk if r["bag_id"]<="BG-musa-0012"]; assert len(ilk)==12
sira={}
satir=[]
for p,r,m,day,gv,so,t,k,idd,ger,yo in MU: satir.append((p,0,dict(ayet=r,duzey="muhatap",muhatap=m,iddia=idd,dayanak=day,taniklar=tan(t),karsi_taniklar=tan(k),sonuc=so,guven=gv,gerekce=ger,yanlis_olur=yo)))
for d in DO: satir.append((d["p"],1,dict(ayet=d["r"],duzey=d["d"],muhatap=d["m"],iddia=d["id"],dayanak=d["day"],taniklar=tan(d["t"]),karsi_taniklar=tan(d["k"]),tarih_id=d["tr"],kosul_id=d["h"] if d["h"][:2]=="KS" else "",olay_id=d["h"] if d["h"][:2]=="O-" else "",baska_donemler=d["bd"],ayirt_edici_oge=d["ae"],yanlis_olur=d["yo"],rakip_aciklama=d["ra"],on_kayit=G if d["s"]=="ayakta" else "",sonuc=d["s"],guven=d["g"],gerekce=d["ger"])))
satir.sort(key=lambda z:(z[0],z[1]))
yeni=[]
for n,(p,_,d) in enumerate(satir,13):
    p+="-musa"
    a=d.pop("ayet"); b=dict.fromkeys(s,""); b.update(bag_id=f"BG-musa-{n:04d}",pasaj_id=p,**d)
    if a!="-": b["ayet_bas"],b["ayet_son"]=a.split("-")
    yeni.append(b)
yaz("baglar.sistem.csv",s,ilk+yeni); print(len(yeni),"yeni bağ")
