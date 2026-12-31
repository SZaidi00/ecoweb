import zipfile,re,html
def sheets(p):
    z=zipfile.ZipFile(p)
    ss=[html.unescape(''.join(re.findall(r'<t[^>]*>(.*?)</t>',x,re.S))) for x in re.findall(r'<si>(.*?)</si>',z.read('xl/sharedStrings.xml').decode(),re.S)] if 'xl/sharedStrings.xml' in z.namelist() else []
    out={}
    for s in sorted(x for x in z.namelist() if 'worksheets/sheet' in x):
        R=[]
        for r in re.findall(r'<row.*?</row>',z.read(s).decode(),re.S):
            o={}
            for a,v in re.findall(r'<c ([^>]*?)(?:/>|>(.*?)</c>)',r,re.S):
                col=re.search(r'r="([A-Z]+)',a).group(1);m=re.search(r'<v>(.*?)</v>',v or '')
                if m: o[col]=ss[int(m.group(1))] if 't="s"' in a else float(m.group(1)) if re.match(r'^-?[\d.]+(E[-+]?\d+)?$',m.group(1)) else m.group(1)
            R.append(o)
        out[s]=R
    return out
