"""İshak, Ya'kûb, İsmâil ve Hârûn için ortak bölümler. Aynı ayetlerin İbrâhim, Mûsâ ve Yûsuf kayıtlarındaki hüküm okunup aynen taşınır.
Böylece aynı ayet iki peygamberin altında iki ayrı hüküm almaz. Metin her peygamber için ayrıca yazılabilir, tanıklar birleşir."""
from yol import *
import csv,re
E="ehl-i-kitap"; P="peygamber"; I="muminler"; K="karsi-cikanlar"
with open(f"{KOK}/sistem/veri/baglar.sistem.csv",encoding="utf-8",newline="") as f: B=list(csv.DictReader(f))
ON=[("T-okuma-","o"),("T-sistem-","s"),("T-musa-","m"),("T-yayin-","y"),("T-tarih-","t"),("T-kissa-","")]
def kis(t): return " ".join(next(k+str(int(x[len(o):])) for o,k in ON if x.startswith(o)) for x in t.split(";") if x)
def birles(a,b): return " ".join(dict.fromkeys((a+" "+b).split()))
def bul(src,m,h="",n=0):
    r=[b for b in B if b["pasaj_id"]==src and b["muhatap"]==m and b["kosul_id"]+b["olay_id"]==h]; assert len(r)>n,(src,m,h,n); return r[n]
def ay(p,b):
    """Kaynak bağın ayet aralığı bu bölümün yalnız bir kısmına düşüyorsa o kısmı verir."""
    lo,hi=int(p[4:7]),int(p[8:11])
    if not b["ayet_bas"]: return "-"
    x,y=max(lo,int(b["ayet_bas"])),min(hi,int(b["ayet_son"]))
    return f"{x}-{y}" if x<=y and (x,y)!=(lo,hi) else "-"
def da(gen): return gen+(" de" if gen[-2] in "ei" else " da")
def muh(p,src,m,ta="",n=0,idd=None,ger=None,k="",yo=None):
    b=bul(src,m,"",n); return (p,ay(p,b),m,b["dayanak"],b["guven"],b["sonuc"],birles(ta,kis(b["taniklar"])),birles(k,kis(b["karsi_taniklar"])),idd or b["iddia"],ger or b["gerekce"],yo or b["yanlis_olur"])
def don(p,src,m,h,ta="",idd=None,ger=None,k="",r=None):
    b=bul(src,m,h); return dict(p=p,r=r or ay(p,b),d=b["duzey"],m=m,day=b["dayanak"],s=b["sonuc"],g=b["guven"],t=birles(ta,kis(b["taniklar"])),k=birles(k,kis(b["karsi_taniklar"])),tr=b["tarih_id"],h=h,id=idd or b["iddia"],ger=ger or b["gerekce"],bd=b["baska_donemler"],ae=b["ayirt_edici_oge"],yo=b["yanlis_olur"],ra=b["rakip_aciklama"])
def medine(gen,t):
    """2:135-141, 3:84 ve 4:163-165. gen: İshak'ın; t: peygamberin kendi tanıkları"""
    a,b,c="002-135-141","003-084-084","004-163-165"
    MU=[muh(a,a+"-ibrahim",E,t[0],idd=f"'Yahudi ya da Hristiyan olun' diyenlere, {gen} ne Yahudi ne Hristiyan olduğu söyleniyor.",ger="Onların sözü ayette aktarılır (135). 140. ayet adları tek tek sayarak sorar: 'Yoksa İbrâhim, İsmâil, İshak, Ya'kûb ve torunları Yahudi ya da Hristiyan mıydı diyorsunuz?'"),
        muh(b,b+"-ibrahim",E,t[1]),
        muh(c,c+"-ibrahim",P,t[2],idd=f"Peygamber'e gelen vahyin, {da(gen)} içinde olduğu önceki peygamberlere gelenle aynı türden olduğu bildiriliyor.",ger="Ayet 'Nûh'a ve ondan sonraki peygamberlere vahyettiğimiz gibi sana da vahyettik' der, sonra adları sayar (163)."),
        muh(c,c+"-ibrahim",E,t[2])]
    DO=[don(a,a+"-ibrahim",E,"KS-yahudi-tartisma",t[0],idd=f"{gen} Yahudi ya da Hristiyan sayılmasına verilen cevap, Medine'de Kitap ehliyle süren tartışmanın parçasıdır."),
        don(a,a+"-ibrahim",E,"O-necran",t[3]),don(a,a+"-ibrahim",E,"O-yahudi-konusmalari"),don(c,c+"-ibrahim",E,"O-yahudi-konusmalari",t[4])]
    return MU,DO
def vasiyet(p,ta,s):
    """2:133: Mukātil'in iniş sözü. ta: iki yeni tanık; s: Derveze, Zemahşerî"""
    MU=[muh(p,"002-124-134-ibrahim",E,s)]
    DO=[don(p,"002-124-134-ibrahim",E,"KS-yahudi-tartisma",s),
        dict(p=p,r="-" if p[4:7]==p[8:11] else "133-133",d="olay",m=E,day="rivayet",s="gosterilemedi",g="dusuk",t=ta,k="",tr="TR-002-9",h="O-yahudi-konusmalari",
         id="Ayet, Yahudilerin Peygamber'e 'Ya'kûb öldüğü gün oğullarına Yahudiliği vasiyet etmedi mi?' demesi üzerine indi.",
         ger="Söz ayete çok iyi uyar ve 140. ayet böyle bir iddiayı gerçekten aktarır. Ama rivayet Mukātil'de zincirsizdir; Vâhidî, İbnü'l-Cevzî ve Âlûsî hep onu yineler. İbn Âşûr da 'senetsiz' olduğunu yazar. Bu yüzden belli bir konuşmaya bağlanmadı; tartışma dönemi bağı ayrıca ayaktadır.",
         bd="",ae="'Yoksa Ya'kûb ölürken siz orada mıydınız?' (133); böyle bir iddiaya cevap gibi durur",yo="Zinciri sağlam bir yol bulunursa.",ra="Söz ayetin kendisinden çıkarılmış bir açıklama olabilir.")]
    return MU,DO
def enam(gen,ta):
    a="006-084-090"
    return [muh(a,a+"-yusuf",P,ta[0],idd=f"Peygamber'e, {da(gen)} içinde olduğu elçilerin yoluna uyması söyleniyor."),
            muh(a,a+"-yusuf",K,ta[1],idd="Mekkelilere, bu elçiler ortak koşsaydı yaptıklarının boşa gideceği ve Muhammed'in onların yolunda geldiği söyleniyor.")]
RV25=dict(rivayet_id="R-sistem-0025",ozet="Yahudiler Peygamber'e 'Ya'kûb'un öldüğü gün oğullarına Yahudiliği vasiyet ettiğini bilmiyor musun?' dedi; 2:133 indi",asil_metin="أن اليهود قالوا للنبي ﷺ: يا محمد، ألست تعلم أن يعقوب يوم مات أوصى بنيه بدين اليهودية؟ فأنزل الله",ilk_soyleyen="Mukātil b. Süleyman",tabaka="daha-sonraki",isnad="zincirsiz",sihhat="hukum-bulunamadi",kalip="olay-uzerine-indi",olay_id="O-yahudi-konusmalari",siyak_uyumu="uyumlu",tarih_celiskisi="yok",**{"not":"İbn Âşûr: Vâhidî ile Begavî senetsiz anar"})
def vahiy(gen,t):
    """4:163-165, yalnız bu bölümü olan peygamberler için. t: Peygamber'e, Kitap ehline ve olaya ait kendi tanıkları"""
    c="004-163-165"
    return [muh(c,c+"-ibrahim",P,t[0],idd=f"Peygamber'e gelen vahyin, {da(gen)} içinde olduğu önceki peygamberlere gelenle aynı türden olduğu bildiriliyor.",ger="Ayet 'Nûh'a ve ondan sonraki peygamberlere vahyettiğimiz gibi sana da vahyettik' der, sonra adları sayar (163)."),
            muh(c,c+"-ibrahim",E,t[1])],[don(c,c+"-ibrahim",E,"O-yahudi-konusmalari",t[2])]
def huzun(p,t):
    """Enbiyâ 78-90: Derveze'nin 'üzüntü yılı' tahmini, İsmâil'deki hükümle aynı"""
    return don(p,"021-085-086-ismail",P,"O-huzun-yili",t)
def hristiyan(p,t,n):
    """Âl-i İmrân 33-41: Îsâ kıssasının girişi. t: Derveze, İbn Kesîr; n: Necran tanıkları"""
    s="003-042-063-isa"
    MU=[(p,"-",E,"mufessir","orta","ayakta",t,"","Îsâ'nın tanrı olduğunu söyleyenlerle tartışılırken, onun ailesindeki olağanüstü doğumların da Allah'ın işi olduğu gösteriliyor.","Kıssa kesilmeden Îsâ'ya ve 'Bu konuda seninle tartışana de ki' (61) sözüne varır. Derveze ile Taberî'den aktaran İbn Kesîr bölümün bütününü bu tartışmaya bağlar. Tartışma sözü bu ayetlerin kendisinde değil, birkaç ayet sonradır; güven bu yüzden orta.","33-41. ayetlerin 42-63'ten ayrı indiği gösterilirse.")]
    DO=[{**don(p,s,E,"KS-hristiyan-tartisma",t),"day":"mufessir","id":"Zekeriyyâ ve Yahyâ kıssası, Medine'de Îsâ'nın konumu üzerine tartışılırken indi.","ger":"Tartışmayı aynı kıssanın sonundaki 61. ayet anar. Karşıdakilerin kim olduğu adıyla yazılmaz. Bağ yıl vermez."},
        {**don(p,s,E,"O-necran",n),"id":"Zekeriyyâ ve Yahyâ kıssası, Necran'dan gelen Hristiyan heyetiyle tartışma üzerine indi."}]
    return MU,DO
