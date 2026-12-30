"""US Open men's injury scenarios. Probabilities of availability and playing strengths
are judgments, not injury probabilities reported by the players or their physicians.
"""
import numpy as np
from itertools import product
# Relative title weights if in the field. Adjustment versus a healthy summer.
# Sinner, Alcaraz, Zverev, Shelton, Djokovic, Fritz, rest of field.
w=np.array([.465,.259,.10,.060,.04,.038,.16])
for sj,ca in [([.13,.34,.53],[.15,.51,.34]),([.22,.39,.39],[.21,.53,.26]),([.30,.47,.23],[.30,.55,.15])]:
 out=np.zeros(7)
 for i,j in product(range(3),repeat=2):
    v=w.copy()
    v[0]*=[0,.58,1][i]
    v[1]*=[0,.35,.78][j]
    out+=sj[i]*ca[j]*v/v.sum()
 print(sj,ca,out.round(3))
