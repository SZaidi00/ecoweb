"""Counts and superlatives in node descriptions: 'N groups eat it/them', 'eaten by N', 'highest trophic level', 'N of the ...'"""
import json,glob,re,collections
WN=dict(zip('one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty'.split(),range(1,21)))
num=r'(\d+|'+'|'.join(WN)+r')'
def v(s): return int(s) if s.isdigit() else WN[s.lower()]
ok=0;c=collections.Counter()
for f in sorted(glob.glob('data/webs/*/*.json')):
    W=json.load(open(f));w=W['meta']['id'];ne=collections.Counter(e['prey'] for e in W['edges']);ni=collections.Counter(e['predator'] for e in W['edges']);tl={n['id']:n['trophicLevel'] for n in W['nodes']}
    for n in W['nodes']:
        d=n['description'];i=n['id']
        for m in re.finditer(num+r' (?:of the )?(?:other )?(?:drawn )?(?:groups?|nodes?|animals?|consumers?|predators?|kinds of animals?)(?: of animals?)?(?: here| in this web| on this map| in the web)? (?:here )?(?:eats?|feeds?|graze|take|hunt)s? (?:on )?(?:it|them|this)\b',d,re.I):
            if v(m[1])!=ne[i]: print('EATEN',w,i,m[0],'actual',ne[i])
            else: ok+=1
        for m in re.finditer(r'(?:[Ee]aten by|[Ff]ood for|[Ff]eeds|[Hh]unted by|[Pp]rey (?:of|for)|[Ss]upports) '+num+r' (?:other )?(?:groups?|nodes?|consumers?|predators?|animals?|of the)[^.]{0,40}',d):
            if v(m[1])!=ne[i]: print('EATENBY',w,i,m[0],'actual',ne[i])
            else: ok+=1
        for m in re.finditer(r'(?:[Ee]ats|[Ff]eeds on|[Tt]akes) '+num+r' (?:other )?(?:groups?|kinds|foods?|prey|nodes)[^.]{0,40}',d):
            if v(m[1])!=ni[i]: print('EATS',w,i,m[0],'actual',ni[i])
            else: ok+=1
        for m in re.finditer(r'[^.]*\b(?:highest|top) trophic level[^.]*',d,re.I):
            if tl[i]<max(tl.values())-1e-9: print('TOPTL',w,i,tl[i],'max',max((t,k) for k,t in tl.items()),m[0].strip()[:140])
            else: ok+=1
        for m in re.finditer(r'[^.]*\b[Nn]othing (?:here |in this web |else )?(?:here )?(?:eats|hunts|preys)[^.]*',d):
            if ne[i] : print('NOTHING',w,i,m[0].strip()[:140],'actual',ne[i])
            else: ok+=1
        for m in re.finditer(r'[^.]*\b(most|more) (?:\w+ ){0,3}(?:predators|consumers|eaters|links|connections) than any[^.]*|[^.]*more groups eat[^.]*|[^.]*most-eaten[^.]*|[^.]*than any other (?:food|fish|animal|group)[^.]*',d): print('SUPER',w,i,'eaten by',ne[i],'eats',ni[i],'| max eaten',ne.most_common(2),'|',m[0].strip()[:170])
print('ok',ok)
