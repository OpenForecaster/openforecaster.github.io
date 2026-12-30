"""Hard Rock full returned market. Power adjustment for overround and longshot bias."""
from pathlib import Path
import numpy as np,json
board=json.loads(Path(__file__).with_name('rocket.json').read_text())
names,odds=zip(*board)
p=100/(np.array(odds)+100)
a=1.
b=2.
for _ in range(40):
 m=(a+b)*.5
 if (p**m).sum()>1:a=m
 else:b=m
print(len(p),'listed players. Implied total',p.sum(),'power',a)
for s in (1,a,1.14):
 x=p**s
 print(round(s,3),dict(zip(names[:9],(x/x.sum())[:9].round(4).tolist())))
