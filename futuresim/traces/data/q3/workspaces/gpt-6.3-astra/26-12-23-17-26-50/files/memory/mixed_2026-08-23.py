"""US Open mixed doubles, top quarter after the Sunday draw.
Sources 156 #1–3, 156b #1, local 223. Fernandez and Tiafoe are
first opponents. Both rounds are scheduled for the listed resolution date.
Condition on a completed defeat that day. Reserve the chance of a replacement
opponent, especially after Tiafoe's treatment in Cincinnati.
"""
import numpy as np
rng=np.random.default_rng(20260823)
names=['Fernandez and Tiafoe','Eala and Auger-Aliassime','Svitolina and Monfils']
# Short sets, no-ad, match tiebreak. Carry same team form across matches.
ratings=np.array([1857,1813,1800,1734],dtype=float)
r=ratings[:,None]+rng.normal(0,39,(4,100000))
# Reduced fitness scenario given treatment Sunday and very short turnaround.
r[1]-=rng.binomial(1,.32,r.shape[1])*36
def win(i,j):return 1/(1+10**((r[j]-r[i])/510))
eala=win(2,3)
opener=win(0,1)
p=np.array([(1-opener),opener*eala*win(2,0),opener*(1-eala)*win(3,0)]).mean(1)
print('Loss by Tue',p.sum(),'R16 win',opener.mean(),'Eala win',eala.mean())
for name,q in zip(names,p/p.sum()*[.946,.984,.976]): print(name,round(q,4))
