"""Use sprint pace and full qualifying prices to model the GP, allowing for changed
setup and rain. Share only part of the team form signal with later races. Include a
small weather premium for Verstappen, partially correct Antonelli's SQ1 damage.
"""
import numpy as np
rng=np.random.default_rng(20260821)
names=['Antonelli','Russell','Leclerc','Hamilton','Verstappen','Norris','Piastri','field']
prior=np.array([.270,.107,.119,.142,.115,.163,.061,.023])
# Racing Post fastest qualifier odds (not the sprint winner).
q=1/np.array([2.75,1+10/3,8,11,21,4,8,100])
q/=q.sum()
print('Qualifying',q.round(3))
# Approximate deficits from front in seconds. FP1 times count less than SQ3.
def project(wet):
    n=120000
    pace=np.array([.050,.010,.048,.207,.28,.009,.092,.62])
    race=-.16*np.log(prior/prior.max())
    latent=pace+rng.normal(0,.098,(n,len(pace)))
    grid=(latent+rng.normal(0,.136 if not wet else .211,latent.shape)).argsort(axis=1).argsort(axis=1)
    merit=.46*latent+.54*race
    if wet:merit[:,4]-=.135
    x=(.054 if wet else .138)*grid+merit+rng.normal(0,.292 if wet else .189,latent.shape)
    x+=1.2*(rng.random(x.shape)<(.133 if wet else .095))
    wins=np.bincount(x.argmin(axis=1),minlength=len(pace))/n
    print('Wet',wet,'pole wins',round(np.mean(grid[np.arange(n),x.argmin(axis=1)]==0),3),wins.round(3))
    return wins
mix=.68*project(False)+.32*project(True)
post=.40*mix+.37*q+.23*prior
print('Sunday',dict(zip(names,post.round(4))))
for track,w,p in [('Italian',.13,[.320,.165,.146,.140,.098,.072,.036,.023]),
                  ('Spanish',.17,[.286,.139,.134,.147,.10,.109,.063,.022]),
                  ('Azerbaijan',.1,[.272,.148,.162,.127,.116,.089,.056,.03])]:
    # Regress circuit and practice effects on other tracks.
    ratio=(post/prior).clip(.62,1.66)
    tilt=np.array(p)*ratio**w
    print(track,dict(zip(names,(tilt/tilt.sum()).round(3))))
