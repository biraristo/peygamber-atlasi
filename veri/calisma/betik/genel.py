import json,re,sys
sys.path.insert(0,'/home/user/w/betik')
from envanter import oku
W='/home/user/w'
B=oku(); kap={(x['sure'],a) for x in B for a in range(x['bas'],x['son']+1)}
H=re.compile('[\u064b-\u065f\u0670\u0640\u06d6-\u06ed]')
def duz(t): return re.sub('[إأآٱ]','ا',H.sub('',t)).replace('ى','ي')
M={(x['chapter'],x['verse']):x['text'] for x in json.load(open(f'{W}/metin/tur-diyanetisleri.json'))['quran']}
r=re.compile(r'رسل|رسول من|رسولا |رسوله? الا|النبيين|النبيون|الانبياء|نبيا|من قبلك|من قبلهم|من قبلكم|قبلهم من|اهلكنا|القرون|قرن|الاولين|القري|قريه|قرية|الطور|سنه الله|سنة|بني اسراييل|طين|صلصال|من تراب|نفس واحده|نفس واحدة|حنيف|حنفاء|ملة|ابليس|السبت|الحواريين|سامري|القرون|امه رسول|الاحزاب|الكتاب من قبل|حوت|سفينه|الفلك المشحون|بشرا? مثل')
for x in json.load(open(f'{W}/metin/simple.json'))['quran']:
    y=(x['chapter'],x['verse'])
    if y in kap: continue
    m=r.findall(duz(x['text']))
    if m: print(f'{y[0]}:{y[1]}',sorted(set(m)),'|',M[y][:230])
