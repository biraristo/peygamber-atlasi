"""İshak bağları. Bölümlerin hepsi İbrâhim, Mûsâ ya da Yûsuf bölümlerinin içindedir; hüküm onlardan taşınır (soy_ortak.py)."""
from soy_ortak import *
i=lambda x:x+"-ibrahim"
M1,D1=vasiyet("002-133-133","s236 s237","o3 o760")
M2,D2=medine("İshak'ın",("o319 o754","o13 o892","","27","76"))
q=M2[3]; M2[3]=(*q[:6],birles("88 o116 o928",q[6]),*q[7:])
MU=M1+M2+enam("İshak'ın",("139 o1872","122 o1856"))+[
muh("011-071-071",i("011-069-076"),P,idd="İshak'ın ve ardından Ya'kûb'un müjdelenmesi, öbür kıssalarla birlikte Peygamber'in yüreğini pekiştirmek için anlatılıyor."),
muh("011-071-071",i("011-069-076"),K,"584 588",idd="Mekkelilere, istedikleri melek inişinin Allah'a zor olmadığı ve elçiye karşı gelenleri İbrâhim'in yakınlığının bile kurtarmadığı söyleniyor.",ger="İbn Âşûr ile Bikāî bunu 69-73 için söyler, 71. ayetteki müjde için ayrı bir söz bulunmadı. Bikāî 'Yanında bir melek gelseydi ya' (12) diyenlere bağlar."),
muh("012-006-006",i("012-006-006"),P,idd="Peygamber'e anlatılan Yûsuf kıssasında, İbrâhim'e ve İshak'a tamamlanan nimet anılıyor.",ger="'Sana en güzel kıssayı anlatıyoruz' (3), 'Bunlar sana bildirdiğimiz gizli haberlerdendir' (102). İshak burada yalnız adıyla geçer; Bikāî ile İbn Kesîr'in açıklamasında güne bağlayan bir söz görülmedi."),
muh("012-006-006",i("012-006-006"),K),
muh("012-038-038",i("012-038-038"),P),
muh("012-038-038",i("012-038-038"),K,ger="Üç müfessir bunu bütün kıssa için söyler. 38. ayet için Mekkelilere ayrı bir söz taramada görülmedi."),
muh("014-039-039",i("014-035-041"),K,idd="Mekkelilere, ataları İbrâhim'in İsmâil ile İshak için yalnız Allah'a şükrettiği hatırlatılıyor.",ger="İbn Kesîr ile İbn Âşûr bağı 35-41'in bütünü için kurar. 39. ayette İshak'ı o güne bağlayan ayrı bir söz taramada görülmedi."),
muh("014-039-039",i("014-035-041"),P),
muh("019-049-050",i("019-041-050"),P,idd="Peygamber'den İbrâhim'i, ona İshak ile Ya'kûb'un verilişiyle birlikte anması isteniyor.",ger="Buyruk bölümün başındadır: 'Kitapta İbrâhim'i de an' (41); 49-50 o anlatımın sonudur."),
muh("019-049-050",i("019-041-050"),P,"o74 o783",n=1,idd="Yakınlarından ayrılan İbrâhim'e İshak ile Ya'kûb'un verilmesi, kavminden sıkıntı gören Peygamber'e umut oluyor.",ger="İbn Atıyye çocukların ayrılığa karşılık ve avuntu olduğunu yazar; Bikāî, İbn Âşûr ve Derveze teselliyi bütün bölüm için söyler. 49. ayet için Peygamber'in adını anan ayrı bir söz görülmedi."),
muh("019-049-050",i("019-041-050"),K,"o401"),
("021-072-073","-",P,"mufessir","orta","ayakta","o409 s114 o421","","Allah'ın elçilerine nasıl yardım ettiği gösterilerek Peygamber'e teselli veriliyor.","İbn Âşûr, İbn Atıyye ve İbnü'z-Zübeyr (Bikāî aktarır) söyler; sözleri suredeki bütün peygamberler içindir, İshak'a özgü değildir.","Dizinin teselli değil yalnız uyarı için kurulduğu gösterilirse."),
("021-072-073","-",K,"mufessir","orta","ayakta","o1895 s114","","Araplara, ataları İbrâhim'in, İshak'ın ve Ya'kûb'un iyilikleri yüzünden korunduğu hatırlatılıyor.","Derveze bu bölüm için adlarını anarak söyler; İbn Atıyye suredeki bütün peygamberler için Kureyş'e uyarı görür.","Bölümde Araplara dönük bir yön olmadığı gösterilirse."),
muh("029-027-027",i("029-016-027"),K,ger="İbn Âşûr ile Taberî bunu 18. ayet için söyler. 27. ayette İshak'ı o güne bağlayan ayrı bir söz taramada görülmedi."),
muh("029-027-027",i("029-016-027"),P,idd="Kavmini bırakan İbrâhim'e İshak ile Ya'kûb'un verilmesi, yalanlanan Peygamber'e teselli ve örnek oluyor.",ger="Ebû Hayyân ile Bikāî teselliyi bütün kıssa için söyler; 27. ayete özgü değildir."),
muh("029-027-027",i("029-016-027"),I),
muh("037-112-113",i("037-083-113"),K,"o212",ger="İbn Âşûr ile Ebû Hayyân ayrı ayrı söyler: 'Soylarından iyi de var, kendine açıkça kötülük eden de' (113). İbn Âşûr bunu Mekke'nin inananları ile müşriklerine örnek sayar."),
muh("037-112-113",i("037-083-113"),E),
muh("037-112-113",i("037-083-113"),P,"o209"),
muh("038-045-047",i("038-045-047"),P,"o428 o1216 o1230"),
]
DO=D1+D2+[don("037-112-113",i("037-083-113"),P,"KS-oldurme-plani","o209",idd="İbrâhim'in ve soyunun kıssası, Peygamber'in Mekke'den çıkışına işaret ediyor.")]
OL=[]; RV=[RV25]
