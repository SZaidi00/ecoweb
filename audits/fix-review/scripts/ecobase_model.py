"""Print an EcoBase model's groups and non-zero diet cells from the GlobalPPREstimation mirror.

Usage: python3 -I ecobase_model.py MODEL_DIET_DATAS_JSON MODEL_DATAS_JSON MODEL_ID [PREDATOR_SEQ ...]
The two JSON files come from github.com/IdoCarmel1/GlobalPPREstimation at commit
7b2989fa2afce05130a198f67901d94c48cf7eec, common_reference_data/ecobase/source_data/.
"""
import html, json, sys
diet = json.load(open(sys.argv[1]))[sys.argv[3]]['group']
info = {g['group_seq']: g for g in json.load(open(sys.argv[2]))[sys.argv[3]]['group']}
want = set(sys.argv[4:])
name = {g['group_seq']: html.unescape(g['group_name']) for g in diet}
for g in sorted(diet, key=lambda g: int(g['group_seq'])):
    s = g['group_seq']
    i = info.get(s, {})
    if want and s not in want:
        print(f"{s:>3} {name[s]:32s} TL {float(i.get('tl', 'nan')):.3f} B {i.get('biomass')} QB {i.get('qb')}")
        continue
    d = g.get('diet_descr') or {}
    cells = d.get('diet', []) if isinstance(d, dict) else []
    if isinstance(cells, dict):
        cells = [cells]
    nz = [(c['prey_seq'], float(c['proportion'])) for c in cells if float(c['proportion']) > 0]
    print(f"{s:>3} {name[s]:32s} TL {float(i.get('tl', 'nan')):.3f} B {i.get('biomass')} QB {i.get('qb')} import {g.get('diet_imp')}")
    for p, v in sorted(nz, key=lambda x: -x[1]):
        print(f"      <- {p:>3} {name.get(p, p):32s} {v:g}")
