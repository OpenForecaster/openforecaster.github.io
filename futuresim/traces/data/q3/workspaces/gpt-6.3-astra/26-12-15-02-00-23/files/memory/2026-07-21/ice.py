"""Sensitivity of July's chance of beating June under two definitions of the series.
The arrest-specific figures cover 11 days in July and differ from total bookings.
Assumed mean daily pace and publication probabilities are scenarios only.
"""
import numpy as np
rng=np.random.default_rng(721)
n=240000
for series,june,july in [('ICE only',1319*30,1474*11),('ICE and CBP',43138,1593*11)]:
    print(series,'pace needed for remaining 20 days',(june-july)/20)
    for retention in (.87,.95,1.0):
        difference=july + rng.normal(july/11*retention,175,n)*20 + rng.normal(0,760,n)-june
        win=np.mean(difference>0)
        print(retention,'given data',round(win,3), 'if July completeness 0.8, 0.88, 0.96', (win*np.array([.80,.88,.96])).round(3))
