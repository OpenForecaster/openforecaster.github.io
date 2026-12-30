"""Update after England 6-4 France. Model regulation scores, extra time and
Messi goals/assists jointly. No shootout penalties. Sports Illustrated and
Bleacher Report put Mbappé at 10 goals and 4 assists, with both Messi and
Mbappé on four assists. BBC has Messi ahead if goals alone tie.
"""
from pathlib import Path
from scipy.optimize import least_squares,brentq
from scipy.stats import poisson
import runpy,numpy as np
bracket=runpy.run_path(str(Path(__file__).with_name('worldcup_2026-07-18.py')))
assert set(bracket['known'])==set(range(73,104))
assert bracket['known'][103]=='England'
# FanDuel and DraftKings Spain, regulation tie and Argentina odds, plus over 2.5
def norm(a):
 a=1/np.array(a)
 return a/a.sum()
reg=(norm([2.30,2.95,3.60])+norm([2.25,3,3.55]))/2
over=(norm([2.30,1+1/1.60])[0]+.41)*.5
s,a=np.indices((17,17))
def score(x):
 p=poisson.pmf(s,x[0])*poisson.pmf(a,x[1])*np.where(s==a,x[2],1)
 return p/p.sum()
def objective(x):
 p=score(x)
 return np.array([p[s>a].sum()-reg[0],p[s==a].sum()-reg[1],p[s+a>2].sum()-over])
x=least_squares(objective,[1.3,1,1.1]).x
assert abs(objective(x)).max()<1e-6
p=score(x)
print('Goals and draw multiplier',x, 'Spain/draw/Argentina at 90',reg, 'O2.5',over)
# Goals are credited exclusively to Messi or another scorer. An assist
# for Messi requires a different scorer. Argentine goals in extra time only
# on a regulation draw. Ignore the very small chance of a scoreless scorer
# from the chasing pack overtaking with six or more goals.
goals90=p.sum(axis=0)
for score_prob in [.32,.36,.4]:
 share=brentq(lambda z: 1-((1-z)**np.arange(17)@goals90)-score_prob,0,1)
 counts=goals90-p.diagonal()
 et=np.convolve(p.diagonal(),poisson.pmf(np.arange(12),x[1]*.288))
 counts=np.pad(counts,(0,len(et)-len(counts)))+et
 assert abs(counts.sum()-1)<1e-8
 from scipy.stats import binom
 k=np.arange(len(counts))
 three=counts@binom.sf(2,k,share)
 two=counts@binom.pmf(2,k,share)
 # Among non-Messi goals, allow a 40% assist share for the playmaker.
 plus=counts@(binom.pmf(2,k,share)*(1-.6**np.maximum(k-2,0)))
 # Small chance of alternate assist attribution or winning on minutes.
 alternative=.13
 messi=three+plus+(two-plus)*alternative
 print('Anytime',score_prob,'Messi scoring share',round(share,4),'3+',round(three,4),'two alone sufficient',round(two+three,4),'needs 2+assist or 3',round(plus+three,4),'mixture',round(messi,4))
