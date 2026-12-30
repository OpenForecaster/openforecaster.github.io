"""Women's AFCON final. Aug 14 Bets.co.za, CAF, AP, BBC, beIN.
Prior relative ratings from Aug 11. Defenses, suspensions, and fatigue are estimates.
"""
import numpy as np
rng=np.random.default_rng(20260815)
n=250000
def matchup(delta=0,penalty=.59):
    # Cameroon 1574 prior, add back 10 for earlier doubts, 14 for 120-min draw vs host, subtract 8 for fatigue.
    # Malawi 1585 prior, 3-1 vs Algeria including red card advantage then 10v10. -18 for missing Kadzere.
    cam=1574+10+14-8+delta
    maw=1585+16-18
    diff=rng.normal(cam-maw,90,n)
    # Low event rate since Cameroon defends deep, Malawi in higher scoring games.
    a,b=1.09*np.exp(diff/480),1.09*np.exp(-diff/480)
    score=rng.poisson(a)-rng.poisson(b)
    et=score+np.where(score==0,rng.poisson(a*.29)-rng.poisson(b*.29),0)
    win=(et>0)|((et==0)&(rng.random(n)<penalty))
    print('Cameroon rating diff',cam-maw,'90 min win/draw/loss',np.round([(score>0).mean(),(score==0).mean(),(score<0).mean()],4),'shootout rate',(et==0).mean(),'win',round(win.mean(),4))
# AFP and match previews Aug 15, Kadzere scored two and Bihina saved four penalties.
for d in (-25,-10,0,5,10,20):matchup(d)
matchup(0,.5)
