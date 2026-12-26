"""Bütün peygamberlerin yan yana sonucu. Aynı ayetler birkaç peygamberin altında durduğu için örtüşen bölümler tek yer sayılır."""
from yol import *
import csv
from collections import Counter as C
oku=lambda a:list(csv.DictReader(open(VERI+a,encoding="utf-8",newline="")))
B=oku("baglar.sistem.csv"); yer={int(r["sure_no"]):r["yer"] for r in oku("sureler.sistem.csv")}
AD=dict(musa="Mûsâ",ibrahim="İbrâhim",isa="Îsâ",adem="Âdem",nuh="Nûh",lut="Lût",salih="Sâlih",hud="Hûd",ishak="İshak",yakub="Ya'kûb",harun="Hârûn",davud="Dâvûd",ismail="İsmâil",suayb="Şuayb",adsiz="Adsız elçiler",suleyman="Süleymân",yunus="Yûnus",uzeyr="Üzeyr",zekeriyya="Zekeriyyâ",yahya="Yahyâ",eyyub="Eyyûb",yusuf="Yûsuf",ilyas="İlyâs",elyesa="Elyesa",idris="İdrîs",zulkifl="Zülkifl",hizir="Hızır",zulkarneyn="Zülkarneyn",lokman="Lokmân")
AD|={"yasin-elcileri":"Yâsîn elçileri","israil-peygamberi":"İsrâil peygamberi"}
MU=[("karsi-cikanlar","Karşı çıkanlar"),("peygamber","Peygamber"),("muminler","Müminler"),("ehl-i-kitap","Kitap ehli"),("munafiklar","Münafıklar")]
def coz(p): a=p.split("-",3); return int(a[0]),int(a[1]),int(a[2]),a[3]
PS={p["pasaj_id"]:coz(p["pasaj_id"]) for p in oku("pasajlar.veri.csv")}
# örtüşen bölümleri birleştir
Y={}; no=0
for s in {v[0] for v in PS.values()}:
    son=-1
    for p,(x,a,b,_) in sorted(((p,v) for p,v in PS.items() if v[0]==s),key=lambda t:t[1][1:3]):
        if a>son: no+=1; son=b
        son=max(son,b); Y[p]=no
if __name__=="__main__":
    ay=[b for b in B if b["sonuc"]=="ayakta"]; m=[b for b in ay if b["duzey"]=="muhatap"]; d=[b for b in B if b["duzey"]!="muhatap"]
    print("bölüm",len(PS),"tek yer",no,"bağ",len(B)); sn=lambda b:yer[int(b["pasaj_id"][:3])]
    yr={Y[p]:yer[v[0]] for p,v in PS.items()}; print("tek yer dağılımı",C(yr.values()))
    for u in("mekki","medeni"):
        print(u,{ad:len({Y[b["pasaj_id"]] for b in m if b["muhatap"]==k and sn(b)==u}) for k,ad in MU})
    sr={"yuksek":3,"orta":2,"dusuk":1}; en={}
    for b in m: y=Y[b["pasaj_id"]]; en[y]=max(en.get(y,0),sr[b["guven"]])
    print("tek yerde en güçlü",C(en.values()),C((yr[y],g) for y,g in en.items()))
    en={}
    for b in m: en[b["pasaj_id"]]=max(en.get(b["pasaj_id"],0),sr[b["guven"]])
    print("bölümde en güçlü",C(en.values()))
    t={}
    for b in d:
        k=(Y[b["pasaj_id"]],b["kosul_id"]+b["olay_id"] or b["iddia"]); q={"ayakta":2,"gosterilemedi":1,"curudu":0}[b["sonuc"]]
        if q>t.get(k,(-1,))[0] or (q==t[k][0] and sr[b["guven"]]>t[k][1]): t[k]=(q,sr[b["guven"]],sn(b),b["duzey"])
    for u in("mekki","medeni"): print(u,"dönem/olay",C(v[0] for v in t.values() if v[2]==u),"ayakta güven",C(v[1] for v in t.values() if v[2]==u and v[0]==2),"olay",C(v[0] for v in t.values() if v[2]==u and v[3]=="olay"))
    print("ayakta hedefler",C((v[2],k[1]) for k,v in t.items() if v[0]==2).most_common())
    print("gösterilemeyen hedefler",C((v[2],k[1]) for k,v in t.items() if v[0]<2).most_common(14))
    print("| Peygamber | Bölüm | Mekke | Medine |\n|---|---|---|---|")
    for q,ad in AD.items():
        ps=[p for p in PS if PS[p][3]==q]; s=[]
        for u in("mekki","medeni"):
            z=C(h for _,h in {(b["pasaj_id"],b["muhatap"]) for b in m if PS[b["pasaj_id"]][3]==q and sn(b)==u}); n=sum(yer[PS[p][0]]==u for p in ps)
            s.append(f"{n}: "+", ".join(f"{a.lower() if a!='Kitap ehli' and a!='Peygamber' else a} {z[k]}" for k,a in MU if z[k]) if n else "yok")
        print(f"| {ad} | {len(ps)} | {s[0]} | {s[1]} |")
