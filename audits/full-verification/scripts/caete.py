"""Wolff (2006) Tables 1-2: Gulf of Nicoya and Caete, rotated pages."""
import sys
from autopool import *
def tab(pg,n):
    D={};cols=None
    W=words(sys.argv[1],pg,-90);left=min(q[0] for q in W if q[4]=='No')-6
    for y,r in rows([q for q in W if q[0]>left],4):
        t=[q[4] for q in r]
        if 'GE' in t:
            g=[q for q in r if q[4]=='GE'][0];k=[q for q in r if q[0]>g[2] and q[4].isdigit()]
            cols={int(q[4]):(q[0]+q[2])/2 for q in k};x0=min(cols.values())-12
            for i in range(min(cols),max(cols)):
                if i not in cols: cols[i]=(cols[i-1]+cols[i+1])/2;print('header number missing in print:',i)
        elif cols and t[0].isdigit() and int(t[0])<=n and len(t)>3:
            for q in r[1:]:
                if q[0]>x0 and re.match(r'^[\d.]+$',q[4]): D.setdefault(min(cols,key=lambda c:abs(cols[c]-(q[0]+q[2])/2)),{})[int(t[0])]=val(q[4])
    print({c:round(sum(d.values()),3) for c,d in sorted(D.items())},sum(map(len,D.values())),'cells');return D
g='mangroves phytoplankton-microphytobenthos zooplankton small-benthos predatory-snails predatory-crabs fiddler-crabs land-crabs wood-borers shrimps pelagic-fish-under-7cm pelagic-fish-over-7cm benthic-fish-under-10cm benthic-fish-over-10cm predatory-fish insects mammals birds detritus'.split()
compare('caete-mangrove-estuary',tab(7,19),{i+1:x for i,x in enumerate(g)},tol=6e-3)
D=tab(6,21);N={i+1:x for i,x in enumerate('phytoplankton,microphytobenthos,mangroves,zooplankton,shrimps,squids,small pelagics,carangids,small demersals,flatfish,catfish,snappers grunts,Lizardfish,Scianids Lutjanids,Rays Sharks,Morays eels,Endobenthos,Epibenthos,Predatory crabs,shore birds,Detritus'.split(','))}
M=automap('gulf-of-nicoya',N);compare('gulf-of-nicoya',D,M)
