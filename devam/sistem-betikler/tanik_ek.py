"""Sure başı/sonu ve zayıf pasaj taramasından çıkan yeni tanıklar. Alıntı, indirilen metinden harekesiyle aynen kesilir."""
import json,re,os
H="/root/ham/"
D={"asur":("ar-tafseer-tahrir-al-tanwir","ibn-asur-tahrir"),"bikai":("nazam-al-durar-al-biqa-i","bikai-nazm"),"razi":("tafsir-al-razi","razi-tefsir"),"hayyan":("al-bahr-al-muhit","ebu-hayyan-bahr"),"atiyye":("al-muharrar-al-wajiz-ibn-atiyyah","ibn-atiyye-muharrer"),"taberi":("ar-tafsir-al-tabari","taberi-tefsir"),"semer":("tafsir-al-samarqandi","semerkandi-bahr"),"vahidi":("al-basit","vahidi-basit"),"sevkani":("fath-al-qadir-al-shawkani","sevkani-feth"),"kesir":("mahasin-al-ta-wil-al-qasimi","kasimi-mehasin"),"zemah":("al-kashshaf-al-zamakhshari","zemahseri-kessaf"),"alusi":("tafsir-al-alusi","alusi-ruh"),"mevsuat":("mawsoo-at-al-tafsir-al-ma-thoor","mevsuat-mesur"),"durr":("al-durr-al-manthur","suyuti-durr"),"kurtubi":("ar-tafseer-al-qurtubi","kurtubi-tefsir")}
HR=re.compile("[\u064b-\u065f\u06d6-\u06ed\u0640]")
def kes(kay,sa,bas,son):
    for d in("tefsir2","cerceve","zayif"):
        f=f"{H}{d}/{D[kay][0]}-{sa.replace(':','-')}.json"
        if os.path.exists(f):
            t=re.sub(r"\s+"," ",re.sub("<[^>]+>"," ",json.load(open(f))["text"])); yer=[i for i,c in enumerate(t) if not HR.match(c)]; y="".join(t[i] for i in yer)
            a=y.find(bas)
            if a<0: continue
            b=y.find(son,a); assert b>=0,(kay,sa,son); b+=len(son); assert b-a<330,(kay,sa,b-a)
            q=t[yer[a]:(yer[b] if b<len(yer) else len(t))]; return re.sub(r"\s+"," ",re.sub(r"صفحة\s*[٠-٩0-9]+|\(p-[٠-٩0-9]+\)"," ",q)).strip()
    raise AssertionError((kay,sa,bas))
# no | pasaj | kaynak | ayet | baş | son | Türkçe | katman | yön | kök | söz | okuma | not
B="bag"; DS="destekler"; Y="yazarin-kendi-sozu"
L=[
(26,"020-009-098","atiyye","20:9","وفي ذكر قصة موسى عليه السلام بأسرها","على جهة التمثيل في أمره","Bu surede Mûsâ kıssasının bütünüyle anlatılması, görevinde gördüğü zorluklara ve insanların inkârına karşı Peygamber'e tesellidir; onun durumuna örnektir",B,DS,"kendi",Y,"İlk sürümdeki tarama notundan geldi, metinden doğrulandı"),
(27,"061-005-005","asur","60:13","فلما نزل الجهاد كره ذلك ناس","وشق عليهم","İbn Abbas: Savaş buyruğu gelince kimi müminler bundan hoşlanmadı, onlara ağır geldi","sebep","bilgi-verir","R-sistem-0004","rivayet","2. ayet için. İbn Âşûr bu rivayeti ayetin dizilişine en uygun sayar"),
(28,"061-005-005","asur","60:13","لو نعلم أحب الأعمال إلى الله لعملنا به فدلهم","فولوا مدبرين","Mukātil b. Hayyân: Müminler 'En sevilen işi bilsek yapardık' dedi; Allah gösterdi, Uhud günü sınandılar ve dönüp kaçtılar","sebep","bilgi-verir","R-sistem-0005","rivayet","2. ayet için. Kelbî de benzerini söyler"),
(29,"033-069-069","mevsuat","33:69","وعظ المؤمنين ألا يؤذوا محمدا فيقولون","موسى","Mukātil b. Süleyman: Allah müminlere, 'Zeyd b. Muhammed' diyerek Muhammed'i incitmemelerini öğütledi; İsrâiloğulları da Mûsâ'yı incitmişti",B,DS,"kendi","adiyla-aktarim","Zeyd'in Peygamber'in oğlu sayılmaması 33:5 ve 33:40'ta da geçer"),
(30,"033-069-069","mevsuat","33:70","قولوا في شأن زينب وزيد سديدا","ما لا يجمل","Mukātil b. Hayyân: Zeyneb ile Zeyd konusunda doğru söz söyleyin, Allah'ın elçisine yakışmayan şeyi yakıştırmayın",B,DS,"kendi","adiyla-aktarim","Bir sonraki ayet (70) için; Sa'lebî'den aktarılır"),
(31,"033-069-069","razi","33:69","وذلك مثل من لم يرض بقسمة النبي","وغير ذلك","Peygamber'in paylaştırmasına ve ganimeti kimine vermesine razı olmamak gibi",B,"farkli-gorus","kendi",Y,"İnkâr sayılmayan incitmeye örnek olarak"),
(2,"028-003-046","bikai","28:85","في إعادته إلى البلد","بلاد العرب","Bu surede anlatılan, Mısır'dan çevresini gözeterek korkuyla çıkıp sonra geri döndürülen Mûsâ'nın hâli bu ayete hazırlıktır",B,DS,"kendi",Y,"Peygamber'in Mekke'den çıkıp dönmesi için; ayetin sözü 28:7 ile ortak: 'geri döndüreceğiz'"),
(3,"028-003-046","asur","28:85","بعد أن قدم لذلك","من المعرضين","Bundan önce Mûsâ'nın elçiliği, iki elçinin durumu karşılaştırılıp ders alınsın diye anlatıldı",B,DS,"kendi",Y,""),
(4,"028-003-046","asur","28:13","من الإيماء إلى تذكير المؤمنين","لا مفر لهم منه","Müminlere yardımın bir süre sonra geleceği hatırlatılıyor, müşriklere tehditten kaçış olmadığı söyleniyor",B,DS,"kendi",Y,"28:13'teki 'Allah'ın sözünün gerçek olduğunu bilsin' sözü için"),
(5,"010-075-093","razi","10:83","وإنما ذكر تعالى ذلك تسلية","أسوة","Muhammed'i teselli için söylendi; kavminin yüz çevirmesine üzülüyordu, önceki peygamberlerde ona örnek var",B,DS,"kendi",Y,"83. ayet için"),
(6,"028-003-046","mevsuat","28:85","لما خرج النبي ﷺ من مكة فبلغ الجحفة","لرادك إلى معاد","Peygamber Mekke'den çıkıp Cuhfe'ye varınca Mekke'yi özledi; Allah 'Seni dönülecek yere döndürecek' ayetini indirdi","sebep","bilgi-verir","R-sistem-0002","rivayet","Kıssa için değil, surenin 85. ayeti için söylenir"),
(7,"028-003-046","durr","28:85","من طرق عن ابن عباس","إلى مكة","İbn Abbas: 'dönülecek yer' Mekke'dir",B,DS,"R-sistem-0003","rivayet","Buhârî 4773'te de vardır. Ahiret, cennet ve ölüm diyen rivayetler de var"),
(8,"021-048-050","hayyan","21:45","وفيه تسلية للرسول","عليه السلام","Peygamber'e teselli: Yahudilerin ataları Mûsâ'ya ineni nasıl inkâr ettiyse, müşrikler de bunu inkâr ediyor",B,DS,"kendi",Y,"50. ayet için"),
(9,"020-009-098","hayyan","20:99","وهي الإعلام بأخبار الأمم","قاست الرسل منهم","Geçmiş toplulukların haberleri, teselli bulsun ve elçilerin neler çektiğini bilsin diye bildirildi",B,DS,"kendi",Y,"99. ayet için"),
(10,"011-096-099","asur","10:109","وضرب مثل لفريقي","ينبغي منه الحذر","Yok olan topluluklar ve Mûsâ'nın elçiliği, ibret alınsın ve sakınılsın diye üstü kapalı biçimde anlatıldı",B,DS,"kendi",Y,"İbn Âşûr'un Hûd girişi; kullanılan metinde 10:109'un sonunda duruyor. Hedef Arap müşrikleridir"),
(11,"011-110-110","asur","10:109","ثم عرض باستئناس","أوتيه","Ardından Mûsâ'nın kavminin kitapta ayrılığa düşmesiyle Peygamber teselli edildi",B,DS,"kendi",Y,"Hûd girişi"),
(12,"011-096-099","bikai","11:102","ولما كان المقصود من ذلك رمي قلوب العرب","عمى التقليد","Amaç, Arapların yüreğini tehditle sarsmak, onları körü körüne uymaktan vazgeçirmektir",B,DS,"kendi",Y,"102. ayet için"),
(13,"045-016-017","asur","44:59","وذلك تثبيت للرسول","لا تسلم من مخالف","Peygamber'i güçlendirmektir: dininin kavmiyle durumu, Mûsâ'nın dininin durumu gibidir, karşı çıkan eksik olmaz",B,DS,"kendi",Y,"Câsiye girişi; kullanılan metinde 44:59'un sonunda duruyor"),
(14,"061-005-005","asur","61:5","ويناسب أن تكون هذه الآية تحذيرا","في مكانهم","Bu ayetin, elçinin buyruğuna karşı gelmekten sakındırması ve okçuların yerinde durmadığı Uhud'daki yenilgiden ders olması uygundur",B,DS,"kendi",Y,"İbn Âşûr birkaç ihtimal sayar; bunu olası görür, rivayet göstermez"),
(15,"061-005-005","asur","61:5","فيجوز أن تكون الجملة معترضة","موجها إلى المنافقين","Söz, Peygamber'i incitenlere dokundurma olabilir; o zaman ikiyüzlülere yöneliktir",B,"farkli-gorus","kendi",Y,"Aynı yerde müminleri uyardığı ihtimali de sayılır"),
(16,"061-005-005","semer","61:5","قالوا بعد ما فروا يوم أحد","تقولون ما لا تفعلون","Sahabe Uhud günü kaçtıktan sonra 'En sevilen işi bilsek yapardık' dedi; 'Yapmayacağınızı niçin söylüyorsunuz' indi","sebep","bilgi-verir","kendi","adsiz-aktarim","2. ayet için; zincir yok. Hemen ardından sözün Uhud'dan önce söylendiği görüşünü de verir"),
(17,"050-013-013","zemah","50:12","وفيه تسلية لرسول الله","وتهديد لهم","Allah'ın elçisine teselli, onlara tehdit var",B,DS,"kendi",Y,""),
(18,"089-010-014","razi","89:6","والمقصود من ذكر الله تعالى حكايتهم","على الإيمان","Amaç, inkârcıları Âd, Semûd ve Firavun'u yok eden tutumdan caydırmak, inananları imanda sağlam tutmaktır",B,DS,"kendi",Y,""),
(19,"004-153-155","atiyye","4:153","على جهة التسلية لمحمد","وعرض الأسوة","Muhammed'i teselli etmek ve ona örnek göstermek için",B,DS,"kendi",Y,"'Mûsâ'dan bundan daha büyüğünü istemişlerdi' sözü için"),
(20,"018-060-082","bikai","18:60","ومن إرشاد من استنكف","ليقتبس من علمه","Yoksul müminlerle oturmaya tenezzül etmeyenlere, Allah'la konuşan Mûsâ'nın bile öğrenmek için Hızır'ın ardından gittiği gösteriliyor",B,DS,"kendi",Y,"Aynı amacı Râzî de söyler; iki metin arasında ortak altı kelimelik dizi yok"),
(21,"018-060-082","bikai","18:60","ومن تبكيت اليهود بقولهم لقريش","فليس بنبي","Kureyş'e 'Bilmezse peygamber değildir' diyen Yahudiler de susturuluyor",B,DS,"kendi",Y,"Mûsâ'nın da bilmediği şeyler olduğu gösterilerek"),
(22,"046-029-032","taberi","46:29","مقرعا كفار قريش","الجن","Kureyş inkârcılarını, cinlerin inandığı şeyi inkâr ettikleri için azarlayarak",B,DS,"kendi",Y,""),
(23,"041-045-045","sevkani","41:45","يتضمن تسلية رسول الله","في القرآن","Kavminin inkârına ve Kur'an'a dil uzatmasına üzülen Peygamber'e teselli içerir",B,DS,"kendi",Y,""),
(24,"023-045-049","bikai","23:45","وزاد في التسلية","هارون","'Kardeşi Hârûn'u da' diyerek teselliyi artırdı",B,DS,"kendi",Y,""),
(25,"027-007-014","hayyan","27:7","وفي هذا تمثيل لكفار قريش","من كان قبلهم","Bozguncu ve üstünlük taslayan Kureyş inkârcılarına örnek ve uyarı",B,DS,"T-kissa-0290","adsiz-aktarim","İbn Atıyye'nin sözünü yineliyor"),

]
def tanik():
    o=[]
    for n,p,k,a,b,s,tr,kt,yo,kok,soz,nt in L:
        if b is None: continue
        o.append(dict(tanik_id=f"T-sistem-{n:04d}",pasaj_id=p+"-musa",katman=kt,kaynak_id=D[k][1],yer=("10:109 tefsiri sonu (Hûd girişi)" if a=="10:109" else "44:59 tefsiri sonu (Câsiye girişi)" if a=="44:59" else "60:13 tefsiri sonu (Saf girişi)" if a=="60:13" else a+" tefsiri"),asil_metin=kes(k,a,b,s),turkce=tr,soz_kimin=soz,kok=kok,yon=yo,okuma="cumle-okundu",**{"not":nt}))
    return o
if __name__=="__main__":
    for r in tanik(): print(r["tanik_id"],r["pasaj_id"],r["yer"],"|",r["asil_metin"],"|",r["turkce"],"\n")
