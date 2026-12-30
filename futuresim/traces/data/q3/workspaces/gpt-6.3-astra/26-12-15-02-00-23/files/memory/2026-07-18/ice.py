"""Sensitivity of monthly arrest lead to an uncertain second-half pace and public reporting lag.
Figures as quoted in the July 17 Independent. Assume June data usually available given the leak.
"""
import numpy as np
rng=np.random.default_rng(718)
n=300000
june=rng.normal(1319*30,430,n)
current=rng.normal(1433*12,275,n)
print("Daily arrests needed for July to overtake June",round((1319*30-1433*12)/19))
for pace in [1250,1360,1433]:
    later=np.maximum(0,rng.normal(pace,180,n))*19 + rng.normal(0,780,n)
    wins=np.mean(current+later>june)
    print("Future mean",pace,"July ahead if published",round(wins,3))
    for pub in [.75,.88,.95]:
        print("July report probability",pub,"July",round(pub*wins,3),"June",round((1-pub*wins)*.91,3),"January",round((1-pub*wins)*.09,3))
