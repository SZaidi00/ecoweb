"""Print each web's full licenseNote for reading. usage: notes.py START COUNT (order of data/webs/index.json)"""
import json,glob,sys
P={f.split('/')[-1][:-5]:f for f in glob.glob('data/webs/*/*.json')}
I=[w['id'] for w in json.load(open('data/webs/index.json'))['webs']]
a,n=int(sys.argv[1]),int(sys.argv[2])
for i,w in enumerate(I[a:a+n],a):
    d=json.load(open(P[w]));m=d['meta'];E=d['edges'];we=sum('weight' in e for e in E)
    print(f"\n### {i} {w} [{m['provenance']}] n{len(d['nodes'])} e{len(E)} w{we} q{len(E)-we} | {m['name']} | {m['curator']}")
    for c in m['citations']: print('  C:',c[:260])
    print(m['licenseNote'])
