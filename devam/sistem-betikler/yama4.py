exec(open("/root/is/yama.py",encoding="utf-8").read().split("# fazla güçlü iki bağ")[0])
degis("028-047-051","-","K",tek="o523"); degis("040-023-046","-","K",tek="o544")
open(p,"w",encoding="utf-8").write("\n".join(L))
p="/root/is/musa_bag2.py"; T=open(p,encoding="utf-8").read().split("\n")
i=[n for n,l in enumerate(T) if '"O-zeyneb"' in l]; assert len(i)==1
T[i[0]]='''x("033-069-069","-","olay",I,M,S,"orta","s29 s30 319 320 321 o531","s31","TR-033-9","O-zeyneb","Mûsâ'yı incitenler örneği, Peygamber'in Zeyneb'le evliliği üzerine söylenenlere bakıyor.","Sure bu evliliği kendisi anlatır (37-40). İki erken müfessir bağı kurar: Mukātil b. Süleyman incitmeyi 'Zeyd b. Muhammed' demek diye, Mukātil b. Hayyân bir sonraki ayetteki 'doğru söz'ü Zeyneb ve Zeyd hakkındaki söz diye açıklar. Bikāî, Kāsımî ve İbn Âşûr da aynı yöndedir. Hiçbiri olayı görmüş birine ulaşmaz, bu yüzden güven orta.","Aynı surenin andığı öteki olaylar; örneğin evde uzun oturanlar (53), o da aynı evliliğin düğününde geçer.","Surenin 37-40. ayetleri evliliği anlatır, 48 ve 57. ayetler bu incitmeyi anar, 70. ayet 'doğru söz söyleyin' der.","69. ayetin surenin evliliği anlatan bölümünden ayrı bir zamanda indiği gösterilirse.","Râzî ganimet paylaşımına itirazı örnek verir. Peygamber de öyle bir gün kendini Mûsâ'ya benzetmiştir."),'''
t="\n".join(T)
for a,b in (('x("028-047-051","-","olay",K,R,G,"dusuk","296"','x("028-047-051","-","olay",K,R,G,"dusuk","296 o522 o525"'),('x("040-023-046","28-28","olay",K,R,G,"dusuk","348 349"','x("040-023-046","28-28","olay",K,R,G,"dusuk","348 349 o543"')):
    assert t.count(a)==1,a; t=t.replace(a,b)
open(p,"w",encoding="utf-8").write(t)
p="/root/is/tanik_ek.py"; t=open(p,encoding="utf-8").read(); i=t.index('(2,"028-003-046"')
t=t[:i]+'''(29,"033-069-069","mevsuat","33:69","وعظ المؤمنين ألا يؤذوا محمدا فيقولون","موسى","Mukātil b. Süleyman: Allah müminlere, 'Zeyd b. Muhammed' diyerek Muhammed'i incitmemelerini öğütledi; İsrâiloğulları da Mûsâ'yı incitmişti",B,DS,"kendi","adiyla-aktarim","Zeyd'in Peygamber'in oğlu sayılmaması 33:5 ve 33:40'ta da geçer"),
(30,"033-069-069","mevsuat","33:70","قولوا في شأن زينب وزيد سديدا","ما لا يجمل","Mukātil b. Hayyân: Zeyneb ile Zeyd konusunda doğru söz söyleyin, Allah'ın elçisine yakışmayan şeyi yakıştırmayın",B,DS,"kendi","adiyla-aktarim","Bir sonraki ayet (70) için; Sa'lebî'den aktarılır"),
(31,"033-069-069","razi","33:69","وذلك مثل من لم يرض بقسمة النبي","وغير ذلك","Peygamber'in paylaştırmasına ve ganimeti kimine vermesine razı olmamak gibi",B,"farkli-gorus","kendi",Y,"İnkâr sayılmayan incitmeye örnek olarak"),
'''+t[i:]; open(p,"w",encoding="utf-8").write(t)
