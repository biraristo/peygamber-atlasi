"""Quranpedia indirilebilir kitaplarını yerel tara. Dizinler kanıt veya tarih değildir."""
import csv
import gzip
import hashlib
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

KOK = Path(__file__).resolve().parents[2]
HAM = KOK / 'ham-metin/qp'
CIKTI = KOK / 'sistem/ayetler'
KALIP = {
    "nispet":r"\b[وف]?نزلت (?:هذه الايه |هذه الايات |الايه |الايات |السوره )?في(?:ه[مان]*|نا|ك|هم|هن)?\b",
    "ardından":r"\b(?:فانزل (?:الله|عز)|فنزلت (?:هذه|الايه|الايات|سوره)|فانزلت هذه)\b",
    "sebep":r"\b[وف]?(?:اسباب|سبب) (?:النزول|نزول)",
    "itiraz ihtimali":r"\b(?:لم تنزل|ما نزلت|لا يصح|ليس بصحيح|لا يثبت)\b",
}
OLAY = {
    "Bedir":r"(?:يوم|غزوه|اسري|اهل|وقعه|اصحاب) بدر|ببدر",
    "Uhud":r"(?:يوم|غزوه|وقعه|شهداء|قتلي) احد",
    "Hendek":r"(?:يوم|غزوه|حفر|وقعه) (?:الخندق|الاحزاب)",
    "Hayber":r"خيبر", "Hudeybiye":r"الحديبيه", "Huneyn":r"(?:غزوه|يوم|وقعه) حنين",
    "Mekke’nin fethi":r"(?:فتح مكه|يوم الفتح)", "Tebük":r"تبوك",
    "Kıble değişimi":r"(?:تحويل|صرف|تغيير|نسخ) القبله",
    "Habeşistan":r"الي (?:ارض )?الحبشه", "Medine’ye göç":r"(?:هاجر|الهجره) الي المدينه",
    "Necran heyeti":r"(?:وفد|نصاري|اهل) نجران", "Vedâ haccı":r"حجه الوداع",
    "İfk":r"(?:حديث|اهل|قصه|حادثه) الافك", "Rıdvan biatı":r"بيعه (?:الرضوان|الشجره)",
    "İsrâ":r"ليله (?:الاسراء|اسري)", "Kurayza":r"قريظه", "Nadîr":r"بني النضير",
    "Zeyneb bint Cahş":r"زينب بنت جحش", "Recm":r"الرجم|رجم اليهود",
    "İlk vahiy":r"بدء الوحي|اول ما نزل", "Akabe biatı":r"بيعه العقبه",
    "Hâtıb":r"حاطب بن ابي بلتعه", "Nadr b. Hâris":r"النضر بن الحارث",
    "Tâif":r"(?:غزوه|يوم|حصار) الطايف", "Benî Mustalik":r"بني المصطلق",
}
TEMIZ = re.compile(r'[\u0640\u064b-\u065f\u0670\u06d6-\u06ed]')
BOS = re.compile('[^ء-غف-ي]+')
DONUS = str.maketrans("أإآٱىةئؤ","اااايهيو")
ETIKET = re.compile(r'<[^>]*>')
DESEN = [(k,re.compile(p)) for k,p in KALIP.items()]
ADLAR = [(k,re.compile(r'\b[وفبل]?(?:'+p+r')\b')) for k,p in OLAY.items()]


# Hızlı ön eleme, asıl karar yine tam desende.
IPUCU = dict(zip(OLAY, "بدر احد # خيبر الحديبيه حنين فتح تبوك القبله الحبشه المدينه نجران الوداع الافك بيعه ليله قريظه النضير زينب رجم # العقبه حاطب النضر الطايف المصطلق".split(), strict=True))
IPUCU.update({"nispet":"نزلت","ardından":"نزل","sebep":"نزول"})
def tara(s):
    s = BOS.sub(' ',TEMIZ.sub('',ETIKET.sub(' ',s)).translate(DONUS))
    return tuple(';'.join(k for k,p in grup if IPUCU.get(k,"#").strip("#") in s and p.search(s)) for grup in (DESEN,ADLAR))


def oku(f):
    # Aynı sayfa onlarca başlık altında gelebilir. Çok büyük kitapları akışta işle.
    ayir = b'{"surah":'
    with gzip.open(f) as g:
        ilk = g.read(1024*1024)
        bas, kalan = ilk.split(b'"ayahs":[',1)
        yield json.loads(bas[:-1]+b'}')['book']
        while True:
            ek = g.read(1024*1024)
            bolum = (kalan+ek).split(ayir)
            if bolum[0].strip():
                raise ValueError('Beklenmeyen şema '+f.name)
            for parca in bolum[1:-1]:
                yield json.loads(ayir+parca.rstrip().removesuffix(b','))
            kalan = ayir + bolum[-1]
            if not ek:
                yield json.loads(kalan.rstrip().removesuffix(b']}'))
                return


def yaz(ad, baslik, satirlar, klasor):
    with (klasor / (ad+'.csv')).open('w',encoding='utf-8',newline='') as f:
        w = csv.writer(f,lineterminator='\n')
        w.writerow(baslik.split())
        w.writerows(satirlar)


def ozet(f):
    return hashlib.sha256(f.read_bytes()).hexdigest()


def main(ham, cikti):
    cikti.mkdir(parents=True,exist_ok=True)
    kitaplar, izler, kapsam = [], [], []
    for f in sorted(ham.glob('[0-9]*.gz'),key=lambda f:int(f.stem)):
        it = oku(f)
        kitap = next(it)
        no = str(kitap['id'])
        if no != f.stem:
            raise ValueError(f)
        tur = 'esbâb' if no in ('460','2919') else 'tefsir'
        sayfalar = {}
        adresler = set()
        for a in it:
            ref = (a['surah'],a['ayah'])
            for c in a['content']:
                if not c.get('text','').strip():
                    continue
                adresler.add(ref)
                kod = hashlib.sha256(c['text'].encode()).hexdigest()
                key = (c.get('part'),c.get('page'),kod)
                if key not in sayfalar:
                    sayfalar[key] = (*tara(c['text']),set())
                sayfalar[key][2].add(ref)
        adet = 0
        for (cilt,sayfa,kod),(isaret,olay,refs) in sayfalar.items():
            if tur=='esbâb' or isaret or olay:
                izler.append([no,cilt,sayfa,kod[:16],';'.join(f'{s}:{a}' for s,a in sorted(refs)),isaret,olay])
                adet += 1
        for s,a in sorted(adresler):
            kapsam.append((s,a,no))
        kitaplar.append([no,tur,kitap['name'],(kitap.get('author') or {}).get('ar_name'),
            kitap['nasher'],kitap['edition'],len(adresler),len(sayfalar),adet,ozet(f)])
        print(no,kitap['name'],len(adresler),len(sayfalar),adet,flush=True)
    k = defaultdict(list)
    for s,a,no in kapsam:
        k[s,a].append(no)
    yaz('kapsam','sure ayet kitaplar',([s,a,';'.join(k[s,a])] for s,a in sorted(k)),cikti)
    yaz('arsiv','kitap tur eser yazar yayinci baski baslik parca iz sha256',kitaplar,cikti)
    yaz('izler','kitap cilt sayfa parca adresler kalip konu',izler,cikti)
    riv = []
    for i,g in enumerate(json.loads((ham/'all.json').read_bytes()),1):
        for j,s in enumerate(g['occasions'],1):
            riv.append([f'M-{i:03}-{j}', ';'.join(f"{g['surah']}:{a}" for a in g['ayahs']),*tara(s),hashlib.sha256(s.encode()).hexdigest()[:16]])
    yaz('derleme','kayit adresler kalip konu parca',riv,cikti)


if __name__=='__main__':
    main(Path(sys.argv[1]) if len(sys.argv)>1 else HAM,Path(sys.argv[2]) if len(sys.argv)>2 else CIKTI)
