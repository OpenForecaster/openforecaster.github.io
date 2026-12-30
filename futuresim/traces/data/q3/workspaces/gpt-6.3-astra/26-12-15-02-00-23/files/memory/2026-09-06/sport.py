"""Soft updates to race and match rates. Weight Ferrari and McLaren losses
lightly on different tracks, varying transferable pace from Monza. Russell
may still take a penalty in Baku. Keep different penalty priors for the two."""
import numpy as np,math
names=['Antonelli','Russell','Leclerc','Hamilton','Norris','Piastri','Verstappen','field']
def norm(a):return a/sum(a)
for name,prior in [('Madrid',[.2763,.1651,.1167,.1147,.1713,.0668,.0685,.0207]),
                   ('Baku',[.3017,.0802,.1628,.1204,.1425,.0624,.0981,.0319])]:
    scenarios=[]
    for f in [.37,1,1.47]:
        factors=np.array([1.23,1.144,.938,.878,.96,.948,1.044,.94])
        if name=='Baku':factors[1]*=1.08
        scenarios.append(norm(prior*factors**f))
    print(name,dict(zip(names,np.average(scenarios,weights=[.22,.55,.23],axis=0).round(4))))
# Change goal rates to reflect Ireland injuries, City's chances after
# United allowed two goals and Inter Miami's most recent home draw.
def soccer(a,b):
    def pois(x):return np.array([math.exp(-x)*x**j/math.factorial(j) for j in range(20)])
    m=np.outer(pois(a),pois(b))
    return np.array([np.tril(m,-1).sum(),np.triu(m,1).sum(),np.trace(m)])
for label,prior,base,delta in [
    ('Israel, Ireland, draw',[.363,.357,.28],[1.24,1.23],[.056,-.019]),
    ('City, United, draw',[.449,.29,.261],[1.61,1.234],[.055,.019])]:
    change=soccer(*np.add(base,delta))-soccer(*base)
    print(label,(prior+change).round(4))
def cup(mu):
    p=soccer(*mu)
    return p[0]+p[2]/2
print('Miami',round(.514+cup([1.61,1.595])-cup([1.62,1.565]),4))
