"""Minste eksempel: start/stopp med holdekontakt på side 7, bygget fra din egen mal.
Kjør: python3 scripts/example.py min_mal.PRO
Malen må ha rails og disse symbolene på side 7: nødstopp, trykknapp NC/NO, NO-kontakt -Q1, spole."""
import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pcs import *
P=Project(sys.argv[1]);p=Page()
for c in P.comps(7):
    if 'INSPOINT' in c[0] or 'SGSIGNAL' in c[0]: p.place(c,*xy(c))
def two(sym,y,name,pins):
    d=p.place(P.find(7,sym),90000,y,name,pins)
    q=sorted(d.values(),key=lambda v:-v[1]);return q[0],q[-1]
s0=p.place(P.find(7,'PCS-S00258-015.SYM'),95000,220000)
stop=two('PCS-S00254-002.SYM',185000,'-S1',['1','2'])
start=two('PCS-S00254.SYM',145000,'-S1',['3','4'])
hold=p.place(P.find(7,'PCS-S00227.SYM','-Q1'),115000,145000,'-Q1',['13','14'])
coil=two('PCS-S00305.SYM',95000,'-Q1',['A1','A2'])
p.rail(260000,[90000]);p.rail(60000,[90000])
p.wire((90000,260000),s0['21']);p.wire(s0['22'],stop[0])
NB,NA=165000,125000
p.wire(stop[1],(90000,NB),start[0]);p.wire((90000,NB),(115000,NB),hold['13'])
p.wire(start[1],(90000,NA),coil[0]);p.wire(hold['14'],(115000,NA),(90000,NA))
p.wire(coil[1],(90000,60000))
P.write(7,p.coms,p.graphics());P.save('example.PRO');print('example.PRO skrevet')
