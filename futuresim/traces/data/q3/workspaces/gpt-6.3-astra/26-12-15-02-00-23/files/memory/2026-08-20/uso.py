"""US Open men's injury scenarios. Probabilities of availability and playing strengths
are judgments, not injury probabilities reported by the players or their physicians.
"""
import numpy as np
from itertools import product
# Relative title weights if in the field. Adjustment versus a healthy summer.
# Sinner, Alcaraz, Zverev, Shelton, Djokovic, Fritz, rest of field.
w=np.array([.465,.27,.09,.062,.036,.047,.172])
# Training in Monte Carlo but knee issue unresolved. Confirmed plans for Alcaraz.
# Vary the chance of absence, playing impaired, and playing close to healthy.
for sj,ca in [([.13,.37,.50],[.012,.47,.518]),([.27,.36,.37],[.03,.56,.41]),([.41,.33,.26],[.07,.64,.29])]:
 out=np.zeros(7)
 for i,j in product(range(3),repeat=2):
    v=w.copy()
    v[0]*=[0,.58,1][i]
    v[1]*=[0,.36,.83][j]
    out+=sj[i]*ca[j]*v/v.sum()
 print(sj,ca,out.round(3))
