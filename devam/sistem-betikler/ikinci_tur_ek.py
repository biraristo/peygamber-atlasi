"""İkinci turda ve muhatap_tara.py taramasında eksik bulunan muhatap bağlarını ekler. Yinelenince değişmez.
ek_tanik.py'den sonra çalıştırılır: ikinci_tur_ek.py <veri klasörü>"""
from yol import *
import csv,sys
V=sys.argv[1]; P,K,I,E="peygamber","karsi-cikanlar","muminler","ehl-i-kitap"
o=lambda *a:["T-okuma-%04d"%n for n in a]; k=lambda *a:["T-kissa-%04d"%n for n in a]; s=lambda *a:["T-sistem-%04d"%n for n in a]; mu=lambda *a:["T-musa-%04d"%n for n in a]
Y=[]
def ek(p,m,t,idd,ger,yo,g="dusuk"): Y.append((p,m,t,idd,ger,yo,g))
YT="Surede inananlara dönük bir teselli ya da güven sözü olmadığı gösterilirse."
def tes(p,t,ger,idd="Peygamber'in yanındaki müminler de teselli ediliyor; Allah'ın inananları kurtardığı gösteriliyor.",g="dusuk"): ek(p,I,t,idd,ger,YT,g)
D="Yalnız Derveze söyler; güven bu yüzden düşük."
DZ="Derveze bunu bölüm için değil, suredeki kıssa dizisi için söyler; güven bu yüzden düşük."
# Enbiyâ dizisi
for p,n in dict(ibrahim=1543).items(): tes("021-051-073-ibrahim",o(n),DZ)
for a,p,n in(("074-075","lut",1544),("076-077","nuh",1545),("085-086","ismail",1547),("085-086","idris",1548),("085-086","zulkifl",1549),("089-090","zekeriyya",1551),("089-090","yahya",1552),("078-082","suleyman",1554),("078-080","davud",1555)): tes(f"021-{a}-{p}",o(n),DZ)
tes("021-091-094-isa",o(1553,1602,1603),"Yalnız Derveze söyler, ama 92-94. ayetlerin müminlere yönelen bir ek olduğunu ayrıca yazar.")
# En'âm dizisi
for p,n in zip("nuh ishak yakub davud suleyman eyyub yusuf harun zekeriyya yahya isa ilyas ismail elyesa yunus lut".split(),range(1871,1887)):
    ek(f"006-084-090-{p}",I,o(n),"Müminler tutumlarında direnmeye ve bu peygamberleri örnek almaya çağrılıyor.","Yalnız Derveze söyler. 90. ayetteki 'onların yoluna uy' sözü Peygamber'edir; müminlere uzanması yorumdur.","90. ayetteki buyruğun yalnız Peygamber'le sınırlı olduğu gösterilirse.")
# İbrâhim suresi: 14. ayet
for p,n in(("nuh",1525),("hud",1526),("salih",1527)): ek(f"014-009-017-{p}",I,o(n),"Müminlere, kendilerini yurttan çıkarmak isteyenlerin ardından o yere yerleşecekleri sezdiriliyor.","Yalnız Derveze söyler. Dayanağı 14. ayettir: 'Onlardan sonra sizi o yere yerleştireceğiz'; bu söz kıssada elçilere söylenir.","14. ayetin yalnız eski elçilere söylendiği gösterilirse.")
tes("023-023-030-nuh",s(117)+o(1088),"Bikāî ile Derveze ayrı ayrı söyler.",g="orta")
for p,n in(("023-031-041-adsiz",1089),("023-045-049-musa",1086),("023-045-049-harun",1087)): tes(p,o(n),DZ)
tes("010-075-093-musa",o(848,850),"Yalnız Derveze söyler. Dayanağı 84-86. ayetlerde Mûsâ'nın kavmini Allah'a güvenmeye çağırması ve onların duasıdır.","Mûsâ'ya inananların güveni ve duası, baskı gören müminlere örnek gösteriliyor.")
ek("020-029-094-harun",I,o(807),"Kıssa inananlara da öğüt ve örnek oluyor.",D,"Kıssanın yalnız Peygamber'e söylendiği gösterilirse.")
ek("020-029-094-harun",K,o(807),"Kıssa inkârcılara da ibret ve öğüt oluyor.",D,"Kıssanın yalnız Peygamber'e söylendiği gösterilirse.")
for p,n in(("026-010-068-musa",817),("026-012-048-harun",818),("027-007-014-musa",825)): tes(p,o(n),D)
ek("017-101-104-musa",I,o(845),"Müslümanlara, Firavun'un ardından yurda yerleşen İsrâiloğulları gibi yurt sahibi olabilecekleri sezdiriliyor.",D,"104. ayetin yalnız İsrâiloğulları'nı anlattığı gösterilirse.")
ek("044-017-033-musa",I,o(1003),"Müminlere, düşmanlarının mirasçısı olabilecekleri sezdiriliyor.",D,"28. ayetin yalnız eski bir olayı anlattığı gösterilirse.")
ek("061-006-006-isa",I,o(952),"Îsâ'nın müjdesi anılarak müminler elçiye bağlılıkta ve savaş çağrısında sağlam durmaya yöneltiliyor.","Yalnız Derveze söyler. Sure müminlere seslenerek açılır (2) ve yine onlara seslenerek biter (14).","6. ayetin yalnız Kitap ehline söylendiği gösterilirse.")
ek("040-053-055-musa",I,o(970),"Mûsâ'ya ve İsrâiloğulları'na verilen, Allah'ın inananlara dünyada da yardım ettiğine kanıt gösteriliyor.","Yalnız Derveze söyler. Hemen önceki ayet 'Elçilerimize ve inananlara dünya hayatında yardım ederiz' der (51).","53-55'in 51. ayetle bağı olmadığı gösterilirse.")
tes("032-023-025-musa",o(1095),D,"Baskı gören müminlere, sabredip inandıkları için önder kılınan İsrâiloğulları örnek gösteriliyor.")
tes("038-071-085-adem",o(1242),D,"Müminler de teselli ediliyor: çağrıya karşı büyüklenenler İblis'in yolundadır.")
tes("017-061-065-adem",o(1351),D,"Müminler rahatlatılıyor: onlara karşı direnenler İblis'e uymaktadır.")
tes("027-045-053-salih",o(1335,1336),D); tes("027-054-058-lut",o(1337),D); tes("071-001-028-nuh",o(1520),D,"Müminler de avutuluyor: inkârcıların tutumu yeni değildir, Nûh kavmi de böyle yapmıştı.")
tes("029-039-040-musa",o(1638),DZ)
tes("037-114-122-harun",o(53),"Yalnız Bikāî söyler; güven bu yüzden düşük.","Baskı altında umudu azalan müminlere, kurtarılan Mûsâ ile Hârûn'un kavmi umut veriyor.")
tes("005-110-120-isa",o(139),"Yalnız Bikāî söyler; güven bu yüzden düşük.","Peygamber'e uyanlar da teselli ediliyor: Îsâ'yı da öldürmeye kalkmışlardı.")
for p,n,h in(("051-031-037-lut",251,"37. ayet: 'Acı azaptan korkanlar için orada bir işaret bıraktık.'"),("051-043-045-salih",258,"Ayetlerde inananlara dönük bir söz yoktur.")): ek(p,I,o(n),"Müminlerin bu topluluğun sonundan ders aldığı anlatılıyor.","Yalnız İbn Âşûr söyler. "+h,"Bölümün yalnız inkârcılara söylendiği gösterilirse.")
ek("016-118-118-musa",I,k(215),"Müslümanlar, Allah'ın yasaklamadığını kendilerine yasaklamaktan sakındırılıyor.","Yalnız İbn Âşûr söyler. Söz 114-116. ayetlerdeki yiyecek buyruklarına bağlıdır.","118. ayetin 114-116 ile bağı olmadığı gösterilirse.")
ek("007-059-064-nuh",I,k(533),"Ümmete geçmiş toplulukların haberi öğretiliyor.","Yalnız İbn Âşûr söyler; kıssanın yan amacı olarak sayar.","Kıssanın yalnız inkârcılara söylendiği gösterilirse.")
ek("007-059-064-nuh",E,o(149),"Kitap ehline de, Peygamber'in kavminden gördüğünü eski elçilerin de gördüğü bildiriliyor.","Yalnız İbn Âşûr söyler, 'Kitap ehli ve başkaları' diyerek. Ayetlerde onlara dönük bir söz yoktur.","Kıssanın yalnız Mekkelilere söylendiği gösterilirse.")
ek("002-135-141-ibrahim",I,s(39),"Müminlere ne cevap verecekleri öğretiliyor ve yardım sözü veriliyor.","Ayet onlara buyurur: 'Allah'a … inandık deyin' (136). Yardım sözünü Ebüssuûd kurar; bu yüzden güven orta.","136. ayetteki 'deyin' sözünün müminlere söylenmediği gösterilirse.","orta")
Y[-1]=Y[-1]+("ayette-acik",)
# Peygamber
ek("007-103-171-musa",P,mu(103,108,109)+o(638),"İnkârcıların inadına üzülen Peygamber teselli ediliyor.","Bikāî, Muhammed Şefî ve Derveze söyler. Zemahşerî teselliyi Medine'deki Yahudilere bağlar; o ayrı bir iddiadır ve çürümüştür.","Kıssanın Peygamber'e dönük bir yanı olmadığı gösterilirse.","orta")
for p,n in(("musa",66),("isa",67)): ek(f"003-187-187-{p}",P,k(n),"Peygamber, Kitap ehlinden göreceği eziyete karşı teselli ediliyor.","Yalnız Şevkânî söyler. Önceki ayet eziyeti haber verir (186).","187. ayetin 186 ile bağı olmadığı gösterilirse.")
ek("002-258-258-ibrahim",P,o(1688),"Önderlerin inatçı tutumu karşısında Peygamber avutuluyor.","Yalnız Derveze söyler, 'olabilir' diyerek.","258. ayetin son sözünün yalnız İbrâhim'le tartışana ait olduğu gösterilirse.")
# karşı çıkanlar
for i,p in enumerate("nuh hud salih ibrahim suayb lut".split()): ek(f"009-070-070-{p}",K,k(553+i,559+i),"Peygamber çağındaki inkârcılara da, yok olan topluluklar örnek gösteriliyor.","Vâhidî ile Şevkânî ikiyüzlülerle birlikte inkârcıları da sayar. 68. ayet ikisini yan yana anar; asıl seslenilenler ikiyüzlülerdir.","70. ayetteki 'onlar'ın yalnız ikiyüzlüler olduğu gösterilirse.","orta")
ek("010-094-095-musa",K,k(199)+o(156),"Söz, Mekkelilere örnek yapılan kıssaların sonucu olarak onlara da dokunuyor.","Yalnız İbn Âşûr söyler. Ayet doğrudan Peygamber'e seslenir.","94-95'in önceki kıssalarla bağı olmadığı gösterilirse.")
ek("051-038-040-musa",K,o(1027,1033),"Peygamber'e 'büyücü ya da deli' diyen inkârcılar, aynı sözü söyleyen Firavun'un sonuyla uyarılıyor.","Uyarıyı yalnız Derveze yazar. Söz benzerliği ayettedir (39, 52).","Bölümün yalnız Peygamber'e teselli olduğu gösterilirse.")
ek("022-044-044-musa",K,o(715)+k(259),"Yalanlayan inkârcılar, önce süre verilip sonra yakalanan topluluklara benzetilerek kınanıyor.","İbn Âşûr ile Derveze ayrı ayrı söyler.","42-44'ün yalnız Peygamber'e teselli olduğu gösterilirse.","orta")
ek("003-003-004-isa",K,s(167)+o(327),"Kur'an'ı inkâr eden müşriklere de cevap veriliyor.","Yalnız İbn Âşûr söyler; asıl muhatabın Hristiyanlar olduğunu da yazar.","Bölümün yalnız Kitap ehline söylendiği gösterilirse.")
# Kitap ehli
for p,n in(("019-041-050-ibrahim",400),("019-049-050-ishak",401),("019-049-050-yakub",402),("019-054-055-ismail",403),("019-056-057-idris",404)): ek(p,E,o(n),"Bu peygamberlerin soyundan gelip yollarından ayrılan Kitap ehli de kınanıyor.","Yalnız İbn Âşûr söyler ve bunu 59. ayetteki 'kötü kuşak' sözünden çıkarır.","59. ayetteki kuşağın Kitap ehli olmadığı gösterilirse.")
ek("006-161-163-ibrahim",E,k(522),"İbrâhim'in dininde olduğunu söyleyen Yahudi ve Hristiyanlara da karşılık veriliyor.","Yalnız Ebüssuûd söyler, Mekkelilerle birlikte sayar.","Sözün yalnız Mekkelilere söylendiği gösterilirse.")
ek("006-146-146-musa",E,k(178),"Yahudilerin 'Allah bize bir şey haram kılmadı' sözü yalanlanıyor.","Yalnız Kurtubî söyler. Ayet Yahudilere konan yasağı anlatır ama onlara seslenmez.","Sözün yalnız müşriklerle tartışma için anıldığı gösterilirse.")
ek("016-118-118-musa",E,k(216),"Yahudilerin yiyecek yasakları konusundaki iddiası çürütülüyor.","Yalnız Ebüssuûd söyler.","Sözün yalnız müşriklerle tartışma için anıldığı gösterilirse.")
ek("018-060-082-musa",E,s(21),"Mekkelilere 'Bilmezse peygamber değildir' diyen Yahudilere de cevap veriliyor.","Yalnız Bikāî söyler. Ayetlerde onlara dönük bir söz yoktur.","Kıssanın Yahudilerle hiçbir ilgisi olmadığı gösterilirse.")
ek("020-133-133-musa",E,o(43),"Kureyş'e zorluk çıkarmayı öğreten Yahudiler de susturuluyor.","Yalnız Bikāî söyler, suredeki bütün kıssalar için.","133. ayetteki isteğin yalnız Mekkelilere ait olduğu gösterilirse.")
ek("002-253-253-musa",E,o(765),"Yahudilerle Hristiyanlar arasındaki ayrılıklara değiniliyor.","Yalnız Derveze söyler, 'olabilir' diyerek.","253. ayetteki ayrılığın başka toplulukları anlattığı gösterilirse.")
# İkinci süzgeçten çıkanlar
KE="Peygamberlerin kurtulup yalanlayanların yok olması, Kureyş inkârcılarına tehdit oluyor."
for p in("074-075-lut","083-084-eyyub","085-086-ismail","085-086-idris","085-086-zulkifl","087-088-yunus","089-090-zekeriyya","089-090-yahya"):
    ek("021-"+p,K,s(114),KE,"Yalnız İbn Atıyye söyler, suredeki bütün peygamberler için. Bu ayetlerde yok olan bir topluluk "+("anlatılır." if p.endswith("lut") else "anlatılmaz."),"Dizinin yalnız Peygamber'e söylendiği gösterilirse.")
for p,n in(("ibrahim",427),("ishak",428),("yakub",429)): ek(f"038-045-047-{p}",K,o(n),"İnkârcılar inatlarından vazgeçmeye çağrılıyor.","Yalnız Râzî söyler, suredeki kıssaların ikinci amacı olarak.","Dizinin yalnız Peygamber'e söylendiği gösterilirse.")
for p,n in(("musa",888),("isa",889),("ibrahim",890),("ismail",891),("ishak",892),("yakub",893)): ek(f"003-084-084-{p}",P,o(n,13),"Peygamber'den, müminlerle birlikte bütün peygamberlere inandığını ilan etmesi isteniyor.","Ayet ona 'De ki' diye buyurur. İbn Âşûr sözün ona ve Müslümanlara öğretildiğini, Derveze onun ilan etmesinin istendiğini yazar.","'De ki' buyruğunun Peygamber'e söylenmediği gösterilirse.","orta"); Y[-1]+=("ayette-acik",)
ek("007-080-084-lut",I,o(491,666),"İnananlar müjdeleniyor ve teselli ediliyor: baskı ve kovma tehdidi eski elçilerin yanındakilere de yapılmıştı.","İbn Âşûr inanan Medinelilere müjde görür, Derveze müminlere teselli. İkisi de bütün kıssa dizisi için söyler.",YT,"orta")
ek("037-123-132-ilyas",I,s(256),"Peygamber'e uyanlara, sonunda üstün gelecekleri sezdiriliyor.","Yalnız Bikāî söyler. Surenin sonu bunu açıkça bildirir: 'Bizim ordumuz üstün gelecektir' (173).",YT)
ek("037-075-082-nuh",I,o(1449),"Peygamber'e uyanlara güven ve müjde veriliyor.",D,YT)
ek("037-114-122-musa",I,o(53),"Baskı altında umudu azalan müminlere, kurtarılan Mûsâ ile Hârûn'un kavmi umut veriyor.","Yalnız Bikāî söyler; güven bu yüzden düşük.",YT)
ek("007-111-151-harun",P,mu(103,108)+o(638),"İnkârcıların inadına üzülen Peygamber teselli ediliyor.","Bikāî, Muhammed Şefî ve Derveze ayrı ayrı söyler. Teselliyi Medine'deki Yahudilere bağlayan görüş ayrı bir iddiadır ve çürümüştür.","Kıssanın Peygamber'e dönük bir yanı olmadığı gösterilirse.","orta")
ek("029-036-037-suayb",P,k(764),"Peygamber'e, elçiliği duyurmada direnmesi ve eziyete sabretmesi öğretiliyor.","Yalnız İbn Âşûr söyler, suredeki kıssaların amacı olarak.","Dizinin yalnız müminlere ve inkârcılara söylendiği gösterilirse.")
ek("002-135-141-ishak",K,o(91),"İbrâhim'e uyduğunu söyleyen Araplara da dokunduruluyor: O, ortak koşanlardan değildi.","Yalnız Âlûsî'den okundu. Sözün yönü Kitap ehlidir.","135. ayetin sonunun yalnız Kitap ehli için olduğu gösterilirse.")
ek("002-133-133-ishak",K,k(459)+s(33),"İbrâhim soyundan gelen Arap müşriklerine de, atalarının oğullarına neyi bıraktığı hatırlatılıyor.","İbn Âşûr ile Râzî bütün İbrâhim bölümü için söyler. 133. ayetin doğrudan sorusu Kitap ehlinedir; güven bu yüzden düşük.","Bölümün yalnız Kitap ehline dönük olduğu gösterilirse.")
ek("046-029-032-musa",P,o(308),"Cinlerin inanması Peygamber'e destek olarak bildiriliyor.","Yalnız İbn Âşûr söyler.","Haberin yalnız müşrikleri azarlamak için olduğu gösterilirse.")
ek("018-065-082-hizir",E,o(83),"'Bilirse peygamberdir' diyen Yahudilere, bir peygamberin her şeyi bilmesinin gerekmediği anlatılıyor.","Yalnız Şevkânî aktarır. Ayetlerde onlara dönük bir söz yoktur.","Kıssanın Yahudilerle hiçbir ilgisi olmadığı gösterilirse.")
if __name__=="__main__":
    with open(f"{V}/baglar.sistem.csv",encoding="utf-8",newline="") as f: r=csv.DictReader(f); al=r.fieldnames; B=list(r)
    n=0
    for p,m,t,idd,ger,yo,g,*da in Y:
        if any(b["pasaj_id"]==p and b["muhatap"]==m and b["iddia"]==idd for b in B): continue
        v=[b["bag_id"] for b in B if b["pasaj_id"]==p and b["muhatap"]==m and b["duzey"]=="muhatap" and b["sonuc"]=="ayakta"]
        if v: print("zaten var",p,m,v); continue
        on=f"BG-{p.split('-',3)[3].split('-')[0]}-"; i=max(int(b["bag_id"][-4:]) for b in B if b["bag_id"].startswith(on))+1
        b=dict.fromkeys(al,""); b.update(bag_id=f"{on}{i:04d}",pasaj_id=p,duzey="muhatap",muhatap=m,iddia=idd,dayanak=(da or["mufessir"])[0],taniklar=";".join(t),yanlis_olur=yo,sonuc="ayakta",guven=g,gerekce=ger)
        B.insert(max(j for j,x in enumerate(B) if x["bag_id"].startswith(on))+1,b); n+=1
    # aynı ayetin başka peygamberde yazılmış dönem ve olay bağları
    for kay,p,ab,an in(("BG-lut-0036","029-016-027-ibrahim","26","26"),("BG-ishak-0003","002-124-134-ibrahim","133","133")):
        q=next(b for b in B if b["bag_id"]==kay)
        if any(b["pasaj_id"]==p and b["iddia"]==q["iddia"] for b in B): continue
        i=max(int(b["bag_id"][-4:]) for b in B if b["bag_id"].startswith("BG-ibrahim-"))+1
        B.insert(max(j for j,x in enumerate(B) if x["bag_id"].startswith("BG-ibrahim-"))+1,dict(q,bag_id=f"BG-ibrahim-{i:04d}",pasaj_id=p,ayet_bas=ab,ayet_son=an)); n+=1
    # Yalnız aynı eski kanıt dizisi ve karar yeniden üretildiyse düzeltmeyi yinele.
    # Yeni araştırmanın sonucunu veya ek bir tanığı asla ezme.
    dizin = {b["bag_id"]: b for b in B}
    with (IS.parent / "guven-gecmisi.csv").open(encoding="utf-8", newline="") as f:
        for g in csv.DictReader(f):
            b = dizin.get(g["bag_id"])
            if (b and b["taniklar"] == g["taniklar"] and b["guven"] == g["eski_guven"]
                    and b["gerekce"] == g["eski_gerekce"] and b["sonuc"] == "ayakta"):
                b.update(guven=g["yeni_guven"], gerekce=g["yeni_gerekce"])
    with open(f"{V}/baglar.sistem.csv","w",encoding="utf-8",newline="") as f: w=csv.DictWriter(f,al,lineterminator="\n"); w.writeheader(); w.writerows(B)
    print(n,"bağ eklendi")
