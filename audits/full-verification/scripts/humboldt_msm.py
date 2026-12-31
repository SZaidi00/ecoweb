"""Tam et al. 2008 Table 3 (La Nina rows) with Table 5; Arbach Leloup et al. 2008 Table 3."""
import sys
from autopool import *
from laytxt import laytab
S=sys.argv[1]
L=open(S+'/dl/mont-st-michel.txt').read().split('\n');i=[k for k,l in enumerate(L) if l.startswith('Table 3')][0]
D=laytab(L[i+3:i+40],'zzz',19,'^116')
ids='birds marine-mammals cephalopods large-crustaceans adult-fishes small-juvenile-fishes mullets zooplankton carnivorous-macrobenthos intertidal-filter-feeders subtidal-filter-feeders meiofauna slipper-limpet european-flat-oyster japanese-oyster common-mussel phytoplankton microphytobenthos detritus'.split()
print(sum(map(len,D.values())),{c:round(sum(d.values()),3) for c,d in sorted(D.items())});compare('mont-saint-michel-bay',D,dict(enumerate(ids,1)))
D,N=tables(S+'/dl/humboldt',(7,8),33,numre=r'^\d\.\d{3}$',tol=3,carry=True)
print(sum(map(len,D.values())),{c:round(sum(d.values()),3) for c,d in sorted(D.items())})
T={}
for l in open(S+'/dl/humboldt.txt'):
    m=re.match(r'\s*(?:\(a\) LN\s*)?(\d+)\. (\D+?)\s+(\d\.\d\d)\s+([\d.]+)\s+([\d.]+)\s+([\d.–]+)',l)
    if m and int(m[1]) not in T: T[int(m[1])]=(float(m[3]),float(m[4]),val(m[6]) or 0)
T[20]=(3.6,.040,2.027)
q={g:b*c for g,(t,b,c) in T.items()}
M=dict(enumerate('diatoms dinoflagellates microzooplankton mesozooplankton macrozooplankton jellyfish macrobenthos sardine anchoveta mesopelagic jumbo-squid other-cephalopods other-small-pelagics horse-mackerel chub-mackerel large-pelagics hake hake hake other-bottom-fishes small-demersals sharks-rays other-bottom-fishes other-bottom-fishes other-bottom-fishes other-bottom-fishes sea-robin other-bottom-fishes sharks-rays seabirds sea-lions cetaceans detritus'.split(),1))
D={c:{p:v for p,v in d.items() if v} for c,d in D.items()}
compare('northern-humboldt-enso-ewe',D,M,q=q,tl={g:t[0] for g,t in T.items()})
