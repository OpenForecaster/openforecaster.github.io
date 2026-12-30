"""Model relative goal strength changes and the actual La Liga fixture.
A narrow loss by Barcelona would still leave them first. Real sit on nine
points too, with seven goals of GD against ten for Barcelona. Atletico
finished their fourth game on seven points so cannot pass them."""
import math,numpy as np
x=np.arange(20)
def poisson(mu):
    return np.array([math.exp(-mu)*mu**j/math.factorial(j) for j in range(len(x))])
def diff(mu,mv):
    return np.outer(poisson(mu),poisson(mv))
d=x[:,None]-x
grid=sum(w*diff(*pair) for pair,w in [((2.19,1.04),.24),((2.5,.9),.54),((2.78,.83),.22)])
print('P(Madrid ahead if four-goal deficit)',grid[d<-3].sum(),'Three-goal tail',grid[d==-3].sum())
def result(mu):
    m=diff(*mu)
    return np.array([m[d>0].sum(),m[d<0].sum(),m[d==0].sum()])
for label,prior,base,adjust in [
  ('Real, Atletico, draw',[.441,.292,.267],[1.51,1.19],[.048,-.022]),
  ('Villa, Forest, draw',[.443,.271,.286],[1.38,1.04],[-.086,-.013]),
  ('City, United, draw',[.445,.295,.260],[1.62,1.26],[-.009,-.026])]:
    # Transfer only the change in probabilities to keep previous residual draw bias.
    updated=np.array(prior)+result(np.add(base,adjust))-result(base)
    print(label,updated.round(4))
