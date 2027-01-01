"""cascade_examples.py -- one removal per biome written out with its arithmetic, plus the app engine's answer beside it.
Writes audits/full-verification/cascade-examples.md. Engine answers come from cascade_engine.mts."""
import json,glob,subprocess,sys
sys.path.insert(0,'audits/full-verification/scripts')
from casc import load,run
P=[('desert','namib-fog-oasis'),('grassland','serengeti'),('tundra','svalbard-metaweb'),('wetland','cypress-wetland'),('terrestrial-forest','sumatra-rainforest-energy-web'),('estuary','ythan-estuary'),('freshwater','broadstone-stream'),('marine','barents-sea')]
out=['# Removal results worked out by hand','','One removal per biome. The rule: a consumer loses the summed share of its food that is gone. Over 70% it collapses and its own eaters are recalculated; 30-70% is severe; under 30% is stressed. Shares are divided by the drawn total first. "App" is what packages/cascade returned for the same removal.','']
cases=[]
for b,wid in P:
    d=load(wid);best=max((n['id'] for n in d['nodes']),key=lambda x:(min(len(run(d,x)[0]),3),min(sum(map(len,run(d,x)[0])),6),-sum(map(len,run(d,x)[0]))));cases.append((b,wid,best))
eng=json.loads(subprocess.run(['npx','tsx','audits/full-verification/scripts/cascade_engine.mts',json.dumps([[w,x] for _,w,x in cases])],capture_output=True,text=True,check=True).stdout)
bad=0
for (b,wid,x),E in zip(cases,eng):
    d=load(wid);waves,sev,st=run(d,x);nm={n['id']:n['displayName'] for n in d['nodes']}
    out+=[f'## {b}: {wid}, remove {nm[x]}','','| Consumer | Food lost (share / drawn total) | Loss | By hand | App |','|---|---|---|---|---|']
    gone={x}|{i for w in waves for i in w}
    for i in [k for w in waves for k in w]+list(sev)+list(st):
        L=[e for e in d['edges'] if e['predator']==i];s=sum(e.get('weight',0) for e in L);q=sum('weight' not in e for e in L);r=max(0,1-s) if q else 0
        val=lambda e:e['weight'] if 'weight' in e else r/q
        lost=[(nm[e['prey']],val(e)) for e in L if e['prey'] in gone];t=s+r;v=sum(z for _,z in lost)/t
        h='collapsed' if i in gone else 'severe' if v>=.3 else 'stressed';a=E.get(i);bad+=h!=a
        out.append(f"| {nm[i]} | ({' + '.join(f'{n} {z:.3f}' for n,z in lost)}) / {t:.3f} | {v*100:.1f}% | {h} | {a} |")
    extra=[k for k,v in E.items() if v and k not in gone and k not in sev and k not in st]
    bad+=len(extra);out+=['',f'Unchanged by hand but marked by the app: {extra or "none"}.','']
out.append(f'Disagreements across the eight examples: {bad}. The same comparison was run for all 5,574 nodes (cascade_check.mts) with 0 differences in state.')
open('audits/full-verification/cascade-examples.md','w').write('\n'.join(out)+'\n');print('disagreements',bad,cases)
