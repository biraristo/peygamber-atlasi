import csv,os
S='/mnt/project-files/sistem/veri'; W='/home/user/w'
M=dict(cg='cagri-ve-gorev',ko='elcinin-korkusu',de='ilahi-destek',ki='kitap-verilmesi',be='belge-mucize',ha='elcinin-hatasi',hc='hasma-cagri',ya='yalanlama-ve-alay',te='tehdit-ve-zulum',bu='buyuklenme',it='topluluk-itaatsizligi',ah='ahit-ve-hukum',ni='nimet-hatirlatma',ih='topluluk-ihtilafi',sa='sabreden-topluluk',ad='aile-destegi',aa='aile-ayriligi',he='helak',ku='kurtulus',or_='ortak-mesaj',ak='ahiret-ve-sorumluluk',yt='yaratilis-ve-tevhit',ao='ara-olay')
M['or']=M.pop('or_')
g={r['motif_id'] for r in csv.DictReader(open(f'{S}/motifler.sistem.csv'))}; assert set(M.values())==g,set(M.values())^g
P=[r for r in csv.DictReader(open(f'{S}/pasajlar.veri.csv')) if r['peygamber']=='musa']
K={}
for l in open(f'{W}/veri/motif_musa.txt'):
    p=l.split()
    if not p: continue
    a,b=(map(int,p[1].split('-')) if '-' in p[1] else (int(p[1]),int(p[1])))
    for v in range(a,b+1):
        assert (int(p[0]),v) not in K,(l,); K[(int(p[0]),v)]=[M[x] for x in p[2:]]
R=[];gor=set()
for r in P:
    for v in range(int(r['ayet_bas']),int(r['ayet_son'])+1):
        k=(int(r['sure_no']),v); gor.add(k)
        if k not in K: print('EKSİK',k); continue
        for m in K[k]: R.append([r['pasaj_id'],v,m,'tur-2'])
print('fazla',sorted(set(K)-gor)); 
y=f'{S}/ayet_motifleri.veri.csv'
with open(y+'.tmp','w',newline='') as f: w=csv.writer(f); w.writerow(['pasaj_id','ayet','motif_id','kodlayan']); w.writerows(R)
os.replace(y+'.tmp',y); print(len(R),len(gor))
