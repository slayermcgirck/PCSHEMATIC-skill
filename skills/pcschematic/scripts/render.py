#!/usr/bin/env python3
"""render.py file.PRO PAGE... [--mec]  -> pgN.png in the current folder (rough preview, needs Pillow)"""
import sys,re
from PIL import Image,ImageDraw,ImageFont
mec='--mec' in sys.argv;args=[a for a in sys.argv[1:] if a!='--mec']
L=open(args[0],encoding='utf-8-sig').read().splitlines()
tok=lambda l:re.findall(r"'[^']*'|\"[^\"]*\"|\S+",l)
key=lambda t:t.strip("'").split('\\')[-1].upper()
def block(i):
    pts=[];i+=1
    while not L[i].startswith('.end'):
        t=L[i].split()
        if t and t[0]=='.Point': pts.append((int(t[2]),int(t[3]),int(t[5])))
        i+=1
    return pts,i
lib={};pages={};cur=None;i=0
while i<len(L):
    l=L[i];t=tok(l)
    if l.startswith('.PCsCADSymbol'):
        s=lib[key(t[1])]={'poly':[],'arc':[]};i+=1
        while i<len(L) and not L[i].startswith('.end'):
            if L[i].startswith('.polyline'): p,i=block(i);s['poly'].append(p)
            elif L[i].startswith('.arc'): s['arc'].append(tok(L[i]))
            i+=1
    elif l.startswith('.PageNo'): cur=pages[t[1]]={'poly':[],'com':[],'text':[]}
    elif cur is not None and l.startswith('.polyline'): p,i=block(i);cur['poly'].append(p)
    elif cur is not None and l.startswith('.Text '): cur['text'].append(t)
    elif cur is not None and l.startswith('.com '):
        c={'file':key(t[1]),'f':int(t[2]),'x':int(t[3]),'y':int(t[4]),'t':[]};cur['com'].append(c);i+=1
        while not L[i].startswith('.end'):
            u=tok(L[i])
            if u and u[0] in('.Name','.Typ','.PinName'): c['t'].append(u)
            i+=1
    i+=1
x0,y0,x1,y1,sc=(440000,230000,1010000,975000,500) if mec else (30000,40000,395000,275000,125)
F=ImageFont.load_default(size=20)
for no in args[1:]:
    p=pages[no];im=Image.new('RGB',((x1-x0)//sc,(y1-y0)//sc),'white');d=ImageDraw.Draw(im)
    P=lambda x,y:((x-x0)/sc,(y1-y)/sc)
    nodes={}
    for pl in p['poly']:
        if len(pl)>1: d.line([P(a[0],a[1]) for a in pl],fill='black')
        for a in pl:
            if a[2]: nodes.setdefault(a[2],[]).append(a)
    for v in nodes.values():
        if len(v)>=3: x,y=P(*v[0][:2]);d.ellipse([x-3,y-3,x+3,y+3],fill='black')
    for c in p['com']:
        s=lib.get(c['file']);m=-1 if c['f']&128 else 1
        if s:
            for pl in s['poly']: d.line([P(c['x']+m*a[0],c['y']+a[1]) for a in pl],fill='black')
            for a in s['arc']:
                X,Y=P(c['x']+m*int(a[2]),c['y']+int(a[3]));R=int(a[7])/sc;a0,a1=int(a[8])/10,int(a[9])/10
                if m<0: a0,a1=180-a1,180-a0
                d.arc([X-R,Y-R,X+R,Y+R],-a1,-a0,fill='black')
        else: x,y=P(c['x'],c['y']);d.rectangle([x-4,y-4,x+4,y+4],outline='red')   # symbol definition missing
        for u in c['t']:
            txt=u[1].strip('\'"')
            if txt: d.text(P(int(u[2]),int(u[3])),txt,fill='black',font=F,anchor='ls')
    for u in p['text']: d.text(P(int(u[2]),int(u[3])),u[1].strip("'"),fill='black',font=F,anchor='ls')
    im.save(f'pg{no}.png');print(f'pg{no}.png')
