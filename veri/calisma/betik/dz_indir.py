# dz_indir.py bas son : Derveze sayfalarını derveze_ham/N.html olarak indirir (tek tek, aralıklı)
import sys,os,time,subprocess
W='/home/user/w/derveze_ham'; a,b=map(int,sys.argv[1:3]); n=h=0
for i in range(a,b+1):
    f=f'{W}/{i}.html'
    if os.path.exists(f) and os.path.getsize(f)>2000: continue
    r=subprocess.run(['curl','-sSf','--compressed','-m','30','--retry','2','--retry-delay','5','-o',f+'.tmp',f'https://shamela.ws/book/23603/{i}'],capture_output=True,text=True)
    if r.returncode: h+=1; print(i,r.stderr.strip()[:120]); 
    else: os.rename(f+'.tmp',f); n+=1
    if h>5: print('çok hata, durdum'); break
    time.sleep(0.4)
print('indi',n,'hata',h)
