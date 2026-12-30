"""Friday news. Price-based match estimates and sensitivity to practice times."""
import numpy as np
from pathlib import Path
import math
past=Path(__file__).parent.parent
b=(past/'2026-09-10/tennis.py').read_text()
exec(b[b.index('def implied'):b.index('def title')])
# Collapse repeated quotes within a book, then average the two and the best-price pair.
fd=np.mean([implied(146,122),implied(134,114)])
dk=np.mean([implied(145,119),implied(127,127)])
win=np.average([fd,dk,implied(137,120)],weights=[.40,.40,.20])
# Semifinal effort, Sabalenka in straight sets, Rybakina in three.
print('Sabalenka',fd,dk,win,round(.78*win+.22*(.533+.019),4))
# Zverev won a fourth straight match without dropping a set. Tight tiebreaks,
# no match score yet on Shelton vs Tiafoe. Allow for uncertainty over fatigue.
print('Zverev',np.average([.544,.575,.620],weights=[.29,.50,.21]))
b=(past/'2026-09-06/sport.py').read_text()
exec(b[b.index('def soccer'):b.index('for label,prior')])
# Penalize Villa slightly for midfield absences and Tuesday travel. Use the
# 2.25 quote to constrain the home estimate, allowing 3 to 7 percent overround.
prior=np.array([.441,.284,.275])
p=prior+soccer(1.386,1.14)-soccer(1.45,1.12)
pr=(1/2.25)*np.mean([1/1.03,1/1.05,1/1.07])
q=np.r_[pr,p[1:]/p[1:].sum()*(1-pr)]
print('Villa Forest draw',p,pr,(.5*p+.5*q).round(4))
# Madrid. Apply modest evidence ratios, varying practice reliability. Both
# Mercedes drivers led sessions. Ferraris were both within about 0.1s of P1
# in FP2 and McLaren had limited running. Allow for uncertain tyre wear.
b=(past/'2026-09-09/sports.py').read_text()
exec(b[b.index('names='):b.index("print('Madrid")])
factor=np.array([1.30,1.24,.511,1.58,1.456,.73,.886,1.6])
runs=[norm(final*factor**t) for t in [.36,1.,1.47]]
print('Madrid',dict(zip(names,np.average(runs,axis=0,weights=[.225,.55,.225]).round(4))))
