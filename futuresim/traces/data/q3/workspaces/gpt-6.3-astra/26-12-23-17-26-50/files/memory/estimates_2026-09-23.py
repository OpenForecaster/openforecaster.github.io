"""Sensitivity checks, September 23. Model inputs are judgments, event data in daily notes."""
from pathlib import Path
import numpy as np
from math import exp,factorial
rng=np.random.default_rng(20260923)
n=250000
# 230. Winning scorer depends on the losing score. Conditional on the
# final result, sample goal time from the order statistic of Portugal goals.
# Prior already had Rodon out. Now Jesus explicitly confirms Ronaldo starts.
# Wilson, Broadhead, and Darlow out. Felix projected starter, Ramos on bench.
for a,b,off in [(2.4,.69,.716),(2.49,.62,.795),(2.58,.565,.865)]:
 goals=rng.poisson(a,n);allowed=rng.poisson(b,n)
 wins=goals>allowed
 time=rng.beta(allowed[wins]+1,goals[wins]-allowed[wins])**.905
 on=((time<np.clip(rng.normal(off,.10,len(time)),.35,1))&(rng.random(len(time))<.988)).mean()
 # In order Ronaldo, Fernandes, Neto, Felix, Ramos. Vary on-pitch status.
 shares=on*np.array([.38,.149,.09,.115,.008])+(1-on)*np.array([.0,.172,.070,.062,.28])
 print('Portugal win draw, scorer chances',round(wins.mean(),4),round((goals==allowed).mean(),4),(wins.mean()*shares).round(4))
# 233. Boonson PB 9.94, season 9.99, Tada won trials in 10.17.
# Reuters flags Xie. Not all Japanese/Chinese starters have been verified.
s=[]
for thailand,sd in [(10.079,.089),(10.05,.081),(10.027,.073)]:
 t=rng.normal([thailand,10.155,10.176,10.175,10.182,10.203,10.21,10.226,10.23,10.263],sd,(n,10))
 t+=rng.exponential(.16,t.shape)*(rng.random(t.shape)<.055)
 eligible=rng.random(t.shape)<[.984,.96,.78,.85,.66,.23,.9,.88,.92,.99]
 t[~eligible]+=10
 s.append(np.bincount(t.argmin(1),minlength=10)/n)
print('Boonson Tada Xie Nishioka Deng Yanagita field',np.array(s).round(3),np.average(s,weights=[.28,.5,.22],axis=0).round(4))
# 235 and 240. Small adjustments for Spain losing Porro, and question
# mark over Dunne with Lawal still absent. Apply relative to last forecast.
def wd(x,y):
 def pmf(r):return np.array([exp(-r)*r**i/factorial(i) for i in range(19)])
 scores=np.outer(pmf(x),pmf(y))
 return np.array([np.tril(scores,-1).sum(),np.triu(scores,1).sum(),np.trace(scores)])
for s in [.5,1,1.5]:
 print('Spain England draw',s,([.455,.285,.26]+wd(1.565-.012*s,1.167+.019*s)-wd(1.565,1.167)).round(4))
 print('Israel Ireland draw',s,([.380,.357,.263]+wd(1.391+.023*s,1.34-.008*s)-wd(1.391,1.34)).round(4))
# 238. RBB withdrawal confirmed in reporting but formal briefing pending.
# Allow possible transfers from Berlin, and a slight boost to Rhine-Ruhr
# following report that both leading evaluations are strong.
for adj in [1.0,1.12,1.28]:
 x=np.array([.702,.252*adj,.0035])
 print('Munich Rhine-Ruhr Berlin',adj,(x/x.sum()).round(4))
# 243. Chotrani faces seed 9 instead of a typical 13-16, Abhay vs unseeded.
# Use the same draws for the other quarters and approximate no impact for seeds
# outside the matches we know. Reassign 9 to Chotrani in the bracket.
code=Path(__file__).with_name('estimates_2026-09-22.py').read_text()
code=code[code.index('def squash'):code.index('y=[squash')]
code=code.replace('def squash(power,defense,n','def squash(power,defense,known,n').replace(' q=[duel',''' if known:
  col=np.argmax(b==8,axis=1)
  b[x,col]=a[:,3]
  a[:,3]=8
  rankless=np.argsort(rng.random((n,3)),axis=1)+13
  a[:,:3]=rankless
 q=[duel''')
# keep original permutation of 13th to 16th placed survivors
code=code.replace('  rankless=np.argsort(rng.random((n,3)),axis=1)+13\n  a[:,:3]=rankless','')
exec(code)
def squash_model(flag):
 global rng
 rng=np.random.default_rng(20260923)
 return np.mean([squash(p,d,flag) for p,d in [(1.05,0.),(1.42,.05),(1.72,.10)]],axis=0)
d=squash_model(True)-squash_model(False)
print('squash change Ng Singh Zaman Chotrani Irfan',d[:5].round(4),([.368,.259,.146,.081,.04]+.8*d[:5]).round(4))
# 246. PTI says Nadeem season best just 81.49. Allow for a return to form
# as well as a wider range of throws than if fully fit. Equipment issues
# for Pathirage remain a potential cost. Try different recovery scenarios.
j=Path(__file__).with_name('javelin_2026-08-29.py').read_text().split("if __name__")[0]
j=j.replace('85.10','nadeem').replace('2.49','2.85')
ns={}
exec(j,ns)
ns['rng']=np.random.default_rng(20260923)
for ability in [81.6,83.0,84.8]:
 ns['nadeem']=ability
 p=np.average([ns['meet'](False,shift,110000)[1] for shift in [.55,-.35,-1.25]],axis=0,weights=[.55,.35,.10])
 q=p.copy();q[0]=0
 print('Pathirage Yadav Nadeem Singh + field',ability,(.97*p+.03*q/q.sum()).round(4))
# 248. Ocon publicly confirms free agency and talks. No specific Aston link.
for rel in [1.15,1.5,2]:
 p=np.array([.851,.063*rel,.029,.021,.012,.024])
 print('Alonso Ocon Perez Tsunoda Drugovich rest',rel,(p/p.sum()).round(4))
# 251. Group phase complete. China meets Thailand followed by winner
# of Korea v Vietnam. QF Sep 26, SF Sep 30 (listed date), final Oct 3.
# Put substantial weight on the listed date implying semifinal elimination.
for k,v,l in [(.74,.53,.70),(.815,.475,.762),(.875,.425,.805)]:
 korea=k*l/(k*l+(1-k)*v)
 print('SK conditional on SF exit',round(korea,3))
 for semi in [.78,.86,.93]:
  print('SK Vietnam Thailand remaining',np.array([semi*korea,semi*(1-korea),.80*(1-semi),.2*(1-semi)]).round(4))
