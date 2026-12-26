# bl.py "KIT sure ayet" ... : blokları baştan sona yazar
import sys; sys.path.insert(0,'betik')
import kayit as K
for q in sys.argv[1:]:
    k,s,a=q.split(); a=int(a)
    for x,y,m,d,h in K.sadeblok(k,int(s)):
        if (x,y)!=(0,0) and x<=a<=y: print(f'## {k} {s}:{x}-{y}\n{d}')
