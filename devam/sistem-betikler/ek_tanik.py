"""Rivayet ve yayın kollarının sonradan gelen tanıklarını yazılmış bağlara katar, onlarla açılan yeni bağları ekler.
Yinelenince değişmez. Bir peygamber için pyaz.py yeniden çalıştırılırsa ardından bu betik de çalıştırılmalı: ek_tanik.py <veri klasörü>"""
from yol import *
import csv,sys
V=sys.argv[1]; P,K,I,E="peygamber","karsi-cikanlar","muminler","ehl-i-kitap"
def y(*a): return ["T-yayin-%04d"%n for n in a]
def k(*a): return ["T-komsu-%04d"%n for n in a]
# bölüm | muhatap | koşul ya da olay | destek | karşı
EK=[
("005-041-043-musa",E,"O-yahudi-davasi",[],["T-okuma-1149"]),
("005-044-045-musa",E,"O-yahudi-davasi",[],["T-okuma-1156"]),
# Derveze. Muhatap yorumları ile iki ayrı nüzul rivayetine itirazlarını ayır.
("005-012-013-musa",I,"",["T-okuma-1115"],[]),
("005-020-026-musa",I,"",["T-okuma-1145"],[]),
("005-044-045-musa",E,"",["T-okuma-1157"],[]),
("005-060-060-musa",E,"",["T-okuma-1160"],[]),
("005-060-060-musa",E,"O-yahudi-konusmalari",[],["T-okuma-1159"]),
("005-066-068-musa",P,"",["T-okuma-1164"],[]),
("005-066-068-musa",E,"O-yahudi-konusmalari",[],["T-okuma-1166"]),
("057-016-016-musa",I,"",["T-okuma-1179"],[]),
("068-048-050-yunus",P,"",y(119,204,208),[]),("037-123-132-ilyas",P,"",y(214,217),[]),("031-012-019-lokman",I,"O-sad-annesi",[],y(213)),("073-015-016-musa",K,"",y(122),[]),("079-015-026-musa",P,"",y(123),[]),
("087-018-019-ibrahim",K,"",y(126),[]),("087-018-019-musa",K,"",y(126),[]),("089-010-014-musa",K,"",y(128),[]),("089-006-008-hud",K,"",y(128),[]),
("091-011-015-salih",K,"",y(187),[]),("017-101-104-musa",P,"",y(134),[]),
("019-016-040-isa",K,"",y(142),[]),("019-016-040-isa",P,"",[],y(141)),("019-016-040-isa",I,"KS-habes",[],y(162,183)),
("020-115-123-adem",P,"",y(193),[]),("021-051-073-ibrahim",P,"",y(146),[]),("021-076-077-nuh",P,"",y(149),[]),("021-105-105-davud",I,"",[],y(151)),
("025-035-036-musa",P,"",y(153),[]),("027-045-053-salih",P,"",y(157),[]),("027-045-053-salih",P,"KS-oldurme-plani",[],y(158)),("027-054-058-lut",P,"",y(159),[]),
("043-026-028-ibrahim",K,"",y(160),[]),("043-046-056-musa",P,"",y(161),[]),
("012-003-111-yusuf",P,"",y(168),y(165)),("012-003-111-yusuf",K,"",y(167),[]),
("071-001-028-nuh",P,"",y(169),[]),("071-001-028-nuh",K,"",y(170),[]),("054-009-017-nuh",K,"",y(171),[]),("054-009-017-nuh",P,"",y(172),[]),
("011-025-049-nuh",P,"",y(173),[]),("010-075-093-musa",P,"",y(174),[]),("002-040-048-musa",E,"",y(175),[]),("002-083-086-musa",E,"",y(176),[]),
("002-135-141-ibrahim",E,"",y(177,178),[]),("026-069-104-ibrahim",P,"",y(179),[]),("043-057-065-isa",K,"",y(181),[]),("003-042-063-isa",E,"",y(182),[]),
("037-083-113-ibrahim",P,"",[],y(184)),("038-017-026-davud",P,"O-ebu-talib-basvuru",[],y(186)),
("011-050-060-hud",P,"",y(189),[]),("041-013-018-hud",K,"",y(190),[]),("041-013-018-salih",K,"",y(196),[]),("054-018-022-hud",K,"",y(195),[]),
("002-030-039-adem",E,"",y(194),[]),("026-176-191-suayb",P,"",y(197),[]),("007-085-093-suayb",P,"KS-oldurme-plani",[],y(198)),
("011-061-068-salih",K,"",y(199),[]),("066-010-010-lut",None,"O-es-kirginligi",y(200),[]),("007-065-072-hud",K,"",y(202),[]),("026-123-140-hud",P,"",[],y(203)),
("003-187-187-musa",E,"",k(28),k(30)),("003-187-187-isa",E,"",k(29),k(31)),("005-012-013-musa",None,"",k(60),k(61)),
("016-026-026-ibrahim",None,"",[],k(86)),("009-030-031-isa",I,"O-tebuk",k(83),k(85)),("009-030-031-uzeyr",I,"O-tebuk",k(82),k(84)),
("011-025-049-nuh",P,"KS-yoksullar",k(94),[]),("026-105-122-nuh",P,"KS-yoksullar",k(95),[]),("060-004-006-ibrahim",None,"O-hatib-mektubu",k(134),[]),
("004-125-125-ibrahim",None,"",k(32),k(33)),("046-012-012-musa",None,"",[],k(127)),
]
G="gosterilemedi"
def olay(pas,ayet,m,h,tr,day,s,g,t,ka,idd,ger,ae,yo,ra,bd="",dz="olay"): return dict(pasaj_id=pas,ayet=ayet,duzey=dz,muhatap=m,h=h,tarih_id=tr,dayanak=day,sonuc=s,guven=g,t=t,k=ka,iddia=idd,gerekce=ger,ayirt_edici_oge=ae,yanlis_olur=yo,rakip_aciklama=ra,baska_donemler=bd)
YENI=[
dict(pasaj_id="091-011-015-salih",ayet="",duzey="muhatap",muhatap=P,h="",dayanak="mufessir",sonuc="ayakta",guven="orta",t=y(129,188),k=[],iddia="Yalanlanan Peygamber'in durumu, kavminin dinlemediği Sâlih'te yansıyor.",gerekce="Horovitz ile Corpus Coranicum yorumu ayrı ayrı söyler; ikincisi 'olmalı' der. Horovitz bunu Peygamber'in geçmişi kendi mücadelesine ayna yaptığı ilk örnek sayar. Ayette Peygamber'e dönen bir söz yoktur.",yanlis_olur="Surenin Peygamber'e karşı bir direniş başlamadan indiği gösterilirse."),
olay("018-083-098-zulkarneyn","",K,"O-bizans-zaferi","TR-018-9","mufessir",G,"dusuk",y(136),y(137,138),"Zülkarneyn kıssası, Bizans imparatoru Herakleios'un zaferini anlatan İskender hikâyesine cevaptır.","Yorum bunu koşullu bir okuma olarak aktarır (Ghaffar). Zafer 628-629'dadır; o zaman sure Medine'nin sonuna, hatta sonrasına düşer. Hikâyenin bir bölümünün altıncı yüzyılda zaten dolaştığı düşünülüyor.","Metin ne Bizans'ı ne İskender'i adıyla anar","Hikâyenin ancak 628'den sonra yazıldığı ve ayetlerin ona dayandığı gösterilirse.","Kıssa Arabistan'da daha önce bilinen bir anlatıdan söz ediyor olabilir."),
olay("027-015-044-suleyman","",K,"O-bizans-yenilgisi","TR-027-9","mufessir",G,"dusuk",y(155,156),[],"Süleymân Bizans imparatorunu, güneşe tapan kraliçe Sâsânîleri temsil ediyor.","Eşleme Corpus Coranicum yorumcularınındır, Ghaffar ile Schmid'e dayanır; tek küme sayıldı. Metin iki devleti anmaz. Kraliçe kıssada savaşmadan inanır, Sâsânîler ise o yıllarda Kudüs'ü almıştı.","'Hükümdarlar bir şehre girince orayı bozar' (34)","Kıssayı bu savaşa bağlayan çağdaş bir kaynak bulunursa.","Kıssa Süleymân'ın bilgisini ve kraliçenin inanmasını kendi içinde anlatır."),
olay("017-002-008-musa","4-8",K,"O-bizans-yenilgisi","TR-017-9","mufessir",G,"dusuk",y(131),[],"Mescid'in yıkılması, Kudüs'ün 614'te Sâsânîlerce alınmasının örneği olarak anlatılıyor.","Eşlemeyi Corpus Coranicum yorumu 'anlaşılan' diyerek kurar. Kudüs'ün alınması İslam kaynaklarından bağımsız biliniyor, ama ayet onu anmaz; surenin tarihi de 614'e daraltılamıyor.","'Mescid'e girsinler' (7)","Ayetleri 614 olayına bağlayan bir rivayet ya da çağdaş kaynak bulunursa.","Ayetler Kudüs'ün eski yıkılışlarını anlatır."),
olay("027-054-058-lut","56-56",P,"KS-oldurme-plani","TR-027-9","mufessir",G,"dusuk",y(159),[],"'Lût ailesini kentinizden çıkarın' sözü, Kureyş'in Peygamber'i sürmeyi konuştuğu günlere karşılık geliyor.","Corpus Coranicum yorumu Peygamber'in Mekke'deki durumunun dolaylı anlatımı der, belli günleri göstermez. Aynı tehdit bütün elçilere yöneltilir (14:13).","'Kentinizden çıkarın' (56); Şuayb ve öteki elçilerde de geçer","Surenin 622'ye yakın indiği kıssadan bağımsız bir kanıtla gösterilirse.","Kovma tehdidi elçi kıssalarının ortak kalıbıdır.",dz="donem"),
olay("012-003-111-yusuf","9-9",P,"KS-habes","TR-012-9","mufessir",G,"dusuk",y(166),y(165),"Kardeşlerin 'Yûsuf'u uzak bir yere atın' sözü, Müslümanların Habeşistan'a gitmek zorunda kaldığı günleri yansıtıyor.","Yalnız Speyer söyler, hicreti de aynı cümlede ekler; yani tek bir olay göstermez. Horovitz kıssadaki sözlerin kendi kişilerine uygun olduğunu, Peygamber'in durumundan söylenmediğini yazar.","'Uzak bir yere atın' (9)","Kıssayı Habeşistan göçüne bağlayan bağımsız bir kaynak bulunursa.","Söz kıssanın olay örgüsünün gereğidir.",dz="donem"),
]
TB=("Yalnız Derveze söyler, bu yüzden güven düşük.","Bağı yalnız Derveze kurar. Mücâhid hemen önceki 29. ayetin Tebük seferi buyrulunca indiğini söyler, bu onu destekler ama 30-31'i anmaz; sözün zinciri Peygamber dönemine ulaşmaz. Ebû'ş-Şeyh'in aktardığı başka bir söz 29'u Kurayza ile Nadîr'e bağlar. Güven bu yüzden düşük.")
# bağ | eski söz (boşsa sona eklenir) | yeni söz
GEREKCE=[
('BG-musa-0070', "Berâ rivayeti sözü buraya kadar getirir: 'Buyruğunu ilk dirilten benim.' Kısasın anılması (45) ise cinayet anlatısına da uyar.", 'Müslim 1700a’da Berâ, 44 ve 45’in sonundaki hükümleri anar. 45’te kısasın ayrıca anılması Derveze’ye kan davasını düşündürür. Müzeynî, el-Muharrer I, 490–491’de bu yoruma karşı Berâ’yı tercih eder. 45’in başındaki hükmün müstakil iniş nedeni açık kalıyor.'),
('BG-musa-0068', "Olayın tanığı Berâ inişi açıkça söyler; olay Buhârî ve Müslim'dedir. Ayet de hakemlik istendiğini kendisi anlatır. Olayın yılı bilinmiyor, bu yüzden bağ 'neden' sorusuna cevap verir, 'ne zaman' sorusuna vermez.", 'Berâ, Müslim 1700a’da 41’i anar. İbn Ömer’in iki kişi anlatısı (Buhârî 4556) olayı anlatır, inişi açıkça söylemez. 42 için İbn Abbas farklı bir davayı aktarır (Ebû Dâvûd 4494). 43 hakemliği anar. Derveze sonraki hükümlerden hareketle zina yorumuna itiraz eder. Orta güven pasajdaki ilişkiye aittir. Her ayetin sebebi ve yılı ayrı ayrı belirlenemiyor.'),
("BG-musa-0061","Yalnız İbn Âşûr söyler; yine de 7. ayetin müminlerin verdiği sözü anması bunu destekler.","İbn Âşûr 7. ayetteki söze dikkat çeker. Derveze de bağlama bakarak müminlere öğüt ihtimalini açık tutar. Taberî ile Râzî’nin 11. ayete dayanan okuması karşısında müminlere dolaylı uyarı ihtimaline düşük güven verdik."),
("BG-musa-0066",""," Derveze de burada Müslümanlara yönelik süregelen bir öğüt görür. Bu yorum Mikdâd rivayetinin ikinci bir yolu sayılmadı."),
("BG-musa-0073",""," Derveze, rivayeti güvenilir hadis kitaplarında görmediğini ve bu okumanın 59-60. ayetleri önceki bağlamdan kopardığını söyler."),
("BG-musa-0221",""," Derveze görüşmenin daha önce yapılmış olabileceğini kabul eder. Bağlama bakarak 68. ayetin sırf bu görüşme üzerine tek başına indiği yorumuna itiraz eder."),
("BG-isa-0054",*TB),("BG-uzeyr-0006",*TB),
("BG-musa-0062",""," Süyûtî'nin aktardığı bir söz 11-13'ü tek parça hâlinde bu olaya bağlar, ama zinciri kopuktur; bir başka söz öldürmek isteyenin Gavres adlı bir bedevî olduğunu söyler."),
("BG-ibrahim-0092",""," Demirci bütün baba-oğul kıssaları için Peygamber'in hayatıyla doğrudan bir bağ bulamadığını yazar."),
("BG-salih-0030",""," Corpus Coranicum yorumu gerçek bir komplonun yansımasını zorunlu görmez."),
("BG-suayb-0005",""," Speyer de tehdidin bütün elçilere yöneltildiğini yazar."),
("BG-davud-0024",""," Nöldeke ile Schwally rivayetin ayetin sözlerinden çıkarıldığını düşünür."),
("BG-ibrahim-0059",""," Süyûtî'nin aktardığı bir başka anlatı sözü yollara dikilen Kureyşlilere verir."),
("BG-ibrahim-0034",""," Süyûtî'de İbn Abbas'a ulaşan ayrı bir yol daha vardır, o da zayıftır."),
("BG-lokman-0003",""," Nöldeke ile Schwally 14-15. ayetleri içeriğine bakıp Medine'ye verir; bu da Mekke'deki olayla bağı zayıflatır, ama rivayet göstermezler."),
("BG-musa-0180",""," Bir başka anlatı sözü Mekke'de geçirir."),
]
def oku(a):
    with open(f"{V}/{a}",encoding="utf-8",newline="") as f: r=csv.DictReader(f); return r.fieldnames,list(r)
s,B=oku("baglar.sistem.csv"); SR={"yuksek":3,"orta":2,"dusuk":1}; var=0; yeni=0
for pas,m,h,t,ka in EK:
    r=[b for b in B if b["pasaj_id"]==pas and (m is None or b["muhatap"]==m) and b["kosul_id"]+b["olay_id"]==h and (h!="" or b["duzey"]=="muhatap" or m is None)]
    if m is None and not h: r=[b for b in r if b["duzey"]!="muhatap"]
    if not r: print("BAĞ YOK",pas,m,h,t,ka); continue
    b=max(r,key=lambda b:(SR[b["guven"]],len(b["taniklar"])))
    for a,l in(("taniklar",t),("karsi_taniklar",ka)):
        e=[x for x in b[a].split(";") if x]; n=[x for x in l if x not in e]; var+=len(n); b[a]=";".join(e+n)
for i,e,n in GEREKCE:
    b=next(b for b in B if b["bag_id"]==i)
    if n.strip() not in b["gerekce"]:
        assert not e or e in b["gerekce"],i
        b["gerekce"]=b["gerekce"].replace(e,n) if e else b["gerekce"]+n
for d in YENI:
    if any(b["pasaj_id"]==d["pasaj_id"] and b["iddia"]==d["iddia"] for b in B): continue
    p=d["pasaj_id"].split("-",3)[3]; on=f"BG-{p.split('-')[0]}-"; n=max(int(b["bag_id"][-4:]) for b in B if b["bag_id"].startswith(on))+1
    b=dict.fromkeys(s,""); d=dict(d); h=d.pop("h"); a=d.pop("ayet"); b["taniklar"]=";".join(d.pop("t")); b["karsi_taniklar"]=";".join(d.pop("k")); b.update(d,bag_id=f"{on}{n:04d}")
    if a: b["ayet_bas"],b["ayet_son"]=a.split("-")
    if h: b["kosul_id" if h[:2]=="KS" else "olay_id"]=h
    son=max(i for i,x in enumerate(B) if x["bag_id"].startswith(on)); B.insert(son+1,b); yeni+=1
with open(f"{V}/baglar.sistem.csv","w",encoding="utf-8",newline="") as f: w=csv.DictWriter(f,s,lineterminator="\n"); w.writeheader(); w.writerows(B)
# Yûsuf'un dönem satırları resim.py'de değil, burada eklenir
s,D=oku("donem_resmi.sistem.csv"); d=YENI[-1]
if not any(r["pasaj_id"]==d["pasaj_id"] and r["kosul_id"]==d["h"] for r in D):
    from sure_resmi import NE
    i=max(i for i,r in enumerate(D) if r["pasaj_id"]==d["pasaj_id"] and r["iliski"]=="gosterilemedi")
    D.insert(i+1,dict(pasaj_id=d["pasaj_id"],kosul_id=d["h"],olay_id="",iliski=G,ne_oluyordu=NE[d["h"]],lehte="Öne sürülen: "+d["iddia"],aleyhte=d["gerekce"],taniklar=";".join(d["t"])))
    with open(f"{V}/donem_resmi.sistem.csv","w",encoding="utf-8",newline="") as f: w=csv.DictWriter(f,s,lineterminator="\n"); w.writeheader(); w.writerows(D)
print(var,"tanık eklendi,",yeni,"yeni bağ")
