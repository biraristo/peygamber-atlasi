# yalnız cümlesi okunmuş bağ tanıkları için baştan sona okunacak kısa bölümleri seçer
import csv,sys,json,collections; sys.path.insert(0,'betik')
import kayit as K
d='/mnt/project-files/sistem/veri/'
T=list(csv.DictReader(open(d+'taniklar.veri.csv')))
rev={v[0]:k for k,v in K.KY.items()}
by=collections.defaultdict(list)
for t in T: 
    if t['pasaj_id']: by[t['pasaj_id']].append(t)
sec={}
for pid,L in by.items():
    if any(t['okuma']=='bolum-okundu' for t in L): continue
    ad=[]
    for t in L:
        if t['katman'] not in('bag','sebep') or t['yon'] not in('destekler','bilgi-verir','farkli-gorus','karsi-cikar'): continue
        k=rev[t['kaynak_id']]; s=int(pid[:3])
        n=K.norm(t['asil_metin'])
        for i,(a,b,m,de,h) in enumerate(K.sadeblok(k,s)):
            if n[:40] in de:
                ad.append((0 if t['katman']=='bag' and t['yon']=='destekler' else 1,len(de),k,s,i,t['tanik_id'],pid)); break
    if ad:
        iyi=[x for x in ad if x[1]>=250 and x[0]==0] or ad
        sec[pid]=min(iyi,key=lambda x:(x[0],x[1]))
    else: print('yok',pid)
g=collections.OrderedDict()
for pid,x in sorted(sec.items()): g.setdefault((x[2],x[3],x[4]),[]).append((x[5],pid,x[1]))
json.dump([[list(k),v] for k,v in g.items()],open('cikti/okunacak.json','w'))
n=[v[0][2] for v in g.values()]
print(len(sec),'pasaj',len(g),'bölüm','toplam',sum(n),'>3000:',sum(x>3000 for x in n),'kısalar toplamı',sum(x for x in n if x<=3000))
