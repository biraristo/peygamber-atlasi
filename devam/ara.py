"""Seçilen kaynak dosyaları için yerel ara kayıt. Çalışma dalına ve hazırlama alanına dokunmaz."""
import argparse
import os
from pathlib import Path
import re
import subprocess
import tempfile
import time

import devir


def git(*args,env=None,required=True):
    p=subprocess.run(['git',*args],cwd=devir.KOK,env=env,stdout=subprocess.PIPE,check=required)
    return p.stdout.decode().strip()


def yol(ad):
    p=Path(ad)
    if (p.is_absolute() or '..' in p.parts or not p.parts or
        any(i.startswith('.') or i=='ham-metin' for i in p.parts) or
        p.suffix.lower() not in ('.md','.py','.csv','.js','.css','.svg','.html','.json','.txt')):
        raise ValueError('Yalnız proje içindeki kaynak dosyalarını seçin: '+ad)
    f=devir.KOK/p
    if f.resolve()!=f or not f.is_file() or f.stat().st_size>5_000_000:
        raise ValueError('Normal bir kaynak dosyası gerekli: '+ad)
    return p.as_posix()


def oturum(yazan):
    _,r,_=devir.oku()
    if r['Durum']!='çalışılıyor' or r['Yazan']!=yazan:
        raise ValueError('Önce açık işi devir.py ile üstlenin.')
    if not re.fullmatch('[A-Za-z0-9_-]+',r['İş']) or not r['Sıra'].isdigit():
        raise ValueError('İş kimliğini ve sıra numarasını kontrol edin.')
    taban=git('rev-parse','HEAD')
    dal=f"ara/{yazan}/{r['İş']}-{r['Sıra']}-{taban[:8]}"
    return taban,dal,r


def kaydet(baslangic,dosyalar):
    taban,dal,r=baslangic
    if oturum(r['Yazan'])!=baslangic:
        raise ValueError('Devir veya HEAD değişti. Yeni oturum başlatın.')
    ref='refs/heads/'+dal
    once=git('rev-parse','--verify','--quiet',ref,required=False)
    if once:
        git('merge-base','--is-ancestor',taban,once)
        if git('for-each-ref','--format=%(worktreepath)',ref):
            raise ValueError('Ara dal bir çalışma alanında açık.')
    with tempfile.TemporaryDirectory() as tmp:
        env=dict(os.environ,GIT_INDEX_FILE=str(Path(tmp)/'index'),GIT_LITERAL_PATHSPECS='1')
        git('read-tree',once or taban,env=env)
        git('add','--','DEVAM.md',*(yol(ad) for ad in dosyalar),env=env)
        agac=git('write-tree',env=env)
        if agac==git('rev-parse',(once or taban)+'^{tree}'):
            return None
        mesaj=f"Taslak {r['İş']} · denetim bekliyor\n\nSıradaki adım: {r['Sıradaki adım']}"
        sha=git('commit-tree',agac,'-p',once or taban,'-m',mesaj,env=env)
        if oturum(r['Yazan'])!=baslangic:
            raise ValueError('Kayıt sırasında devir değişti.')
        git('update-ref',ref,sha,once or '0'*len(sha))
        return sha


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('yazan',choices=['Claude','ChatGPT'])
    p.add_argument('dosyalar',nargs='+')
    p.add_argument('--izle',action='store_true',help='Oturum açıkken iki saniyede bir tara.')
    a=p.parse_args()
    bas=oturum(a.yazan)
    print('Yerel ara dal',bas[1],flush=True)
    while True:
        sha=kaydet(bas,a.dosyalar)
        if sha:
            print('Yerel taslak',sha,flush=True)
        if not a.izle:
            return
        time.sleep(2)


if __name__=='__main__':
    try:
        main()
    except ValueError as e:
        raise SystemExit(str(e))
    except KeyboardInterrupt:
        pass
