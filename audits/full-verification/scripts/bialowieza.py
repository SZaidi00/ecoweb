"""Rebuild bialowieza-seasonal-vertebrate-web from the authors' archive (alixsauve/SeasonalFoodWeb v1.1). usage: DATA_DIR"""
import csv,sys,collections,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from matrix_lib import compare
G=sys.argv[1]
rd=lambda p:list(csv.DictReader(open(f'{G}/{p}',encoding='utf-8-sig')))
clade={r['Taxon']:r['Clade'] for r in rd('ProcessedData/SpDensitySeasonsFinal.csv')}
intake=rd('ProcessedData/PerCapitaIntakePreyBiomass.csv')
cl2={}
for r in intake: cl2[r['LowerTaxon']]=r['LowerClade']
P={'Canis_lupus':'wolf','Lynx_lynx':'lynx','Vulpes_vulpes':'red-fox','Nyctereutes_procyonoides':'raccoon-dog','Mustela_erminea':'small-mustelids','Mustela_nivalis':'small-mustelids','Martes_martes':'medium-mustelids','Mustela_putorius':'medium-mustelids','Mustela_vison':'medium-mustelids','Lutra_lutra':'otter','Meles_meles':'badger'}
for s in 'Accipiter_gentilis Accipiter_nisus Buteo_buteo Aquila_pomarina Falco_subbuteo Pernis_apivorus'.split(): P[s]='diurnal-raptors'
for s in 'Strix_aluco Glaucidium_passerinum Aegolius_funereus Asio_otus'.split(): P[s]='owls'
def node(t):
    c=cl2[t]
    if t in('Sciurus_vulgaris','Glis_glis','Dryomys_nitedula','Castor_fiber'): return 'squirrels-dormice-beaver'
    if t=='Lepus_europaeus': return 'hare'
    if t=='Undet._birds': return 'passerines-and-unidentified-birds'
    if t=='Carcass': return 'carcass'
    if t=='Lumbricidae_sp.': return 'earthworms'
    if t=='Hymenoptera': return 'hymenoptera'
    if t=='Undet._bats': return 'bats'
    if t=='Astacus_sp.': return 'fish-and-crayfish'
    return {'Ungulate':'ungulates','Rodent':'voles-and-mice','Shrew/Mole':'shrews-moles-hedgehog','Passerine':'passerines-and-unidentified-birds','Piciforme':'woodpeckers','Reptile':'reptiles','Amphibian':'amphibians','Fish':'fish-and-crayfish'}.get(c,'other-birds' if 'forme' in c else 'UNKNOWN:'+c)
dens={}
for r in rd('BPF_Data/PredPostBreedingBiomass.csv'):
    k=next((v for h,v in r.items() if h and ('axon' in h or 'pecies' in h)),None)
    v=next((v for h,v in r.items() if h and 'PostBreedingDensity' in h),None)
    if v not in(None,'','NA'): dens[k]=float(v)
D=collections.defaultdict(dict);tot=collections.Counter();n=0
for r in intake:
    v=r['IntakePrey_S']
    if v in('','NA') or float(v)<=0: continue
    D[r['UpperTaxon']][r['LowerTaxon']]=float(v);tot[r['UpperTaxon']]+=float(v);n+=1
pref={(r['LowerTaxon'],r['UpperTaxon']):float(r['FracBioInDiet_S'] or 0) for r in rd('ProcessedData/PredPref.csv')}
print('summer links',n,'in PredPref',sum(v>0 for v in pref.values()),'predators',len(D),'prey',len({p for d in D.values() for p in d}),'no density',[p for p in D if p not in dens])
q={p:tot[p]*dens.get(p,0) for p in D}
D={p:{k:v/tot[p] for k,v in d.items()} for p,d in D.items()}
print('max |intake share - PredPref|',max(abs(v-pref[(k,p)]/100) for p,d in D.items() for k,v in d.items()))
M={t:node(t) for d in D.values() for t in d};M.update({p:P[p] for p in D})
g=collections.defaultdict(list)
for t,x in M.items(): g[x].append(t)
for x in ('other-birds','passerines-and-unidentified-birds','voles-and-mice','shrews-moles-hedgehog'): print(x,len(g[x]),g[x][:14])
compare('bialowieza-seasonal-vertebrate-web',D,M,q)
