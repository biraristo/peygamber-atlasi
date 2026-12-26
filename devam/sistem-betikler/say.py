import json,re,csv
q=json.load(open("/root/ham/npm/x/package/dist/quran.json"))
yer={r["sure_no"]:r["yer"] for r in csv.DictReader(open("/root/kopya/veri/sureler.sistem.csv"))}
def duz(t):
    t=re.sub("[\u0610-\u061a\u064b-\u065f\u06d6-\u06ed\u0640]","",t.replace("\u0670","ا"))
    t=re.sub("[ٱأإآ]","ا",t).replace("ى","ي").replace("ء","").replace("ؤ","و").replace("ئ","ي")
    return re.sub("ا+","ا",t)
A=[(s["id"],v["id"],duz(v["text"])) for s in q for v in s["verses"]]
def ara(ad,pat):
    b=[(s,v) for s,v,t in A if re.search(pat,t)]
    print(f"{ad}: {len(b)} mekki={[f'{s}:{v}' for s,v in b if yer[str(s)]=='mekki']} öteki={[f'{s}:{v}' for s,v in b if yer[str(s)]!='mekki'][:100]}")
if __name__=="__main__":
    print([t for s,v,t in A if (s,v) in((33,69),(33,53),(26,8),(62,6),(79,15))])
    ara("ey hâdû","يايها الذين هادوا"); ara("ey âmenû","يايها الذين امنوا"); ara("ezâ","(يوذ|توذ|اذوا موسي|اذيهم|يوذين|اوذ)")
    ara("firavn de'bi","كداب ال فرعون"); ara("nakarat","وما كان اكثرهم مومنين"); ara("istifzaz ard","ستفز.*من الارض"); ara("istifzaz","ستفز")
    ara("ey ehl-i kitap","ياهل الكتاب|ي اهل الكتاب"); ara("büyücü ya da deli","ساحر او مجنون"); ara("aydınlığa çıkar","خرج.*من الظلمات الي النور")
