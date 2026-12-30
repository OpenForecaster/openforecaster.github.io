"""Estimate July 17 leader from the latest closes. Use --date YYYY-MM-DD --caps NVDA GOOGL AAPL in $T."""
import argparse
from datetime import date
import numpy as np
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--date',type=date.fromisoformat,required=True)
parser.add_argument('--caps',nargs=3,type=float,required=True)
args=parser.parse_args()
assert date(2026,7,10)<=args.date<=date(2026,7,17)
sessions=int(np.busday_count(args.date,date(2026,7,17))) # no scheduled closures this week
print('Trading sessions remaining',sessions)
rng=np.random.default_rng(702)
f=np.array(args.caps)
corr=np.array([[1,.5,.44],[.5,1,.48],[.44,.48,1]])
v=np.array([.029,.026,.021])
m=rng.multivariate_normal(np.zeros(3),corr*v[None,:]*v[:,None]*sessions,300000)
print('NVDA GOOGL AAPL estimates in trillions',f)
for x in [.75,.88,1,1.15,1.30,1.5]:
 print(x,np.bincount((np.log(f)+x*m).argmax(1),minlength=3)/len(m))
