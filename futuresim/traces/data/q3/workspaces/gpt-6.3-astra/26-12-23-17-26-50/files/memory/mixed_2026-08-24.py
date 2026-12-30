"""US Open mixed, top quarter. Tuesday schedule #156, first-round odds
#156b #1 and #156q #1-2, Tiafoe treatment article 807. Most weight on
normalized prices with some shrinkage toward Aug 23 probabilities for
volatile short sets. Estimate conditional on a completed loss Tuesday.
"""
import numpy as np
def devig(x,y):return y/(x+y)
opener=.75*devig(1.55,2.25)+.25*.561
eala=.77*devig(1.15,5.0)+.23*.573
print('Djokovic and Sabalenka win R16',opener,'Eala and FAA win R16',eala)
# Unknown pair chemistry and abbreviated sets. Range of estimated QF odds.
names=['Fernandez and Tiafoe','Eala and Auger-Aliassime','Svitolina and Monfils']
for q_e,q_m in [(.42,.21),(.48,.26),(.54,.31)]:
 p=np.array([(1-opener),opener*eala*q_e,opener*(1-eala)*q_m])
 print('Tue loss',round(sum(p),4),'conditional, allowing for replacements')
 print(dict(zip(names,(p/p.sum()*[.981,.99,.99]).round(4))))
