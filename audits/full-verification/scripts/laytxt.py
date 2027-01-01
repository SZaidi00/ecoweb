"""Read a matrix from pdftotext -layout text: tables whose numbers line up in character columns."""
import re,sys
from autopool import *
def laytab(lines,header_re,nmax,end=None,off=0):
    D={};N={};cols=None
    for l in lines:
        if end and re.search(end,l): break
        h=[(int(m[0]),(m.start()+m.end())/2) for m in re.finditer(r'(?<![\d.])\d+(?![\d.])',l)]
        if cols is None or re.search(header_re,l):
            s=[a for a,_ in h]
            if len(s)>4 and s==sorted(s): cols=dict(h);continue
        if not cols: continue
        m=re.match(r'\s*(\d+)\b',l)
        if not m or not 1<=int(m[1])<=nmax: continue
        g=int(m[1])
        for v in re.finditer(r'(?<![\w.])\d?\.\d+',l):
            p=(v.start()+v.end())/2;c=min(cols,key=lambda c:abs(cols[c]-p))
            if g in D.get(c,{}): print('clash',g,c)
            D.setdefault(c,{})[g]=float(v[0])
    return D
if __name__=='__main__':
    S=sys.argv[1]
    L=open(S+'/dl/eritrea.txt').read().split('\n');i=[k for k,l in enumerate(L) if l.startswith('Table 2. Diet composition matrix for')][0]
    D=laytab(L[i+1:i+60],'zzz',19,r'^20 ')
    ids='large-reef-hunters near-reef-pelagics large-pelagics carnivorous-reef-fishes large-herbivorous-reef-fishes small-omnivorous-reef-fishes small-herbivorous-reef-fishes plankton-eating-fishes cephalopods echinoderms crustaceans molluscs-and-worms meiobenthos decomposers sessile-animals zooplankton phytoplankton benthic-algae detritus'.split()
    print(sum(map(len,D.values())),{c:round(sum(d.values()),3) for c,d in D.items()})
    compare('eritrea-reef-ecopath',D,dict(enumerate(ids,1)),tol=6e-4)
    L=open(S+'/dl/leyte.txt').read().split('\n')
    i=[k for k,l in enumerate(L) if l.startswith('Table 2. Diet matrix')][0];D=laytab(L[i+1:i+24],'zzz',18,r'SUM')
    ids='fish-eating-fish invertebrate-hunting-fish seaweed-eating-fish coral-eating-fish plankton-eating-fish bottom-feeding-fish detritus-eating-fish cephalopods crustaceans molluscs sea-cucumbers sea-urchins bottom-animals corals zooplankton phytoplankton seaweeds-and-seagrass detritus'.split()
    print(sum(map(len,D.values())),{c:round(sum(d.values()),3) for c,d in D.items()})
    compare('leyte-gulf-reef-ecopath',D,dict(enumerate(ids,1)),tol=6e-4)
    L=open(S+'/dl/seine.txt').read().split('\n');i=[k for k,l in enumerate(L) if l.strip('\x0c ').startswith('Table 2. Common diet matrix')][0];D=laytab(L[i+3:i+40],'zzz',15,'Import')
    ids='seabirds fish-piscivores fish-planktivores fish-benthos-feeders fish-endobenthic-feeders benthic-predators benthic-filter-feeders benthic-deposit-feeders suprabenthos meiofauna zooplankton bacteria microphytobenthos phytoplankton detritus'.split()
    print(sum(map(len,D.values())),{c:round(sum(d.values()),3) for c,d in D.items()});compare('seine-southern-channel',D,dict(enumerate(ids,1)),tol=6e-4)
    L=open(S+'/dl/faroe.txt').read().split('\n');i=[k for k,l in enumerate(L) if l.strip('\x0c ').startswith('Table 2')][0];D=laytab(L[i+8:i+40],'zzz',20,'^Table 3')
    ids='baleen-whales toothed-mammals seabirds cod haddock saithe redfish greenland-halibut other-bottom-fishes other-deep-water-fishes herring blue-whiting mackerel other-open-water-fishes seabed-animals squid large-zooplankton small-zooplankton phytoplankton detritus'.split()
    print(sum(map(len,D.values())),{c:round(sum(d.values()),3) for c,d in D.items()});compare('faroe-shelf-ecopath',D,dict(enumerate(ids,1)),tol=6e-4)
