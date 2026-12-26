from yol import *
import csv
V=VERI
ol=list(csv.DictReader(open(V+"siyer_olaylari.sistem.csv")))
F={"yuksek":"yüksek","orta":"orta","dusuk":"düşük"}
yil=lambda r: r["en_erken"] if r["en_erken"]==r["en_gec"] else f"{r['en_erken']}-{r['en_gec']}"
kos={"O-ilk-vahiy":"Görevin başlangıcı, küçük bir çevre","O-acik-davet":"Alay, \"mecnun\", \"şair\", \"büyücü\" suçlamaları","O-habes-1":"İşkence, yurttan ayrılma","O-hamza":"Güç dengesinde değişim","O-omer":"Güç dengesinde değişim","O-boykot":"Açlık, tecrit","O-huzun-yili":"Koruyucunun kaybı","O-taif":"Başka bir kentte reddedilme","O-isra":"","O-akabe":"Yeni bir yurt umudu","O-hicret":"Öldürme planı, Mekke'den ayrılış","O-kible":"Yahudilerle tartışmalar","O-bedir":"İlk büyük savaş","O-uhud":"Yenilgi, kayıplar","O-hendek":"Kuşatma, iç gerilim","O-hudeybiye":"Barış, akrabalık sorunları","O-fetih":"Eski düşmanlarla karşılaşma","O-tebuk":"Geri duranlar","O-necran":"Hristiyanlarla görüşmeler","O-veda":"Tamamlanma","O-vefat":""}
satir="\n".join(f"| {yil(r).replace('623.9-624.2','623 sonu-624 başı')} | {r['ad']} | {kos[r['olay_id']]} | {F[r['guven']]} |" for r in ol if r["olay_id"] in kos)
metin=open(f"{IS}/proje_sablon.md",encoding="utf-8").read().replace("@@OLAYLAR@@",satir)
import glob
t=[r["pasaj_id"] for f in glob.glob(V+"taniklar.*.csv") for r in csv.DictReader(open(f,encoding="utf-8",newline=""))]
for k,q in(("@@TM@@","-musa"),("@@TI@@","-ibrahim"),("@@TN@@","-nuh"),("@@TY@@","-yusuf"),("@@TS@@","-isa"),("@@TA@@","-adem"),("@@TL@@","-lut"),("@@TSA@@","-salih"),("@@THU@@","-hud"),("@@TSU@@","-suayb")): metin=metin.replace(k,str(sum(x.endswith(q) for x in t)))
open(f"{KOK}/vahiy-zaman-cizgisi-proje.md","w",encoding="utf-8").write(metin)
