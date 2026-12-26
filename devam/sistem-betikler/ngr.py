import json,re,sys
z=lambda t:re.sub(r"[^\u0621-\u064a ]"," ",re.sub("[\u064b-\u065f\u06d6-\u06ed\u0640\u0670]","",re.sub("<[^>]+>"," ",t))).replace("أ","ا").replace("إ","ا").replace("آ","ا").split()
def g(f):
    try: return z(json.load(open("/root/ham/zayif/"+f))["text"])
    except Exception: return []
def n(w,k=6): return {tuple(w[i:i+k]) for i in range(len(w)-k+1)}
kuran=set()
for l in json.load(open("/root/kopya/../ham/quran.json")) if False else []: pass
R="tafsir-al-razi";B="nazam-al-durar-al-biqa-i"
import glob
tot=o=0
for f in glob.glob(f"/root/ham/zayif/{B}-*.json"):
    s=f.split(B)[1]; b=n(g(B+s)); r=n(g(R+s)); t=n(g("ar-tafsir-al-tabari"+s)); tot+=len(b); o+=len((b&r)-t)
print("Bikâî altılı",tot,"Râzî ile ortak",o, "%.2f"%(100*o/max(tot,1)))
b=n(g(B+"-18-60.json"))&n(g(R+"-18-60.json")); print(len(b),[" ".join(x) for x in list(b)[:8]])
