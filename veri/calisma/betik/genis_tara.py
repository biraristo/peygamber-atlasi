# geniş kelime taraması: verilen pasaj kesitlerinde Peygamber'in dönemine değinen her cümle parçası
import sys,re; sys.path.insert(0,'betik')
import kayit as K
from kalan_bos import kesit
DES=r'قريش|مكة|العرب\b|مشرك|اليهود|النصاري|نجران|تسلي|تعريض|هذه الامة|لمحمد|محمد|رسول الله|النبي ﷺ|النبيء ﷺ|نزلت|المدينة|الصحابة|كفار|تهديد|اهل الكتاب|لاصحاب'
KIT='TB ZM IA RZ KR BK ES SV AL AS IK DM VE MF MM MV IC BG VB SK EH KS SN EB'.split()
def tara(s,a,b,adlar,once=70,sonra=150,des=DES,kit=KIT):
    o=[]
    for k in kit:
        for x,y,m,d,h in K.sadeblok(k,s):
            if (x,y)==(0,0) or y<a or x>b: continue
            son=-1; parca=[]
            for r in re.finditer(des,d):
                bas=max(0,r.start()-once); bit=min(len(d),r.end()+sonra)
                if parca and bas<=parca[-1][1]: parca[-1][1]=max(parca[-1][1],min(bit,parca[-1][0]+520)) if bit-parca[-1][0]<520 else parca[-1][1]
                else: parca.append([bas,bit])
            for p in parca: o.append(f'[{k} {x}] '+d[p[0]:p[1]])
    return o
if __name__=='__main__':
    i,j=map(int,sys.argv[1:3]); g=list(kesit().items())
    for (s,a,b),v in g[i:j]:
        o=tara(s,a,b,v); print(f'=== {s}:{a}-{b} {v} {len(o)} parça {sum(map(len,o))}')
        if len(sys.argv)>3: print('\n'.join(o))
