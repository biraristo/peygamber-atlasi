import sys,random; sys.path.insert(0,"/root/kopya/araclar"); sys.dont_write_bytecode=True
import sina,sistem
v=sistem.Veri(); s=sina.Sirala(v); e="elci-allah"
G=["ibrahim","nuh","hud","salih","lut","suayb","isa"]
m=sina.sure_birimleri(s,sina.eksen_paylari(v,e,{"musa"}))
for ad,g in (("hepsi",G),("isa haric",G[:-1]),("yalniz isa",["isa"]),("yalniz ibrahim",["ibrahim"])):
    k=sina.sure_birimleri(s,sina.eksen_paylari(v,e,set(g)))
    print(ad,{y:(round(sina.kayma_olc(k[y],random.Random(1))[0],2),len(k[y]),tuple(round(x,2) for x in sina.fark_araligi(m[y],k[y],random.Random(1)))) for y in k})
# tek tek motifler ve yalniz tur-1
import collections
mot={x["motif_id"]:x["eksen"] for x in v["motifler"]}
for mm in [x for x in mot if mot[x]==e]:
    asil=v.tablolar["ayet_motifleri"]; 
    P=v.sozluk("pasajlar"); MED={x["sure_no"] for x in v["sureler"] if x["yer"]=="medeni"}
    c=collections.Counter((P[a["pasaj_id"]]["sure_no"] in MED) for a in asil if a["motif_id"]==mm and a["kodlayan"]=="tur-1" and P[a["pasaj_id"]]["peygamber"]=="musa")
    c2=collections.Counter((P[a["pasaj_id"]]["sure_no"] in MED) for a in asil if a["motif_id"]==mm and a["kodlayan"]=="tur-1" and P[a["pasaj_id"]]["peygamber"]!="musa")
    print(mm,"musa mekke/medine",c[False],c[True],"oteki",c2[False],c2[True])
