"""Grand Prix winner probabilities from Aug 22 priors, new comments on Aug 24
and Toto Wolff's statement on Mercedes components. Penalty probabilities
and effects are judgements, varied below to preserve uncertainty.
"""
import numpy as np
from itertools import product
names=['Antonelli','Russell','Leclerc','Hamilton','Norris','Piastri','Verstappen','field']
def model(gp,prior,pace,ka,gr,boost):
    # Probabilities for no penalty, ten positions, or back of grid.
    p=np.zeros(8)
    for k,g in product(range(3),repeat=2):
        for recovery in ([1.,.23,.09],[1.,.35,.17],[1.,.49,.25]):
            per=np.array(prior)*np.array(pace)
            pen=np.array([recovery[k],recovery[g]])
            per[:2]*=pen**boost
            p+=per/per.sum()*ka[k]*gr[g]/3
    assert abs(p.sum()-1)<1e-8
    print(gp, dict(zip(names,np.round(p,4))))
# Norris and Antonelli on relative pace. Ferrari planning home upgrades.
# High-speed cornering is a McLaren advantage, slow cornering Mercedes.
model('Monza',[.316,.186,.146,.126,.081,.039,.084,.022],
      [.965,.981,1.083,1.126,1.33,1.03,.91,1],[.055,.33,.615],[.90,.055,.045],.92)
model('Madrid',[.28,.162,.133,.127,.127,.069,.081,.021],
      [1.01,.976,1.,1.053,1.39,1.057,.939,1],[.992,.006,.002],[.915,.04,.045],1.22)
model('Baku',[.269,.164,.162,.116,.099,.06,.101,.029],
      [1.075,1.038,1.006,1.061,1.155,.978,.95,1],[.986,.01,.004],[.744,.133,.123],.98)
