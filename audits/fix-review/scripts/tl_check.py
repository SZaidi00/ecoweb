"""Recompute prey-averaged trophic levels (TL_i = 1 + mean TL of prey, producers and detritus = 1)
by solving the linear system exactly, and compare with the levels stored in a web file.

Usage: python3 -I tl_check.py WEB_JSON
"""
import json, sys
import numpy as np
w = json.load(open(sys.argv[1]))
ids = [n['id'] for n in w['nodes']]
ix = {i: k for k, i in enumerate(ids)}
base = {n['id'] for n in w['nodes'] if n['functionalRole'] in ('producer', 'detritus')}
prey = {i: [] for i in ids}
for e in w['edges']:
    prey[e['predator']].append(e['prey'])
n = len(ids); A = np.eye(n); b = np.ones(n)
for i in ids:
    if i in base or not prey[i]:
        continue
    for p in prey[i]:
        A[ix[i], ix[p]] -= 1 / len(prey[i])
tl = np.linalg.solve(A, b)
for nd in w['nodes']:
    print(f"{nd['id']:32s} stored {nd['trophicLevel']:5.2f}  prey-averaged {tl[ix[nd['id']]]:5.2f}")
