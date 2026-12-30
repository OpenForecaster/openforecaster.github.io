"""FanDuel via CBS Sports August 12. Scheffler, McIlroy, Schauffele, Fleetwood, Young, Burns, Morikawa, Matsuyama."""
import numpy as np
odds=np.array([480,1300,1800,2000,2200,2200,2500,2500,2700,2700,2700,3000,3300,3300,3300,3500,4000,4500,4500,4500,4500,4500,5000,5000,5000,5500,6000,6000,6000,6500,6500,6500,6500,6500,7000,7000,8000,8000,8000,8000,8000,10000,10000,10000,10000,10000,10000,10000,10000,10000,10000,12500,12500,12500,12500,12500,12500,12500,15000,17500,17500,17500,17500,17500,22500,25000,35000,50000,75000])
p=100/(100+odds)
lo,hi=1,2
for i in range(50):
    power=(lo+hi)/2
    if sum(p**power)>1:lo=power
    else:hi=power
print('raw total',sum(p),'exponent',power)
for label,values in [('multiplicative',p/p.sum()),('power',p**power)]:
    print(label,values[:8].round(4))
