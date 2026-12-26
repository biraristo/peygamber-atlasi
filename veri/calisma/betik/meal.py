import json,sys
D={(x['chapter'],x['verse']):x['text'] for x in json.load(open('/home/user/w/metin/tur-diyanetisleri.json'))['quran']}
for q in sys.argv[1:]:
    s,r=q.split(':'); a,b=(map(int,r.split('-')) if '-' in r else (int(r),int(r)))
    print(f'## {s}')
    for v in range(a,b+1): print(v,D[(int(s),v)])
