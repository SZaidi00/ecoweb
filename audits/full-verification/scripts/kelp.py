"""kelp.py DATA_DIR -- rebuild santa-barbara-kelp-forest from 1_Nodes.csv + 2_Links.csv."""
import csv,json,re,sys,collections
R=lambda f:list(csv.DictReader(open(sys.argv[1]+'/'+f,encoding='latin-1')))
N=R('1_Nodes.csv');L=R('2_Links.csv');w=json.load(open('data/webs/marine/santa-barbara-kelp-forest.json'))
lic=w['meta']['licenseNote'];M={}
for g,nn,ns,ids,sps in re.findall(r'\* ([\w-]+) \((\d+) spp / (\d+) stage nodes; Node\.IDs \[([\d, ]+)\]\): sp\.IDs (.*)',lic):
    ids=[int(x) for x in ids.split(',')];assert len(ids)==int(ns),g
    for i in ids: assert i not in M;M[i]=(g,)
M={k:v[0] for k,v in M.items()}
nid=next(k for k in N[0] if k.lower().strip('\ufeffï»¿').replace('_','.')=='node.id');print('node columns',list(N[0])[:14]);print('link columns',list(L[0]))
ids={int(r[nid]):r for r in N};print('nodes',len(ids),'mapped',len(M),'unknown ids',[i for i in M if i not in ids])
c,r,tc='consumers','resources','Consumer.Interaction.Code'
cnt=collections.Counter();E=collections.Counter();selfs=collections.Counter();inc=collections.defaultdict(set)
for x in L:
    a,b=int(x[c]),int(x[r])
    if a in M and b in M:
        cnt[x[tc]]+=1
        if x[tc] in('20','6'): continue
        inc[a].add(b)
        if M[a]==M[b]: selfs[M[a]]+=1
        else: E[M[b],M[a]]+=1
print('links',len(L),'free-living',sum(cnt.values()),dict(cnt),'self',sum(selfs.values()),dict(selfs));W={(e['prey'],e['predator']) for e in w['edges']}
print('pooled',len(E),'web',len(W),'missing',[(k,E[k]) for k in E if k not in W],'extra',W-set(E),'cross rows',sum(E.values()))
free=[i for i,q in ids.items() if i not in M];print('unmapped working groups',collections.Counter(ids[i].get('Working.Group') or ids[i].get('Working_Group') for i in free).most_common(12))
t={i:1. for i in M}
for _ in range(2000):
    d=0
    for a in M:
        if inc[a]: v=1+sum(t[b] for b in inc[a])/len(inc[a]);d=max(d,abs(v-t[a]));t[a]=v
    if d<1e-12: break
sp=collections.defaultdict(lambda:collections.defaultdict(list));sc=next(k for k in N[0] if k=='sp.ID')
for i,g in M.items(): sp[g][ids[i][sc]].append(t[i])
print('TL differences',{n['id']:(n['trophicLevel'],round(v,3)) for n in w['nodes'] if abs((v:=sum(sum(x)/len(x) for x in sp[n['id']].values())/len(sp[n['id']]))-n['trophicLevel'])>.0051},'species',sum(map(len,sp.values())))
loc=next((k for k in L[0] if k=='localities'),None);print(loc,sum(1 for x in L if int(x[c]) in M and int(x[r]) in M and x[tc] not in('20','6') and re.search(r'santa barbara|channel island',x[loc] or '',re.I)))
