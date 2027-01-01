"""docx tables -> lists (stdlib). docxtab.py FILE prints; tables(path)"""
import zipfile,re,html,sys
def tables(p):
    x=zipfile.ZipFile(p).read('word/document.xml').decode()
    return [[[html.unescape(''.join(re.findall(r'<w:t(?: [^>]*)?>([^<]*)',c))).strip() for c in re.findall(r'<w:tc>.*?</w:tc>',r,re.S)] for r in re.findall(r'<w:tr[ >].*?</w:tr>',t,re.S)] for t in re.findall(r'<w:tbl>.*?</w:tbl>',x,re.S)]
if __name__=='__main__':
    for i,t in enumerate(tables(sys.argv[1])):
        print('## table',i,len(t))
        for r in t: print(' | '.join(r))
