import sys,random; sys.path.insert(0,"/mnt/project-files/sistem/araclar"); sys.dont_write_bytecode=True
import sina,sistem
v=[x for x in dir(sistem) if "eri" in x]; 
veri=sistem.Veri() if hasattr(sistem,"Veri") else None
s=sina.Sirala(veri)
sina.KARISTIRMA=5000
G=["ibrahim","nuh","hud","salih","lut","suayb","isa"]
for e in("elci-kavmi","elci-hasim"):
    for ad,g in [("musa",["musa"]),("hepsi",G),("isa haric",G[:-1]),("yalniz isa",["isa"])]+[("yalniz "+x,[x]) for x in("ibrahim","nuh")]:
        r=sina.kayma_olc(s,sina.eksen_paylari(veri,e,set(g)),random.Random(610))
        print(e,ad,r)
