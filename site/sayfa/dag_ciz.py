# Nur dağı: Copernicus GLO-30 yükseklik verisinden alacakaranlık görünüşü
import numpy as np,sys,math
from numba import njit,prange
from scipy.ndimage import zoom,gaussian_filter
from PIL import Image
W,H,cik=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
P=dict(a.split('=') for a in sys.argv[4:]);g=lambda k,d:float(P.get(k,d))
w=np.load('/tmp/src/dag/w.npy');Z=int(g('Z',7))
la=math.radians(21.458);dy=30.9;dx=30.9*math.cos(la)
h=zoom(w,(Z,Z),order=3).astype('f4');px,py=dx/Z,dy/Z;N=h.shape[0]
# küçük ölçekli kaya dokusu: eğimle büyüyen, birkaç ölçekte gürültü
R=np.random.default_rng(4)
def gur(o):
    n=int(N/o)+3;return zoom(R.standard_normal((n,n)).astype('f4'),(N/n+.02,)*2,order=3)[:N,:N]
gy,gx=np.gradient(gaussian_filter(h,4),py,px);eg=np.clip(np.hypot(gx,gy),0,1.3)
d=0
for o,s in((22,7),(11,4.6),(5.5,2.9),(2.8,1.7),(1.4,.9)):
    q=gur(o);d=d+s*(1-2*np.abs(np.tanh(q*.8)))
h=(h+d*np.clip(eg*1.5,.16,1.6)*g('puruz',1)).astype('f4')
ORT=N/2;tepe=(ORT,ORT) # dizinin ortası 21.4575,39.8592
def yer(e,n):return ORT+e/px,ORT-n/py  # metre doğu, kuzey -> sütun, satır
@njit(fastmath=True)
def hh(h,x,y):
    n=h.shape[0]
    if x<1 or y<1 or x>=n-2 or y>=n-2:return -1e4
    i,j=int(y),int(x);a,b=y-i,x-j
    return (h[i,j]*(1-b)+h[i,j+1]*b)*(1-a)+(h[i+1,j]*(1-b)+h[i+1,j+1]*b)*a
@njit(parallel=True,fastmath=True)
def izle(h,W,H,ex,ey,ez,F,Rr,U,fl,cx0,cy0,px,py):
    t=np.full((H,W),-1.,np.float32)
    for r in prange(H):
        for c in range(W):
            u=(c-cx0)/fl;v=(cy0-r)/fl
            dxx=F[0]+Rr[0]*u+U[0]*v;dyy=F[1]+Rr[1]*u+U[1]*v;dz=F[2]+U[2]*v
            s=20.;o=20.
            while s<9000:
                z=ez+dz*s;k=z-hh(h,ex+dxx*s/px,ey-dyy*s/py)
                if z>1200 and dz>0:break
                if k<0:
                    a,b=o,s
                    for _ in range(8):
                        m=(a+b)/2
                        if ez+dz*m<hh(h,ex+dxx*m/px,ey-dyy*m/py):b=m
                        else:a=m
                    t[r,c]=b;break
                o=s;s+=max(1.5,k*.35,s*.0012)
    return t
@njit(parallel=True,fastmath=True)
def golge(h,X,Y,Zz,m,L,px,py):
    o=np.ones(X.shape,np.float32)
    for r in prange(X.shape[0]):
        for c in range(X.shape[1]):
            if not m[r,c]:continue
            s=6.;q=1.
            while s<2500:
                k=Zz[r,c]+1+L[2]*s-hh(h,X[r,c]+L[0]*s/px,Y[r,c]-L[1]*s/py)
                if k<0:q=0.;break
                q=min(q,k*14/s);s+=max(3.,k*.4)
            o[r,c]=q
    return o
yon=math.radians(g('yon',38));uz=g('uz',1500);hed=np.array([g('hx',0),g('hy',40),g('hz',470)])  # kamera, hedefin güneybatısında
e=-math.sin(yon)*uz;n=-math.cos(yon)*uz
ex,ey=yer(hed[0]+e,hed[1]+n);ez=max(hh(h,ex,ey)+g('yuk',12),g('ez',0))
F=np.array([hed[0]-(hed[0]+e),hed[1]-(hed[1]+n),hed[2]-ez]);F/=np.linalg.norm(F)
Rr=np.array([F[1],-F[0],0]);Rr/=np.linalg.norm(Rr);U=np.cross(Rr,F)
fl=g('fl',1.5)*g('ol',W);cx0,cy0=W*g('cx',.5),H*g('cy',.6)
t=izle(h,W,H,ex,ey,ez,F,Rr,U,fl,cx0,cy0,px,py);m=t>0
cc,rr=np.meshgrid(np.arange(W),np.arange(H));u=(cc-cx0)/fl;v=(cy0-rr)/fl
D=F[None,None]+Rr[None,None]*u[...,None]+U[None,None]*v[...,None]
X=ex+D[...,0]*t/px;Y=ey-D[...,1]*t/py;Zz=ez+D[...,2]*t
gy,gx=np.gradient(h,py,px);from scipy.ndimage import map_coordinates as mc
nx=-mc(gx,[Y,X],order=1,mode='nearest');ny=mc(gy,[Y,X],order=1,mode='nearest');nz=np.ones_like(nx)
q=np.sqrt(nx*nx+ny*ny+1);nx/=q;ny/=q;nz/=q
az,yk=math.radians(g('az',290)),math.radians(g('yk',24));L=np.array([math.sin(az)*math.cos(yk),math.cos(az)*math.cos(yk),math.sin(yk)])
S=golge(h,X.astype('f4'),Y.astype('f4'),Zz.astype('f4'),m,L,px,py);S=gaussian_filter(S,.6)
ay=np.clip(nx*L[0]+ny*L[1]+nz*L[2],0,1)*S
gen=gaussian_filter(h,18);oy=np.clip(.5+(h-gen)/26,0,1);ao=.35+.65*mc(oy,[Y,X],order=1,mode='nearest')
renk=lambda *a:np.array(a,'f4')
taban=renk(.62,.50,.47)*(.8+.35*mc(np.clip(gur(5)*.5+.5,0,1),[Y,X],order=1)[...,None]) 
# ufkun kızıllığı arkadan, ay ışığı yandan
gok=renk(.13,.14,.30);kiz=renk(.55,.27,.26);ayr=renk(.78,.76,1.0)
arka=np.clip(nx*F[0]+ny*F[1],0,1)
I=taban*((gok*(.45+.55*nz)[...,None]*ao[...,None]*1.15)+ayr*ay[...,None]*g('ay',.72)+kiz*arka[...,None]*.35*ao[...,None])
# gök
el=D[...,2]/np.linalg.norm(D,axis=2);yy=np.clip((el-g('uf',.02))/g('gok',.55),0,1)[...,None]
k0,k1,k2,k3=renk(.93,.56,.42),renk(.52,.30,.44),renk(.20,.19,.42),renk(.045,.055,.15)
sk=np.where(yy<.14,k0+(k1-k0)*(yy/.14),np.where(yy<.42,k1+(k2-k1)*((yy-.14)/.28),k2+(k3-k2)*np.clip((yy-.42)/.58,0,1)**.8))
me,mn=g('me',45),g('mn',18);mx,my=yer(me,mn);mz=hh(h,mx,my)+5
lx,ly,lz=(mx-X)*px,(Y-my)*py,mz-Zz;r2=lx*lx+ly*ly+lz*lz;rl=np.sqrt(r2)
isk=np.clip((nx*lx+ny*ly+nz*lz)/rl*.7+.3,0,1)*g('isk',520)/(r2+g('yu',260))*np.exp(-rl/g('me_',110))
I=I+taban*renk(1,.68,.30)*np.clip(isk,0,1.6)[...,None]*m[...,None]
# hava: uzaklaştıkça ufuk rengine karışır
sis=1-np.exp(-np.clip(t-uz*.55,0,None)/g('sis',5200));sr=renk(.50,.31,.44)
I=I*(1-sis[...,None])+sr*sis[...,None]*.9
yk_=np.clip((rr-cy0-H*g('kb',.1))/(H*g('ks',.2)),0,1)[...,None]**.8
I=I*(1-yk_)+renk(.09,.106,.22)*yk_
I=np.where(m[...,None],I,sk)
I=np.clip(I,0,1)**(1/1.12)+R.normal(0,.004,I.shape)
Image.fromarray((np.clip(I,0,1)*255).astype('u1')).save(cik)

import json
def ek(e_,n_,dz=0):
    x,y=yer(e_,n_);z=hh(h,x,y)+dz;p=np.array([(x-ex)*px,-(y-ey)*py,z-ez]);d_=p@F;c,r=cx0+p@Rr/d_*fl,cy0-p@U/d_*fl
    gor=not(0<=r<H and 0<=c<W) or t[int(r),int(c)]<0 or t[int(r),int(c)]>np.linalg.norm(p)-g('tol',14)
    return [round(float(c)/W*1000,1),round(float(r)/W*1000,1),round(float(d_)),bool(gor)]
# patika: mağaradan kameraya doğru, yamaçta zikzak
ce,cn=hed[0]+e,hed[1]+n;ge=np.array([ce-me,cn-mn]);bo=np.linalg.norm(ge);ge/=bo;yan=np.array([-ge[1],ge[0]])
Q=[]
for i in range(900):
    a=i/899;s_=a**1.25*760;f=s_/760
    gen_=min(1,s_/60)*(16+95*min(1,s_/420))*(1-f**2*.8)
    fz=2*math.pi*(3.1*(1-(1-f)**1.7))
    q_=np.array([me,mn])+ge*s_+yan*(gen_*math.sin(fz)+g('kay',0)*f*(1-f))
    Q.append(ek(q_[0],q_[1],.4))
json.dump(dict(oran=H/W,magara=ek(me,mn,2),tepe=ek(85,62),yol=Q),open(cik.rsplit('.',1)[0]+'.json','w'))
print(ek(me,mn,2),ek(85,62),Q[-1],sum(z[3] for z in Q))
