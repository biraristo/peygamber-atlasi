"""Zayıf pasajlarda, muhatap adı geçen bütün cümleler (amaç sözcüğü aranmadan). kisi.py 11:69-76 asur,bikai [uzunluk]"""
import json,re,sys
sys.path.insert(0,"/root/is"); import io,contextlib
src=open("/root/is/tam.py",encoding="utf-8").read().split("s,r=sys.argv")[0]; exec(src)
N=r"قريش|مكة|المشرك|مشرك|العرب|العربي|النبيء|النبي ﷺ|لنبيه|رسول الله|محمد|الرسول|المسلمين|المؤمنين أن|المخاطب|السامع|يهود|النصار|أهل الكتاب|المنكر|المكذب|هؤلاء|قومك|تسل|أبيكم|أبو العرب|بني إسرائيل"
L=int(sys.argv[3]) if len(sys.argv)>3 else 330
for sr in sys.argv[1].split(";"):
    s,r=sr.split(":"); a,b=(r.split("-")+[r])[:2]
    for k in sys.argv[2].split(","):
        g=set()
        for v in range(int(a),int(b)+1):
            t=hz(json.load(open(f"{H}{KS[k]}-{s}-{v}.json")).get("text") or ""); t=re.sub(r"﴿[^﴾]{60,}﴾",lambda m:m.group(0)[:30]+"…﴾",t)
            for c in re.split(r"(?<=[.؛])\s|(?<=،)\s(?=و|ف)",t):
                m=re.search(N,c)
                if m and c[:50] not in g and not re.search("أخرج|حدثنا|حدثني|روي عن|عن ابن",c[:60]):
                    g.add(c[:50]); print(f"{s}:{v} {k} • {c if len(c)<L else c[max(0,m.start()-L//2):m.end()+L//2]}")
