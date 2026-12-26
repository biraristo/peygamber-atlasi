# oku.py sure bas son [kitap,kitap] [azami harf]  : bölümü örten blokları basar
import json,sys,os,re
H=re.compile('[\u064b-\u065f\u0670\u0640\u06d6-\u06ed\u08f0-\u08f2]')
def sade(t):
    t=H.sub('',t); t=re.sub(r'\(p-[٠-٩]+\)|صفحة [٠-٩]+|\[\[.*?\]\]','',t,flags=re.S) if False else H.sub('',t)
    return re.sub(r'\(p-[٠-٩]+\)','',t)
D='/home/user/w/duz'
KS='ar-tafsir-al-tabari al-kashshaf-al-zamakhshari al-muharrar-al-wajiz-ibn-atiyyah tafsir-al-razi ar-tafseer-al-qurtubi nazam-al-durar-al-biqa-i tafsir-abi-al-su-ood fath-al-qadir-al-shawkani tafsir-al-alusi ar-tafseer-tahrir-al-tanwir ar-tafsir-ibn-kathir al-durr-al-manthur en-asbab-al-nuzul-by-al-wahidi en-tafsir-maarif-ul-quran mawsoo-at-al-tafsir-al-ma-thoor tafsir-al-mawardi tafsir-ibn-al-jawzi ar-tafsir-al-baghawi al-basit tafsir-al-samarqandi al-bahr-al-muhit mahasin-al-ta-wil-al-qasimi adwa-al-bayan tafsir-ibn-abi-hatim'.split()
def bloklar(k,s,a,b):
    p=f'{D}/{k}/{s}.json'
    if not os.path.exists(p): return []
    return [x for x in json.load(open(p)) if not(x[1]<a or x[0]>b)]
if __name__=='__main__':
    s,a,b=map(int,sys.argv[1:4]); ks=sys.argv[4].split(',') if len(sys.argv)>4 and sys.argv[4]!='-' else KS
    n=int(sys.argv[5]) if len(sys.argv)>5 else 10**9
    if n==0:
        for k in ks: print(k,[(x[0],x[1],len(x[2])) for x in bloklar(k,s,a,b)])
        sys.exit()
    for k in ks:
        for x in bloklar(k,s,a,b): print(f'\n=== {k} [{s}:{x[0]}-{x[1]}] ({len(x[2])})\n{sade(x[2])[:n]}')
