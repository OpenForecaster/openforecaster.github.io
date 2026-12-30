"""Model uncertainty in the Florida District 7 primary and California District 14 special.
Inputs from Ellis Insight, Washington Examiner, The Downballot, prior fundraising and June election.
Assumptions on survey bias, late breaks and vote transfers are subjective.
"""
import numpy as np
rng=np.random.default_rng(20260817)
n=250000
# Older FL polls left 41% undecided. Prior weighted projection already models late breaks.
# New Capitol Strategic Partners topline 44 to 27, 10% others, 19% undecided. Ignore prompted result.
old=rng.normal(.055,.135,n)
recent=rng.dirichlet(np.array([.44,.27,.1,.19])*400,n)
late=rng.dirichlet([7.4,8.0,3.0],n)
base=recent[:,0]-recent[:,1]+(late[:,0]-late[:,1])*recent[:,3]
for wt,bias in [(.55,.055),(.72,.035),(.85,.01)]:
    # Bias in favor of Elijah allowed if poll overrepresents supporters or ignores named alternatives.
    corr=rng.normal(0,.067,n)
    margin=(1-wt)*old+wt*(base-bias+rng.normal(0,.069,n))+corr
    print('Elijah survey weight',wt,'average margin',round(margin.mean(),4),'win',round((margin>0).mean(),4))
# California. Primary 42.8 v 16.8. Vary conversion of voters who backed other candidates.
for gains,ads in [(.30,.03),(.35,.023),(.4,.014)]:
    baseline=rng.dirichlet(480*np.array([.428,.168,.404]),n)
    transfers=rng.beta(gains*18,(1-gains)*18,n)
    after=baseline[:,0]+baseline[:,2]*transfers-rng.normal(ads,.026,n)
    turnout=np.exp(rng.normal(0,.115,n))
    print('Wahab share of transferred votes',gains,'estimated vote',round(after.mean(),4),'win',round(np.mean(after*turnout>1-after),4))
