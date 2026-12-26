"""Claude ve ChatGPT için ortak iş kaydı. Git'e yazmaz, ağ kullanmaz."""
import argparse
import csv
import os
import subprocess
import sys
import tempfile
from pathlib import Path

KOK = Path(__file__).resolve().parents[1]
NOT = KOK / "DEVAM.md"
AYRAC = "<!-- atlas-devir -->"
ALAN = ("Sıra", "Durum", "Yazan", "İş", "Son kayıt", "Sıradaki adım", "Dayanak")


def oku():
    a,b,c = NOT.read_text(encoding="utf-8").split(AYRAC)
    kayit = dict(x[2:].split(" = ",1) for x in b.splitlines() if x.startswith("- "))
    if set(kayit) != set(ALAN) or kayit["Durum"] not in ("açık","çalışılıyor"):
        sys.exit("DEVAM.md başlığında alan hatası var.")
    return a,kayit,c


def satirlar(ad):
    with (KOK / ad).open(encoding="utf-8-sig",newline="") as f:
        return list(csv.DictReader(f))


def kapsam():
    ps = {p["pasaj_id"] for p in satirlar("sistem/veri/pasajlar.veri.csv")}
    secim = [r["pasaj_id"] for r in satirlar("devam/ikinci-tur-orneklem.csv")]
    kod = satirlar("devam/ikinci-tur-kod.csv")
    tamam = [r["pasaj_id"] for r in kod if r["tur"]=="muhatap" and r["kod"]]
    if (len(set(secim))!=len(secim) or sorted(secim)!=sorted(tamam)
        or set(secim)-ps or any(r["pasaj_id"] not in secim or not r["kod"] for r in kod)):
        sys.exit("İkinci tur örneklemi ve kodları uyuşmuyor. Önce eşleştirin.")
    return ps,ps-set(tamam)


def calistir(*args):
    return subprocess.run([sys.executable,*args],cwd=KOK,check=True,stdout=subprocess.PIPE).stdout


def kontrol():
    kapsam()
    try:
        print(calistir("sistem/araclar/sistem.py","denetle").decode().strip().splitlines()[-1])
        calistir("-m","unittest","discover","-s","sistem/araclar")
        rapor=calistir("sistem/araclar/incele.py","rapor").decode().splitlines()
        if rapor!=(KOK/"devam/arastirma-denetimi.md").read_text(encoding="utf-8").splitlines():
            sys.exit("Rapor eski. incele.py rapor ile yeniden üretin ve farkı inceleyin.")
    except subprocess.CalledProcessError as e:
        print(e.stdout.decode()[-2600:],file=sys.stderr)
        sys.exit("Denetim başarısız. Devir tamamlanmadı.")


def git(*args):
    return subprocess.check_output(["git",*args],cwd=KOK)


def paket(taban, dosya):
    if git("status","--porcelain").strip():
        sys.exit("Önce yalnız incelenen değişiklikleri commit edin. Çalışma ağacı temiz olmalı.")
    asil=git("rev-parse","--verify","--end-of-options",taban+"^{commit}").decode().strip()
    git("merge-base","--is-ancestor",asil,"HEAD")
    kontrol()
    fark=git("diff","--binary","--no-ext-diff",asil,"HEAD","--")
    if not fark:
        sys.exit("Gönderilecek değişiklik yok.")
    with Path(dosya).open("xb") as f:
        f.write(("Peygamber Atlası | taban "+asil+"\n"+
                 "Önce git apply --check ile doğrula. Sonra uygula ve python3 devam/devir.py kontrol çalıştır.\n\n").encode())
        f.write(fark)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    alt=p.add_subparsers(dest="komut")
    for k in ("durum","kontrol","kalan"):
        alt.add_parser(k)
    for k in ("al","devral","kaydet","birak"):
        a=alt.add_parser(k)
        a.add_argument("sira",type=int)
        a.add_argument("yazan",choices=("ChatGPT","Claude"))
        a.add_argument("islem",help="İş kimliği")
        a.add_argument("son",help="Yapılan veya devir gerekçesi")
        a.add_argument("sirada",help="İlk somut adım")
        a.add_argument("dosya",help="Depoya göre dayanak dosyası")
    a=alt.add_parser("paket")
    a.add_argument("taban")
    a.add_argument("dosya")
    x=p.parse_args()
    if x.komut=="paket":
        return paket(x.taban,x.dosya)
    if x.komut=="kontrol":
        return kontrol()
    ps,kalan=kapsam()
    if x.komut=="kalan":
        print(*sorted(kalan),sep="\n")
        return
    if x.komut in (None,"durum"):
        print(NOT.read_text(encoding="utf-8").split(AYRAC)[1].strip())
        print(f"İkinci tur {len(ps)-len(kalan)}/{len(ps)}, kalan {len(kalan)}.")
        return
    if x.komut in ("kaydet","birak"):
        kontrol()
    with tempfile.TemporaryDirectory(dir=KOK) as tmp:
        kilit=KOK/".atlas-yaziliyor"
        try:
            kilit.mkdir()
        except FileExistsError:
            sys.exit("Başka bir yerel kayıt işlemi var. Önce onu kontrol edin.")
        try:
            once,r,sonra=oku()
            if x.sira!=int(r["Sıra"]):
                sys.exit("Eski sıra numarası. Son durumu yeniden okuyun.")
            if (x.komut=="al") != (r["Durum"]=="açık"):
                sys.exit("İşin durumu bu komuta uygun değil.")
            if x.komut in ("kaydet","birak") and x.yazan!=r["Yazan"]:
                sys.exit("İş diğer oturumda.")
            if x.komut!="al" and x.islem!=r["İş"]:
                sys.exit("İş kimliği değişti.")
            yol=(KOK/x.dosya).resolve()
            if KOK not in yol.parents or not yol.is_file() or Path(x.dosya).is_absolute():
                sys.exit("Dayanak dosyası depo içinde olmalı.")
            durum="açık" if x.komut=="birak" else "çalışılıyor"
            deger=[str(x.sira+1),durum,x.yazan,x.islem,x.son,x.sirada,x.dosya]
            if any(not s.strip() or len(s.splitlines())!=1 or AYRAC in s for s in deger):
                sys.exit("Alanlar tek satır ve dolu olmalı.")
            blok="\n"+"".join(f"- {k} = {v}\n" for k,v in zip(ALAN,deger))
            yeni=Path(tmp)/"devam"
            yeni.write_text(once+AYRAC+blok+AYRAC+sonra,encoding="utf-8")
            os.replace(yeni,NOT)
        finally:
            kilit.rmdir()
    print("Yerel kayıt güncellendi. Git ile paylaşılana dek diğer oturum bunu göremez.")


if __name__=="__main__":
    main()
