import numpy as np
rng=np.random.default_rng(702)
print('SK hynix current gross proceeds at spot in USD billion',17.79*2425000/1525.6/1000)
for vol in [.05,.065,.08]:
 n=rng.normal(0,vol*4**.5,300000)
 print('SK hynix daily volatility',vol,'P(>25) among IPOs with 3, 5 or 7% discount',[(17.79*2425000/1525.6/1000*np.exp(n)*(1-disc)>25).mean().round(4) for disc in [.03,.05,.07]])
