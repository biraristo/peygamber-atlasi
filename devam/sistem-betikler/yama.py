import re
p="/root/is/musa_bag1.py"; L=open(p,encoding="utf-8").read().split("\n")
def bul(ps,r,m,ic=""):
    k=[i for i,l in enumerate(L) if l.startswith(f'("{ps}","{r}",{m},') and ic in l]; assert len(k)==1,(ps,r,m,ic,k); return k[0]
def alan(i): return list(eval(L[i].rstrip(","),V))
V=dict(A="ayette-acik",M="mufessir",Y="yuksek",O="orta",D="dusuk",S="ayakta",G="gosterilemedi",P="peygamber",I="muminler",K="karsi-cikanlar",E="ehl-i-kitap",B="birden-cok",X="belirsiz")
T="V"
def yaz(i,a): L[i]="("+",".join(repr(x) if "'" not in x or '"' in x else '"'+x+'"' for x in a)+"),"
def degis(_p,_r,_m,_ic="",**k):
    i=bul(_p,_r,_m,_ic); a=alan(i)
    ad=["p","r","m","day","gv","so","t","k","id","ger","yo"]
    for x,y in k.items():
        if x=="tek": a[6]=(a[6]+" "+y).strip()
        elif x=="kek": a[7]=(a[7]+" "+y).strip()
        else: a[ad.index(x)]=y
    yaz(i,a)
def ekle(ps,*a):
    i=max(j for j,l in enumerate(L) if l.startswith((f'("{ps}"',f"('{ps}'")))
    L.insert(i+1,""); yaz(i+1,[ps,*a])
O,D,S,G,M="orta","dusuk","ayakta","gosterilemedi","mufessir"
# fazla güçlü iki bağ
degis("017-101-104","103-104","P",day=M,t="225 226",ger="Aynı deyim iki yerde de kullanılır: 76'da Peygamber için, 103'te Firavun için 'yurttan sürüp çıkarmak' (istifzâz mine'l-arz). Bu deyim Kur'an'da yalnız bu iki ayette geçer; kendim sayarak doğruladım. Benzetmeyi ayet kendisi kurmaz, benzerliği biz ve Vâhidî görüyoruz; İbn Âşûr da kıssayı müşriklerin düzenine bağlar.")
degis("014-005-008","-","P",gv=O,ger="Aynı görev cümlesi iki kez kurulur: 'İnsanları karanlıklardan aydınlığa çıkarman için' (1), 'Kavmini karanlıklardan aydınlığa çıkar' (5). Karşılaştırmayı ayet açıkça yapmaz, iki cümlenin eşliğinden çıkar; güven bu yüzden orta.")
# yeni tanıkla güçlenenler
degis("010-075-093","83-83","P",gv=O,tek="s5",ger="Bikāî ile Râzî ayrı ayrı söyler. Râzî'ye göre Peygamber kavminin yüz çevirmesine üzülüyordu.",yo="83. ayetteki az sayının teselliden başka bir amaçla anıldığı metinden gösterilirse.")
degis("011-096-099","-","K",gv=O,tek="s10 s12",ger="İbn Atıyye, İbn Âşûr ve Bikāî ayrı ayrı söyler. 100-102. ayetlerdeki 'Rabbinin yakalaması böyledir' sözü yönü destekler.")
degis("004-153-155","-","P",gv=O,tek="s19",ger="İbn Âşûr ile İbn Atıyye ayrı ayrı söyler: atalarının Mûsâ'dan daha büyüğünü istemesi, Peygamber'e 'aldırma' demektir.",yo="153. ayetin yalnız Kitap ehlini suçlamak için söylendiği metinden gösterilirse.")
degis("005-020-026","-","P",gv=O,tek="o129",ger="Kurtubî söyler, Şevkânî yineler; ikisi tek kök sayılır. Râzî ise 26. ayetteki 'üzülme' sözünün Peygamber'e de söylenmiş olabileceğini yazar, bunu bir ihtimal olarak verir.",yo="'Üzülme' sözünün yalnız Mûsâ'ya söylendiği kesinleşir ve teselliyi başka tefsirin söylemediği görülürse.")
degis("050-013-013","-","P",gv=O,tek="s17",ger="İbn Âşûr ile Zemahşerî ayrı ayrı söyler; 'Söylediklerine sabret' buyruğu surenin sonundadır (39).")
degis("046-029-032","-","K",gv=O,tek="s22",ger="Taberî ile Kurtubî ayrı ayrı söyler. İbn Âşûr'un sözü Kurtubî'nin yolundan gelir, ayrı sayılmaz.")
degis("018-060-082","-","X",m="karsi-cikanlar",so=S,gv=D,t="230 s20",k="231",id="Yoksul Müslümanlarla oturmaya tenezzül etmeyen varlıklı inkârcılara, Mûsâ'nın bile öğrenmek için başkasının ardından gittiği gösteriliyor.",ger="Râzî ile Bikāî ayrı ayrı söyler; iki metin arasında ortak cümle bulunmadı. Surenin 28. ayeti Peygamber'e yoksul müminlerle oturmasını söyler, bu yönü destekler. Yine de kıssanın içinde muhataba dönen bir söz yoktur, İbn Âşûr da güncel bir olay görmez. Güven bu yüzden düşük.",yo="Kıssanın 28-36. ayetlerdeki varlıklı-yoksul tartışmasıyla bağı olmadığı gösterilirse.")
# tanık eklenenler
degis("020-133-133","-","K",tek="o44",ger="İtirazı da cevabı da ayet verir. Mûsâ adıyla anılmaz, 'ilk sayfalar' denir; Bikāî bunu bu suredeki Âdem ve Mûsâ kıssaları gibi haberler diye açıklar.")
degis("020-009-098","-","P","sabretsin",tek="s9",ger="Vâhidî, Râzî, İbn Âşûr ve Ebû Hayyân ayrı ayrı söyler. Ayette sabır buyruğu kıssadan sonra gelir (130), kıssaya açıkça bağlanmaz.")
degis("011-110-110","-","P",tek="s11"); degis("041-045-045","-","P",tek="s23"); degis("045-016-017","-","P",tek="s13")
degis("028-003-046","-","I",tek="s4"); degis("061-005-005","-","I",tek="s14",ger="Bölümün önü inananlara seslenir: 'Yapmayacağınızı niçin söylüyorsunuz?' (2-4). Kurtubî bağı savaş buyruğundan, İbn Âşûr elçinin buyruğuna uymamaktan kurar.")
degis("089-010-014","-","K",tek="s18"); degis("006-154-154","-","K",tek="o143"); degis("004-163-165","-","E",tek="o118"); degis("029-039-040","-","K",tek="o197")
degis("017-002-008","-","K",kek="o163"); degis("006-091-092","-","K",tek="o141",kek="o140"); degis("004-160-161","-","E",tek="o110"); degis("002-083-086","-","E",tek="o85"); degis("005-060-060","-","E",tek="o133"); degis("040-053-055","-","P",tek="o233"); degis("016-124-124","-","B",tek="o162")
# yeni bağlar
ekle("028-003-046","-","peygamber",M,O,S,"s2 s3 s7","","Mûsâ'nın yurdundan korkuyla çıkıp geri döndürülmesi, Peygamber'e yurduna döneceği sözünün hazırlığı oluyor.","Bikāî bağı açıkça kurar, İbn Âşûr iki elçinin durumunun karşılaştırıldığını yazar. İki ayet aynı sözü kullanır: 'Onu sana geri döndüreceğiz' (7) ve 'Seni dönülecek yere döndürecek' (85). Bu kullanım Kur'an'da yalnız bu iki yerdedir; kendim sayarak doğruladım. Karşılaştırmayı ayet kendisi kurmaz.","85. ayetteki 'dönülecek yer'in Mekke değil ahiret olduğu ve 7. ayetle bağı bulunmadığı gösterilirse.")
ekle("021-048-050","-","peygamber",M,D,S,"s8","","Yahudilerin ataları da Mûsâ'ya ineni inkâr ettiği için Peygamber, müşriklerin inkârı karşısında teselli ediliyor.","Yalnız Ebû Hayyân söyler.","Teselliyi başka tefsirlerin de söylemediği kesinleşirse.")
ekle("061-005-005","-","munafiklar",M,D,S,"s15","s14","Peygamber'i sözle ya da karşı gelerek incitenlere, elçisini inciten bir kavmin sonu hatırlatılıyor.","Yalnız İbn Âşûr söyler ve bunu birkaç ihtimalden biri olarak verir. Bölüm 'Ey inananlar' diye seslenir.","5. ayetin 2-4'teki seslenişin devamı olduğu kesinleşirse.")
ekle("089-010-014","-","muminler",M,D,S,"s18","","İnananlar, yok edilen toplulukların sonunu dinleyip imanda sağlam durmaya çağrılıyor.","Yalnız Râzî söyler.","Bölümde inananlara dönük bir işaret olmadığı gösterilirse.")
ekle("017-002-008","-","ehl-i-kitap",M,D,S,"o163","221 222","İsrâiloğulları'nın geride kalanlarına, dönerlerse cezanın da döneceği söyleniyor.","Yalnız İbn Atıyye söyler. 8. ayetin 'Dönerseniz biz de döneriz' sözü İsrâiloğulları'na uygundur, ama sure Mekkî olduğu için karşıda bir Yahudi topluluğu olması beklenmez.","8. ayetin Mekkelilere söylendiği metinden gösterilirse.")
open(p,"w",encoding="utf-8").write("\n".join(L))
# dönem ve olay
p="/root/is/musa_bag2.py"; t=open(p,encoding="utf-8").read()
a='x("048-029-029","-","olay",I,M,S,"dusuk","389",""'; assert t.count(a)==1; t=t.replace(a,'x("048-029-029","-","olay",I,M,S,"orta","389 o250",""')
a="Surenin tarihi en sağlam olanlardandır. Bağı kuran tek tanık Râzî'dir, bu yüzden güven düşük."; assert t.count(a)==1; t=t.replace(a,"Surenin tarihi en sağlam olanlardandır. Bağı Râzî ile Semerkandî ayrı ayrı kurar.")
a='x("005-012-013","13-13","olay",E,M,G,"dusuk","100 101"'; assert t.count(a)==1; t=t.replace(a,'x("005-012-013","13-13","olay",E,M,G,"dusuk","100 101 o126"')
Y='''x("028-003-046","-","olay",P,R,G,"dusuk","s2 s6","s3","TR-028-9","O-hicret","Mûsâ'nın yurdundan çıkıp dönmesi, Peygamber'in hicret yolunda Mekke'yi özlemesi üzerine anlatılıyor.","Rivayet kıssa için değil 85. ayet içindir; Dahhâk, Süddî ve Mukātil'e ulaşır, zinciri kesiktir. İbn Âşûr sureyi Mekkî sayar ve sözü hicretten önce verilmiş bir haber olarak okur. Surenin tarihi bütün Mekke dönemini kapsar.","KS-yurt-arayisi;KS-himayesiz","'Geri döndüreceğiz' sözü yalnız 28:7 ve 28:85'te geçer","85. ayetin hicret yolunda indiği sağlam zincirli bir rivayetle gösterilirse.","Dönülecek yer ahirettir; söz genel bir müjdedir."),
x("061-005-005","-","olay",I,M,G,"dusuk","s14 s16","421","TR-061-9","O-uhud","Elçisini dinlemeyen kavim örneği, Uhud'da buyruğa uymayan okçulara ve kaçanlara bakılarak anlatılıyor.","İbn Âşûr bunu olası görür, rivayet göstermez. Semerkandî 2. ayet için Uhud'dan söz eden bir anlatı verir, ama zinciri yoktur ve aynı yerde sözün Uhud'dan önce söylendiği görüşünü de aktarır.","","yok","Surenin Uhud'dan sonra indiği kıssadan bağımsız bir kanıtla gösterilirse.","Söz verip yerine getirmeyen herkese genel bir uyarıdır."),
x("002-087-091","89-89","olay",E,R,G,"dusuk","o86","","TR-002-9","","Söz, Nadîroğullarından Sellâm b. Mişkem'in 'Bize bildiğimiz bir şey getirmedi' demesi üzerine indi.","İbn İshak yoluyla İbn Abbas'a bağlanır; sağlamlık hükmü bulunamadı ve olayın yılı yok. Dönem bağını destekler, tek bir olayı göstermeye yetmez.","","yok","Rivayetin zinciri sağlam çıkarsa bağ yeniden açılır.","Medine Yahudileriyle süren genel tartışma."),
x("005-060-060","-","olay",E,R,G,"dusuk","o132","","TR-005-9","","Ayet, Yahudilerin Peygamber'e kimlere inandığını sorup Îsâ'nın adını duyunca reddetmesi üzerine indi.","İbn İshak yoluyla İbn Abbas'a bağlanır; sağlamlık hükmü bulunamadı. Rivayet 59. ayet içindir, Kurtubî 60'ı da ona katar.","","yok","Rivayetin zinciri sağlam çıkarsa bağ yeniden açılır.","Medine Yahudileriyle süren genel tartışma."),
x("033-007-008","-","donem",P,M,G,"dusuk","o203","","TR-033-9","KS-kusatma","Elçilerden alınan ağır söz, Hendek kuşatmasının anlatımına giriş oluyor.","İbn Atıyye bu elçilerin belirleyici savaşlar verdiğini söyler ve hemen ardından Hendek anlatılır (9-27). Ama 7-8, önündeki evlatlık konusuna da (1-6) bağlanabilir. İki açıklama eşit güçtedir.","KS-ic-gerilim","yok","7-8'in 9-27 ile birlikte indiği bağımsız bir kanıtla gösterilirse.","Ayet, Peygamber'e verilen buyrukların (1-6) dayanağını anlatıyor."),
x("045-016-017","-","olay",P,R,G,"dusuk","o245","","TR-045-9","","Bölüm, Kureyş önderlerinin Peygamber'i atalarının dinine çağırması üzerine indi.","İbn Abbas'a zincirsiz bağlanır ve kıssadan sonraki ayet içindir (18). Olayın yılı bilinmiyor; böyle çağrılar Mekke boyunca anlatılır.","","yok","Sağlam zincirli bir rivayet bulunursa.","İsrâiloğulları'nın ayrılığa düşmesi genel bir uyarı olarak anılıyor."),
]'''
i=t.rstrip().rfind("]"); t=t[:i]+Y+"\n"; open(p,"w",encoding="utf-8").write(t)
# yazıcı
p="/root/is/musa_yaz.py"; t=open(p,encoding="utf-8").read()
t=t.replace("from musa_bag1 import MU; from musa_bag2 import DO","from musa_bag1 import MU; from musa_bag2 import DO; from tanik_ek import tanik",1)
a='def T(i,b,d,e,g,tur'; assert t.count(a)==1
t=t.replace(a,'''ekle("taniklar.sistem.csv","tanik_id",tanik())
ekle("rivayetler.sistem.csv","rivayet_id",[
 dict(rivayet_id="R-sistem-0002",ozet="Peygamber hicret yolunda Cuhfe'ye varınca Mekke'yi özledi, 28:85 indi",asil_metin="لما خرج النبي ﷺ من مكة، فبلغ الجحفة، اشتاق إلى مكة",ilk_soyleyen="Dahhâk (Süddî, Mukātil ve Yahyâ b. Sellâm da aktarır)",tabaka="tabii",isnad="kesik",sihhat="hukum-bulunamadi",kalip="olay-uzerine-indi",olay_id="O-hicret",siyak_uyumu="uyumlu",tarih_celiskisi="tartismali",**{"not":"Sa'lebî sözü İbn Abbas'a da bağlar, aynı yoldan (Mukātil, Dahhâk). Sure Mekkî sayılır; rivayet doğruysa 85. ayet surenin geri kalanından biraz sonradır"}),
 dict(rivayet_id="R-sistem-0003",ozet="İbn Abbas 28:85'teki 'dönülecek yer'i Mekke diye açıkladı",asil_metin="لرادك إلى معاد قال إلى مكة",ilk_soyleyen="İbn Abbas",tabaka="tanik-olmayan-sahabi",isnad="kesintisiz",sihhat="sahih",hukmu_veren="Buhârî, 4773",kalip="dogrudan-soz-yok",siyak_uyumu="uyumlu",tarih_celiskisi="yok",**{"not":"Ayetin anlamını söyler, ne zaman indiğini söylemez. Ahiret, cennet ve ölüm diyen başka sözler de vardır"})])
'''+a,1); open(p,"w",encoding="utf-8").write(t)
