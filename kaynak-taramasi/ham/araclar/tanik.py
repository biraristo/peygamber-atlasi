import json,csv,glob,re,sys,unicodedata
# tanik*.jsonl -> taniklar.yayin.csv ; her alıntı ham metinde aranır, bulunamazsa yazılmaz
PDF='/home/user/pdf/'; V='/mnt/project-files/sistem/veri/'
OFF=json.load(open('/home/user/work/sayfa.json'))  # kaynak_id -> [dosya, ilk pdf sayfasının basılı numarası]
def n(s):
    s=unicodedata.normalize('NFKC',s).lower()
    return re.sub(r'[\W\d_]+','',s)
cache={}
def pages(f):
    if f not in cache:
        t=open(PDF+f+'.txt',encoding='utf-8',errors='replace').read().split('\f'); cache[f]=[n(x) for x in t]
    return cache[f]
def bul(f,q):
    P=pages(f); k=n(q)
    for i,p in enumerate(P):
        if k in p: return i,i
    # sayfa sonunda bölünmüş alıntı: baş ve son parçayı ara
    for i in range(len(P)-1):
        for c in range(25,len(k)-24):
            pass
        a=k[:25]; b=k[-25:]
        if a in P[i] and b in P[i+1]:
            j=len(k)
            h=next((c for c in range(len(k)-1,24,-1) if k[:c] in P[i]),0)
            if k[h:] in P[i+1]: return i,i+1
    return None
rows=[];bad=0;say={}
pas={r['pasaj_id'] for r in csv.DictReader(open(V+'pasajlar.veri.csv'))}; bir={r['birim_id'] for r in csv.DictReader(open(V+'nuzul_birimleri.veri.csv'))}
def no(f):
    m=re.search(r'(\d+)',f.split('/')[-1]); return int(m.group(1))
for f in sorted(glob.glob('/home/user/work/tanik*.jsonl'),key=no):
    for ln,l in enumerate(open(f),1):
        if not l.strip(): continue
        r=json.loads(l); k=r['kaynak']; dos,ilk=(r['dosya'],0) if r.get('dosya') else OFF[k]  # dosya: sayfasız kaynakta (ör. Corpus Coranicum) sure dosyası
        parca=[x for x in r['alinti'].split(' [...] ')]
        yer=[bul(dos,x) for x in parca]
        if None in yer: print('BULUNAMADI',f,ln,k,r['alinti'][:90]); bad+=1; continue
        a=min(x[0] for x in yer)+ilk; b=max(x[1] for x in yer)+ilk
        if r.get('pasaj') and r['pasaj'] not in pas: print('PASAJ YOK',r['pasaj'],f,ln); bad+=1; continue
        if r.get('birim') and r['birim'] not in bir: print('BİRİM YOK',r['birim'],f,ln); bad+=1; continue
        kok=r.get('kok_id') or 'kendi'; nt=r.get('not','')
        if r.get('kok','kendi')!='kendi': nt='Asıl söz: '+r['kok']+('. '+nt if nt else '')  # kok yalnız kendi / T-... / R-...
        say['x']=say.get('x',0)+1
        rows.append([f"T-yayin-{say['x']:04d}",r.get('pasaj',''),r.get('birim',''),r['katman'],k,r.get('yer') or (f's. {a}' if a==b else f's. {a}-{b}'),r['alinti'],r.get('turkce') or r['alinti'],r.get('kimin','yazarin-kendi-sozu'),kok,r['yon'],r.get('okuma','bolum-okundu'),nt])
with open(V+'taniklar.yayin.csv','w',newline='',encoding='utf-8') as g:
    c=csv.writer(g); c.writerow('tanik_id,pasaj_id,birim_id,katman,kaynak_id,yer,asil_metin,turkce,soz_kimin,kok,yon,okuma,not'.split(',')); c.writerows(rows)
print(len(rows),'tanık yazıldı,',bad,'sorun')
