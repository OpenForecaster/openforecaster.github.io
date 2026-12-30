"""NBC, ABC Australia and SwimSwam through Aug 13 heats. Walsh 52.57 PB and Douglass 51.01 relay, 100 free scratched. Time priors in seconds.
Heat and final performances share a meet-level random component. Only two
Americans qualify for A final. Final probability includes risk of scratching.
"""
import numpy as np
rng=np.random.default_rng(20260813)
n=250000
def sprint(start):
    swimmers=['Walsh','Douglass','Manuel','Huske','Curzan','Harris','remaining field']
    mean=np.array([23.707,23.681,24.062,24.102,24.155,24.036,24.21])
    sd=np.array([.163,.165,.173,.173,.179,.168,.17])
    atmeet=rng.normal(size=(n,len(mean)))*.57*sd
    heat=mean+atmeet+[.14,.14,.08,.08,.075,.15,.12]+rng.normal(size=atmeet.shape)*.93*sd
    heat+=1000*(rng.random(heat.shape)>[.99,start,.85,.77,.71,.985,1])
    eligible=(heat<900)
    eligible[:,:5]&=np.argsort(np.argsort(heat[:,:5],axis=1),axis=1)<2
    final=mean+atmeet+rng.normal(size=atmeet.shape)*.82*sd+1000*~eligible
    print('Douglass entry',start,'make A final',eligible.mean(axis=0).round(3))
    print(dict(zip(swimmers,(np.bincount(final.argmin(axis=1),minlength=len(mean))/n).round(4))))
def distance(gap):
    # Ledecky 488.57 vs Pallister 491.12 season best. Worlds gap .36 last year.
    # Pallister tapered to peak at this meet per coach and swimmer, not Glasgow.
    names=['Ledecky','Pallister','Fairweather','remaining field']
    times=rng.normal([487.8,487.8+gap,497,498.4],[2.3,2.48,4.0,3.98],(n,4))
    times+=1000*(rng.random(times.shape)>[.995,.986,.96,1])
    print('Ledecky advantage',gap,dict(zip(names,(np.bincount(times.argmin(axis=1),minlength=len(names))/n).round(4))))
for p in [.75,.864,.963]:sprint(p)
for gap in [-.15,.59,1.37]:distance(gap)
