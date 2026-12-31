import openpyxl,json,sys
ws=openpyxl.load_workbook(sys.argv[1],data_only=True).worksheets[0]
R=list(ws.iter_rows(values_only=True));ids="single-cell-algae large-algae filamentous-algae diatoms-and-colonies tiny-round-algae picoplankton bacteria nanoflagellates small-ciliates-bacteria-eaters small-ciliates-mixed medium-ciliates-wide-diet medium-ciliates-narrow-diet large-ciliates small-rotifers medium-rotifers large-rotifers asplanchna water-fleas-and-calanoids cyclopoid-copepods predatory-water-fleas fish-larvae juvenile-fish planktivorous-fish piscivorous-fish".split()
P=set()
for r in R[2:27]:
    if r[0] and '/' in str(r[0]):
        c=int(str(r[0]).split('/')[1])
        for j in range(1,25):
            if r[j]==1: P.add((ids[int(R[1][j])-1],ids[c-1]))
w={(e['prey'],e['predator']) for e in json.load(open('data/webs/freshwater/lake-constance-pelagic.json'))['edges']}
print(len(P),len(w),'missing',P-w,'extra',w-P)
