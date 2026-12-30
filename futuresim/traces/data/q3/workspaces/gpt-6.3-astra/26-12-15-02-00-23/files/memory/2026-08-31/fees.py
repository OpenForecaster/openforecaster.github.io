"""Enzo and Barcola have market-confirmed destinations. Al Jazeera Sport
used £123m earlier and now 'about £120m' for Barcola. Allow full amount,
rounded or an initial fee. Give Burgos, TN and echo reports of a higher
Enzo package correlated weight, not three separate observations."""
import numpy as np
rng=np.random.default_rng(20260831)
n=300000
def trial(full,rounding,extra):
    package=rng.random(n)<full
    barcola=np.where(package,np.where(rng.random(n)<rounding,120.,123.),106.)
    barcola+=rng.normal(0,.52,n)
    # Packages centered near £118m, £120m, £126m, £136m respectively.
    cls=rng.choice(4,n,p=[.115,.885-extra,.51*extra,.49*extra])
    enzo=rng.normal(np.array([117.6,120.4,126,136])[cls],np.array([1.38,1.45,2.65,2.54])[cls],n)
    enzo=np.where(package,enzo,rng.normal(np.array([110,115,119,120])[cls],3.1,n))
    # If both packages are reported as £120m, reporting order is uncertain.
    enzo=np.where(np.rint(enzo)==np.rint(barcola),barcola+rng.uniform(-.45,.55,n),enzo)
    rogers=rng.normal(117,.46,n)
    anderson=rng.normal(116,.46,n)
    alvarez=(rng.random(n)<.023)*rng.normal(120,11,n)
    v=np.bincount(np.argmax([enzo,barcola,rogers,anderson,alvarez],axis=0),minlength=5)/n
    print('Fernandez, Barcola, Rogers, Anderson, Alvarez',v.round(3))
    return v
p=.25*trial(.82,.43,.27)+.5*trial(.915,.66,.48)+.25*trial(.98,.83,.68)
print('Mix',p.round(4))
