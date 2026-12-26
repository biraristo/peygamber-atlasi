"""Karşılaştırma tablosunu (xlsx) üretir"""
import os,sys
BURASI=os.path.dirname(os.path.abspath(__file__)); KOK=os.path.dirname(os.path.dirname(BURASI)); sys.path.insert(0,BURASI)
from analiz import *
from openpyxl import Workbook
from openpyxl.styles import Font,Alignment,PatternFill
from openpyxl.utils import get_column_letter as L
wb=Workbook(); ws=wb.active; ws.title='Sıralar'
SOY={'rivayet-iskeleti':'Rivayet','noldeke':'Nöldeke','muir':'Muir','ayet-uzunlugu':'Ayet uzunluğu','mevdudi':'Mevdûdî','muhammed-ali':'Muhammad Ali','hirschfeld':'Hirschfeld','bell':'Bell','osman-mushafi':'Mushaf tertibi','ibn-mesud-mushafi':'Mushaf tertibi','ubey-mushafi':'Mushaf tertibi','berki-tertibi':'Mushaf tertibi','ali-mushafi':'Mushaf tertibi'}
O=[s for s in S if s!='ortalama-ayet-uzunlugu']; TUM=O; O=[s for s in O if s!='bell-musa-1939']
ws.append(['No','Sure']+[S[l]['ad'] for l in O]); ws.append(['','Soy']+[SOY[S[l]['soy']] for l in O])
for s in range(1,115):
    r=[s,AD[s]]
    for l in O:
        v=[x for x in V[l] if x[0]==s]
        if not v: r.append(None)
        elif l=='mevdudi': r.append(int(max(v,key=lambda x:x[2]-x[1])[3]))
        elif S[l]['birim']=='parca': r.append(round(poz(l)[s]) if s in poz(l) else None)
        else: r.append(v[0][3] if v[0][3]%1 else int(v[0][3]))
    ws.append(r)
for c in ws[1]: c.font=Font(bold=True); c.alignment=Alignment(wrap_text=True,vertical='top')
for c in ws[2]: c.font=Font(italic=True)
F=PatternFill('solid',fgColor='EFEFEF')
for c in list(ws[1])+list(ws[2]): c.fill=F
ws.column_dimensions['A'].width=5; ws.column_dimensions['B'].width=14
for i in range(3,len(O)+3): ws.column_dimensions[L(i)].width=17
ws.freeze_panes='C3'; ws.row_dimensions[1].height=62
w2=wb.create_sheet('Açıklamalar'); w2.append(['Liste','Sahibi','Yıl','Neden bu soyda','Konuya bakıyor mu','Kaynak','Kaynağın adresi','Not'])
K={}
for f in ('siralama','veri','yayin','sistem'):
    for r in rd(f'kaynaklar.{f}.csv'): K[r['kaynak_id']]=r
ev={'evet':'Evet','hayir':'Hayır','kismen':'Kısmen','bilinmiyor':'Bilinmiyor'}
for l in TUM:
    q=S[l]; k_=K[q['asil_kaynak_id']]
    n=q['not']
    if l=='bell-musa-1939': n+=' Bu yüzden "Sıralar" sayfasında yoktur; pasajları "Bell ve Mûsâ" sayfasındadır.'
    elif q['birim']=='parca' and l!='mevdudi': n+=' Bu liste sureleri böler; "Sıralar" sayfasında parçaların ayet ağırlıklı ortalama yeri yazılıdır. Yeri bilinen parçalar surenin yarısından azsa hücre boştur.'
    if l in('grimme-1895','neuwirth-erken-mekke','corpus-coranicum','dogrul-1934','muhammed-ali-1917','bell-musa-1939','mevdudi'): n+=' "Sıralar" sayfasında aynı sayı, aynı dönem ya da grup demektir.'
    w2.append([q['ad'],q['sahibi'],int(q['yil']),q['soy_gerekcesi'],ev[q['kissa_icerigi_kullaniyor']],k_['ad'],k_['adres'],n.strip()])
for c in w2[1]: c.font=Font(bold=True); c.fill=F
for col,w in zip('ABCDEFGH',(38,34,8,60,14,34,40,70)): w2.column_dimensions[col].width=w
for r in w2.iter_rows(min_row=2):
    for c in r: c.alignment=Alignment(wrap_text=True,vertical='top')
w2.freeze_panes='B2'
w3=wb.create_sheet('Bell ve Mûsâ'); w3.append(['No','Sure','Ayetler','Bell\'in verdiği dönem','Not'])
_b=[r for r in rd('sira_degerleri.siralama.csv') if r['siralama_id']=='bell-musa-1939']
for r in sorted(_b,key=lambda r:(float(r['sira'] or 9),int(r['sure_no']),int(r['ayet_bas']))):
    w3.append([int(r['sure_no']),AD[int(r['sure_no'])],f"{r['ayet_bas']}-{r['ayet_son']}" if r['ayet_bas']!=r['ayet_son'] else r['ayet_bas'],r['donem'] or 'Dönem yazmaz ya da belirsiz',r['not']])
for c in w3[1]: c.font=Font(bold=True); c.fill=F
for col,w in zip('ABCDE',(6,14,12,46,70)): w3.column_dimensions[col].width=w
for r in w3.iter_rows(min_row=2):
    for c in r: c.alignment=Alignment(wrap_text=True,vertical='top')
w3.freeze_panes='A2'
wb.save(KOK+'/siralama/sure-siralamalari-karsilastirma.xlsx')
print(ws.max_row,ws.max_column,w2.max_row)
