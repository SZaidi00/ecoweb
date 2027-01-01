import csv,json,collections,sys
D=sys.argv[1]
nm={};gr={}
for r in list(csv.reader(open(D+'/nodes.csv')))[1:]: nm[int(r[0])]=r[1].strip();gr[int(r[0])]=r[2].strip()
ed=[tuple(map(int,r[:2])) for r in list(csv.reader(open(D+'/edges.csv')))[1:]]
g=collections.defaultdict(list)
for i in nm: g[gr[i]].append(nm[i])
for k,v in g.items(): print(k,len(v),v)
c=collections.Counter((gr[a],gr[b]) for a,b in ed)
print(len(ed),'self',sum(a==b for a,b in ed))
out=collections.defaultdict(lambda:[0,0])
for a,b in ed: out[a][0]+=1;out[b][1]+=1
for k in g: 
    ids=[i for i in nm if gr[i]==k];print(k,'out',sum(out[i][0] for i in ids),'in',sum(out[i][1] for i in ids), 'out->',dict(collections.Counter(gr[b] for a,b in ed if gr[a]==k)),'in<-',dict(collections.Counter(gr[a] for a,b in ed if gr[b]==k)))
