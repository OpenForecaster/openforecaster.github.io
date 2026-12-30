"""Simulate uncertainty in outstanding CA14 ballots and Berlin polling.
The shifts, polling standard deviations and scenario weights are subjective.
"""
import numpy as np
rng=np.random.default_rng(20260819)
n=180000
# CA14. Alameda election night early mail and latest partial unofficial.
initial=np.array([32149,30457])
current=np.array([33399,32043])
margin=current[0]-current[1]
print('CA14 early, second batch, current Wahab shares',*[round((x/x.sum())[0],4) for x in (initial,current-initial,current)])
print('Wahab share needed',[(size,round((size-margin)/2/size,4)) for size in (28000,40000,54000)])
# Republican appeal by late pro-Hernandez PAC and late progressive ballots both possible.
# Treat the second, relatively small batch separately. Its precise composition isn't established.
late=rng.triangular(24000,40000,57000,n).astype(int)
similar=rng.beta(1.6,17,n)
small=rng.normal((current-initial)[0]/sum(current-initial),.031,n)
total=0
for shift,wt in [(-.033,.28),(0,.37),(.026,.35)]:
    mail=rng.normal(initial[0]/initial.sum()+shift,.031,n)
    share=small*similar+mail*(1-similar)
    win=np.mean(2*rng.binomial(late,share)+margin>late)
    total+=win*wt
    print('CA shift',shift,'win',round(win,4))
print('CA14 mixture',round(total,4))
# Berlin INSA Aug 14, Civey through Aug 3 and July polls from notes.
parties=['CDU','Die Linke','AfD','Greens','SPD']
polls=np.array([[20,19,17,16,15],[19,21,18,17,12],[20,22,16,17,12],[18,18,19,16,13]])
mu=np.average(polls,axis=0,weights=[.49,.33,.13,.05])
print('Berlin weighted mean',mu)
for sd in [1.85,2.4,2.85]:
    x=rng.normal(mu,sd,(n,5))
    print(sd,dict(zip(parties,(np.bincount(x.argmax(axis=1))/n).round(4))))

# Allow for the late CDU recovery and a nominal SPD trend beyond the latest poll.
for drift in [[0,0,0,0,0],[.45,-.1,-.15,0,.4],[.9,-.35,-.3,0,.5]]:
    x=rng.normal(mu+drift,[2.65,2.75,2.4,2.55,2.55],(n,5))
    print(drift,dict(zip(parties,(np.bincount(x.argmax(axis=1))/n).round(4))))
