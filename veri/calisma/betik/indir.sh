#!/bin/bash
# kitap listesi x 114 sure
B=https://raw.githubusercontent.com/spa5k/tafsir_api/main/tafsir
while read k; do mkdir -p "tefsir/$k"; for s in $(seq 1 114); do [ -s "tefsir/$k/$s.json" ] || echo "$k/$s.json"; done; done < betik/kitaplar.txt > /tmp/liste.txt
wc -l < /tmp/liste.txt
xargs -a /tmp/liste.txt -P 12 -I{} sh -c 'curl -sfS --retry 4 --retry-delay 2 -m 60 -o "tefsir/{}" "'$B'/{}" 2>/dev/null || { echo "{}" >> cikti/indirilemeyen.txt; rm -f "tefsir/{}"; }'
