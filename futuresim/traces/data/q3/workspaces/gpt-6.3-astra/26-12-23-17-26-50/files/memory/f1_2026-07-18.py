"""Spa points simulation after qualifying. Before Sunday Antonelli leads
179-154-147-108, wins countback vs Russell. Russell has seven points on
Hamilton and wins countback if they tie. Leclerc cannot move up to P2.
Sky grid after penalties: ANT VER RUS LEC HAM PIA LIN BOR LAW GAS.
"""
import numpy as np
rng=np.random.default_rng(20260718)
n=180000
# Driver order in simulation: Antonelli Russell Hamilton Leclerc Verstappen
# Hadjar Norris Piastri plus 6 midfield cars. Saturday prices referenced
# in source 41. Apply grid shifts for Piastri and Ferrari, pole margin for
# Antonelli, with Norris and Hadjar at P13/22. Dry race forecast.
pts=np.array([25,18,15,12,10,8,6,4,2,1,0,0,0,0])
base=np.array([.493,.158,.074,.081,.156,.001,.012,.022,.001,.0005,.0005,.0003,.0003,.0002])
base/=base.sum()
p2=[]
for scale,dnf,ferrari in [(1.2,.09,1),(1.2,.09,1.35),(1.2,.09,.75),(1.26,.135,1),(1.15,.06,1)]:
 team=rng.normal(0,.39,(n,len(pts)//2)).repeat(2,axis=1)
 driver=rng.normal(0,.32,team.shape)
 strength=base.copy()
 strength[2:4]*=ferrari
 perf=scale*np.log(strength)+team+driver+rng.gumbel(0,1,team.shape)
 perf[rng.random(perf.shape)<dnf]-=14
 rank=(-perf).argsort(axis=1).argsort(axis=1)
 table=pts[rank[:,:4]]+np.array([179,154,147,108])
 assert np.all(table[:,0]>=table[:,1:].max(axis=1)) and np.all(table[:,1]>table[:,3])
 russell=(table[:,1]>=table[:,2]).mean()
 print('DNF',dnf,'Ferrari multiplier',ferrari,'Win',np.round((rank[:,:8]==0).mean(axis=0),3))
 print('P2 Russell',round(russell,4),'Hamilton',round(1-russell,4),'Tie',round((table[:,1]==table[:,2]).mean(),4))
 p2.append(russell)
print('Mixture',np.average(p2,weights=[.46,.17,.13,.14,.1]))
