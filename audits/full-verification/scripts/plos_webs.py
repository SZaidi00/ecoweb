"""Rebuild webs whose diet table is in a PLOS supplement. usage: plos_webs.py SUPDIR"""
import sys;sys.path.insert(0,__file__.rsplit('/',1)[0])
from matrix_lib import *;from docx_tables import load
S=sys.argv[1]
T=lambda p:[b for a,b in load(f'{S}/{p}') if a=='t']
# xinhuwei
t=T('xinhuwei-estuary-dolphin-ecopath/s004')[0]
ids='humpback-dolphin open-water-fish-hunters bottom-fish-hunters large-bottom-feeding-fish small-bottom-feeding-fish plankton-eating-fish omnivorous-fish cephalopods mantis-shrimps crabs shrimps snails bivalves amphipods bristle-worms carnivorous-zooplankton herbivorous-zooplankton phytoplankton detritus'.split()
M={str(i+1):n for i,n in enumerate(ids)}
D={h:{r[0]:num(r[k+2],.0049) for r in t[1:]} for k,h in enumerate(t[0][2:])}
compare('xinhuwei-estuary-dolphin-ecopath',D,M)
print('  source lt0.01 cells',sum('<' in c for r in t[1:] for c in r))
# baltic
t=T('baltic-sea/s001');b=T('baltic-sea/s001')[0]
ids='cyanobacteria phytoplankton microzooplankton temora acartia pseudocalanus other-mesozooplankton mysids meiozoobenthos macrozoobenthos sprat sprat herring herring cod cod cod cod grey-seal water-column-detritus sediment-detritus'.split()
M={str(i+1):n for i,n in enumerate(ids)};t=t[1]
D={h:{r[0]:num(r[k+2]) for r in t[1:] if r[0]} for k,h in enumerate(t[0][2:])}
q={str(i+1):num(r[1])*(num(r[3]) or 0) for i,r in enumerate(b[1:])}
compare('baltic-sea',D,M,q)
# kzn
t=T('kzn-bight-thukela-ecopath/s003')[0]
ids='phytoplankton phytoplankton bacteria-and-microplankton bacteria-and-microplankton copepods copepods copepods large-zooplankton small-bottom-invertebrates large-suspension-feeders echinoderms molluscs prawns-and-shrimps large-crustaceans cuttlefish-and-squids cuttlefish-and-squids flatfishes gurnards lizardfish-and-other-hunters lizardfish-and-other-hunters red-tjor-tjor pinky-grunt other-near-bottom-fishes small-pelagic-fishes large-pelagic-fishes skates-and-small-sharks skates-and-small-sharks large-sharks cetaceans suspended-dead-matter settled-dead-matter dissolved-organic-matter'.split()
M={str(i+1):n for i,n in enumerate(ids)}
D={h:{r[0]:num(r[k+1].split(', ')[-1]) for r in t[1:] if r[0]} for k,h in enumerate(t[0][1:])}
print([ (h,round(sum(d.values()),3)) for h,d in D.items() if abs(sum(d.values())-1)>.011])
compare('kzn-bight-thukela-ecopath',D,M)
# chassahowitzka: Table 4/5 in the article XML (argument 2)
import re,xml.etree.ElementTree as ET
if len(sys.argv)>2:
    tb={}
    for t in ET.parse(sys.argv[2]+'/chassahowitzka-spring-river-ecopath/src').getroot().iter('table-wrap'):
        tb[(t.findtext('label') or '').strip()]=[[''.join(c.itertext()).strip() for c in tr] for tr in t.iter('tr')]
    ids='common-snook red-drum gray-snapper sea-catfishes sheepshead pinfish striped-mullet gars american-eel largemouth-bass largemouth-bass sunfishes sunfishes lake-chubsucker lake-chubsucker saltwater-small-fishes freshwater-small-fishes blue-crab crayfish mud-crabs grass-shrimps amphipods plant-dwelling-invertebrates bottom-invertebrates periphyton-and-diatoms filamentous-algae water-plants periphyton-and-diatoms detritus'.split()
    M={str(i+1):n for i,n in enumerate(ids)};t=tb['Table 4']
    D={h:{r[0]:num(r[k+2]) for r in t[1:]} for k,h in enumerate(t[0][2:])}
    q={str(i+1):num(r[1])*(num(r[3]) or 0) if r[3]!='NA' else 0 for i,r in enumerate(tb['Table 5'][1:])}
    compare('chassahowitzka-spring-river-ecopath',D,M,q)
# banc d'arguin: tables 2,3,4 of File S1, percent
t=T('banc-darguin/s001')[1:4];D={}
for x in t:
    H=x[0][2:] if x[0][1].startswith('Prey') else x[0][1:];off=2 if x[0][1].startswith('Prey') else 1
    for k,h in enumerate(H): D[h]={r[0]:(num(r[k+off]) or 0)/100 for r in x[1:] if r[0]}
print('banc column sums off by >0.5%:',{h:round(sum(d.values()),4) for h,d in D.items() if abs(sum(d.values())-1)>.005})
D['23']['32']=.134;D['2']['39']=.02
ids='marine-mammals coastal-birds meagre meagre mullets pelagic-l mackerels sardines sardines mackerels selacians coastal-m small-demersals drums-croakers drums-croakers sparids-seabreams sparids-seabreams catfish catfish selacians shelf-l shelf-m groupers groupers sparids-seabreams sparids-seabreams drums-croakers small-demersals small-demersals octopus cephalopods'.split()+['banc-benthos']*6+['shelf-benthos']*6+['shelf-zooplankton']*2+['banc-zooplankton']*2+['phytoplankton']*2+['algae-eelgrass','detritus']
compare('banc-darguin',D,{str(i+1):n for i,n in enumerate(ids)})
