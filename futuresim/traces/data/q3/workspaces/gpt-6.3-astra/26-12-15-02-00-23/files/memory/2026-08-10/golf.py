"""DraftKings outright prices Aug 10 from Golf.com, 69 players. Compare two margin adjustments."""
import numpy as np
odds=np.array([445,970,1950,1950,2000,2100,2150,2350,2600,3000,3100,3300,3300,3800,3900,4000,4000,4100,4200,4800,4900,5200,5300,5500,5500,5600,5600,6000,6600,6700,6700,6900,6900,7000,7000,7000,7400,7400,7800,8200,8200,8200,9000,9000,9400,9800,10500,11000,11000,11000,11500,12000,13000,13000,15000,15000,16000,16500,16500,20000,20000,22000,22000,24000,24000,30000,32000,35000,55000])
p=100/(100+odds)
lo,hi=1,2
for i in range(50):
    power=(lo+hi)/2
    if sum(p**power)>1:lo=power
    else:hi=power
print('raw total',sum(p),'exponent',power)
for label,values in [('multiplicative',p/p.sum()),('power',p**power)]:
    print(label,values[:8].round(4))
