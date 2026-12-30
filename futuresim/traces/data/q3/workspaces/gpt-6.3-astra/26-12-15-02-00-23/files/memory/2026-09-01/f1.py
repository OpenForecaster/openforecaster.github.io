"""Monza. Combine results across betting books with updated pace assumptions and grid penalties. BBC quotes Wolff confirming full penalty for Antonelli, with Baku the most likely round for Russell per BBC. Vary that chance as the date is still uncertain. Prices via GPFans and RG, Sep 1."""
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
    return p

# Decimal prices: bet365, BetRivers and LetsBetMD plus assumed remaining field prices.
price=np.array([[11,3.25,8,8,2.5,17,15,28],[11,3.25,7,7,2.65,15,15,29],[13,3.2,10,8.5,2.65,19,17,32]])
odds=1/price
mkt=(odds/odds.sum(axis=1,keepdims=True)).mean(axis=0)
prior=model('Monza',[.316,.186,.146,.126,.081,.039,.084,.022],
      [.965,.981,1.083,1.126,1.33,1.03,.91,1],[.005,.015,.98],[.98,.012,.008],.92)
monza=.816*mkt+.184*prior
for label,x in [('Market',mkt),('Monza',monza)]:print(label,dict(zip(names,x.round(4))))
for baku_pen in [.48,.67,.85]:
    madrid=model('Madrid',[.28,.162,.133,.127,.127,.069,.081,.021],
      [1.,1.054,.94,.98,1.65,1.08,.939,1],[.992,.006,.002],[.961,.019,.02],1.22)
    baku=model('Baku',[.269,.164,.162,.116,.099,.06,.101,.029],
      [1.035,1.105,.972,1.021,1.64,1.066,.95,1],[.986,.01,.004],[1-baku_pen,.25*baku_pen,.75*baku_pen],.98)
    if baku_pen==.67:print('Madrid',dict(zip(names,madrid.round(4))))
    print('Baku',baku_pen,dict(zip(names,baku.round(4))))
