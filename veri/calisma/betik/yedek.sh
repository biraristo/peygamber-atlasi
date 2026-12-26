#!/bin/bash
# çalışma klasörünün proje klasörüne yedeği (tefsir ve Derveze metinleri bilerek alınmaz)
cd /home/user/w || exit 1
H=/mnt/project-files/veri/calisma
cp betik/*.py betik/*.sh betik/*.txt $H/betik/ && cp -r veri/. $H/veri/
tar czf /tmp/calisma.tgz betik/*.py betik/*.sh betik/*.txt veri metin cikti/bul_onbellek.json cikti/ad.json cikti/aralik.json && cp /tmp/calisma.tgz $H/peygamber-verisi-calisma.tgz && ls -l $H/peygamber-verisi-calisma.tgz
