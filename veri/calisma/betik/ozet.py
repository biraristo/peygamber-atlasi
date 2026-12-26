# ozet.py : her bölüm için, tefsirlerde kıssayı muhataba / döneme / önceki söze bağlayan cümleleri toplar.
import json,re,os,sys,csv
sys.path.insert(0,'/home/user/w/betik')
from kaynak import KY
from kayit import blok,SAY,norm,sade_harita
W='/home/user/w'
def w(*x): return [re.compile(y) for y in x]
A=w('تسلي|يسلي|يسلى','تثبيت|تثبت قلب','معشر قريش|كفار قريش|مشركي قريش|مشركو قريش','كفار مكه|كفار مكة|اهل مكة|مشركي مكة|مشركو مكة','مشركي العرب|مشركو العرب|كفار العرب','لقومه من قريش|قومك من قريش|كفار قومك|قومك يا محمد|يا محمد[^.]{0,60}قومك','اليهود الذين|يهود المدينة','في عهد (رسول|النبي)|في زمن (رسول|النبي)|زمان (محمد|رسول|النبي)|عصر النبي|المعاصرين','نزلت في|فنزلت|نزلت هذه|سبب نزول|فانزل الله|انزل الله تعالي (هذه|فيه)|نزول (الاية|السورة|هذه)')
B=w('تعريض|يعرض ب|عرض ب','مناسبة|وجه النظم|وجه الاتصال|اتصال|انتقال','لما ذكر|لما قص|لما بين|لما كان|لما حك|لما فرغ|لما هدد|لما وعد','الغرض من|المقصود من|المراد من ذكر|القصد من|فائدة ذكر|الحكمة في','عبرة|اعتبار|يعتبر|ليعتبروا|موعظة','تهديد|وعيد|تخويف|يخوف|تحذير|يحذر|انذار','احتجاج|حجة علي|رد علي|ابطال|تكذيب|شبهة','اقتد|اسوة|تاس|اصبر|صبر|كما صبر','توبيخ|تقريع|تبكيت|التفات','استئناف|اعتراض|عطف علي|تفريع','القصص|القصة|قصة|تنظير|تمثيل|تشبيه')
C=w('قريش','قومك','مكة','المشركين|المشركون|المشركي','العرب','النبي|رسول الله|محمد','اليهود|اهل الكتاب|بني اسراييل|النصاري','المدينة|الهجرة|هجرة','المسلمين|المومنين|المؤمنين|اصحابه')
def puan(s): return 5*sum(bool(r.search(s)) for r in A)+2.2*sum(bool(r.search(s)) for r in B)+1*sum(bool(r.search(s)) for r in C)
SIRA='AS BK TB RZ MM ES IK KR IA EH AL SV BG IC VB SK MV ZM KS MF VE DM EB SN'.split()
EN=re.compile(r'Makkah|Mecca|Quraysh|Quraish|Holy Prophet|solace|consol|revealed|Jews|infidels of|connection|preceding|previous verses|sequence',re.I)
def parcala(t):
    t=SAY.sub(' ',t); t=re.sub(r'صفحة [٠-٩0-9]+',' ',t)
    for c in re.split(r'\n+|(?<=[^٠-٩0-9])\s?\.\s|\s؟\s|؛ |(?<=[a-z\])”"])\. ',t):
        c=' '.join(c.split())
        if len(c)<40: continue
        while len(c)>520:   # uzun cümle: virgülden böl
            i=max(c.rfind('، ',200,480),c.rfind(', ',200,480))
            if i<0: i=c.rfind(' ',0,480)
            yield c[:i+1]; c=c[i+1:].strip()
        yield c
def ozet(s,a,b,sinir=2600,kitapbasi=3):
    ad=[]
    for ks,k in enumerate(SIRA):
        L=[]
        for (x,y,t) in blok(k,s):
            if (x,y)==(0,0) or y<a or x>b: continue
            for i,c in enumerate(parcala(t)):
                if KY[k][5]=='en': p=2.6*len(set(m.lower() for m in EN.findall(c)))
                else:
                    n=norm(c); p=puan(n)
                    if x==a and i<2 and k in('AS','BK','RZ','ES','KS','EH'): p+=3   # bağlayan cümle çoğu kez açılıştadır
                if p>=4.5: L.append((p,x,y,c,k))
        L.sort(key=lambda z:-z[0]); n0=3+ (b-a)//25
        ad+= [(z[0]-0.05*ks,)+z[1:] for z in L[:max(kitapbasi,n0)+(3 if k in('AS','BK') else 0)]]
    ad.sort(key=lambda z:-z[0])
    sec=[];top=0
    for p,x,y,c,k in ad:
        ws=set(norm(c).split()); es=None
        for z in sec:
            if len(ws&z['w'])/max(1,min(len(ws),len(z['w'])))>0.62: es=z;break
        if es:
            if k not in [e[0] for e in es['es']] and k!=es['k']: es['es'].append((k,x))
            continue
        if top+len(c)*0.72>sinir: continue
        top+=len(c)*0.72; sec.append(dict(p=round(p,1),x=x,y=y,c=c,k=k,w=ws,es=[]))
    sec.sort(key=lambda z:(z['x'],-z['p']))
    for i,z in enumerate(sec,1): z['n']=i; z['w']=None
    return sec
H=re.compile('[\u064b-\u065f\u0670\u0640\u06d6-\u06ed\u08f0-\u08f2]')
if __name__=='__main__':
    os.makedirs(W+'/cikti/ozet',exist_ok=True)
    TR=json.load(open(W+'/metin/tur-diyanet.json')) if os.path.exists(W+'/metin/tur-diyanet.json') else None
    kipi=sys.argv[1:]
    sinir=2600
    if kipi and kipi[-1].startswith('+'): sinir=int(kipi.pop()[1:])
    for q in kipi:
        s,a,b=map(int,q.split('-')); z=ozet(s,a,b,sinir)
        json.dump(z,open(f'{W}/cikti/ozet/{s:03d}-{a:03d}-{b:03d}.json','w'),ensure_ascii=False)
        print(f'\n##### {s:03d}-{a:03d}-{b:03d}')
        for x in z: print(f"[{x['n']}] {x['k']} {x['x']}{'' if x['x']==x['y'] else '-'+str(x['y'])}{' ='+','.join(e[0] for e in x['es']) if x['es'] else ''}: {H.sub('',x['c'])}")
