"""qassinnguit-glacier-foreland: own reading of Figure 6 (300 dpi image in the PDF, page 11). Totals must equal the paper's 14, 22 and 37 prey."""
import sys;sys.path.insert(0,__file__.rsplit('/',1)[0])
from matrix_lib import web
G={}
for n,l in {'nebria-rufescens':'Nebria','mitopus-morio':'Mitopus','collinsia-holmgreni':'Collinsia','acleris-arcticana':'Acleris','simulium-vittatum':'Simulium','arctosa-insignita':'Arctosa','pemphigus-sp':'Pemphigus','chironomid-midges':'Orthocladius Smittia Hydrosmittia Diamesa Bryophaenocladius Chaetocladius Limnophyes Tokunagaia','mosquitoes':'Culex Aimpiger Anigripes','anthomyiid-muscid-blow-flies':'Fucellia Lasiomma Pegomya Spilogona Calliphora','fungus-gnats-allies':'Sciarid Cecidomyiid Rymosia Ormosia Chromatomyia Psychoda Culicoides','isotomid-springtails':'Isotoma Folsomia Tetracanthella Parisotoma Isotomiella','other-springtails':'Lepidocyrtus Ceratophysella UnidCollembola','other-linyphiid-spiders':'Bathyphantes Improphantes Oreoneta','trombidiform-mites':'Eupodoid Penthaleus Cyta','sarcoptiform-mites':'Tectocepheus Oribatulid Uropodid'}.items():
    for x in l.split(): G[x]=n
F={'Nebria':'Mitopus Eupodoid Collinsia Oreoneta Arctosa Parisotoma Folsomia Isotoma Lepidocyrtus Ceratophysella Orthocladius Tokunagaia Simulium Anigripes',
'Collinsia':'Nebria Mitopus Eupodoid Penthaleus Cyta Bathyphantes Improphantes Oreoneta Arctosa Isotomiella Isotoma Lepidocyrtus Pemphigus Culicoides Cecidomyiid Anigripes Aimpiger Culex Simulium Tokunagaia Limnophyes Bryophaenocladius',
'Mitopus':'Nebria Acleris Orthocladius Smittia Hydrosmittia Diamesa Bryophaenocladius Chaetocladius Limnophyes Tokunagaia Simulium Fucellia Lasiomma Pegomya Sciarid Cecidomyiid Rymosia Spilogona Ormosia Chromatomyia Psychoda Calliphora Pemphigus UnidCollembola Ceratophysella Isotoma Folsomia Tetracanthella Parisotoma Isotomiella Oreoneta Collinsia Uropodid Oribatulid Tectocepheus Cyta Eupodoid'}
print({k:len(v.split()) for k,v in F.items()})
A={(G[p],G[c]) for c,v in F.items() for p in v.split()};E={(e['prey'],e['predator']) for e in web('qassinnguit-glacier-foreland')['edges']}
print(len(A),len(E),'missing',sorted(A-E),'extra',sorted(E-A))
