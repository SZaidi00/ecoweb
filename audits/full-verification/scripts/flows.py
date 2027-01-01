"""flows.py -- chesapeake-bay, prince-william-sound, cypress-wetland rebuilt from the SCOR flow files (foodwebviz)."""
import json,glob,collections,sys
sys.path.insert(0,'audits/full-verification/scripts')
from scor import read
D='/home/user/ibs-pan/foodwebviz/examples/data/'
def go(wid,file,M,detr,drop=0,bscale=1,self_in_total=False):
    names,l,B,F,_=read(D+file);w=json.load(open(glob.glob(f'data/webs/*/{wid}.json')[0]))
    G={i:g for g,v in M.items() for i in v};assert sorted(G)==list(range(1,len(names)+1)),[i for i in range(1,len(names)+1) if i not in G]
    P=collections.Counter();T=collections.Counter()
    for (i,j),v in F.items():
        if j in detr or v<=0: continue
        if G[j] in detr or G[j]=='detritus': continue
        if G[i]==G[j]:
            if self_in_total: T[G[j]]+=v
            continue
        P[G[i],G[j]]+=v;T[G[j]]+=v
    S={k:v/T[k[1]] for k,v in P.items()};E={(e['prey'],e['predator']):e['weight'] for e in w['edges']}
    small={k:round(v,4) for k,v in S.items() if k not in E}
    print('##',wid,'pooled links',len(S),'web',len(E),'missing',{k:v for k,v in small.items() if v>=drop},'| under cut-off',len([v for v in small.values() if v<drop]),'extra',{k:v for k,v in E.items() if k not in S},'diff',{k:(E[k],round(S[k],4)) for k in E if k in S and abs(E[k]-S[k])>.00051+1e-9})
    N={n['id']:n for n in w['nodes']};tl={g:1. for g in M}
    for _ in range(500):
        for g in M:
            q=[(p,v) for (p,c),v in E.items() if c==g];s=sum(v for _,v in q)
            if s: tl[g]=1+sum(tl[p]*v for p,v in q)/s
    print('  TL',{g:(N[g]['trophicLevel'],round(tl[g],3)) for g in M if abs(N[g]['trophicLevel']-tl[g])>.0151},'\n  B',{g:(b,round(sum(B.get(i,0) for i in M[g])*bscale,4)) for g in M if (b:=(N[g].get('metrics')or{}).get('biomass')) is not None and abs(b-sum(B.get(i,0) for i in M[g])*bscale)>.0006})
go('chesapeake-bay','Chesapeake_Bay_mesohaline_C_annual.scor',{'phytoplankton':[1],'benthic-diatoms':[4],'detritus':[34,35,36],'bacteria':[2,3,5],'zooplankton':[8],'oysters':[13],'other-suspension-feeders':[11,12],'meiofauna':[17],'ciliates':[7],'menhaden':[23],'forage-fish':[21,22,24],'microflagellates':[6],'deposit-feeding-benthos':[14,15,16,18],'ctenophores':[9],'fish-larvae':[20],'sea-nettle':[10],'blue-crab':[19],'benthivorous-fish':[25,26,27,28,29],'piscivorous-fish':[30,31,32,33]},{34,35,36})
go('prince-william-sound','Alaska_Prince_William_Sound.scor',dict(zip('mesozooplankton infaunal-zoobenthos intertidal-invertebrates macrozooplankton epifaunal-zoobenthos wild-salmon-fry hatchery-salmon-fry pacific-herring small-pelagics sea-otter demersal-fish birds salmon transient-marine-mammals resident-marine-mammals pinnipeds phytoplankton macroalgae detritus'.split(),([i] for i in range(1,20)))),{19},self_in_total=True)
go('cypress-wetland','Cypress_Wetland_Florida_wet_season.scor',{'detritus':[5,64,66,67,68],'phytoplankton':[38],'periphyton':[40,42],'macrophytes':[39,41],'cypress-trees':[43,44,45,46,47,48,65],'aquatic-inverts':[33,37,49],'apple-snail':[50],'terr-insects':[53],'deer-hogs':[20,21],'waterfowl-rails':[12,32],'small-mammals':[4,17,22,23,24,25],'raptors':[1,51,52],'land-birds':[6,13,14,15,16,18],'herb-fish':[34],'mesomammals':[2,27,28,29,30,31],'turtles':[61],'pred-fish':[35,63],'amphibians':[3,54,55,56,57,58],'big-predators':[19,26],'wading-birds':[7,8,9,10,11,36],'lizards-snakes':[59,60],'alligators':[62]},{5,64,66,67,68},drop=.005)
