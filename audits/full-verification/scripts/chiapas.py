import sys,re,subprocess
from autopool import *
pdf=sys.argv[1]
D,N=tables(pdf,(78,79),33,numre=r'^\d\.\d+$')
N={g:n for g,n in N.items()};D.pop(3,None)
print(sum(map(len,D.values())),{c:round(sum(d.values()),3) for c,d in sorted(D.items())})
M=automap('carretas-pereyra',N,{2:'crocodylians',20:'anchovies-planktivores',9:'small-omnivorous-fishes',25:'crabs',26:'crabs',29:'benthic-worms',30:'benthic-worms',13:'eleotrid-sleepers',17:'eleotrid-sleepers',5:'ariid-catfishes',4:'ariid-catfishes',14:'anchovies-planktivores',16:'small-omnivorous-fishes',12:'gobies-mojarras',18:'gobies-mojarras',15:'mugilids'})
compare('carretas-pereyra',D,M,tol=6e-4)
D,N=tables(pdf,(34,35),34,numre=r'^\d\.\d+$')
print(sum(map(len,D.values())),{c:round(sum(d.values()),3) for c,d in sorted(D.items())});print(N)
for r in rows([q for q in words(pdf,36,90)],3)[:40]: print(round(r[0]),[(q[4],round(q[0])) for q in r[1]][:20])
print('---')
C={82:28,94:29,107:30,120:31,133:32,145:33,158:34};W=[q for q in words(pdf,36) if q[0]<175]
P=[(q[1]+q[3],int(q[4])) for q in W if round(q[0])==63 and q[4].isdigit()]
for q in W:
    if re.match(r'^0\.\d{3}$',q[4]):
        p=min(P,key=lambda p:abs(p[0]-11*2-q[1]-q[3]));p=[p for p in P if p[0]>q[1]+q[3]];p=min(p)[1]
        D.setdefault(p,{})[C[min(C,key=lambda c:abs(c-q[0]))]]=float(q[4])
print(sum(map(len,D.values())),{c:round(sum(d.values()),3) for c,d in sorted(D.items()) if abs(sum(d.values())-1)>.0021})
M=automap('chantuto-panzacola',N,{3:'eleotrid-sleepers',4:'eleotrid-sleepers',5:'ariid-catfishes',7:'piscivorous-fishes',21:'piscivorous-fishes',9:'anchovies-planktivores',20:'anchovies-planktivores',10:'benthic-feeding-fishes',14:'benthic-feeding-fishes',11:'gobies-mojarras',13:'gobies-mojarras',15:'small-omnivorous-fishes',17:'small-omnivorous-fishes',26:'crabs',27:'crabs',29:'benthic-worms',30:'benthic-worms'})
compare('chantuto-panzacola',D,M,tol=6e-4)
