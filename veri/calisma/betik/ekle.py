# stdin: T|/R|/A| satırları; T ve A'da pasaj alanı "a,b,c" olabilir -> tek tek yazar; "O|KIT sure bas" -> okundu.txt
import sys
W='/home/user/w'; o=[]; ok=[]
for l in sys.stdin:
    l=l.rstrip('\n')
    if not l.strip(): continue
    if l.startswith('O|'): ok+= [x.strip() for x in l[2:].split(',')]; continue
    p=l.split('|')
    if p[0] in('T','A') and ',' in p[1]:
        for q in p[1].split(','): o.append('|'.join([p[0],q]+p[2:]))
    else: o.append(l)
open(f'{W}/veri/kayit/04-okuma.txt','a').write('\n'.join(o)+'\n')
v=set(open(f'{W}/veri/okundu.txt').read().split('\n'))
open(f'{W}/veri/okundu.txt','a').write(''.join(x+'\n' for x in ok if x not in v))
print('satır',len(o),'okundu +',len([x for x in ok if x not in v]))
