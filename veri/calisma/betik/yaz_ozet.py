# python3 yaz_ozet.py i j : envanter bölümlerinin (Musa önce) i..j arası özetlerini basar
import sys,json; sys.path.insert(0,'/home/user/w/betik')
from envanter import oku
import ozet
_T={}
def ozet_tr():
    if not _T:
        d=json.load(open('/home/user/w/metin/tur-diyanetisleri.json')); d=d.get('quran',d) if isinstance(d,dict) else d
        for v in d: _T[(v['chapter'],v['verse'])]=' '.join(v['text'].split())
    return _T
def liste():
    B=[x for x in oku() if x['tur']!='genel' and x['pey']!=['Adsız kavimler']]
    ilk={(73,15),(87,18),(53,36),(54,41),(7,103)}
    B=[x for x in B if (x['sure'],x['bas']) not in ilk]
    M=[x for x in B if 'Mûsâ' in x['pey']]; O=[x for x in B if 'Mûsâ' not in x['pey']]
    return M+O,len(M)
if __name__=='__main__':
    L,m=liste()
    if len(sys.argv)<3: print(len(L),m); sys.exit()
    i,j=int(sys.argv[1]),int(sys.argv[2])
    for x in L[i:j]:
        z=json.load(open(f"/home/user/w/cikti/ozet/{x['sure']:03d}-{x['bas']:03d}-{x['son']:03d}.json"))
        print(f"\n={x['sure']}:{x['bas']}-{x['son']} {','.join(x['pey'])[:60]} | {x['konu'][:60]}")
        TR=ozet_tr(); s=x['sure']
        for et,ay in (('ÖN',range(x['bas']-3,x['bas'])),('ARD',range(x['son']+1,x['son']+4))):
            print(et,' '.join(f"({a}) {TR[(s,a)][:210]}" for a in ay if (s,a) in TR))
        for q in z: print(f"{q['n']} {q['k']}{q['x']}{'='+','.join(e[0] for e in q['es']) if q['es'] else ''}: {ozet.H.sub('',q['c'])}")
