import numpy as np
rng=np.random.default_rng(702)
f=np.array([4.94*.9934*1.0403,4.44450815*.9861*.9916*.9952,4.60*1.0088*.9972])
corr=np.array([[1,.5,.44],[.5,1,.48],[.44,.48,1]])
v=np.array([.029,.026,.021])
m=rng.multivariate_normal(np.zeros(3),corr*v[None,:]*v[:,None]*5,300000)
print('NVDA GOOGL AAPL estimates in trillions',f)
for x in [.75,.88,1,1.15]: print(x,np.bincount((np.log(f)+x*m).argmax(1))/len(m))
