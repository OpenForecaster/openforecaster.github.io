import numpy as np
rng=np.random.default_rng(702)
f=np.array([4.930,4.302,4.660])  # July 13 close, MacDailyNews, corroborated by TradingKey
corr=np.array([[1,.5,.44],[.5,1,.48],[.44,.48,1]])
v=np.array([.029,.026,.021])
m=rng.multivariate_normal(np.zeros(3),corr*v[None,:]*v[:,None]*4,300000)
print('NVDA GOOGL AAPL estimates in trillions',f)
for x in [.75,.88,1,1.15]: print(x,np.bincount((np.log(f)+x*m).argmax(1))/len(m))
