"""Monza post-qualifying odds via Motorsports Wire. BetMGM as of 17:51 ET.
Compare two margin corrections. Partly incorporate the pole sitter's upside,
Leclerc and Hamilton second row after Piastri penalty. Mercedes strongest on
long runs. Verstappen starts ahead of Piastri and Norris, all +1600."""
import numpy as np
def norm(a):return a/sum(a)
drivers=['Russell','Leclerc','Hamilton','Gasly','Verstappen','Piastri','Norris','Antonelli','remaining']
implied=np.array([118/218,1/5,1/7.5,1/11,1/17,1/17,1/17,1/21,.022])
power=1.
while sum(implied**power)>1:power+=.0001
print('proportional',norm(implied).round(3),'power',norm(implied**power).round(3))
independent=np.array([.50,.172,.105,.093,.052,.03,.021,.022,.005])
after=.42*norm(implied)+.36*norm(implied**power)+.22*norm(independent)
print('Monza',dict(zip(drivers,after.round(4))))
# Moderate cross-circuit read-across. Russell engine penalty more likely in Baku.
dr=['Antonelli','Russell','Leclerc','Hamilton','Norris','Piastri','Verstappen','remaining']
for name,prior,fac in [('Madrid',[.2695,.1597,.1188,.1183,.1808,.0643,.0692,.0194],[1.027,1.036,.984,.971,.949,1.041,.991,1.07]),
                       ('Baku',[.2908,.087,.163,.1226,.1523,.06,.0951,.0292],[1.028,.914,.99,.973,.927,1.031,1.022,1.083])]:
    print(name,dict(zip(dr,norm(np.multiply(prior,fac)).round(4))))
