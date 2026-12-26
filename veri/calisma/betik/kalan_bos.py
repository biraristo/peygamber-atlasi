import csv,sys,collections; sys.path.insert(0,'betik')
import kayit as K
D='/mnt/project-files/sistem/veri/'
T={r['pasaj_id'] for r in csv.DictReader(open(D+'taniklar.veri.csv'))}
P=[r for r in csv.DictReader(open(D+'pasajlar.veri.csv')) if r['pasaj_id'] not in T]
OK={tuple(l.split()) for l in open('veri/okundu.txt') if l.strip() and l[0]!='#'}
def kesit():
    g=collections.OrderedDict()
    for r in P:
        s=int(r['pasaj_id'][:3]); g.setdefault((s,int(r['ayet_bas']),int(r['ayet_son'])),[]).append(r['pasaj_id'][12:])
    return g
if __name__=='__main__':
    for (s,a,b),v in kesit().items():
        z=[]
        for k in 'ZM IA RZ KR AS IK MM TB BK ES MV IC SK MF BG'.split():
            n=sum(len(d) for x,y,m,d,h in K.sadeblok(k,s) if (x,y)!=(0,0) and not(y<a or x>b) and (k,str(s),str(x)) not in OK)
            z.append(f'{k}{n}')
        print(f'{s}:{a}-{b}',v,*z)
