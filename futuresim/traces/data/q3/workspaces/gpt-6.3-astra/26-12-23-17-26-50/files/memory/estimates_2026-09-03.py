"""Sensitivity checks for September 3. Weights below are subjective."""
import numpy as np
from math import exp, factorial
# 177. La Liga forecast team rates adjusted for Abde and Lo Celso absences.
# Cucho projected to start in four reports, still allow Parrott to start instead.
madrid, betis = 2.19, 1.10
first=(1-exp(-madrid-betis))/(madrid+betis)
print('team scores first',round(madrid*first,3),round(betis*first,3))
for start in (.67,.83,.94):
 print('Cucho',start,round((.341*start+.015*(1-start))*first,3))
# 186. Set aside replacement share from Aug 30 model. Only Baker and Cook
# in squad as possible extra quicks. Allow for rotation in a dead rubber.
for baker in (.32,.48,.64):
 print('Baker/Cook conditional split of replacement wins',(.092*np.array([baker,1-baker])).round(3))
# 230. Loss of regular central defender Rodon. Change in Portugal victory
# probability under scenarios for added goals per game, and implied lift
# to the match winner shares assuming no personnel change for Portugal.
def outcome(xg,away=.71):
 goals=np.arange(20)
 def pmf(x):return np.array([exp(-x)*x**int(k)/factorial(int(k)) for k in goals])
 scores=np.outer(pmf(xg),pmf(away))
 return np.array([np.tril(scores,-1).sum(),np.trace(scores),np.triu(scores,1).sum()])
baseline=outcome(2.31)
for change in (.00,.09,.16):
 new=outcome(2.31+change)
 print('Rodon',change,'WDL',new.round(3),'Ronaldo',round(.269*new[0]/baseline[0],3),'draw',round(.175*new[1]/baseline[1],3))
# 249. The king appoints a PM from the party finishing first. PAM recruiting
# RNI officeholders, but finance minister comments leave PM nomination unclear.
for pam,istiqlal,rni,pjd in [(.49,.222,.166,.094),(.44,.235,.194,.104)]:
 print('Lekjaa, El Mansouri, Baraka, Chouki, Benkirane')
 print(np.round([pam*.615,pam*.335,istiqlal*.867,rni*.861,pjd*.896],3))
