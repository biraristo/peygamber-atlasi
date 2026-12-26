"""İsmâil bağları. 19:54-55, 21:85-86 ve 38:48 İsmâil'e özgüdür; ötekilerin hükmü İbrâhim'den taşınır (soy_ortak.py)."""
from soy_ortak import *
i=lambda x:x+"-ibrahim"; b="002-125-133"; s=i("002-124-134"); w="014-037-039"; z="037-099-111"
M1,D1=vasiyet(b,"s243 s244","")
M2,D2=medine("İsmâil'in",("o318 o753","o12 o891","","26","75"))
q=M2[3]; M2[3]=(*q[:6],birles("87 o117 o927",q[6]),*q[7:])
MU=M1+M2+enam("İsmâil'in",("152 o1883","135 o1867"))+[
muh(b,s,K,"o2",idd="Mekke müşriklerine, soyundan geldikleri İbrâhim ile İsmâil'in bu evi yalnız Allah için yaptığı hatırlatılıyor."),
("002-135-141","136-140",K,"mufessir","dusuk","ayakta","o321","","İsmâil'in adının İbrâhim'in hemen ardından sayılması, ondan gelen Arapları da İbrâhim'in yoluna bağlıyor.","Yalnız Harâllî söyler, Bikāî aktarır.","Sıralamanın bir amaç taşımadığı gösterilirse."),
muh(w,i("014-035-041"),K,"o35 s245 s246",idd="Kureyş'e, Mekke'ye yerleştirilmelerinin atalarının duasıyla gelen bir nimet olduğu hatırlatılıyor ve buna nankörlük etmeleri kınanıyor.",ger="Bikāî, Ebû Hayyân ve Şevkânî doğrudan bu yerleşmeyi (37) anar; İbn Kesîr ile İbn Âşûr bütün bölüm için söyler. Hemen önünde 'Allah'ın nimetini nankörlükle değiştirenler' (28) anlatılır."),
muh(w,i("014-035-041"),P),
("019-054-055","-",P,"ayette-acik","yuksek","ayakta","s247","","Peygamber'den İsmâil'i kitapta anması isteniyor.","Buyruk ayettedir: 'Kitapta İsmâil'i de an' (54).","Ayetin sözü yanlış çevrilmişse; bağ doğrudan bu söze dayanır."),
("019-054-055","-",K,"mufessir","orta","ayakta","s247 o164 o403","","Mekkelilere, soyundan gelmekle övündükleri İsmâil'in de insan bir elçi olduğu ve ailesine namazı buyurduğu anlatılıyor.","Mukātil ile Süddî 'Mekkelilere anlat' der. Bikāî, Kureyş'in İsmâil'i elçi saydığını, bu yüzden 'Sen de insansın' itirazının düştüğünü yazar. İbn Âşûr suredeki övgülerde yoldan ayrılan torunların kınandığını söyler.","Anmanın Mekkelilere okunmak için olmadığı gösterilirse."),
("019-054-055","-",P,"mufessir","dusuk","ayakta","o165","","Sözünü 'Allah dilerse' diyerek veren İsmâil örnek gösterilip, Peygamber'e 'Yarın yaparım' dememesi öğretiliyor.","Yalnız Bikāî söyler; Kehf 23-24'ü buraya getirir. Meryem suresinde böyle bir söz yoktur.","Bağı başka tefsirlerin de kurmadığı kesinleşirse."),
("021-085-086","-",P,"mufessir","orta","ayakta","o414 o1547 o1586 s114","","Sabreden İsmâil ile öbür elçiler, baskı gören Peygamber'e örnek ve teselli oluyor.","İbn Âşûr, İbn Atıyye ve Derveze ayrı ayrı söyler; sözleri suredeki bütün peygamberler içindir. Ayet üçünü 'Hepsi sabredenlerdendi' diye över (85), bu övgüyü Peygamber'in durumuna kendisi bağlamaz.","Dizinin teselli değil yalnız uyarı için kurulduğu gösterilirse."),
muh(z,i("037-083-113"),P,"o210"),
(z,"102-107",E,"mufessir","dusuk","ayakta","798","","Kitap ehliyle ayrılık çıkmasın diye kurban edilecek oğlun adı verilmiyor.","Yalnız İbn Âşûr söyler. Kurbanın İsmâil mi İshak mı olduğu ilk kuşaklarda da tartışmalıdır; ayet ad vermez.","Adın başka bir nedenle anılmadığı gösterilirse."),
("038-048-048","-",P,"ayette-acik","yuksek","ayakta","s248 815 o430 o1218","","Sabretmesi istenen Peygamber'e İsmâil örnek veriliyor.","'Söylediklerine sabret ve kulumuz Dâvûd'u an' (17) ile başlayan dizi 'İsmâil'i, Elyesa'ı ve Zülkifl'i de an' (48) diye sürer. Taberî bunu 'onları örnek al' diye açıklar.","48. ayetteki 'an' buyruğunun 17. ayetteki diziyle bağı olmadığı gösterilirse."),
("038-048-048","-",K,"mufessir","orta","ayakta","816 o430","","Mekkelilere de iyi kulların anılmasıyla öğüt veriliyor.","Taberî hemen ardından gelen 'Bu bir öğüttür' (49) sözünü 'sana ve kavmine' diye açıklar. Râzî kıssaların inkârcıları inattan döndürmek için de anlatıldığını yazar.","49. ayetteki 'öğüt' sözünün yalnız Peygamber'e dönük olduğu gösterilirse."),
]
DO=D1+D2+[
don(b,s,E,"O-kible","o1680"),
don(b,s,I,"O-omer-makam"),
dict(p="021-085-086",r="-",d="olay",m=P,day="mufessir",s="gosterilemedi",g="dusuk",t="o1573",k="",tr="TR-021-9",h="O-huzun-yili",id="Kurtarılan elçiler dizisi, Hatice ile Ebû Tâlib'in ölümünden sonraki sıkıntılı günlerde indi.",ger="Yalnız Derveze söyler, 'olabilir' der. Yılı dizinin teselli tonundan çıkarır; bu döngüdür.",bd="",ae="yok",yo="Surenin 619'dan sonra indiği kıssadan bağımsız bir kanıtla gösterilirse.",ra="Teselli Mekke'nin bütün baskı yıllarına uyar."),
don(z,i("037-083-113"),P,"KS-oldurme-plani","o208 o210"),
]
OL=[]; RV=[RV25]
