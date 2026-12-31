"""Compare weddell-sea.json with the full Jacob et al. web in GATEWAy (species level)."""
import pickle,json,collections,re,sys
N,F,E=pickle.load(open(sys.argv[1],'rb'));f='Weddell Sea'
L=collections.defaultdict(set)
for a,b in E[f]: L[N[a][1]].add(N[b][1])
kind={N[g][1]:N[g][5] for g in F[f]}
S=lambda p:{x for x in kind if re.search(p,x)}
G={'copepods':S('Rhincal|Calanus|Calanoid|Metridia|Paraeuch'),'antarctic-krill':S('Euphausia superba'),'salps':S('[Ss]alp|Ihlea|Tunic'),
'antarctic-silverfish':S('Pleuragram'),'myctophid-fish':S('Electrona|Gymnosc|Protomyc|Bathylag|Notolepis'),'adelie-penguin':S('adeliae'),'emperor-penguin':S('forsteri'),
'crabeater-seal':S('Lobodon'),'leopard-seal':S('Hydrurga'),'weddell-seal':S('Leptonych'),'minke-whale':S('acutoro'),'sperm-whale':S('Physeter'),'killer-whale':S('Orcinus'),
'flying-seabirds':S('Fulmarus|Thalassoica|Halobaena|Daption|Pagodroma|Aphrod|Macronectes|Procellaria|Oceanites|Sterna|Pachyptila'),
'squid':S('Gonatus|teuth|Teuth|Alluro|Psychro|Kondak|Mesonych|Moroteu|Galiteu|Slosar|Martialia|Brachio|Onych'),
'phytoplankton+ice algae':{x for x in kind if kind[x]=='primary producer'},'detritus':S('^Phytodet|^Sediment')}
print({k:sorted(v) for k,v in G.items() if k in('copepods','salps','squid','flying-seabirds')})
used=set().union(*G.values());fish={x for x in kind if kind[x]=='ectotherm vertebrate'}-used;inv={x for x in kind if kind[x]=='invertebrate'}-used
mam={x for x in kind if kind[x]=='endotherm vertebrate'}-used
G2=dict(G,**{'other fish (not in web)':fish,'other invertebrates':inv,'other mammals':mam})
w=json.load(open('data/webs/marine/weddell-sea.json'));web=collections.defaultdict(set)
for e in w['edges']: web[e['predator']].add(e['prey'])
for c in G:
    if c in('phytoplankton+ice algae','detritus'): continue
    d=set().union(*(L[x] for x in G[c])) if G[c] else set()
    print(c,'| source groups eaten:',{k:len(d&v) for k,v in G2.items() if d&v},'| web:',sorted(web[c]),'| web links absent in source:',[p for p in web[c] if p in G and not d&G[p]])
print('fish total',len(fish),'used as prey by',{c:len(set().union(*(L[x] for x in G[c]))&fish) for c in G if G[c]})
for q in('superba','Orcinus','Physeter','Lobodon','acutoro','Hydrurga'): print(q,sorted(set().union(*(L[x] for x in S(q))))[:45])
