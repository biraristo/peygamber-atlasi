# kullanılmayan kısa etiketleri siler (Mûsâ dışı bölüm)
import re
p='veri/kayit/02-kissa.txt'; L=open(p,encoding='utf8').read().split('\n')
i=next(k for k,l in enumerate(L) if l.startswith('# ---- Musa dışındaki'))
tum='\n'.join(L)
for k in range(i,len(L)):
    m=re.match(r'^(\d+)#(\w+)',L[k])
    if m and not re.search(r'(<|\|)'+m[2]+r'\b',tum): L[k]=m[1]+L[k][m.end():]
open(p,'w',encoding='utf8').write('\n'.join(L))
