"""Consumers whose drawn weights do not add to ~1; print the ones whose own description gives no reason, with what the licenseNote says about totals."""
import json,glob,re,collections
R=r'not drawn|self|itself|itselves|own kind|import|outside|omit|left out|cannibal|within|excluded|sum to|add up'
for f in sorted(glob.glob('data/webs/*/*.json')):
    W=json.load(open(f));s=collections.Counter();q=set()
    for e in W['edges']:
        if 'weight' in e: s[e['predator']]+=e['weight']
        else: q.add(e['predator'])
    L=W['meta']['licenseNote'];D={n['id']:n['description'] for n in W['nodes']}
    rng=re.search(r'drawn diets add up to (\d\.\d+)(?:[–-](\d\.\d+))?',L)
    if rng:
        lo,hi=float(rng[1]),float(rng[2] or rng[1])
        a,b=min(s.values()),max(s.values())
        if abs(round(a,2)-lo)>.0101 or abs(round(b,2)-hi)>.0101: print('RANGE',W['meta']['id'],rng[0],'actual',round(a,3),round(b,3))
        continue
    bad=[(k,round(v,3)) for k,v in s.items() if (v<.97 or v>1.021) and k not in q and not re.search(R,D[k],re.I)]
    if bad:
        # is the number or the node named in the note next to a sum?
        un=[(k,v) for k,v in bad if not re.search(re.escape(('%.3f'%v).rstrip('0'))[:5],L)]
        if un: print('SUM',W['meta']['id'],un)
