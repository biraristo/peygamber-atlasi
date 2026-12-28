"""Eski metnin mekanik ön hazırlığı: bağlantı, tanık, kaynaksız cümle. Yorum yapmaz.
Kullanım: python3 on_hazirlik.py   (8 yazılmış olayın olaylar/<klasor>/isci-raporlari/on-hazirlik.md dosyasını yazar)"""
import json,re,sys,time
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
S=Path(__file__).resolve().parent;sys.path.insert(0,str(S))
from kontrol import indir,sade
D=S/'depo-okuma/atlas-yeni'
KL={'002':'002-merib','003':'003-fil','004':'004-kusay','005':'005-hasimticaret','007':'007-zemzem','008':'008-adak','012':'012-anababa','013':'013-babaolum'}
R=[json.loads(l) for l in (D/'veri/taniklar.jsonl').read_text().split('\n') if l.strip()]
URL=re.compile(r'https?://[^\s<>|`"\]»”]+')
def url(t): return [u.rstrip('.,;:*') if u.count('(')>=u.count(')') else u.rstrip('.,;:*)') for u in URL.findall(t)]
ENGEL=('islamansiklopedisi.org.tr','dasi.cnr.it','openedition.org','hal.science','archives-ouvertes.fr')
AR=re.compile(r'[\u0621-\u06ff\ufb50-\ufdff\ufe70-\ufeff][\u0600-\u06ff\ufb50-\ufdff\ufe70-\ufeff\s،:؛.]*')
def bak(u): return u,((None,'engelli site, denenmedi') if any(x in u for x in ENGEL) else indir(u))
is_={}
for no,kl in KL.items():
    f=next((D/'dosyalar').glob(no+'-*.md'));t=f.read_text();oid=re.search(r'O-[\w-]+',f.stem)[0]
    is_[no]=(kl,f,t,[r for r in R if r['olay_id']==oid])
hep={u for _,_,t,rr in is_.values() for u in url(t)+[x for r in rr for x in url(str(r.get('baglanti') or ''))]}
with ThreadPoolExecutor(8) as ex: P=dict(ex.map(bak,hep))
hal=lambda u:'açıldı' if P[u][0] is not None and len(P[u][0])>=200 else P[u][1] or 'okunur metin az'
for no,(kl,f,t,rr) in is_.items():
    ids={r['id'] for r in rr};on=next(iter(ids)).rsplit('-',1)[0] if ids else '';kul=set(re.findall(r'T-[\w-]+?-\d{2,3}\b',t))
    if on:  # "T-x-01 .. T-x-14" ve "T-x-03, 15" yazımları
        for a,b in re.findall(re.escape(on)+r'-(\d+)`?\s*(?:\.\.|–|…)\s*`?(?:'+re.escape(on)+r'-)?(\d+)',t.split('---',1)[-1]): kul|={f'{on}-{i:02d}' for i in range(int(a),int(b)+1)}
    o=[f'# Ön hazırlık: {no}','',f'Betik çıktısı ({time.strftime("%d.%m.%Y %H:%M")}), yorum değildir. Eski metin: `{f.relative_to(S)}`. "Açıldı" yalnız sayfanın yanıt verdiğini, "alıntı var" yalnız Arapça metnin o sayfada geçtiğini gösterir.','',f'## Eski tanıklar ({len(rr)})','','| Kimlik | Kaynak | Yer | Okuma durumu | Bağlantı | Arapça alıntı | Metinde |','|---|---|---|---|---|---|---|']
    for r in rr:
        us=url(str(r.get('baglanti') or ''));al=[a.strip() for a in AR.findall(r['ozet_ve_alinti']) if len(sade(a))>=15];q='yok'
        if al:
            pg=[P[u][0] for u in us if P[u][0]];say=sum(any(sade(a) in p for p in pg) for a in al);q=f'{say}/{len(al)} sayfada var' if pg else f'{len(al)} alıntı, sayfa okunamadı'
        c=lambda x:str(x or '').replace('|','/').replace('\n',' ')
        o.append(f"| `{r['id']}` | {c(r['kaynak_adi'])}, {c(r['yazar_ravi'])} | {c(r['yer_no'])} | {r['okuma_durumu']} | {'<br>'.join(u+': '+hal(u) for u in us) or 'BAĞLANTI YOK'} | {q} | {'evet' if r['id'] in kul else 'HAYIR'} |")
    x=sorted(k for k in kul-ids if on and k.startswith(on))
    if x: o+=['','**Metinde anılan ama tanık dosyasında olmayan kimlik:** '+', '.join(x)]
    m=sorted(set(url(t)));o+=['',f'## Metindeki bağlantılar ({len(m)})','']+[f'- {hal(u)}: {u}' for u in m]
    ek=[];mod=''
    for n,l in enumerate(t.split('\n'),1):
        if l.startswith('## '): mod=l[3:]
        if not mod.startswith('Modül') or l.startswith(('#','```')) or re.match(r'^\|[\s:|-]+\|$',l) or len(l)<40: continue
        if re.search(r'\bT-[\w-]+-\d+|https?://',l): continue
        if re.search(r'\b\d{3,4}\b|[%~]\s?\d|\d+ (kişi|deve|gün|yıl|ay|km|m)\b|akademi|araştırmacı|tarihçi|İbn |Taberî|Buhârî|Müslim',l): ek.append((n,mod.split(':')[0].split('—')[0].strip(),l.strip()))
    o+=['',f'## Sayı, yıl ya da kaynak adı geçen ama tanık kimliği ya da bağlantısı olmayan satırlar ({len(ek)})','','Elle bakılacak adaylar. Kaynak bir önceki satırda verilmiş olabilir.','']+[f'- satır {n} ({a}): {l}' for n,a,l in ek]
    p=S/'olaylar'/kl/'isci-raporlari';p.mkdir(parents=True,exist_ok=True);(p/'on-hazirlik.md').write_text('\n'.join(o)+'\n')
    us=[u for r in rr for u in url(str(r.get('baglanti') or ''))]
    print(no,'tanık',len(rr),'bağlantı',len(set(m)|set(us)),'açılan',sum(hal(u)=='açıldı' for u in set(m)|set(us)),'metinde kullanılmayan',len(ids-kul),'kaynaksız satır',len(ek))
