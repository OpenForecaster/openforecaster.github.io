"""Combine independent form estimates with prices after removing the
bookmakers' margin. The four semifinal pairings are now fixed, but no
results for the women's night session had appeared yet at the cutoff."""
import numpy as np
def implied(fav,dog):
    x=fav/(fav+100)
    y=100/(dog+100)
    return x/(x+y)
def norm(x):return np.array(x)/sum(x)
def title(a,b,fin):
    s=np.outer([a,1-a],[b,1-b])
    f=np.array(fin)
    odds=np.r_[(s*f).sum(1),(s*(1.-f)).sum(0)]
    assert abs(sum(odds)-1.)<1e-8
    return odds
# BetMGM, SportsLine, Winners and Whiners. Prices probably correlated.
s_odds=np.mean([implied(300,240),implied(325,253),implied(311,243)])
z_odds=np.mean([implied(487,358),implied(450,390)])
# H2H, tournament form and fatigue give more competitive estimates.
s=.78*s_odds+.22*.591
z=.81*z_odds+.19*.705
print('Zverev Shelton market',z_odds,s_odds, 'blended',z,s)
# VSiN quotes even money Zverev outright, providing another reference.
p=title(z,s,[[.561,.712],[.337,.448]])
print('Zverev Khachanov Shelton Tiafoe',p.round(4))
sab=.4*implied(178,170)+.4*.64+.2*.644
ryb=.3*(1-implied(108,100))+.32*.52+.18*(1-implied(146,119))+.2*.55
print('Sabalenka Rybakina semi',sab,ryb)
p=title(sab,ryb,[[.533,.538],[.411,.465]])
# Kalshi outright prices add up to 104%. Normalize for a mutually exclusive market.
print('Sabalenka Pegula Rybakina Gauff',(.59*p+.41*norm([38,14,26,26])).round(4))
