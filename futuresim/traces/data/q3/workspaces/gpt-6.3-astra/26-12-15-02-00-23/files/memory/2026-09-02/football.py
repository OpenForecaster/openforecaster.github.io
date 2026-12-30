"""New team news for Betis against Real Madrid. Two sources select Cucho,
one Parrott. Approximate first-goal shares of starting XI accounting
for substitutions. Expected goal rates varied around the Aug 31 estimates."""
from math import exp,factorial
import numpy as np
labels=['Mbappe','Vinicius','Bellingham','Antony','Cucho','Parrott','Riquelme','0-0']
def first(x,y,m,c):
    zero=exp(-x-y)
    real=(1-zero)*x/(x+y)
    betis=1-zero-real
    return np.array([real*m,real*.17,real*.161,betis*.209,
                     betis*(.301*c+.033*(1-c)),betis*(.301*(1-c)+.033*c),betis*.145,zero])
pts=[first(x,y,m,c) for x,y,m,c in [(2.38,1.02,.504,.81),(2.16,1.14,.483,.704),(2.02,1.26,.45,.5)]]
print(dict(zip(labels,np.average(pts,weights=[.24,.54,.22],axis=0).round(4))))
# David expected to be second or third choice. Modest lift to Atletico 
# attacking depth against Real, compare pre and post expected chances.
def derby(r,a):
    def poisson(m):return np.array([exp(-m)*m**i/factorial(i) for i in range(14)])
    mat=np.outer(poisson(r),poisson(a))
    return np.array([np.tril(mat,-1).sum(),np.triu(mat,1).sum(),np.trace(mat)])
print('Madrid derby',np.array([.455,.281,.264])+derby(1.58,1.242)-derby(1.58,1.22))
