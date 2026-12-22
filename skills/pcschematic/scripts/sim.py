#!/usr/bin/env python3
"""Logic check of a contactor control circuit (page 7).
sim.py file.PRO "" "S1start" "" "T1" "S1stop"
Each argument is one step: what is pressed/active. S1start/S1stop = NO/NC side of S1, S0 = e-stop,
S3/S4 = limit switch actuated, QF3 = overload tripped, T1 = timer has elapsed.
Prints what is energised after each step; reports SHORT or oscillation."""
import re,sys
T=re.compile(r"'[^']*'|\"[^\"]*\"|\S+")
L=open(sys.argv[1],encoding='utf-8-sig').read().splitlines()
a=next(i for i,l in enumerate(L) if l.startswith('.PageNo 7 '));b=next(i for i,l in enumerate(L) if l.startswith('.PageNo 8 '))
par={}
def fd(x):
    par.setdefault(x,x)
    while par[x]!=x: x=par[x]
    return x
comps=[];rail={};i=a
while i<b:
    l=L[i]
    if l.startswith('.polyline 128'):
        pts=[];i+=1
        while L[i]!='.end': pts.append(L[i].split()[-1]);i+=1
        for p in pts[1:]: par[fd(p)]=fd(pts[0])
    elif l.startswith('.com '):
        name=None;pins=[];nodes=[];i+=1
        while L[i]!='.end':
            u=T.findall(L[i])
            if u:
                if u[0]=='.Name': name=u[1]
                if u[0]=='.PinName': pins.append(u[1])
                if u[0]=='.con': nodes.append(u[6])
            i+=1
        if 'SGSIGNAL' in l: rail[name]=nodes[0]
        else: comps.append((name,dict(zip(pins,nodes))))
    i+=1
plus=rail.get('+24V',rail.get('L1'));zero=rail.get('0V',rail.get('N'))
NC=[('95','96'),('21','22'),('1','2'),('61','62'),('15','16')];NO=[('13','14'),('3','4'),('53','54'),('97','98'),('15','18'),('23','24')]
on=set();elapsed=False
for step in sys.argv[2:]:
    press=step.split();elapsed=elapsed or 'T1' in press
    for it in range(20):
        edges=[]
        for n,p in comps:
            k=n[1:]
            for pair in NC+NO:
                if not set(pair)<=set(p): continue
                no=pair in NO
                if k=='S0': act='S0' in press
                elif k in('S1','S2'): act=k+('start' if no else 'stop') in press
                elif k in('S3','S4') or k.startswith('QF'): act=k in press
                elif k=='T1': act=elapsed
                else: act=n in on
                if act==no: edges.append((fd(p[pair[0]]),fd(p[pair[1]])))
        def reach(s):
            seen={fd(s)};ch=True
            while ch:
                ch=False
                for x,y in edges:
                    if (x in seen)!=(y in seen): seen|={x,y};ch=True
            return seen
        l=reach(plus);z=reach(zero)
        if l&z: sys.exit(f'SHORT at step "{step}"')
        new={n for n,p in comps for q,r in (('A1','A2'),('X1','X2')) if q in p and fd(p[q]) in l and fd(p[r]) in z}
        if new==on: break
        on=new
        if '-T1' not in on: elapsed=False
    else: sys.exit(f'OSCILLATES at step "{step}"')
    print(f'{step or "(nothing)":20} -> {" ".join(sorted(x[1:] for x in on))}')
