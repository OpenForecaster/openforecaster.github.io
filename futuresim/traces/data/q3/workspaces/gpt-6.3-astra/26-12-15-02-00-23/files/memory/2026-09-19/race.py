"""Women's half marathon forecasts, September 19. Times are only relative
to the field. Top eight personal bests from WA preview and Athletics Illustrated.
Separate absence or fade risk from typical race-to-race variability.
The last few rows approximate the remaining competitive field."""
import numpy as np
rng=np.random.default_rng(20260919)
# Personal best minus one hour in seconds, form offset, probability of
# a big fade/illness, additional uncertainty in returning to the distance.
entries=[('Ngetich',184,-25,.095,17),('Rengeruk',212,19,.103,29),
         ('Gebreselama',261,-11,.061,10),('Zeray',312,-18,.074,14),
         ('Jerono',321,-13,.069,14),('Loleo',335,-15,.074,14),
         ('Kelati',364,-9,.072,16),('Lukan',403,-20,.076,17),
         ('Chebet',393,-14,.085,14),
         # Conservative estimates for remaining depth, not PB claims.
         ('Paternain',413,-21,.092,18),
         ('Grovdal',383,8,.112,23)]+[('depth',p,2,.084,15) for p in (368,386,400,419,425,441,447,459,469,482,490,510,530)]
names,pb,form,fade,extra=zip(*entries)
def race(pace,sd,ng,weather):
    n=93000
    size=n,len(entries)
    mean=(np.array(pb)-184)*pace+form
    mean[0]+=ng
    # More variable event at slower pack pace, offset slightly by finishing speed.
    perf=mean+rng.normal(0,np.hypot(sd,extra),size)+rng.exponential(.50*sd,size)
    if weather:perf[:,0]+=rng.normal(2,13,n)
    late=rng.random(size)<fade
    perf[late]+=rng.uniform(78,265,late.sum())
    pr=np.bincount(perf.argmin(axis=1),minlength=len(entries))/n
    print(pace,sd,'prob',pr[:7].round(4),'sum',round(sum(pr[:7]),4))
    return pr
# Strong PB favorite and a 9–0 record against the leading Ethiopian
# across recent distances. Vary pace, aptitude and half marathon fitness.
sims=[race(*row) for row in [(.75,38,-3,0),(.62,44,0,0),(.50,49,5,1),(.58,47,38,1)]]
p=np.average(sims,weights=[.23,.37,.25,.15],axis=0)
print('Copenhagen',dict(zip(names[:10],p[:10].round(4))))

# Allow small additional weight for dominance across other distances
# (world no. 1, 42-second cross-country win and 9–0 vs Gebreselama).
q=p.copy()
q[0]*=1.14
print('after extra form weight',dict(zip(names[:6],(q/sum(q))[:6].round(4))))
