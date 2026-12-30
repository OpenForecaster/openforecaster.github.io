"""172. Both transfers are resolved, but their final fees are still uncertain.
Morgan Rogers at £117m per Al Jazeera Sport July 22 #555. Liverpool package
£106m plus £17m add-ons per Al Jazeera Sport Aug 29 #398. Enzo target c.£130m per Mirror vs TyC €140m or about £120m.
Sensitivity to inclusion of add-ons. Al Jazeera #347 reports Enzo target of £120m.
Elliot Anderson July 2 #564 first reported up to £116m, subsequently
quoted at £116m on July 22 #555 and August 22 #291. August 30 #346
now calls Barcola second most expensive ever, suggests counting add-ons.
Aug 31 #658 states approximately £120m for Barcola. Allow both £120m and £123m.
AS via query 172 reports near €140m (~£120m) for Enzo. Still conflicting news.
Prices in GBP millions. Model ties as a split between the joint leaders.
"""
import numpy as np
rng=np.random.default_rng(20260831)
names=['Morgan Rogers','Bradley Barcola','Enzo Fernández']
n=250000
def sample(full_b,full_e):
 # Reporting conventions correlated, add-ons on Barcola unusually large.
 shared=rng.random(n)
 b=np.where(shared<full_b,rng.choice([120.,123.],n,p=[.49,.51]),106.)
 gross=rng.choice([110,115,118,120,122,125,130,135,140],size=n,p=[.014,.046,.09,.531,.076,.124,.092,.019,.008])
 extra=np.where(rng.random(n)<.38,0.,rng.choice([5,10,15,20],size=n,p=[.22,.42,.27,.09]))
 enzo=np.where(.5>rng.random(n),shared,rng.random(n))
 e=gross-(enzo>=full_e)*extra
 fees=np.stack((np.full(n,117.),b,e))
 wins=fees==fees.max(axis=0)
 return (wins/wins.sum(axis=0)).mean(axis=1)
if __name__=='__main__':
 scenarios=[(.72,.63),(.915,.85),(.99,.97)]
 out=np.array([sample(p,t) for p,t in scenarios])
 print(names,out.round(3),np.average(out,weights=[.2,.6,.2],axis=0).round(3))
