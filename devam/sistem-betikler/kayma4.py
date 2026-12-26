p="/mnt/project-files/sistem/araclar/sina.py"; a=open(p,encoding="utf-8").read()
def d(x,y):
    global a
    assert a.count(x)==1,(a.count(x),x[:80]); a=a.replace(x,y)
d('''    konum, pay = zip(*birimler.values())
    gozlenen, karisik, asan = spearman(konum, pay), list(pay), 0
    for _ in range(KARISTIRMA):
        rnd.shuffle(karisik)
        asan += abs(spearman(konum, karisik)) >= abs(gozlenen) - 1e-12
''','''    konum, pay = zip(*birimler.values())
    gozlenen, asan = spearman(konum, pay), 0
    a, b = siralar(konum), siralar(pay)  # karıştırmak sıraları değiştirmez; ortalama ve payda sabit kalır
    ma, mb = statistics.mean(a), statistics.mean(b)
    a, b = [x - ma for x in a], [y - mb for y in b]
    esik = abs(sum(x * y for x, y in zip(a, b))) - 1e-9
    for _ in range(KARISTIRMA):
        rnd.shuffle(b)
        asan += abs(sum(x * y for x, y in zip(a, b))) >= esik
''')
open(p,"w",encoding="utf-8").write(a)
p="/mnt/project-files/sistem/araclar/test_sistem.py"; a=open(p,encoding="utf-8").read()
d('''        rnd = random.Random(3)
        yeni = {n: n + rnd.uniform(-90, 90) for n in range(1, 115)}
''','''        yeni = {n: n if n % 5 else (n * 37) % 115 + n / 4 for n in range(1, 115)}  # ölçülen surelerde dağınık, yön aynı
''')
open(p,"w",encoding="utf-8").write(a)
