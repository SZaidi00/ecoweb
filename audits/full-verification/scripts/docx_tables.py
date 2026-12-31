"""Print paragraphs and tables of a .docx (stdlib only). usage: python3 -I docx_tables.py FILE [table#]"""
import sys,zipfile,re
import xml.etree.ElementTree as ET
W='{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
def load(p):
    b=ET.fromstring(zipfile.ZipFile(p).read('word/document.xml'))[0];o=[]
    t=lambda e:''.join((x.text or '') if x.tag==W+'t' else ('\t' if x.tag==W+'tab' else '') for x in e.iter())
    for e in b:
        if e.tag==W+'p': o.append(('p',t(e)))
        elif e.tag==W+'tbl':
            rows=[]
            for r in e.iter(W+'tr'):
                row=[]
                for c in r.findall(W+'tc'):
                    g=c.find(f'{W}tcPr/{W}gridSpan');n=int(g.get(W+'val')) if g is not None else 1
                    row+=[' '.join(t(q) for q in c.findall(W+'p')).strip()]+['']*(n-1)
                rows.append(row)
            o.append(('t',rows))
    return o
if __name__=='__main__':
    k=0
    for a,b in load(sys.argv[1]):
        if a=='p':
            if b.strip() and len(sys.argv)<3: print('P',b[:400])
        else:
            k+=1
            if len(sys.argv)<3: print('TABLE',k,len(b),'rows',[len(r) for r in b][:3],b[0][:6])
            elif int(sys.argv[2])==k:
                for r in b: print(' | '.join(r))
