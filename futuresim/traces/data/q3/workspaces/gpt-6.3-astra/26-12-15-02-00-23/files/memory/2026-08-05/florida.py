"""St. Pete Polls reported on Aug 5. Treat 29.5-14 lead, 41 undecided, as noisy.
Unobserved votes split between minor candidates. Test propensity of undecideds
to favor leading opponent over incumbent plus an uncertain net late swing.
"""
import numpy as np
rng=np.random.default_rng(20260805)
for undecided_mix,shift in [([.32,.42,.13,.13],.025),([.26,.5,.12,.12],.028),([.22,.56,.11,.11],.03)]:
    support=rng.dirichlet(np.array([.295,.14,.08,.075,.41])*235,200000)
    undecided=rng.dirichlet(np.array(undecided_mix)*19,200000)
    vote=support[:,:4]+support[:,4:]*undecided
    swing=rng.normal(shift,.034,len(vote))
    vote[:,0]-=swing
    vote[:,1]+=swing
    print('Uncommitted scenario',undecided_mix,'shares',np.round(vote.mean(axis=0),3),'winning chance',np.round(np.bincount(vote.argmax(axis=1))/len(vote),3))
