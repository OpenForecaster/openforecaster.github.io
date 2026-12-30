"""FL-7 primary. Scenario-weighted undecided allocation after Victory Insights (Aug 4-6)
and St Pete Polls. Reweight for Elijah fundraising and local endorsements as of Aug 13. Effective poll size reflects correlated errors.
"""
import numpy as np
rng=np.random.default_rng(20260813)
# St Pete residual allotted to both minor candidates. Victory Insights had them at ~5 and ~3.
A=np.array([.295,.14,.08,.075,.41])
B=np.array([.28,.22,.049,.033,.418])
n=180000
for weight in [.35,.58,.8]:
    shares=rng.dirichlet(((1-weight)*A+weight*B)*260,n)
    agg=0
    for mass,mix,swing in [(.275,[.36,.40,.13,.11],.017),(.46,[.29,.49,.12,.10],.022),(.265,[.22,.58,.11,.09],.03)]:
        u=rng.dirichlet(18*np.array(mix),n)
        vote=shares[:,:4]+shares[:,4:]*u
        late=rng.normal(swing,.032,n)
        vote[:,0]-=late
        vote[:,1]+=late
        p=np.bincount(vote.argmax(axis=1),minlength=4)/n
        print('Weight on Victory',weight,'mix',mix,'mean',vote.mean(axis=0).round(3),'win',p.round(3))
        agg=agg+mass*p
    print('weighted outcome',agg.round(3))
