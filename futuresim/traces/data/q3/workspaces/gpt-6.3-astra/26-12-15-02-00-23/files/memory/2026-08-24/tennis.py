"""Draw and early order confirmed on 24 August by TennisTemple and Tennis365.
Use mostly the time indicated by the listed resolution date, with 15% for later rounds.
Eala and Auger-Aliassime favored by WinComparator. The odds table is
ambiguous as to which team gets 1.15, so shrink the headline to the prior.
"""
import numpy as np
def draw(p,q,pe,ps):
    v=np.array([p,(1-p)*q*pe,(1-p)*(1-q)*ps])
    print('Raw',v.round(3),'cond.',(v/v.sum()).round(3))
    return .85*v/v.sum()+.15*v
mix=.26*draw(.35,.8,.452,.301)+.49*draw(.418,.709,.46,.337)+.25*draw(.49,.557,.472,.413)
print('Most likely eliminators',mix.round(4),mix.sum())
