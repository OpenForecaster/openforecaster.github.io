"""Straight knockout probabilities for Wimbledon with one half's QFs complete.
QF prices from date-capped SI, DraftKings, Bleacher Nation, Racing Post. Semifinal
and final estimates from grass form, pre-quarterfinal lines and matchup history."""
import numpy as np
def draw(players,semi,quarter,lowersemi,final,first=None):
 # In the upper half both semifinalists are known. In the lower half
 # 2 vs 3 and 4 vs 5 are quarterfinals, with four possible semifinals.
 left=np.array([semi,1-semi]); x,y=quarter
 a=np.array([x,1-x]); b=np.array([y,1-y])
 rhs=np.array(lowersemi)
 right=np.r_[a*(rhs@b),b*((1-rhs.T)@a)]
 p=np.array(final)
 winner=np.r_[left*(p@right),right*((1-p.T)@left)]
 assert np.isclose(winner.sum(),1)
 def pr(arr):print(dict(zip(players,arr.round(4))))
 print('P(final)'); pr(np.r_[left,right])
 print('P(title)'); pr(winner)
 if first is not None:
  print('P(first finalist)');pr(np.r_[first*left,(1-first)*right])
# Sinner healthy vs Struff. Djokovic injured calf and played 5h15. Allow for
# recovery in two rest days. Scheduling estimate still provisional.
draw(['Sinner','Djokovic','Fritz','Zverev','Cobolli','Fery'],.851,(.533,.702),
 [[.707,.825],[.692,.815]],[[.784,.817,.902,.956],[.568,.583,.735,.851]],.717)
# Muchova 9 straight on grass, Gauff leads H2H 6-1 on other courts. No post-QF
# semifinal two-way prices yet. Kostyuk slightly ahead of Noskova on this surface.
draw(['Muchova','Gauff','Kostyuk','Paolini','Noskova','Mertens'],.522,(.696,.595),
 [[.544,.667],[.409,.52]],[[.503,.645,.551,.671],[.449,.582,.501,.617]])
