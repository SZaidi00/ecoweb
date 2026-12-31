"""Potter Cove from the 2018 supplement itself: Appendix_A.xlsx (links) Appendix_B.xlsx (species). usage: A B MULTIWEB.txt"""
import sys,re,os,io,contextlib,collections
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from xl import sheets
A=sheets(sys.argv[1])['Hoja1'];B=sheets(sys.argv[2])['Hoja1']
R=[[c.strip() for c in r]+['']*4 for r in A[2:] if len(r)>1 and r[1].strip()]
sys.argv=['x',sys.argv[3]]
with contextlib.redirect_stdout(io.StringIO()): import potter as Q
print('rows',len(R),'pairs',len({(r[1],r[0]) for r in R}),'first empty predator',sum(not r[0] for r in R));print(R[:4])
for r in B[2:]: print(r)
N={x for r in R for x in r[:2]};print(sorted(x for x in N if not next((1 for n,q in Q.rules if re.search(q,x)),None)))
X=dict([('detritus','detritus-necromass')]);FG={'Demersal fish':'demersal-fish','Echinodermata':'echinoderms','Amphipoda':'amphipods','Polychaeta':'annelid-worms','Oligochaeta':'annelid-worms','Zooplankton':'zooplankton','Phytoplankton':'phytoplankton','Diatoms':'diatoms','Demospongiae':'sponges','Hexactinellida':'sponges','Detritus (algae)':'detritus-necromass','Detritus (feces)':'detritus-necromass','Necromass':'detritus-necromass','Gastropoda':'gastropods','Red algae':'red-algae','Brown algae':'brown-algae','Green algae':'green-algae','Nemertea':'nemertean-worms','Isopoda':'isopods-mysids','Malacostraca':'isopods-mysids','Salpida':'salps','Bivalvia':'bivalves','Copepoda':'copepods','Ascidiacea':'bryozoans-ascidians','Bryozoa':'bryozoans-ascidians','Cephalopoda':'cephalopods','Cnidaria':'cnidarians','Pennatulacea':'cnidarians','Priapulida':'priapulid-worms','Chitonida':'?chiton'}
import difflib
S={r[0].strip():FG[r[4].strip()] for r in B[4:] if len(r)>4 and r[4]};S['Euphausia superba']='antarctic-krill'
for a in ('Hippomedon kergueleni','Orchomene plebs','Pseudorchomene plebs','Pontogeneiella sp.'): S[a]='amphipods'
for a in ('Stylocordyla borealis','Mycale acerata'): S[a]='sponges'
for a in ('Camptoplites sp.','Cellarinella sp.'): S[a]='bryozoans-ascidians'
mp={}
for x in N:
    k=x if x in S else (difflib.get_close_matches(x,S,1,.8) or [None])[0];mp[x]=S.get(k)
    if k!=x: print('  name',x,'->',k)
print('strings',len(N),'unmapped',[x for x in N if not mp[x]]);P=collections.defaultdict(set)
for r in R: P[mp[r[1]],mp[r[0]]].add((r[1],r[0]))
C={k for k in P if k[0]!=k[1]};W={(e['prey'],e['predator']) for e in Q.W['edges']}
print('pooled',len(C),'web',len(W),'missing',{k:P[k] for k in C-W},'extra',W-C,'within',sum(len(v) for k,v in P.items() if k[0]==k[1]));print(collections.Counter(r[3] for r in R),'degree sum',sum(int(r[3]) for r in B[4:] if len(r)>3 and r[3].isdigit()))
