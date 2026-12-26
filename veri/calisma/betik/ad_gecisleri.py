import json,re,csv
W='/home/user/w'
Q=json.load(open(f'{W}/metin/simple.json'))['quran']
H=re.compile('[\u064b-\u065f\u0670\u0640\u06d6-\u06ed]')
def duz(t):
    t=H.sub('',t); return re.sub('[إأآٱ]','ا',t).replace('ى','ي').replace('ؤ','و').replace('ئ','ي')
SURE="Fâtiha,Bakara,Âl-i İmrân,Nisâ,Mâide,En'âm,A'râf,Enfâl,Tevbe,Yûnus,Hûd,Yûsuf,Ra'd,İbrâhîm,Hicr,Nahl,İsrâ,Kehf,Meryem,Tâhâ,Enbiyâ,Hac,Mü'minûn,Nûr,Furkân,Şuarâ,Neml,Kasas,Ankebût,Rûm,Lokmân,Secde,Ahzâb,Sebe',Fâtır,Yâsîn,Sâffât,Sâd,Zümer,Mü'min,Fussilet,Şûrâ,Zuhruf,Duhân,Câsiye,Ahkâf,Muhammed,Fetih,Hucurât,Kâf,Zâriyât,Tûr,Necm,Kamer,Rahmân,Vâkıa,Hadîd,Mücâdele,Haşr,Mümtehine,Saf,Cum'a,Münâfikûn,Tegâbün,Talâk,Tahrîm,Mülk,Kalem,Hâkka,Meâric,Nûh,Cin,Müzzemmil,Müddessir,Kıyâme,İnsân,Mürselât,Nebe',Nâziât,Abese,Tekvîr,İnfitâr,Mutaffifîn,İnşikâk,Burûc,Târık,A'lâ,Gâşiye,Fecr,Beled,Şems,Leyl,Duhâ,İnşirâh,Tîn,Alak,Kadir,Beyyine,Zilzâl,Âdiyât,Kâria,Tekâsür,Asr,Hümeze,Fîl,Kureyş,Mâûn,Kevser,Kâfirûn,Nasr,Tebbet,İhlâs,Felak,Nâs".split(',')
assert len(SURE)==114
P='^(?:[وفبلك]|ول|فل|وب)?(?:%s)$'
kural=[('Âdem','ad','ادم',None),('İdrîs','ad','ادريس',None),('Nûh','ad','نوحا?',None),
('Hûd','ad','هودا?',{(7,65),(11,50),(11,53),(11,58),(11,60),(11,89),(26,124)}),
('Sâlih','ad','صالحا?',{(7,73),(7,75),(7,77),(11,61),(11,62),(11,66),(11,89),(26,142),(27,45)}),
('İbrâhîm','ad','ابراهيم',None),('Lût','ad','لوطا?',None),('İsmâîl','ad','اسماعيل',None),('İshâk','ad','اسحاق',None),
('Ya\'kûb','ad','يعقوب',None),('Ya\'kûb','diğer ad (İsrâîl)','اسراييل',{(3,93),(19,58)}),('Yûsuf','ad','يوسف',None),('Şuayb','ad','شعيبا?',None),
('Mûsâ','ad','موسي',None),('Hârûn','ad','هارون',None),('Dâvûd','ad','داوود',None),('Süleymân','ad','سليمان',None),
('Eyyûb','ad','ايوب',None),('İlyâs','ad','الياس',None),('İlyâs','diğer ad (İl Yâsîn, tartışmalı)','ياسين',{(37,130)}),
('Elyesa\'','ad','اليسع',None),('Yûnus','ad','يونس',None),('Yûnus','unvan (Zünnûn)','النون',{(21,87)}),('Yûnus','unvan (balık sahibi)','الحوت',{(68,48)}),
('Zülkifl','ad','الكفل',None),('Zekeriyyâ','ad','زكريا',None),
('Yahyâ','ad','يحيي',{(3,39),(6,85),(19,7),(19,12),(21,90)}),
('Îsâ','ad','عيسي',None),('Îsâ','unvan (Mesîh)','المسيح',None),
('Muhammed','ad','محمد',None),('Muhammed','diğer ad (Ahmed)','احمد',{(61,6)})]
sat=[]
for ad,tur,k,izin in kural:
    r=re.compile(P%k)
    for x in Q:
        y=(x['chapter'],x['verse'])
        if izin is not None and y not in izin: continue
        b=[w for w in x['text'].split() if r.match(duz(w))]
        if b: sat.append([ad,tur,y[0],SURE[y[0]-1],y[1],len(b),' '.join(b),x['text'].replace('۞','').strip()])
        elif izin is not None: print('BULUNAMADI',ad,y,x['text'])
sira=[]; [sira.append(a) for a,*_ in kural if a not in sira]
sat.sort(key=lambda r:(sira.index(r[0]),r[2],r[4],r[1]))
json.dump(sat,open(f'{W}/cikti/ad.json','w'),ensure_ascii=False)
with open(f'{W}/cikti/ad-gecisleri.csv','w',newline='',encoding='utf-8-sig') as f:
    w=csv.writer(f); w.writerow(['peygamber','gecis_turu','sure_no','sure','ayet','ayetteki_gecis_sayisi','metindeki_bicim','arapca_metin']); w.writerows(sat)
for a in sira:
    for t in dict.fromkeys(r[1] for r in sat if r[0]==a):
        z=[r for r in sat if r[0]==a and r[1]==t]; print('%-10s %-34s geçiş %3d  ayet %3d  sure %2d'%(a,t,sum(r[5] for r in z),len(z),len({r[2] for r in z})))
print('ad geçen ayet (25 peygamber, Muhammed hariç):',len({(r[2],r[4]) for r in sat if r[0]!='Muhammed'}),'sure:',len({r[2] for r in sat if r[0]!='Muhammed'}))
