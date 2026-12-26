import csv,re,sys
K="""
002-040-048-musa 40:nimet-hatirlatma,ahit-ve-hukum 41-42:topluluk-ihtilafi 43:ahit-ve-hukum 44:topluluk-ihtilafi 45-46:ahit-ve-hukum 47:nimet-hatirlatma 48:ahiret-ve-sorumluluk
002-049-074-musa 49-50:kurtulus,nimet-hatirlatma 51:topluluk-itaatsizligi 52:nimet-hatirlatma 53:kitap-verilmesi 54-55:topluluk-itaatsizligi 56-57:nimet-hatirlatma 58:ahit-ve-hukum 59:topluluk-itaatsizligi 60:nimet-hatirlatma,belge-mucize 61:topluluk-itaatsizligi 62:ahiret-ve-sorumluluk 63:ahit-ve-hukum 64-66:topluluk-itaatsizligi 67-71:topluluk-itaatsizligi,ahit-ve-hukum 72:topluluk-itaatsizligi 73:belge-mucize 74:topluluk-itaatsizligi
002-083-086-musa 83-84:ahit-ve-hukum 85-86:topluluk-itaatsizligi
002-087-091-musa 87:kitap-verilmesi,topluluk-itaatsizligi 88-91:topluluk-ihtilafi
002-092-093-musa 92:belge-mucize,topluluk-itaatsizligi 93:ahit-ve-hukum,topluluk-itaatsizligi
002-108-108-musa 108:topluluk-itaatsizligi
002-122-123-musa 122:nimet-hatirlatma 123:ahiret-ve-sorumluluk
002-135-141-musa 135-137:ortak-mesaj 138:ortak-mesaj 139-141:ortak-mesaj,ahiret-ve-sorumluluk
002-211-211-musa 211:nimet-hatirlatma,topluluk-itaatsizligi
002-246-248-musa 246-247:topluluk-itaatsizligi 248:belge-mucize
002-253-253-musa 253:ortak-mesaj,topluluk-ihtilafi
003-003-004-musa 3-4:ortak-mesaj,kitap-verilmesi
003-011-011-musa 11:yalanlama-ve-alay,helak
003-084-084-musa 84:ortak-mesaj
003-093-093-musa 93:ahit-ve-hukum
003-187-187-musa 187:ahit-ve-hukum,topluluk-ihtilafi
004-047-047-musa 47:ortak-mesaj,topluluk-itaatsizligi
004-153-155-musa 153:topluluk-itaatsizligi 154:ahit-ve-hukum 155:topluluk-itaatsizligi
004-160-161-musa 160-161:topluluk-itaatsizligi,ahit-ve-hukum
004-163-165-musa 163-165:ortak-mesaj
005-012-013-musa 12:ahit-ve-hukum 13:topluluk-itaatsizligi
005-020-026-musa 20:nimet-hatirlatma 21:ahit-ve-hukum 22:topluluk-itaatsizligi 23:sabreden-topluluk 24:topluluk-itaatsizligi 25:elcinin-korkusu,topluluk-itaatsizligi 26:topluluk-itaatsizligi
005-041-043-musa 41-43:topluluk-ihtilafi
005-044-045-musa 44-45:ahit-ve-hukum,kitap-verilmesi
005-060-060-musa 60:topluluk-itaatsizligi
005-066-068-musa 66:topluluk-ihtilafi 67: 68:topluluk-ihtilafi
006-084-090-musa 84-90:ortak-mesaj
006-091-092-musa 91:kitap-verilmesi,topluluk-ihtilafi 92:ortak-mesaj
006-146-146-musa 146:ahit-ve-hukum,topluluk-itaatsizligi
006-154-154-musa 154:kitap-verilmesi
006-155-157-musa 155-157:ortak-mesaj
007-103-171-musa 103:cagri-ve-gorev,yalanlama-ve-alay 104-106:hasma-cagri 107-108:belge-mucize 109-110:yalanlama-ve-alay 111-114:hasma-cagri 115-117:hasma-cagri,belge-mucize 118-119:helak 120-122:sabreden-topluluk 123-124:tehdit-ve-zulum 125-126:sabreden-topluluk 127:tehdit-ve-zulum 128:sabreden-topluluk 129:sabreden-topluluk 130:helak 131-132:yalanlama-ve-alay 133:belge-mucize,buyuklenme 134-135:yalanlama-ve-alay 136:helak 137:kurtulus 138-140:topluluk-itaatsizligi 141:nimet-hatirlatma,kurtulus 142:cagri-ve-gorev,aile-destegi 143:elcinin-hatasi 144:cagri-ve-gorev 145:kitap-verilmesi,ahit-ve-hukum 146-147:yalanlama-ve-alay,ahiret-ve-sorumluluk 148:topluluk-itaatsizligi 149:topluluk-itaatsizligi 150:topluluk-itaatsizligi 151:elcinin-korkusu 152:topluluk-itaatsizligi 153:ahiret-ve-sorumluluk 154:kitap-verilmesi 155:topluluk-itaatsizligi,elcinin-korkusu 156:elcinin-korkusu 157:ortak-mesaj 158:ortak-mesaj 159:sabreden-topluluk 160:nimet-hatirlatma,belge-mucize 161:ahit-ve-hukum 162-163:topluluk-itaatsizligi 164:topluluk-itaatsizligi 165-166:topluluk-itaatsizligi 167:topluluk-itaatsizligi 168:topluluk-ihtilafi 169:topluluk-ihtilafi 170:sabreden-topluluk 171:ahit-ve-hukum
008-052-054-musa 52-54:yalanlama-ve-alay,helak
009-111-111-musa 111:ahit-ve-hukum
010-075-093-musa 75-76:yalanlama-ve-alay,buyuklenme 77-82:hasma-cagri 83:sabreden-topluluk,tehdit-ve-zulum 84-86:sabreden-topluluk 87:ahit-ve-hukum,cagri-ve-gorev 88:elcinin-korkusu,buyuklenme 89:ilahi-destek 90:kurtulus,helak 91-92:helak 93:kurtulus,topluluk-ihtilafi
010-094-095-musa 94-95:ortak-mesaj
011-017-017-musa 17:ortak-mesaj,kitap-verilmesi
011-096-099-musa 96:cagri-ve-gorev,belge-mucize 97:yalanlama-ve-alay 98-99:helak
011-110-110-musa 110:kitap-verilmesi,topluluk-ihtilafi
014-005-008-musa 5:cagri-ve-gorev,sabreden-topluluk 6:nimet-hatirlatma 7-8:ahit-ve-hukum
016-118-118-musa 118:ahit-ve-hukum,topluluk-itaatsizligi
016-124-124-musa 124:ahit-ve-hukum,topluluk-ihtilafi
017-002-008-musa 2:kitap-verilmesi 3:nimet-hatirlatma 4-5:topluluk-itaatsizligi 6:nimet-hatirlatma 7-8:topluluk-itaatsizligi
017-101-104-musa 101:belge-mucize,yalanlama-ve-alay 102:hasma-cagri 103:tehdit-ve-zulum,helak 104:kurtulus
018-060-082-musa 60-82:ara-olay 67-78:elcinin-hatasi
019-051-053-musa 51-52:cagri-ve-gorev 53:aile-destegi
020-009-098-musa 9: 10-16:cagri-ve-gorev 15:ahiret-ve-sorumluluk 17-23:belge-mucize 21:ilahi-destek 24:cagri-ve-gorev 25-35:elcinin-korkusu 29-32:aile-destegi 36-41:ilahi-destek 38-40:ara-olay,aile-destegi 42-44:cagri-ve-gorev 45:elcinin-korkusu 46:ilahi-destek 47-52:hasma-cagri 53-55:yaratilis-ve-tevhit 56:yalanlama-ve-alay 57:yalanlama-ve-alay 58-62:hasma-cagri 63-64:yalanlama-ve-alay 65-66:hasma-cagri 67:elcinin-korkusu 68:ilahi-destek 69:belge-mucize 70:sabreden-topluluk 71:tehdit-ve-zulum 72-73:sabreden-topluluk 74-76:ahiret-ve-sorumluluk 77:kurtulus,ilahi-destek 78-79:helak 80:nimet-hatirlatma,kurtulus 81-82:ahit-ve-hukum 83-84:cagri-ve-gorev 85-91:topluluk-itaatsizligi 92-94:topluluk-itaatsizligi 95-97:topluluk-itaatsizligi 98:yaratilis-ve-tevhit
020-133-133-musa 133:ortak-mesaj
021-048-050-musa 48:kitap-verilmesi 49:ahiret-ve-sorumluluk 50:ortak-mesaj
022-044-044-musa 44:yalanlama-ve-alay,helak
023-045-049-musa 45:cagri-ve-gorev 46-47:yalanlama-ve-alay,buyuklenme 48:yalanlama-ve-alay,helak 49:kitap-verilmesi
025-035-036-musa 35:kitap-verilmesi,aile-destegi 36:yalanlama-ve-alay,helak
026-010-068-musa 10-11:cagri-ve-gorev 12-14:elcinin-korkusu 13:aile-destegi 15:ilahi-destek 16-17:cagri-ve-gorev 18-19:hasma-cagri 20-21:elcinin-hatasi 22:hasma-cagri 23-26:hasma-cagri 24:yaratilis-ve-tevhit 26:yaratilis-ve-tevhit 27:yalanlama-ve-alay 28:yaratilis-ve-tevhit,hasma-cagri 29:tehdit-ve-zulum 30-31:hasma-cagri 32-33:belge-mucize 34-35:yalanlama-ve-alay 36-44:hasma-cagri 45:belge-mucize 46-48:sabreden-topluluk 49:tehdit-ve-zulum 50-51:sabreden-topluluk 52:kurtulus,ilahi-destek 53-56:tehdit-ve-zulum 57-58:helak 59:kurtulus 60:tehdit-ve-zulum 61:sabreden-topluluk 62:ilahi-destek 63:belge-mucize 64:helak 65:kurtulus 66:helak 67-68:yalanlama-ve-alay
026-192-197-musa 192-197:ortak-mesaj
027-007-014-musa 7-9:cagri-ve-gorev 10-12:belge-mucize 10:ilahi-destek 13:yalanlama-ve-alay 14:buyuklenme,helak
027-076-076-musa 76:topluluk-ihtilafi
028-003-046-musa 3: 4:tehdit-ve-zulum,buyuklenme 5-6:kurtulus 7:ilahi-destek,aile-destegi,ara-olay 8-9:ara-olay 10-13:ara-olay,aile-destegi 14:ilahi-destek,ara-olay 15-17:elcinin-hatasi,ara-olay 18-19:ara-olay 20:tehdit-ve-zulum,ara-olay 21-22:elcinin-korkusu,ara-olay 23-28:ara-olay 29:cagri-ve-gorev,ara-olay 30:cagri-ve-gorev 31-32:belge-mucize 31:ilahi-destek 33-34:elcinin-korkusu 34:aile-destegi 35:ilahi-destek,aile-destegi 36:yalanlama-ve-alay 37:hasma-cagri 38-39:buyuklenme 40-42:helak 43:kitap-verilmesi 44-46:ortak-mesaj
028-047-051-musa 47-51:ortak-mesaj 48:yalanlama-ve-alay
028-076-082-musa 76-79:buyuklenme,ara-olay 80:sabreden-topluluk,ara-olay 81-82:helak,ara-olay
029-039-040-musa 39:buyuklenme,yalanlama-ve-alay 40:helak
032-023-025-musa 23:kitap-verilmesi 24:sabreden-topluluk 25:topluluk-ihtilafi
033-007-008-musa 7-8:ortak-mesaj
033-069-069-musa 69:topluluk-itaatsizligi
037-114-122-musa 114-116:kurtulus 117:kitap-verilmesi 118:ilahi-destek 119-122:kurtulus
038-012-015-musa 12-13:yalanlama-ve-alay 14-15:yalanlama-ve-alay,helak
040-023-046-musa 23-24:yalanlama-ve-alay,cagri-ve-gorev 25-26:tehdit-ve-zulum 27:elcinin-korkusu 28-35:sabreden-topluluk,hasma-cagri 36-37:buyuklenme 38-44:sabreden-topluluk,hasma-cagri 39-40:ahiret-ve-sorumluluk 45:kurtulus,helak 46:helak
040-053-055-musa 53-54:kitap-verilmesi 55:ortak-mesaj
041-045-045-musa 45:kitap-verilmesi,topluluk-ihtilafi
042-013-013-musa 13:ortak-mesaj
042-051-051-musa 51:cagri-ve-gorev
043-046-056-musa 46:cagri-ve-gorev,hasma-cagri 47-50:yalanlama-ve-alay 51-54:buyuklenme 55-56:helak
044-017-033-musa 17-21:hasma-cagri 22:elcinin-korkusu 23:kurtulus,ilahi-destek 24-29:helak 28:kurtulus 30-31:kurtulus 32-33:nimet-hatirlatma
045-016-017-musa 16:nimet-hatirlatma,kitap-verilmesi 17:topluluk-ihtilafi
046-010-010-musa 10:ortak-mesaj
046-012-012-musa 12:ortak-mesaj,kitap-verilmesi
046-029-032-musa 29-32:ortak-mesaj
048-029-029-musa 29:ortak-mesaj
050-013-013-musa 13:yalanlama-ve-alay
051-038-040-musa 38:cagri-ve-gorev,belge-mucize 39:yalanlama-ve-alay,buyuklenme 40:helak
052-001-001-musa 1:
053-036-049-musa 36-37:ortak-mesaj,kitap-verilmesi 38-42:ahiret-ve-sorumluluk 43-49:yaratilis-ve-tevhit 47:ahiret-ve-sorumluluk
054-041-042-musa 41-42:yalanlama-ve-alay 42:helak
057-016-016-musa 16:topluluk-ihtilafi
061-005-005-musa 5:topluluk-itaatsizligi
062-005-005-musa 5:topluluk-ihtilafi
066-011-011-musa 11:sabreden-topluluk
069-009-010-musa 9-10:yalanlama-ve-alay,helak
073-015-016-musa 15:cagri-ve-gorev 16:yalanlama-ve-alay,helak
079-015-026-musa 15: 16-17:cagri-ve-gorev 18-19:hasma-cagri 20:belge-mucize 21-24:yalanlama-ve-alay 24:buyuklenme 25-26:helak
085-017-018-musa 17-18:yalanlama-ve-alay
087-018-019-musa 18-19:ortak-mesaj,kitap-verilmesi
089-010-014-musa 10:buyuklenme 11-12:buyuklenme 13-14:helak
095-001-003-musa 2:
"""
import os
K+=open(os.path.expanduser("~/is/kontrol.txt")).read()
V="/mnt/project-files/sistem/veri/"
P={r["pasaj_id"] for r in csv.DictReader(open(V+"pasajlar.veri.csv")) if r["peygamber"] in ("musa","ibrahim","nuh","hud","salih","lut","suayb","isa")}
M={r["motif_id"] for r in csv.DictReader(open(V+"motifler.sistem.csv"))}
out=[];g=set();bos=[]
for l in K.strip().splitlines():
    pid,*rest=re.split(r" (?=\d+(?:-\d+)?:)",l); g.add(pid); kod=set()
    s,b,e=int(pid[:3]),int(pid[4:7]),int(pid[8:11])
    for r in rest:
        a,m=r.strip().split(":"); x,y=(a.split("-")+[a])[:2]
        for i in range(int(x),int(y)+1):
            assert b<=i<=e,(pid,i)
            for t in [z for z in m.split(",") if z]:
                assert t in M,t; kod.add((i,t))
    d={i for i,_ in kod}; bos+= [f"{pid}:{i}" for i in range(b,e+1) if i not in d]
    out+=[(pid,i,t,"tur-1") for i,t in sorted(kod)]
print("eksik pasaj",P-g,"fazla",g-P,"motifsiz",bos,len(out))
w=csv.writer(open(V+"ayet_motifleri.sistem.csv","w",newline=""),lineterminator="\n"); w.writerow(["pasaj_id","ayet","motif_id","kodlayan"]); w.writerows(out)
