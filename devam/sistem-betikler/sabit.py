import json,csv,os
base=os.path.expanduser("~/ham/npm/x/package/dist/")
ch=json.load(open(base+"chapters/tr/index.json"))
duz={79:"Nâziât",107:"Mâûn",11:"Hûd",38:"Sâd"}
V="/mnt/project-files/sistem/veri/"
with open(V+"sureler.sistem.csv","w",newline="") as f:
    w=csv.writer(f,lineterminator="\n"); w.writerow(["sure_no","ad","ayet_sayisi"])
    for c in ch: w.writerow([c["id"],duz.get(c["id"],c["translation"]),c["total_verses"]])
P="""adem|Hz. Âdem|yirmi-bes|
idris|Hz. İdrîs|yirmi-bes|
nuh|Hz. Nûh|yirmi-bes|
hud|Hz. Hûd|yirmi-bes|Âd kavmi
salih|Hz. Sâlih|yirmi-bes|Semûd kavmi
ibrahim|Hz. İbrâhim|yirmi-bes|
lut|Hz. Lût|yirmi-bes|
ismail|Hz. İsmâil|yirmi-bes|
ishak|Hz. İshak|yirmi-bes|
yakub|Hz. Ya'kūb|yirmi-bes|İsrâil adıyla da anılır
yusuf|Hz. Yûsuf|yirmi-bes|
eyyub|Hz. Eyyûb|yirmi-bes|
suayb|Hz. Şuayb|yirmi-bes|Medyen ve Eyke
musa|Hz. Mûsâ|yirmi-bes|
harun|Hz. Hârûn|yirmi-bes|
davud|Hz. Dâvûd|yirmi-bes|
suleyman|Hz. Süleyman|yirmi-bes|
ilyas|Hz. İlyâs|yirmi-bes|
elyesa|Hz. Elyesa'|yirmi-bes|
zulkifl|Hz. Zülkifl|yirmi-bes|Peygamberliği tartışılmıştır
yunus|Hz. Yûnus|yirmi-bes|Zünnûn ve "balık sahibi" olarak da anılır
zekeriyya|Hz. Zekeriyyâ|yirmi-bes|
yahya|Hz. Yahyâ|yirmi-bes|
isa|Hz. Îsâ|yirmi-bes|Mesîh ve Meryem oğlu olarak da anılır
muhammed|Hz. Muhammed|yirmi-bes|Kıssası izlenmez; ad geçişleri için
uzeyr|Üzeyir|tartismali|
lokman|Lokmân|tartismali|
zulkarneyn|Zülkarneyn|tartismali|
hizir|Musa'nın karşılaştığı bilge kul|adsiz|Adı ayette yok; Kehf 65
yasin-elcileri|Şehre gönderilen üç elçi|adsiz|Yâsîn 13-29
israil-peygamberi|Musa'dan sonraki adsız peygamber|adsiz|Bakara 246-248, Tâlût kıssası
adsiz|Kim olduğu söylenmeyen elçi|adsiz|Örnek: Mü'minûn 31-41""".split("\n")
with open(V+"peygamberler.sistem.csv","w",newline="") as f:
    w=csv.writer(f,lineterminator="\n"); w.writerow(["peygamber","ad","kume","not"])
    for p in P: w.writerow(p.split("|"))
