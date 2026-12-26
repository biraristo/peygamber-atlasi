"""Yerel Quranpedia dosyalarında fişlerin metin karşılığını sınar. Ağ kullanmaz."""
import csv
import gzip
import hashlib
import json
import re
import sys
from pathlib import Path
from sistem import KOK, Veri
from incele import duz


def oku(dosya):
    with dosya.open(encoding="utf-8-sig",newline="") as f:
        return list(csv.DictReader(f))


def temiz(s):
    return duz(re.sub(r'<[^>]+>|[٠-٩0-9]+', ' ', s.replace('ﷺ','صلى الله عليه وسلم')))


def denetle(dizin):
    tablo = KOK/'ayetler'
    taniklar = Veri().sozluk('taniklar')
    kitaplar = {r['kitap']:r for r in oku(tablo/'arsiv.csv')}
    satirlar = oku(tablo/'nispet.csv')
    for no in sorted({r['kitap'] for r in satirlar if r['kitap']}):
        dosya = dizin/(no+'.gz')
        if hashlib.sha256(dosya.read_bytes()).hexdigest()!=kitaplar[no]['sha256']:
            raise ValueError('Dosya sürümü farklı Q'+no)
        with gzip.open(dosya) as f:
            veriler = json.load(f)['ayahs']
        adresler = {f"{v['surah']}:{v['ayah']}":v['content'] for v in veriler}
        for r in satirlar:
            if r['kitap']!=no:
                continue
            i = r['tanik_id']
            if r['kontrol'] in ('anlam','açık'):
                print(i,'Bağlamı ayrıca incele')
                continue
            metin = temiz(taniklar[i]['asil_metin'])
            aday = [f"{x['part']}/{x['page']}" for x in adresler[r['adres']]
                    if metin and metin in temiz(x['text'])]
            if r['yer'] not in aday:
                raise ValueError((i,aday))
            print(i,'Q'+no,r['yer'],'· Metin bulundu')


if __name__=='__main__':
    denetle(Path(sys.argv[1]))
