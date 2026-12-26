"""Bir ya da daha çok peygamberin pasajları ile önü/ardı ve sure başı/sonu ayetlerini 22 tefsirden indirir. indir.py ibrahim nuh ... """
import csv,sys,os,concurrent.futures as F,urllib.request,json,time
V="/root/kopya/veri/"; H="/root/ham/tum/"
ED="ar-tafseer-tahrir-al-tanwir nazam-al-durar-al-biqa-i tafsir-al-razi al-bahr-al-muhit al-muharrar-al-wajiz-ibn-atiyyah ar-tafsir-al-tabari tafsir-al-samarqandi al-basit fath-al-qadir-al-shawkani mahasin-al-ta-wil-al-qasimi al-kashshaf-al-zamakhshari tafsir-al-alusi tafsir-abi-al-su-ood ar-tafseer-al-qurtubi mawsoo-at-al-tafsir-al-ma-thoor al-durr-al-manthur ar-tafsir-ibn-kathir tafsir-al-mawardi tafsir-ibn-al-jawzi ar-tafsir-al-baghawi adwa-al-bayan".split()
R=lambda f:list(csv.DictReader(open(V+f,encoding="utf-8",newline="")))
n={int(r["sure_no"]):int(r["ayet_sayisi"]) for r in R("sureler.sistem.csv")}
A=set()
for p in R("pasajlar.veri.csv"):
    if p["peygamber"] not in sys.argv[1:]: continue
    s,a,b=int(p["sure_no"]),int(p["ayet_bas"]),int(p["ayet_son"])
    A|={(s,v) for v in range(max(1,a-3),min(n[s],b+4)+1)}|{(s,1),(s,2),(s,n[s])}
W=[(e,s,v) for s,v in sorted(A) for e in ED if not os.path.exists(f"{H}{e}-{s}-{v}.json")]
print(len(A),"ayet",len(W),"dosya",flush=True)
def al(x):
    e,s,v=x
    for k in range(3):
        try:
            d=urllib.request.urlopen(f"https://raw.githubusercontent.com/spa5k/tafsir_api/main/tafsir/{e}/{s}/{v}.json",timeout=40).read(); json.loads(d); break
        except urllib.error.HTTPError as h:
            if h.code==404: d=b'{"text":""}'; break
            time.sleep(1+k); d=None
        except Exception: time.sleep(1+k); d=None
    if d is None: return 0
    open(f"{H}{e}-{s}-{v}.json","wb").write(d); return 1
t=time.time()
with F.ThreadPoolExecutor(32) as ex: o=sum(ex.map(al,W))
print(o,"indi",len(W)-o,"kaldı",round(time.time()-t),"sn")
