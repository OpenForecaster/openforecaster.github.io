"""Model uncertainty over fees (in GBP millions), completion and bonus
conventions for the largest completed move to a Premier League side.
Rumoured bids are inputs to possible outcomes. The probabilities of a move
reflect both the news and the listed Aug 27 dates of the destination questions.
"""
import numpy as np
rng=np.random.default_rng(20260826)
n=250000
def estimate(pc,pb,report):
    gross=rng.random(n)<report
    enzo=rng.random(n)<pc
    barcola=rng.random(n)<pb
    # BBC and Guardian say Chelsea want 120, Schira says City eye 111.
    # Hold the 120 reference in most scenarios but allow a higher offer or a compromise.
    e=rng.normal(rng.choice([113,120,125],n,p=[.24,.56,.20]),2.2,n)
    e=(e-(~gross)*rng.uniform(1,12,n))*enzo
    # Plateau above 110, Bailey says 120 could work, Athletic wider spread.
    b=rng.normal(rng.choice([112,118,123],n,p=[.29,.43,.28]),3.55,n)
    b=(b-(~gross)*rng.uniform(2,14,n))*barcola
    # Alvarez prefers Spain, Arsenal forwards could form part of exchange.
    j=(rng.normal(122,14,n)-(~gross)*rng.uniform(6,16,n))*(rng.random(n)<.132)
    r=rng.normal(117,.53,n)
    a=rng.normal(116,.5,n)
    pr=np.bincount(np.argmax([r,e,b,a,j],axis=0),minlength=5)/n
    print(pc,pb,report,pr.round(4))
    return pr
print('P Enzo moves, P Barcola moves, P includes bonuses. Top fee Rogers, Fernandez, Barcola, Anderson, Alvarez')
p=.25*estimate(.58,.8,.49)+.50*estimate(.84,.94,.65)+.25*estimate(.97,.98,.79)
print('mean',p.round(4))
print('with 20% prior',(.8*p+.2*np.array([.306,.255,.366,.027,.038])).round(4))
