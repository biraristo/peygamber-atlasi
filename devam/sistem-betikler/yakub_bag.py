"""Ya'kûb bağları. 19:6 dışındaki bölümler İbrâhim, Mûsâ ya da Yûsuf bölümlerinin içindedir; hüküm onlardan taşınır (soy_ortak.py)."""
from soy_ortak import *
i=lambda x:x+"-ibrahim"; Yu="012-003-111-yusuf"; m3="003-093-093"; k="012-004-100"
M1,D1=vasiyet("002-132-133","s238 s239","o4 o759")
M2,D2=medine("Ya'kûb'un",("o320 o755","o14 o893","","28","77"))
q=M2[3]; M2[3]=(*q[:6],birles("89 o121 o929",q[6]),*q[7:])
MU=M1+M2+enam("Ya'kûb'un",("140 o1873","123 o1857"))+[
muh(m3,m3+"-musa",E,"61 o897",idd="Ya'kûb'un kendine yasakladığı yiyecek üzerinden, Yahudilerden Tevrat'ı getirip okumaları isteniyor."),
muh("011-071-071",i("011-069-076"),P,idd="Ya'kûb'un müjdelenmesi, öbür kıssalarla birlikte Peygamber'in yüreğini pekiştirmek için anlatılıyor."),
muh("011-071-071",i("011-069-076"),K,"585 589",idd="Mekkelilere, istedikleri melek inişinin Allah'a zor olmadığı ve elçiye karşı gelenleri İbrâhim'in yakınlığının bile kurtarmadığı söyleniyor.",ger="İbn Âşûr ile Bikāî bunu 69-73 için söyler, 71. ayetteki müjde için ayrı bir söz bulunmadı. Bikāî 'Yanında bir melek gelseydi ya' (12) diyenlere bağlar."),
muh(k,Yu,P,"",idd="Peygamber'e, bu kıssanın ona vahiyle bildirildiği söyleniyor.",ger="Kıssa ona seslenerek açılır ve biter: 'Sana kıssaların en güzelini anlatıyoruz' (3), 'Bunlar sana vahyettiğimiz gayb haberleridir; sen yanlarında değildin' (102)."),
muh(k,Yu,P,"o33",n=1,idd="Kendi ailesi içinde acı çeken Ya'kûb ile Yûsuf, yakınlarından düşmanlık gören Peygamber'e teselli oluyor.",ger="İbn Âşûr Ya'kûb'u adıyla anar: ikisi de kendi yakınlarından çekti. Taberî, İbn Atıyye, Râzî ve İbn Kesîr aynı teselliyi Yûsuf ile kardeşleri üzerinden kurar. Benzetmeyi ayet kendisi kurmaz."),
muh(k,Yu,K,"",ger="102-111. ayetler onlara döner. Sözün kıssadaki Ya'kûb'a özgü bir yönü yoktur."),
muh(k,Yu,E,"y39"),
("019-006-006","-",P,"ayette-acik","yuksek","ayakta","s240","","Zekeriyyâ'nın 'Bana ve Ya'kûb ailesine mirasçı olsun' yakarışı, Peygamber'e Rabbinin rahmeti olarak anlatılıyor.","Bölüm ona seslenerek açılır: 'Rabbinin, kulu Zekeriyyâ'ya rahmetini anmadır' (2). Mukātil bu sözü 'ey Muhammed' diye açıklar. Ya'kûb burada yalnız soy adıyla geçer; ayeti belli bir güne bağlayan söz taramada görülmedi.","2. ayetteki 'Rabbinin' sözünün Peygamber'e seslenmediği gösterilirse."),
muh("019-049-050",i("019-041-050"),P,idd="Peygamber'den İbrâhim'i, ona İshak ile Ya'kûb'un verilişiyle birlikte anması isteniyor.",ger="Buyruk bölümün başındadır: 'Kitapta İbrâhim'i de an' (41); 49-50 o anlatımın sonudur."),
muh("019-049-050",i("019-041-050"),P,"o75 o784",n=1,idd="Yakınlarından ayrılan İbrâhim'e İshak ile Ya'kûb'un verilmesi, kavminden sıkıntı gören Peygamber'e umut oluyor.",ger="İbn Atıyye çocukların ayrılığa karşılık ve avuntu olduğunu yazar; Bikāî, İbn Âşûr ve Derveze teselliyi bütün bölüm için söyler. 49. ayet için Peygamber'in adını anan ayrı bir söz görülmedi."),
muh("019-049-050",i("019-041-050"),K,"o402"),
muh("019-058-059",i("019-058-059"),E),
muh("019-058-059",i("019-058-059"),K),
("021-072-073","-",P,"mufessir","orta","ayakta","o410 s114 o421","","Allah'ın elçilerine nasıl yardım ettiği gösterilerek Peygamber'e teselli veriliyor.","İbn Âşûr, İbn Atıyye ve İbnü'z-Zübeyr (Bikāî aktarır) söyler; sözleri suredeki bütün peygamberler içindir, Ya'kûb'a özgü değildir.","Dizinin teselli değil yalnız uyarı için kurulduğu gösterilirse."),
("021-072-073","-",K,"mufessir","orta","ayakta","o1896 s114","","Araplara, ataları İbrâhim'in, İshak'ın ve Ya'kûb'un iyilikleri yüzünden korunduğu hatırlatılıyor.","Derveze bu bölüm için adlarını anarak söyler; İbn Atıyye suredeki bütün peygamberler için Kureyş'e uyarı görür.","Bölümde Araplara dönük bir yön olmadığı gösterilirse."),
muh("029-027-027",i("029-016-027"),K,ger="İbn Âşûr ile Taberî bunu 18. ayet için söyler. 27. ayette Ya'kûb'u o güne bağlayan ayrı bir söz taramada görülmedi."),
muh("029-027-027",i("029-016-027"),P,idd="Kavmini bırakan İbrâhim'e İshak ile Ya'kûb'un verilmesi, yalanlanan Peygamber'e teselli ve örnek oluyor.",ger="Ebû Hayyân ile Bikāî teselliyi bütün kıssa için söyler; 27. ayete özgü değildir."),
muh("029-027-027",i("029-016-027"),I),
muh("038-045-047",i("038-045-047"),P,"o429 o1217 o1231"),
]
DO=D1+D2+[
don(m3,m3+"-musa",E,"KS-yahudi-tartisma","61 o897"),
dict(p=m3,r="-",d="olay",m=E,day="rivayet",s="gosterilemedi",g="dusuk",t="58",k="",tr="TR-003-9",h="O-yahudi-konusmalari",id="Ayet, Yahudilerin 'Hem İbrâhim'in yolundayım diyorsun hem deve eti yiyorsun' demesi üzerine indi.",ger="Söz ayete uyar, ama Kelbî ile Ebû Revk'tan zincirsiz gelir. Derveze bu rivayetin sahih kitaplarda bulunmadığını, içerikle ise uyuştuğunu yazar (T-okuma-0899). Tartışma dönemi bağı bu rivayete muhtaç değildir, ayetin kendisine dayanır.",bd="",ae="Yiyecek yasağı ve 'Tevrat'ı getirin' sözü (93)",yo="Zinciri sağlam bir yol bulunursa.",ra="Ayet, süren yiyecek tartışmasının bir parçası olabilir; tek bir konuşma gerekmez."),
don(k,Yu,I,"O-kissa-istegi"),
don(k,Yu,P,"KS-akraba-dusmanligi","o33",idd="Ya'kûb'un kendi çocuklarından çektiği, Peygamber'in yakın akrabasından düşmanlık gördüğü yılların karşılığıdır."),
don(k,Yu,K,"O-yesrib-sorusu","y39"),
don(k,Yu,P,"O-huzun-yili",idd="Ya'kûb'un oğlundan ayrı kalma acısı, Peygamber'in Hatice ile Ebû Tâlib'i yitirdiği günlerin karşılığıdır."),
don(k,Yu,I,"KS-yurt-arayisi","o34"),
don("019-058-059",i("019-058-059"),E,"O-yesrib-sorusu","688"),
]
OL=[]; RV=[RV25]
