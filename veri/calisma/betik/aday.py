# Envanterde olmayan ayetlerde kisa tefsirler/mealler peygamber ya da kavmini aniyor mu?
import json,re,sys
sys.path.insert(0,'/home/user/w/betik')
from envanter import oku
W='/home/user/w'
B=oku(); kap={(x['sure'],a) for x in B for a in range(x['bas'],x['son']+1)}
Q={(x['chapter'],x['verse']):x['text'] for x in json.load(open(f'{W}/metin/simple.json'))['quran']}
H=re.compile('[\u064b-\u065f\u0670\u0640\u06d6-\u06ed]')
def duz(t): return re.sub('[إأآٱ]','ا',H.sub('',t)).replace('ى','ي')
ar={'Âdem':r'\bو?[لب]?ادم\b(?! *عليه الصلاه)','Nûh':r'\bنوحا?\b','Hûd':r'\bهودا?\b|\bعادا?\b(?= )|قوم عاد','Sâlih':r'ثمود|\bقوم صالح|ناقه|\bالناقة','İbrâhîm':'ابراهيم','Lût':r'\bلوطا?\b','İsmâîl':'اسماعيل','İshâk':r'اسحاق|اسحق',"Ya'kûb":'يعقوب','Yûsuf':'يوسف','Şuayb':'شعيب|مدين','Mûsâ':'موسي|فرعون|التوراة|بني اسراييل|بنو اسراييل|بني إسرائيل','Hârûn':'هارون','Dâvûd':'داوود|داود|الزبور','Süleymân':'سليمان','Eyyûb':r'\bايوب','Yûnus':r'\bيونس','Zekeriyyâ':'زكريا','Yahyâ':r'\bيحيي بن|\bيحيي عليه','Îsâ':'عيسي|المسيح|الانجيل|مريم','Üzeyr':r'\bعزيرا?\b','İdrîs':'ادريس','İlyâs':r'\bالياس\b','Hızır':'الخضر\b','Lokmân':'لقمان','diğer':'ذو القرنين|ذي القرنين|بلعام|بلعم'}
tr={'Âdem':r'\bÂ?[ÂA]dem\b(?!oğ)','Nûh':r'\bN[uû]h\b','Hûd':r'\bH[uû]d\b|\bÂd\b','Sâlih':r'Sem[uû]d','İbrâhîm':r'İbrah[iî]m|İbrâh[iî]m','Lût':r'\bL[uû]t\b','Mûsâ':r'\bM[uû]s[aâ]\b|Firavun|Tevrat|İsrailoğul','Îsâ':r'\b[İÎ]s[aâ]\b|İncil|Meryem','Dâvûd':r'D[aâ]v[uû][dt]|Zebur','Süleymân':r'S[uü]leyman','Yûsuf':r'Y[uû]suf','Yûnus':r'Y[uû]nus','Üzeyr':'Üzeyir|Uzeyir','Şuayb':r'Şuay[bp]|Medyen',"Ya'kûb":r'Ya[’\'´]?k[uû][bp]'}
def yukle(k):
    D={}
    for s in range(1,115):
        for a,b,t in json.load(open(f'{W}/duz/{k}/{s}.json')):
            for i in range(a,b+1): D[(s,i)]=(t,b-a+1)
    return D
AR={k:yukle(k) for k in ('ar-tafsir-muyassar','ar-tafsir-al-mukhtasar','ar-tafsir-al-jalalayn')}
TM=yukle('turkish-mokhtasar')
ML={}
for f in ('tur-diyanetisleri','tur-elmalilihamdiya','tur-muhammedesed'):
    ML[f]={(x['chapter'],x['verse']):x['text'] for x in json.load(open(f'{W}/metin/{f}.json'))['quran']}
out=[]
for y,t in Q.items():
    if y in kap: continue
    p={}
    for k,D in AR.items():
        if y in D:
            d=duz(D[y][0])
            for ad,r in ar.items():
                if re.search(r,d): p.setdefault(ad,[]).append(k.split('-')[-1][:4]+('*' if D[y][1]>1 else ''))
    for k,D in [('tmuh',TM)]+[(f[4:8],m) for f,m in ML.items()]:
        if y in D:
            d=D[y][0] if isinstance(D[y],tuple) else D[y]
            for ad,r in tr.items():
                if re.search(r,d): p.setdefault(ad,[]).append(k)
    if p: out.append((y,p,t))
print(len(out))
for y,p,t in out:
    print(f'{y[0]}:{y[1]}',' '.join(f"{a}({','.join(v)})" for a,v in p.items()))
