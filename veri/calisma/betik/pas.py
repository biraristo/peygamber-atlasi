# pas.py pasaj_id... : pasajın var olan tanıklarını kısaca yazar
import csv,sys
V=list(csv.DictReader(open('/mnt/project-files/sistem/veri/taniklar.veri.csv')))
for p in sys.argv[1:]:
    print('##',p)
    for t in V:
        if t['pasaj_id']==p: print(t['tanik_id'][2:],t['kaynak_id'].split('-')[0],t['yer'].split(' ')[0],t['katman'],t['yon'][:3],t['soz_kimin'][:5],t['okuma'][:1],'|',t['turkce'][:130],'|',t['not'][:60])
