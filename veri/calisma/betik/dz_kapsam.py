# pasajlar için Derveze bölümlerini ve uzunluklarını listeler: python3 betik/dz_kapsam.py [musa|hepsi]
import csv,json,os,sys
W='/home/user/w'; P=list(csv.DictReader(open('/mnt/project-files/sistem/veri/pasajlar.veri.csv')))
sp=[tuple(map(int,l.split())) for l in open(f'{W}/veri/derveze/sure_sayfa.txt')]
OK={tuple(l.split()) for l in open(f'{W}/veri/okundu.txt') if l.startswith('DZ')}
top=0
for s,b in sp:
    pp=[p for p in P if int(p['sure_no'])==s and (sys.argv[1]!='musa' or p['peygamber']=='musa')]
    if not pp: continue
    B=json.load(open(f'{W}/derveze_duz/{s}.json')); son=[x[1] for x in sp if x[1]>b]
    print(f'# {s} s{b}', 'giriş',len(B[0][3]))
    for a,c,pg,t in B[1:]:
        q=[p['pasaj_id'] for p in pp if not(int(p['ayet_son'])<a or int(p['ayet_bas'])>c)]
        if q: print('  ',f'{a}-{c}',pg,len(t),'OKUNDU' if ('DZ',str(s),str(a)) in OK else '',' '.join(q)); top+=len(t)
print('toplam harf',top)
