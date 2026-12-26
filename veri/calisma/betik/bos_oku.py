import sys,pickle,os; sys.path.insert(0,'betik')
import kayit as K
# (sure, ayet, etiket)
L=[(2,87,'isa'),(2,127,'ismail'),(2,133,'ishak yakub'),(3,11,'musa'),(3,39,'yahya'),(3,59,'adem'),(3,84,'liste'),(5,101,'adsiz'),(7,69,'nuh'),(7,74,'hud'),(7,142,'harun'),(7,151,'harun'),(8,52,'musa'),(8,54,'musa'),(9,30,'isa'),(10,87,'harun'),(10,89,'harun'),(11,89,'dördü'),(12,5,'yakub'),(12,18,'yakub'),(12,86,'yakub'),(12,6,'ibrahim ishak'),(12,38,'ibrahim ishak'),(14,37,'ismail'),(14,39,'ishak'),(15,58,'lut'),(17,3,'nuh'),(17,57,'uzeyr'),(18,65,'hizir'),(19,28,'harun'),(19,49,'ishak yakub'),(19,53,'harun'),(20,30,'harun'),(20,90,'harun'),(20,133,'musa ibrahim'),(21,48,'harun'),(21,71,'lut'),(21,72,'ishak yakub'),(21,85,'idris zulkifl'),(23,45,'harun'),(26,13,'harun'),(27,15,'davud'),(28,34,'harun'),(29,26,'lut'),(29,27,'ishak yakub'),(29,31,'ibrahim'),(34,15,'suleyman'),(34,19,'suleyman'),(35,11,'adem'),(37,114,'harun'),(38,30,'davud'),(38,45,'ishak yakub'),(40,31,'nuh hud salih'),(40,34,'yusuf'),(53,50,'hud salih'),(53,53,'lut'),(55,14,'adem'),(66,10,'lut'),(69,4,'hud'),(87,18,'ibrahim')]
c='cikti/bos_metin.pkl'
if os.path.exists(c): M=pickle.load(open(c,'rb'))
else:
    M=[]
    for s,a,e in L:
        D={k:[x for x in K.sadeblok(k,s) if x[0]<=a<=x[1]] for k in K.KY if k not in('MK','VE')}
        D={k:v[0] for k,v in D.items() if v and len(v[0][3])>60}
        sec=[]
        for k,az in (('BK',2600),('AS',2600),('IA',1800),('ES',1200),('RZ',1800),('IK',1500)):
            if k in D and len(D[k][3])<=az and len(sec)<2 and len(D[k][3])>=250: sec.append(k)
        if not sec:
            k=min((k for k in D if k in('BK','AS','IA','RZ','ES','KR','ZM','VB') and len(D[k][3])>=300),key=lambda k:len(D[k][3])); sec=[k]
        M.append((s,a,e,[(k,D[k][0],D[k][1],D[k][3]) for k in sec]))
    pickle.dump(M,open(c,'wb'))
n=int(sys.argv[1]); top=0; pp=[[]]
for s,a,e,S in M:
    t=f'=== {s}:{a} {e}\n'+''.join(f'[{k} {x}-{y}] {d}\n' for k,x,y,d in S)
    if top+len(t)>27500: pp.append([]); top=0
    pp[-1].append(t); top+=len(t)
if n==0: print(len(pp),[sum(map(len,x)) for x in pp],[(m[0],m[1],[(q[0],len(q[3])) for q in m[3]]) for m in M])
else: print(n,'/',len(pp)); print(''.join(pp[n-1]))
