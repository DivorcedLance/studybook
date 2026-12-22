"""Lee un .xlsx mostrando celda=valor (y fórmula), agrupando por rango de columnas. Uso: xlc.py archivo.xlsx [hoja] [colA-colZ]"""
import sys,zipfile,re,html
def col2n(c):
    n=0
    for ch in c: n=n*26+ord(ch)-64
    return n
p=sys.argv[1]; want=sys.argv[2] if len(sys.argv)>2 else None
rng=sys.argv[3].split('-') if len(sys.argv)>3 else None
z=zipfile.ZipFile(p);ss=[]
if 'xl/sharedStrings.xml' in z.namelist():
    x=z.read('xl/sharedStrings.xml').decode('utf8')
    ss=[html.unescape(''.join(re.findall(r'<t[^>]*>([^<]*)</t>',s))) for s in re.findall(r'<si>(.*?)</si>',x,re.S)]
wb=re.findall(r'<sheet [^>]*name="([^"]*)"',z.read('xl/workbook.xml').decode('utf8'))
fs=sorted([n for n in z.namelist() if re.match(r'xl/worksheets/sheet\d+\.xml',n)],key=lambda n:int(re.findall(r'\d+',n)[0]))
for i,n in enumerate(fs):
    name=wb[i] if i<len(wb) else n
    if want and want not in name: continue
    print('=== ',name)
    x=z.read(n).decode('utf8')
    for r in re.findall(r'<row [^>]*>(.*?)</row>',x,re.S):
        o=[]
        for a,b in re.findall(r'<c ([^>]*?)(?:/>|>(.*?)</c>)',r,re.S):
            ref=re.search(r'r="([A-Z]+)(\d+)"',a)
            if rng and not (col2n(rng[0])<=col2n(ref.group(1))<=col2n(rng[1])): continue
            v=re.search(r'<v>([^<]*)</v>',b or ''); f=re.search(r'<f>([^<]*)</f>',b or '')
            if not v: continue
            v=v.group(1)
            if 't="s"' in a: v=ss[int(v)]
            else:
                try: v=str(round(float(v),2))
                except: pass
            if v.strip() and v.strip()!='Ö': o.append(ref.group(1)+ref.group(2)+'='+v.strip()[:70]+(' {'+html.unescape(f.group(1))[:60]+'}' if f else ''))
        if o: print(' | '.join(o))
