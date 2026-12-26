n=$1; python3 kume.py s$n.txt k$n.out ${2:-6} ${3:-180} && python3 bol.py $n
