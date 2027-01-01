"""Compare a web's weighted edges with an EcoBase model, given a node -> source-group mapping.

Usage: python3 -I ecobase_compare.py DIET_JSON MODEL_JSON MODEL_ID WEB_JSON MAPPING_JSON [--tol 0.0015]
MAPPING_JSON: {"web-node-id": [source group_seq, ...], ...}. Unmapped source groups are ignored.
Pooling rule (the atlas's stated rule): prey pools add their members' shares; predator pools average
their members' diets weighted by consumption Q = B x Q/B. Links inside one pool are dropped.
Prints missing links, extra links, weight differences over the tolerance, and source trophic levels.
"""
import json, sys
from collections import defaultdict
dietf, modelf, mid, webf, mapf = sys.argv[1:6]
tol = float(sys.argv[sys.argv.index('--tol') + 1]) if '--tol' in sys.argv else 0.0015
groups = {g['group_seq']: g for g in json.load(open(dietf))[mid]['group']}
info = {g['group_seq']: g for g in json.load(open(modelf))[mid]['group']}
web = json.load(open(webf))
mapping = json.load(open(mapf))
node_of = {str(s): n for n, seqs in mapping.items() for s in seqs}
def cells(g):
    d = g.get('diet_descr') or {}
    c = d.get('diet', []) if isinstance(d, dict) else []
    return [c] if isinstance(c, dict) else c
src = defaultdict(float)
for node, seqs in mapping.items():
    qs = {str(s): float(info[str(s)]['biomass']) * float(info[str(s)]['qb']) for s in seqs
          if float(info[str(s)].get('qb', 0) or 0) > 0}
    tot = sum(qs.values())
    for s, q in qs.items():
        for c in cells(groups[s]):
            p = node_of.get(c['prey_seq'])
            v = float(c['proportion'])
            if p is None or p == node or v <= 0:
                continue
            src[(p, node)] += v * q / tot
webw = {(e['prey'], e['predator']): e.get('weight') for e in web['edges']}
miss = sorted(k for k in src if k not in webw and round(src[k], 3) > 0)
extra = sorted(k for k in webw if k not in src)
diff = sorted(k for k in src if k in webw and webw[k] is not None and abs(src[k] - webw[k]) > tol)
print(f'source pooled links {len([k for k in src if round(src[k],3)>0])}, web links {len(webw)}')
for k in miss: print('MISSING in web', k, round(src[k], 4))
for k in extra: print('EXTRA in web', k, webw[k])
for k in diff: print('WEIGHT', k, 'web', webw[k], 'source', round(src[k], 4))
tl = {n['id']: n['trophicLevel'] for n in web['nodes']}
for node, seqs in mapping.items():
    qs = {str(s): float(info[str(s)]['biomass']) * max(float(info[str(s)].get('qb', 0) or 0), 0) for s in seqs}
    tot = sum(qs.values())
    stl = (sum(float(info[s]['tl']) * q for s, q in qs.items()) / tot) if tot > 0 else sum(float(info[str(s)]['tl']) for s in seqs) / len(seqs)
    if abs(stl - tl[node]) > 0.05:
        print(f'TL {node}: web {tl[node]} source {stl:.2f}')
