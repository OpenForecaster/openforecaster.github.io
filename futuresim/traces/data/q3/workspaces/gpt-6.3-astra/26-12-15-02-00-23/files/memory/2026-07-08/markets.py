import numpy as np
rng=np.random.default_rng(702)
f=np.array([4.94,4.44450815*.9861,4.60])
corr=np.array([[1,.5,.44],[.5,1,.48],[.44,.48,1]])
v=np.array([.029,.026,.021])
m=rng.multivariate_normal(np.zeros(3),corr*v[None,:]*v[:,None]*7,300000)
print('NVDA GOOGL AAPL estimates in trillions',f)
for x in [.75,.88,1,1.15]: print(x,np.bincount((np.log(f)+x*m).argmax(1))/len(m))
print('SK hynix current gross proceeds at spot in USD billion',17.79*2076000/1498.5/1000)
for vol in [.05,.065,.08]:
 n=rng.normal(0,vol,300000)
 for gap in [0,.015,.03]:
  print('SK hynix daily volatility',vol,'overnight adjustment',gap,'P(>25) among IPOs with 0, 2, 4 or 6% discount',[(17.79*2076000/1498.5/1000*np.exp(n+gap)*(1-disc)>25).mean().round(4) for disc in [0,.02,.04,.06]])
