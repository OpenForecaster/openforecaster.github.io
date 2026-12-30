"""Sep 26 estimates. Scenario weights and relative strengths are judgments.
The listed resolution dates are useful but can be approximate."""
import numpy as np,math
from pathlib import Path
past=Path(__file__).parent.parent
def norm(p):
    p=np.asarray(p)
    return p/p.sum()
def avg(x,w):
    return np.average(x,weights=w,axis=0)
# Squash. Game strength under three scenarios, with variation across matches.
# Watanabe matchup not as difficult for Singh per coach. Recent 4,4 loss
# to Sivasangari and draining SF. Men's earlier final matchup estimates
# nudged toward Abhay after a fourth straight three-game win.
def best5(p):
    return p**3*(1+3*(1-p)+6*(1-p)**2)
def series(p,w):
    s=avg([best5(x) for x in p],w)
    return np.array([s,1-s])
print('Sivasangari, Anahat',series([.582,.679,.744],[.227,.5,.273]).round(4))
print('Ng Eain Yow, Abhay',series([.441,.531,.605],[.251,.462,.287]).round(4))
# Badminton. HT #1985,2117, and other schedules on Sep 26, with a
# quarterfinal against No.4 Chen on Sep 27. Discount timing evidence
# rather than treating the resolution date as a guarantee of elimination.
chen=avg([.59,.715,.816],[.249,.493,.258])
stage=np.array([chen,(1-chen)*.783,(1-chen)*.217])
print('Sindhu QF SF F',stage.round(4),avg([stage,norm(stage*[1,.104,.052])],[.265,.735]).round(4))
# Ireland. Hours of squad discussion displaced scheduled training. No
# injury in Pristina and keeper Kelleher still available. Keep the impact
# small with some chance of rotation and squad response helping Ireland.
b=(past/'2026-09-06/sport.py').read_text()
exec(b[b.index('def soccer'):b.index('for label,prior')])
x=np.array([1.422,1.149])
d=avg([soccer(*(x+delta)) for delta in [[-.027,.033],[.04,-.048],[.114,-.142]]],[.239,.525,.236])-soccer(*x)
print('Israel Ireland draw', (np.array([.423,.309,.268])+d).round(4))
# Korea's place and opponent path corroborated in Korea Times. China vs
# Thailand scheduled today, no final score found. Allow a reporting lag.
prev=np.array([.865,.084,.018,.017,.015,.001])
p=avg([norm(prev*[1.02,r,1.,1.,1.,1.]) for r in [.031,.174,.67]],[.44,.39,.17])
print('South Korea Thailand Uzbekistan China win Japan DPRK',p.round(4))
# EFE's change of analyst view is informative but not a palace source.
# Use similar weights for the alternatives of an informed shift or
# speculation around the party coordinator. Midaoui an outside option.
p=avg([[.274,.655,.049,.013,.005,.004],[.493,.442,.038,.014,.006,.007],
       [.686,.266,.027,.009,.006,.006]],[.31,.455,.235])
print('Lekjaa El Mansouri Midaoui Bensaid Ouahbi rest',p.round(4))
# Consumer protection. State responses could concern autonomous agent
# safety, chat-related harms, or a more general claim. Alabama's demand
# already used safeguards language, and its probe is ongoing. The fresh
# news is about agent activity, not a confirmed court motion.
p=avg([[.708,.088,.050,.054,.013,.087],
       [.112,.604,.088,.033,.076,.087],
       [.197,.241,.15,.111,.084,.217]],[.557,.294,.149])
print('Alabama Florida NY TX MA rest',p.round(4))
