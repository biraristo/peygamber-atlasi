"""Ayetin doğrudan seslendiği kişi bağ tablosunda yazılmış mı? Yalnız aday gösterir, tabloyu değiştirmez.
Kullanım: python3 seslenis_tara.py <quran_tr.json>   (npm: quran-json, dist/quran_tr.json)
Kıssadaki kişilerin birbirine sözü de yakalanır; her aday okunarak ayıklanır."""
import csv,json,re,sys,unicodedata,collections
from pathlib import Path
V=Path(__file__).resolve().parents[2]/"sistem/veri"
rd=lambda f:list(csv.DictReader(open(V/f,encoding="utf-8",newline="")))
def sade(t):
    t="".join(c for c in unicodedata.normalize("NFD",t.replace("ٱ","ا").replace("ٰ","")) if not unicodedata.combining(c) and c!="ـ")
    return re.sub(r"\s+"," "," "+re.sub(r"[^\u0621-\u064A ]"," ",t.replace("ى","ي"))+" ")
IZ={"peygamber":r" (?:يا|ي)?ا?يها (?:النبي|الرسول) | (?!(?:و|ف|ا|ب|ل|ك)*(?:ذلك|كذلك|تلك|اوليك|اولئك|ملك|الملك|الفلك|فلك|هنالك|يشرك|نشرك|اشرك|الشرك|شرك|مالك|يملك|املك|نملك|اهلك|يهلك|هلك|يترك|ترك|شك|هذانك) )\w{2,}ك | (?:و|ف|ا|ل|ب)*(?:اليك|عليك|لك|قبلك|ربك|بك|منك|معك|لربك|بربك|قومك|قلبك|فؤادك|اتاك|جاءك|كذبوك|يكذبوك|يحزنك|يحزنكم|يسلونك|يسالونك|يستفتونك|اوحينا اليك|تر|رايت|اريت|ارايت|فاصبر|اصبر|اذكر|اتل|نبيهم|نبئهم|اقصص|كنت|تكن|تكونن|تحسبن|انظر|سل|سلهم|سيلهم|فاعرض|فاعف|بشر|تحزن|نقص|نقصه|نتلوه|نتلوها|نتلو|نوحيه|نوحيها|يدريك|ادريك|ادراك|تقم|تطع|ترك|تري|لعلك|انك|انت|حسبك|نبيك|تعجب|ذرهم|ذرني|ذكر) ",
"muminler":r" (?:يا|ي)?ا?يها الذين (?:ا|ء)*منوا ","ehl-i-kitap":r"اهل الكتب|اهل الكتاب|بني اسر","2cogul":r"كم |تم | (?:ا|و|ف|ل)*ت\w+ون "}
def adaylar(yol):
    M={(s["id"],v["id"]):v for s in json.load(open(yol,encoding="utf-8")) for v in s["verses"]}
    var=collections.defaultdict(set)
    for b in rd("baglar.sistem.csv"):
        if b["duzey"]=="muhatap" and b["sonuc"]=="ayakta": var[b["pasaj_id"]].add(b["muhatap"])
    for p in rd("pasajlar.veri.csv"):
        s,a,z=int(p["sure_no"]),int(p["ayet_bas"]),int(p["ayet_son"])
        for m,iz in IZ.items():
            if m in var[p["pasaj_id"]]: continue
            if m=="2cogul" and var[p["pasaj_id"]]&{"muminler","ehl-i-kitap","karsi-cikanlar","birden-cok","munafiklar"}: continue
            bul=[x for x in range(a-1,z+2) if (s,x) in M and re.search(iz,sade(M[s,x]["text"]))]
            if bul: yield p,m,sorted(var[p["pasaj_id"]]),[(x,"" if a<=x<=z else "*",re.findall(iz,sade(M[s,x]["text"])),M[s,x]["translation"]) for x in bul]
if __name__=="__main__":
    n=collections.Counter()
    for p,m,v,b in adaylar(sys.argv[1]):
        n[m]+=1; print("##",p["pasaj_id"],m,"var:"+",".join(v))
        for x,k,i,t in b: print("  ",f"{x}{k}","/".join(w.strip() for w in i)[:40],"|",t)
    print(dict(n))
