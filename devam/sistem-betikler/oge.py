import json,re,csv
q=json.load(open("/root/ham/npm/x/package/dist/quran.json"))
yer={r["sure_no"]:r["yer"] for r in csv.DictReader(open("/root/kopya/veri/sureler.sistem.csv"))}
def duz(t):
    t=re.sub("[\u0610-\u061a\u064b-\u065f\u06d6-\u06ed\u0640]","",t.replace("\u0670","ا").replace("ٱ","ا"))
    return re.sub("[أإآ]","ا",t).replace("ى","ي")
A=[(s["id"],v["id"],duz(v["text"])) for s in q for v in s["verses"]]
def ara(ad,pat):
    b=[(s,v) for s,v,t in A if re.search(pat,t)]
    print(ad,len(b),"mekki:",[f"{s}:{v}" for s,v in b if yer[str(s)]=="mekki"],"medeni/tart:",[f"{s}:{v}" for s,v in b if yer[str(s)]!="mekki"][:40])
ara("ya ehlel kitab","يا?ا?هل الكتاب|ياهل الكتاب")
ara("ehlel kitab","اهل الكتاب")
ara("ya beni israil","ي[ا]*بني? ?اسر")
ara("ellezine hadu","الذين هادوا")
ara("yahud","يهود")
ara("ya eyyuhellezine amenu","يا?يها الذين امنوا")
ara("istifzaz","فزز|ستفز")
ara("sahir ev mecnun","ساحر او مجنون|مجنون")
ara("eza (azev, yuzi)","اذوا|يوذ|توذ|اذيت|اذي |اوذ|ءاذ")
ara("kablehum","قبلهم")
ara("katl/kital emri","قاتلوا|القتال|يقاتل")
print("-----")
ara("deb'i ali firavn","داب ال فرعون")
ara("de'b","داب ")
ara("istifzaz mine'l-ard","ستفز.*من الارض")
ara("zulumat->nur cikar","(اخرج|يخرج|لتخرج|ليخرج).*الظلمات الي النور")
ara("26 nakarat","وما كان اكثرهم مومنين")
ara("hel etake","هل اتاك|هل اتيك")
ara("uhricu min diyar","(اخرج|خرج).*ديار")
ara("ya ehle/ellezine utu","ايها الذين اوتوا|ايها الذين هادوا")
ara("musa anilan","موسي")
