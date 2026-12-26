"""Seçilmiş tarihî konulara katalogdan git. Hiçbir etiket nüzûl sebebi sayılmaz."""
import json
import gzip
from tara import HAM, CIKTI, yaz, ozet

AD = {4580:'İfk',4581:'İfk',5508:'Nadîr sürgünü',5298:'Hudeybiye',
      3300:'Bedir esirleri',3299:'Bedir esirleri',1854:'Bedir',1855:'Uhud',
      1890:'Uhud',1963:'Hamrâülesed',3222:'Bedir',3247:'Kurayza',3330:'Tebük',
      3346:'Huneyn',4941:'Hendek',4943:'Hendek',5550:'Fetih',5995:'Tebük',
      4063:'İsrâ ve mi‘rac',831:'Kıble değişimi',839:'Kıble değişimi',
      3389:'Hicret',3271:'Bedir',5304:'Rıdvan biatı',5317:'Hudeybiye'}

def main():
    adlar = ['topics-index.gz','topics.gz','all.json']
    dizin, kartlar = [json.load(gzip.open(HAM/a))['data'] for a in adlar[:2]]
    ust = {x['id']:x['parent_id'] for x in dizin}
    alan = []
    for r in kartlar:
        for t in r['topics']:
            i = t['id']
            yol = []
            while i and i not in yol:
                yol.append(i)
                if i in AD:
                    alan.append([str(r['surah'])+':'+str(r['ayah']),AD[i],'/'.join(map(str,yol))])
                    break
                i = ust.get(i)
    yaz('konular','adres konu yol',alan,CIKTI)
    yaz('ek_dosyalar','dosya sha256',[(a,ozet(HAM/a)) for a in adlar],CIKTI)

if __name__=='__main__':
    main()
