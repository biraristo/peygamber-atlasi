# açılış: gerçek yükseklik verisinden çizilen Nur dağı (dag/ciz.py) ve mağaradan zaman çizgisine inen patika
import json,math,random
from ortam import S
def sahne(ad,W,H,son,kalin,yildiz):
    J=json.load(open(S+f'sayfa/{ad}.json'));Q=[(x*W/1000,y*W/1000,d,g) for x,y,d,g in J['yol']]
    # görünen parçalar; vadiye inince ekranda serbest eğriyle sayfanın ortasına bağlanır
    ys=max(q[1] for q in Q[:1]);kes=son[0]*H
    P=[]
    for q in Q:
        if q[1]>kes:break
        if q[3]:P.append(q)
    a=P[-1];b0=(W/2,H)
    y1=a[1];n=60
    yo=1 if P[-1][0]>P[-8][0] else -1
    for i in range(1,n+1):
        f=i/n;y=y1+(H-y1)*f**1.25;mer=a[0]+(W/2-a[0])*min(1,f*1.25)**1.2
        P.append((mer+yo*W*son[1]*math.sin(math.pi*2*f**.85)*(1-f)**.9,y,a[2]*(1-f)**1.6+60,True))
    # yumuşat
    for _ in range(3):P=[P[0]]+[tuple((P[i-1][c]+2*P[i][c]+P[i+1][c])/4 for c in(0,1,2))+(True,) for i in range(1,len(P)-1)]+[P[-1]]
    g=lambda d:max(.9,min(kalin,kalin*230/(d+170)))*W/1000
    L,R=[],[]
    for i,(x,y,dd,_) in enumerate(P):
        p,q=P[max(i-1,0)],P[min(i+1,len(P)-1)];u,v=q[0]-p[0],q[1]-p[1];m=math.hypot(u,v) or 1;w=g(dd)*(.5+.5*abs(v)/m)
        L.append((x-v/m*w,y+u/m*w));R.append((x+v/m*w,y-u/m*w))
    f=lambda l:' '.join(f'{x:.1f} {y:.1f}' for x,y in l)
    yol='M'+f(L)+' '+f(R[::-1])+'z';orta='M'+f([(p[0],p[1]) for p in P]);mx,my=J['magara'][0]*W/1000,J['magara'][1]*W/1000
    r=random.Random(7);yl=''
    for k in range(yildiz[0]):
        x,y=r.uniform(0,W),r.uniform(0,yildiz[2]*H)
        if yildiz[1](x/W,y/H):continue
        b=r.random()**3;yl+=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{(.55+1.5*b)*W/yildiz[3]:.1f}" opacity="{.3+.65*r.random():.2f}"{f""" class="kp" style="animation-delay:-{r.uniform(0,6):.1f}s" """ if r.random()<.35 else ""}/>'
    return f'''<svg class="shn {ad}" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><defs><radialGradient id="i{ad}"><stop offset="0" stop-color="#ffe7b0" stop-opacity=".95"/><stop offset=".16" stop-color="#ffd166" stop-opacity=".55"/><stop offset="1" stop-color="#ffb84d" stop-opacity="0"/></radialGradient>
<linearGradient id="y{ad}" gradientUnits="userSpaceOnUse" x1="0" y1="{my:.0f}" x2="0" y2="{H}"><stop offset="0" stop-color="#ffcf70"/><stop offset=".6" stop-color="#ffe9bd"/><stop offset="1" stop-color="#fff"/></linearGradient><mask id="m{ad}" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}"><path class="ciz" pathLength="1" d="{orta}" fill="none" stroke="#fff" stroke-width="{W*.04:.0f}" stroke-linejoin="round"/></mask></defs>
<image href="kapak-{ad}.webp" width="{W}" height="{H}"/><g fill="#fff">{yl}</g>
<linearGradient id="g{ad}" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#171b38" stop-opacity="0"/><stop offset="1" stop-color="#171b38"/></linearGradient><rect y="{H*.74:.0f}" width="{W}" height="{H*.26:.0f}" fill="url(#g{ad})"/><g mask="url(#m{ad})"><path d="{orta}" fill="none" stroke="#ffc861" stroke-opacity=".2" stroke-width="{W*son[3]:.0f}" stroke-linejoin="round"/><path fill="url(#y{ad})" d="{yol}"/></g>
<circle class="nur" cx="{mx:.0f}" cy="{my:.0f}" r="{W*son[2]:.0f}" fill="url(#i{ad})"/></svg>'''
def svg():
    return sahne('dik',1080,2150,(.725,.16,.075,.018),7,(260,lambda x,y:y<.36 or y>.47 and .2<x<.8,.6,1080))+sahne('yatay',2200,1375,(.8,.07,.035,.006),3.4,(520,lambda x,y:.22<x<.78 and y<.52,.62,1500))
