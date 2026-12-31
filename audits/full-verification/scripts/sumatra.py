"""sumatra.py DIR_WITH_sumatra-4.xlsx,-6.xlsx -- aggregate the web's forest diets to the paper's own blocks and compare fluxes."""
import sys,json,collections
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from xl import sheets
B=sys.argv[1]+'/sumatra-'
rows=[r for s in sheets(B+'6.xlsx').values() for r in s if r.get('A')=='F']
src={(r['C'],r['B']):float(r['D']) for r in rows}
g={r['B']:float(r['C']) for s in sheets(B+'4.xlsx').values() for r in s if r.get('A')=='F' and 'C' in r}
w=json.load(open('/home/user/ecoweb/data/webs/terrestrial-forest/sumatra-rainforest-energy-web.json'))
# lower-bound intakes of the soil nodes: named guilds in the paper's table (guilds under 1% are printed only as 'Other')
I={'springtails-kin':['Collembola','Symphyla','Pauropoda','Diplura_Detritivores','Psocoptera'],'earthworms':['Lumbricina'],
 'ground-ants':['Formicidae_Predators/scavengers'],'cockroaches-termites':['Blattodea'],'centipedes':['Chilopoda'],'moss-mites':['Oribatida'],
 'soil-beetles':['Coleoptera_Predators','Coleoptera_Herbivores','Coleoptera_Decomposers'],'other-soil-hunters':['Diptera','Diplura_Predators'],
 'soil-arachnids':['Araneae','Pseudoscorpiones'],'millipedes-woodlice':['Diplopoda','Isopoda'],'predatory-mites':['Mesostigmata'],
 'soil-plant-eaters':['Thysanoptera','Orthoptera','Lepidoptera','Hemiptera_Sternorrhyncha']}
I={k:sum(g[x] for x in v) for k,v in I.items()}
print('named soil intake',round(sum(I.values()),1),'Other',g.get('Other'));print({k:round(v,1) for k,v in I.items()})
blk=lambda n:'Birds' if n.endswith('birds') else 'Canopy arthropods' if n.startswith('canopy') else 'Earthworms' if n=='earthworms' else {'plants':'Resources: Living plant material','litter':'Resources: Leaf and root litter','fungi':'Resources: Fungi','bacteria':'Resources: Bacteria','soil-matter':'Resources: Soil organic matter'}.get(n,'Soil arthropods')
F=collections.Counter();tot=0
for e in w['edges']:
    c=e['predator']
    if c in I and c!='earthworms': F[blk(e['prey'])]+=e['weight']*I[c]
tot=sum(v for k,v in I.items() if k!='earthworms'); F['Soil arthropods']+=tot-sum(F.values())
S={k[0]:v for k,v in src.items() if k[1]=='Soil arthropods'};T=sum(S.values())
print('soil arthropod diet by block: source share vs web share');[print(f'  {k:38s}{S[k]/T:.3f} {F[k]/tot:.3f}') for k in S]
for b in('Birds','Canopy arthropods','Earthworms'):
    s={k[0]:v for k,v in src.items() if k[1]==b};t=sum(s.values());print(b,'total',round(t,3),{k:round(v/t,3) for k,v in s.items()})
tl={n['id']:n['trophicLevel'] for n in w['nodes']}
B={n['id']:(n.get('metrics') or {}).get('biomass') for n in w['nodes']}
print('biomass sum',{b:round(sum(v for k,v in B.items() if v and blk(k)==b),3) for b in ('Birds','Canopy arthropods','Soil arthropods','Earthworms')},'source',{r['E']:r.get('F') for r in rows if r['E']!='Resources'})
t=sum(v for v in B.values() if v);print('earthworm share of weight',round(B['earthworms']/t,4),'springtail share of energy (lower bound)',round(I['springtails-kin']/314.3,3))
