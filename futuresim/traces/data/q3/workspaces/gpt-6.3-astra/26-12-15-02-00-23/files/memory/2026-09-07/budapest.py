"""Final entries from Athletics Illustrated, HDsports, World Athletics preview.
Use three scenarios for performance noise, a separate chance of a bad day,
and actual eight-person cut format for the throws. Inputs for expected form
are estimates based on season and lifetime marks, DL Final and recent races."""
import numpy as np
rng=np.random.default_rng(20260907)
n=95000
ids=np.arange(n)
def report(names,runs):
    p=np.average(runs,axis=0,weights=[.23,.54,.23])
    print('top estimates',[(names[i],round(p[i],4)) for i in np.argsort(-p)[:8]])
    print('favorite sensitivity',[round(x[np.argmax(p)],3) for x in runs])
def throws(names,form,spread):
    # form is today's expected peak performance, not career best.
    # A bad attempt carries a chance of failing either cut.
    runs=[]
    for sd in [.86,1,1.22]:
        mu=np.array(form)
        day=rng.normal(size=(n,8,1))*sd*spread
        trials=mu[None,:,None]+day+rng.normal(size=(n,8,4))*sd*spread*1.25
        trials[rng.random(trials.shape)<.186]=-100
        trials[rng.random((n,8))<.019]=-200
        alive=np.ones((n,8),dtype=bool)
        for t,keep in [(2,6),(3,4)]:
            now=trials[:,:,:t].max(axis=2)
            now[~alive]=-999
            alive[ids[:,None],now.argsort(axis=1)[:,:8-keep]]=False
        final=trials.max(axis=2)
        final[~alive]=-999
        runs.append(np.bincount(final.argmax(axis=1),minlength=8)/n)
    report(names,runs)
throws(['Pathirage','Weber','Peters','Thompson','Wegner','Walcott','Yego','Nadeem'],
       [89.1,87.33,85.46,83.62,84.22,83.86,80.34,81.89],2.20)
throws(['Yan','Vilagos','Kitaguchi','Ruiz','Borge','Little','Moorby','Sietina'],
       [67.99,64.3,63.89,64.23,61.27,61.65,60.05,60.97],2.04)
# Two-round 200m, estimated typical times. Times anchored to recent marks,
# with Makanakaishe Charamba and Sinesipho Dambile ahead of Tebogo in Brussels.
names=['Bednarek','Dambile','Figueroa','Tebogo','De Grasse','Charamba','Hssine',
       'Hicklin','Levell','Ogando','Brown','Lindsey','Onwuzurike','Mumenthaler','Taylor','King']
mu=np.array([19.725,19.917,20.042,19.886,19.98,19.98,20.1,20.11,19.979,20.065,20.16,20.082,20.19,20.195,20.212,20.26])
runs=[]
for sigma in [.105,.134,.162]:
    day=mu+rng.normal(size=(n,16))*sigma*.68
    # Bednarek and Tebogo listed in the 100 as well. Allow fatigue and illness.
    day[:,[0,3]]+=(rng.random((n,2))<.146)*.135
    day[rng.random((n,16))<.027]+=2
    semi=day+rng.normal(size=(n,16))*sigma*.88
    # Approximate top eight over the two semis to avoid inferring lane allocations.
    final=day+rng.normal(size=(n,16))*sigma*.82
    final[ids[:,None],semi.argsort(axis=1)[:,8:]]=99.
    runs.append(np.bincount(final.argmin(axis=1),minlength=len(names))/n)
report(names,runs)
# No pacers in a championship. Mix a slower race favoring milers with a
# sustained fast pace favoring performances so far this year. Balew absent.
names=['Ingebrigtsen','Hocker','Yihune','Wolfe','Fisher','Ntakarutimana','Mehary',
       'Kemboi','Young','Blanks','Krop','Robinson']
def norm(x):return np.array(x)/sum(x)
report(names,[norm([.132,.078,.152,.073,.105,.104,.09,.078,.056,.067,.041,.039]),
              norm([.236,.221,.111,.087,.078,.053,.048,.036,.042,.038,.033,.031]),
              norm([.324,.286,.079,.084,.053,.029,.031,.023,.027,.02,.024,.021])])
