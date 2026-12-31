"""Neutel dune soils: Added Table 2 feeding relations + groups present in v4fiii/s4fiii (NERC dataset csv)."""
import csv,glob,sys
from matrix_lib import web
z=sys.argv[1]+'/tay/z/Soil food webs, Successions - Jacobian Matrices/'
for f in sorted(glob.glob(z+'*.csv')):
    r=list(csv.reader(open(f)));h=[x for x in r[0] if x.strip()]
    print(f[-10:],len(r),len(r[0]),r[0][:3])
F={'Prmi':'Prco Nemi Prne Coll Cryp Ncry Fune Bami Bane Phne','Prco':'Prne Fune Bane Phne','Nemi':'Prne Fune Bane Phne','Prne':'Amoe Fune Bane Flag Phne Bact','Amoe':'Flag Bact','Coll':'Fung','Cryp':'Fung','Ncry':'Fung','Fune':'Fung','Bami':'Bact','Bane':'Bact','Flag':'Bact','Phne':'Root','Fung':'Detr','Bact':'Detr'}
N=dict(Prmi='predatory-mites',Prco='predatory-springtails',Nemi='nematode-eating-mites',Prne='predatory-nematodes',Amoe='amoebae',Coll='springtails',Cryp='moss-mites',Ncry='other-fungus-eating-mites',Fune='fungus-eating-nematodes',Bami='bacteria-eating-mites',Bane='bacteria-eating-nematodes',Flag='flagellates',Phne='root-eating-nematodes',Fung='fungi',Bact='bacteria',Root='roots',Detr='detritus')
for w in('hulshorsterzand-soil-succession','schiermonnikoog-soil-succession'):
    W=web(w);ids={n['id'] for n in W['nodes']};e={(x['predator'],x['prey']) for x in W['edges']};s={(N[a],N[b]) for a,l in F.items() for b in l.split() if N[a] in ids and N[b] in ids}
    print(w,len(e),len(s),e^s)
