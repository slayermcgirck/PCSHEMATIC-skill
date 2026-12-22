"""Build/modify PCSCHEMATIC .PRO files (text, UTF-8 BOM, CRLF). Coordinates are 1/1000 mm.
Components are cloned from a template project, or instantiated from a .SYM definition."""
import re
T=re.compile(r"'[^']*'|\"[^\"]*\"|\S+")
ATTR=('.Name','.Typ','.Art','.Func','.SingleRef','.SignalRef','.MultiRef','.PinName','.PinFunc','.PinLab','.PinDes')

def base(tok): return tok.strip("'").split('\\')[-1].upper()
def xy(c): u=T.findall(c[0]); return int(u[3]),int(u[4])
def nameof(c):
    for l in c:
        u=T.findall(l)
        if u and u[0]=='.Name': return u[1]
def setattr_(c,key,val):
    """set .Typ/.Art/.Name of a component and drop database links that point to the old article"""
    out=[]
    for l in c:
        if l.startswith(('.portal','.AppData')) and key in('.Typ','.Art'): continue
        if l.startswith(key+' '): v=T.findall(l);v[1]=val;l=' '.join(v)
        out.append(l)
    return out
def symdef(path):
    L=open(path,encoding='utf-8-sig',errors='replace').read().replace('\r','').split('\n')
    while L and not L[-1]: L.pop()
    return L

class Project:
    def __init__(s,path): s.L=open(path,encoding='utf-8-sig',newline='').read().split('\r\n')
    def save(s,path): open(path,'w',encoding='utf-8-sig',newline='').write('\r\n'.join(s.L))
    def _span(s,no):
        a=next(i for i,l in enumerate(s.L) if l.startswith(f'.PageNo {no} '))
        b=next((i for i in range(a+1,len(s.L)) if s.L[i].startswith('.PageNo ')),len(s.L))
        return a,b
    def split(s,no):
        """head, graphics, pagehead, components, trailer"""
        a,b=s._span(no);sec=s.L[a:b]
        ph=next(i for i,l in enumerate(sec) if l.startswith('.Pagehead'))
        first=next((i for i,l in enumerate(sec) if l.startswith(('.polyline','.Text','.arc'))),ph)
        pe=next(i for i in range(ph,len(sec)) if sec[i]=='.end')
        coms=[];i=last=pe+1
        while i<len(sec):
            if sec[i].startswith('.com '):
                j=sec.index('.end',i);coms.append(sec[i:j+1]);i=last=j+1
            else: i+=1
        return sec[:first],sec[first:ph],sec[ph:pe+1],coms,sec[last:]
    def comps(s,no): return s.split(no)[3]
    def find(s,no,sym,name=None):
        for c in s.comps(no):
            if base(T.findall(c[0])[1])==sym.upper() and (name is None or nameof(c)==name): return c
        raise KeyError((no,sym,name))
    def write(s,no,coms=None,graphics=None):
        """replace components and/or graphics of a page (None keeps what is there)"""
        a,b=s._span(no);head,mid,ph,old,tail=s.split(no)
        new=head+(mid if graphics is None else graphics+[''])+ph+['']
        for c in (old if coms is None else coms): new+=c+['']
        s.L[a:b]=new+tail
    def add_symbol(s,d):
        key=base(T.findall(d[0])[1])
        if any(l.startswith('.PCsCADSymbol') and base(T.findall(l)[1])==key for l in s.L): return
        i=next(i for i,l in enumerate(s.L) if l.startswith('.PageNo '));s.L[i:i]=d+['']

class Page:
    def __init__(s): s.nodes={};s.wires=[];s.gfx=[];s.coms=[];s.txt=[]
    def node(s,p): return s.nodes.setdefault(p,len(s.nodes)+1)
    def place(s,tpl,x,y,name=None,pins=None):
        """clone component tpl to (x,y); returns {pinname:(x,y)}"""
        ox,oy=xy(tpl);dx,dy=x-ox,y-oy
        u=T.findall(tpl[0]);u[3],u[4]=str(x),str(y);out=[' '.join(u)];res={};pi=0;cur=None
        for l in tpl[1:]:
            v=T.findall(l);k=v[0] if v else ''
            if k=='.con':
                cur=(int(v[2])+dx,int(v[3])+dy);v[2],v[3]=map(str,cur);v[6]=str(s.node(cur));l=' '.join(v)
            elif k in ATTR:
                v[2]=str(int(v[2])+dx);v[3]=str(int(v[3])+dy)
                if k=='.Name' and name: v[1]=name
                if k=='.PinName':
                    if pins: v[1]=pins[pi]
                    res[v[1]]=cur;pi+=1
                if k in('.SingleRef','.MultiRef'): v[1]='""'
                l=' '.join(v)
            out.append(l)
        s.coms.append(out);return res
    def symbol(s,d,header_from,x,y,name,typ='""',art='""',pins=None):
        """instance of a .SYM definition d; header_from = any existing component (for the .com flags).
        Also call Project.add_symbol(d). Returns {pinname:(x,y)}"""
        sym=T.findall(d[0])[1]
        u=T.findall(header_from[0]);u[1]=sym if sym.startswith("'") or ' ' not in sym else f"'{sym}'"
        u[2]='0';u[3],u[4]=str(x),str(y);out=[' '.join(u)];res={};pi=0;cur=None;seen=set()
        for l in d[1:]:
            v=T.findall(l);k=v[0] if v else ''
            if k not in ATTR+('.con','.SymbRef'): continue
            if k in('.Name','.Typ','.Art','.Func','.SymbRef','.SingleRef'):
                if k in seen: continue
                seen.add(k)
            if k=='.con':
                cur=(int(v[2])+x,int(v[3])+y);v[2],v[3]=map(str,cur);v[6]=str(s.node(cur))
            elif k!='.SymbRef':
                v[2]=str(int(v[2])+x);v[3]=str(int(v[3])+y)
                if k=='.Name': v[1]=name
                if k=='.Typ': v[1]=typ
                if k=='.Art': v[1]=art
                if k=='.PinName':
                    if pins and pi<len(pins): v[1]=pins[pi]
                    res.setdefault(v[1],cur);pi+=1
            out.append(' '.join(v))
        s.coms.append(out+['.end']);return res
    def wire(s,*pts):
        """orthogonal wire through the points. A junction is only made at an end point, so split
        a rail into points at every tap."""
        for a,b in zip(pts,pts[1:]):
            if a!=b: s.node(a);s.node(b);s.wires.append((a,b))
    def rail(s,y,taps,left=40000,right=380000):
        s.wire(*[(x,y) for x in [left]+sorted(set(taps))+[right]])
    def line(s,*pts): s.gfx.append(pts)
    def box(s,x0,y0,x1,y1): s.line((x0,y0),(x1,y0),(x1,y1),(x0,y1),(x0,y0))
    def text(s,t,x,y,h=25): s.txt.append(f".Text '{t}' {x} {y} 0 0 0 {h} 0 8 0 0 0 2 0 0 0 5 0 0 0 0")
    def graphics(s):
        o=[]
        for a,b in s.wires:
            o+=['.polyline 128 0 0 0 1 0 0 250 0 0 0 0 0 0 0 0 20',
                f'.Point 1048576 {a[0]} {a[1]} 0 {s.nodes[a]}',f'.Point 0 {b[0]} {b[1]} 0 {s.nodes[b]}','.end']
        for g in s.gfx:
            o+=['.polyline 0 0 0 0 1 0 0 250 0 0 0 0 0 0 0 0 20']
            o+=[f'.Point {1048576 if i==0 else 0} {p[0]} {p[1]} 0 0' for i,p in enumerate(g)]+['.end']
        return o+s.txt
