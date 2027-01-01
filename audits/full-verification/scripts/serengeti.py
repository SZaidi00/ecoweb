"""serengeti.py FW_DIR"""
import csv,json,sys
w=json.load(open(__import__('glob').glob('data/webs/*/serengeti.json')[0]))
r=[(int(a),int(b)) for a,b in list(csv.reader(open(sys.argv[1]+'/Serengeti_interactions.csv')))[1:] if b]
M={1:'decaying-matter',3:'fruits-nectar',4:'grains-seeds',5:'grasses-herbs',7:'trees-shrubs',12:'harvester-termites',13:'flies',14:'crickets-grasshoppers',73:'gazelles',87:'large-grazers',88:'buffalo',92:'giraffe',95:'elephant',11:'ants',31:'rodents-hares',86:'lion',20:'frogs',50:'small-carnivores',67:'jackals',74:'wild-dog-cheetah',80:'leopard-hyena',91:'nile-crocodile',75:'mamba-python',51:'vulture-eagle',49:'large-raptors'}
H={6,54,58,76,78,81,84,90,62};pr=set(r);print('links',len(pr),'pristine',len([x for x in pr if not set(x)&H]),'nodes',len({i for x in pr for i in x}-H))
S={(M[b],M[a]) for a,b in pr if a in M and b in M and a!=b};E={(e['prey'],e['predator']) for e in w['edges']}
print('drawn',len(E),'source',len(S),'missing',S-E,'extra',E-S,'self',[M[a] for a,b in pr if a==b and a in M])
inc={}
for a,b in pr:
    if a not in H and b not in H: inc.setdefault(a,set()).add(b)
nodes=set(range(1,96))-H
def tl(inc,nodes):
    t={i:1. for i in nodes}
    for _ in range(3000):
        for a in inc: t[a]=1+sum(t[b] for b in inc[a])/len(inc[a])
    return t
t=tl(inc,nodes);sub={a:{b for b in inc[a] if b in M and b!=a} for a in M if a in inc};u=tl({a:s for a,s in sub.items() if s},M)
print([(n['id'],n['trophicLevel'],round(t[k],2),round(u[k],2)) for k,g in M.items() for n in w['nodes'] if n['id']==g])
