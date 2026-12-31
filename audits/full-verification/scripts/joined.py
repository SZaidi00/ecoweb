"""One compact line per occurrence of each species page that joins 2+ webs. usage: joined.py [START END]"""
import json,glob,re,sys
N={}
for f in glob.glob('data/webs/*/*.json'):
    W=json.load(open(f))
    for n in W['nodes']: N[W['meta']['id'],n['id']]=n
E=[json.load(open(f)) for f in sorted(glob.glob('data/species/entries/*.json'))]
E=[e for e in E if len({o['web'] for o in e['occurrences']})>1]
a,b=(int(sys.argv[1]),int(sys.argv[2])) if len(sys.argv)>2 else (0,9999)
def lat(d): 
    L=re.findall(r'\b([A-Z][a-z]{3,} (?:[a-z]{4,}|spp?\.))',d); G=[x for x in L if x.split()[0] not in('Functional','Trophic','This','These','They','Eats','Small','Large','Also','Table','Model','Reported','Diet','Biomass','Every','Aggregation','Together','Their','Single','Group','Eaten','Other','Recorded','Most','Links','Source','Node','Feeds','Young','Adult','Total','Dead','With','From','Main','Both','Here','Pooled','When','Three','Four','Five','Half','Living','Only','Many','Some','Removing','Published','Mean','Standing','Within','Fish','Birds','Animals','Tiny','Bottom','Species','Name','Kind','Marine','Mostly','North','South','West','East','Atlantic','Pacific','Arctic','Antarctic','Because','Nothing','Predators','Predatory','Common','Larvae','Adults')]
    s=[];[s.append(x) for x in G if x not in s];return '; '.join(s[:3])
for i,e in enumerate(E):
    if not a<=i<b: continue
    print(f"#{i} {e['name']} [{e['kind']}] x{len(e['occurrences'])}")
    for o in e['occurrences']:
        n=N[o['web'],o['node']];aka=n.get('alsoKnownAs') or []
        print('  ',o['web'][:14],'|',n['displayName'] if n['displayName']!=e['name'] else '=','|',','.join(aka)[:60],'|',lat(n['description'])[:85] or n['description'][:75],'|',n['trophicLevel'],n['kind'][:4])
print(len(E))
