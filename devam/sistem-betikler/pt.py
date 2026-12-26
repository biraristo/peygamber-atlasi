"""Bütün peygamberler için ortak: alıntıyı indirilen metinden harekesiyle keser, tanık kaydı kurar, bağları yazar."""
from yol import *
import json,re,os
exec(open(f"{IS}/tam.py",encoding="utf-8").read().split("s,r=sys.argv")[0])
KY=dict(asur="ibn-asur-tahrir",bikai="bikai-nazm",razi="razi-tefsir",hayyan="ebu-hayyan-bahr",atiyye="ibn-atiyye-muharrer",taberi="taberi-tefsir",semer="semerkandi-bahr",vahidi="vahidi-basit",sevkani="sevkani-feth",kasimi="kasimi-mehasin",zemah="zemahseri-kessaf",alusi="alusi-ruh",ebus="ebussuud-tefsir",kurtubi="kurtubi-tefsir",mevsuat="mevsuat-mesur",durr="suyuti-durr",kesir="ibn-kesir-tefsir",maverdi="maverdi-nuket",cevzi="ibnulcevzi-zad",begavi="begavi-mealim",sinkiti="sinkiti-edva")
HR=re.compile("[\u064b-\u065f\u06d6-\u06ed\u0640\u0670]")
def ham(kay,sa):
    for d in("tum","tefsir2","cerceve","zayif"):
        f=f"{HAM}{d}/{KS[kay]}-{sa.replace(':','-')}.json"
        if os.path.exists(f): yield re.sub(r"\s+"," ",re.sub("<[^>]+>"," ",json.load(open(f)).get("text") or ""))
def kes(kay,sa,bas,son):
    for t in ham(kay,sa):
        yer=[i for i,c in enumerate(t) if not HR.match(c)]; y="".join(t[i] for i in yer); a=y.find(bas)
        if a<0: continue
        b=y.find(son,a); assert b>=0,(kay,sa,son); b+=len(son); assert b-a<345,(kay,sa,b-a)
        q=t[yer[a]:(yer[b] if b<len(yer) else len(t))]
        return re.sub(r"\s+"," ",re.sub(r"صفحة\s*[٠-٩0-9]+|\(p-[٠-٩0-9]+\)|\[\[.*?\]\]"," ",q)).strip()
    raise AssertionError((kay,sa,bas))
def tanik(L):
    o=[]
    for n,p,k,a,b,s,tr,kt,yo,kok,soz,nt in L:
        o.append(dict(tanik_id=f"T-sistem-{n:04d}",pasaj_id=p,katman=kt,kaynak_id=KY[k],yer=a+" tefsiri",asil_metin=kes(k,a,b,s),turkce=tr,soz_kimin=soz,kok=kok,yon=yo,okuma="cumle-okundu",**{"not":nt}))
    return o
def tan(t):
    ad=lambda x:"T-okuma-%04d"%int(x[1:]) if x[0]=="o" else "T-sistem-%04d"%int(x[1:]) if x[0]=="s" else "T-musa-%04d"%int(x[1:]) if x[0]=="m" else "T-yayin-%04d"%int(x[1:]) if x[0]=="y" else "T-tarih-%04d"%int(x[1:]) if x[0]=="t" else "T-kissa-%04d"%int(x)
    return ";".join(ad(x) for x in t.split())
