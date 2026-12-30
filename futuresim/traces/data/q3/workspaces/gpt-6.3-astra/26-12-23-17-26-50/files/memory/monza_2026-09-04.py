"""Sept 4. 836 and 182 #1–5. Simulate qualifying and race for the most
competitive teams. Practice gaps approximated where missing, especially
Piastri, Hamilton, Red Bull. Mercedes near equal to Ferrari on long runs.
Allow wide strategy and setup uncertainty, especially on McLaren after tow
experiments. Antonelli start at the back. Vary traffic and safety-car costs.
"""
import numpy as np
rng=np.random.default_rng(20260904)
names=['Russell','Antonelli','Leclerc','Hamilton','Norris','Piastri','Verstappen','Lawson']
n=130000
# Soft performance priors from recent weeks, before grid position.
prior=np.array([.01,-.04,.105,.1,0,.177,.263,.43])
# FP2 Russell, Leclerc +.120, Kimi +.141 w traffic. Norris +.384.
fp=np.array([0,.075,.120,.395,.384,.46,.54,.67])
# Range from near even on normalized stints (Motorsport) to a .44s
# delta Mercedes-McLaren on same tyres (Autosport and The Race).
stint=np.array([.025,.01,.025,.11,.279,.35,.343,.332])
def sim(w,attrition=.105):
 shift=rng.normal(0,[.125,.133,.163,.163],(n,4)).repeat(2,axis=1)
 q=(1-w)*prior+w*fp+shift+rng.normal(0,.162,(n,8))
 q[:,1]+=10
 grid=np.argsort(np.argsort(q,axis=1),axis=1)
 grid[:,1]=21
 pace=(1-w)*prior+w*stint+shift+rng.normal(0,.212,(n,8))
 # Monza slipstreams ease passing, diminishing effective penalty beyond midfield.
 cost=rng.uniform(.064,.125,(n,1))*(.7+.3*(rng.random((n,1))>.32))
 running=pace+cost*(np.minimum(5,grid)+np.maximum(0,grid-5)*.212)+.042*(grid>0)
 # Alternative strategy and pit-window luck, and car running in clear air on hard tyres.
 recovery = rng.random(n)
 running[:,1]-=np.select([recovery<.09,recovery<.38],[.49,.22],.045)
 running[rng.random(running.shape)<attrition]+=15
 return .982*np.bincount(running.argmin(1),minlength=8)/n
if __name__=='__main__':
 model=np.array([sim(w) for w in [.35,.58,.78]])
 price=np.array([.248,.072,.127,.132,.293,.059,.034,.002])
 mix=.765*np.average(model,axis=0,weights=[.2,.56,.24])+.235*price
 for s,m,x in zip(names,model.T,mix):print(s,m.round(3),round(x,3))
