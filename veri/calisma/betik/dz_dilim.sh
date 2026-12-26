#!/bin/bash
# kullanım: dz_dilim.sh N sure:bas ... -> bölümlerin N. dilimi (15000 harf), 0'dan başlar
n=$1; shift
python3 -I /home/user/w/betik/dz_oku.py "$@" 2>&1 | python3 -I -c "
import sys,re
t=sys.stdin.read(); n=int('$n'); 
# sözlük notlarını kısalt
print('TOPLAM',len(t),'dilim',n); print(t[n*15000:(n+1)*15000])"
