import pickle,sys
M=pickle.load(open('/home/user/w/cikti/bos_metin.pkl','rb')); a,b=map(int,sys.argv[1:3])
for i,(s,ay,e,S) in enumerate(M[a:b],a):
    print(f'=== {i} {s}:{ay} {e}')
    for k,x,y,d in S: print(f'[{k} {x}-{y}] {d}')
