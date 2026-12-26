# 25 peygamber adinin gectigi ayetler
import json,re,collections
Q=json.load(open('/home/user/w/metin/simple.json'))['quran']
H=re.compile('[\u064b-\u065f\u0670\u0640\u06d6-\u06ed]')
def duz(t):
    t=H.sub('',t); return re.sub('[إأآٱ]','ا',t).replace('ى','ي').replace('ؤ','و').replace('ئ','ي')
kel=collections.Counter()
for x in Q:
    for w in duz(x['text']).split(): kel[w]+=1
kok={'Âdem':'ادم','İdris':'ادريس','Nuh':'نوح','Hud':'هود','Salih':'صالح','İbrahim':'ابراهيم','Lut':'لوط','İsmail':'اسماعيل','İshak':'اسحاق|اسحق','Yakub':'يعقوب','Yusuf':'يوسف','Şuayb':'شعيب','Musa':'موسي','Harun':'هارون|هرون','Davud':'داوود|داود|داوُد','Süleyman':'سليمان','Eyyub':'ايوب','İlyas':'الياس|ال ياسين|ياسين','Elyesa':'اليسع','Yunus':'يونس','Zülkifl':'الكفل','Zekeriya':'زكريا','Yahya':'يحيي','İsa':'عيسي','Mesih':'المسيح','Muhammed':'محمد','Ahmed':'احمد','Zünnun':'النون','İsrail':'اسراييل','Üzeyir':'عزير','Lokman':'لقمان','Zülkarneyn':'القرنين','Meryem':'مريم','Firavun':'فرعون','Karun':'قارون','Haman':'هامان','Semud':'ثمود','Âd':'عاد','Medyen':'مدين','Eyke':'الايكة|ليكة','Ress':'الرس','Hicr':'الحجر','Mutefikat':'الموتفك','Talut':'طالوت','Calut':'جالوت','Azer':'ازر','Tübba':'تبع','Ahkaf':'الاحقاف'}
for a,k in kok.items():
    print(a,[(w,n) for w,n in kel.items() if re.search(k,w)])
