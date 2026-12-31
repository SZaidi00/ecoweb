"""sitios.py ESM.docx -- compare sitios-novos-reservoir links with the paper's annual diet table (ESM3), by presence and size."""
import sys,json
sys.path.insert(0,'audits/full-verification/scripts')
from docx_tables import load
t=[b for a,b in load(sys.argv[1]) if a=='t'][-1]
for r in t: print(' | '.join(x.strip()[:6] for x in r))
ids='great-egret striated-heron crested-caracara snowy-egret neotropic-cormorant other-birds arapaima-gigas peacock-bass-cichla peacock-bass-cichla nile-tilapia nile-tilapia atherinidae-silversides atherinidae-silversides pescada prochilodus-brevis leporinus-piau astyanax-bimaculatus poecilia other-invertebrates melanoides-tuberculata shrimp insects ostracods cladocerans rotifers copepods phytoplankton detritus'.split()
M={i+1:x for i,x in enumerate(ids)}
def f(s):
    try: return float(s.replace(',','.'))
    except ValueError: return 0
S={}
for r in t[1:]:
    k=r[0].strip()
    p=M.get(int(k)) if k.isdigit() else ('detritus' if k.lower().startswith('det') else None)
    if not p: continue
    for c in range(1,27):
        if f(r[c]) and p!=M[c]: S.setdefault((p,M[c]),[]).append((c,f(r[c])))
E={(e['prey'],e['predator']):e['weight'] for e in json.load(open('data/webs/freshwater/sitios-novos-reservoir.json'))['edges']}
print(len(S),len(E));print('MISSING in web',{k:v for k,v in S.items() if k not in E});print('EXTRA in web',{k:v for k,v in E.items() if k not in S})
print('DIFF single',{k:(v[0][1],E[k]) for k,v in S.items() if k in E and ids.count(k[1])==1 and ids.count(k[0])==1 and abs(v[0][1]-E[k])>.006})
