"""Washington singles forecast at July 25, after the draw and before qualifier placement.
Earlier hard-court estimates and rounded ratings. WTA draws from the WTA and Tennis Temple.
The men's seeds, most R1 pairings and likely quarters are from Tennis Temple, ESPN and
TennGrand. Vary unresolved placements. Set unknown entrants near qualifier level.
"""
import numpy as np
from pathlib import Path
import runpy
pre=runpy.run_path(str(Path(__file__).with_name('dc_2026-07-22.py')))
rng=np.random.default_rng(20260725)
women=pre['women'].copy()
women.pop('Sara Bejlek')
women['Ashlyn Krueger']=1853
women['bye']=-20000
wtadraw=[
'Jessica Pegula','bye','Magdalena Frech','Ann Li',
'Janice Tjen','Q1','Anna Kalinskaya','Q2',
'Madison Keys','Liudmila Samsonova','Wang Xinyu','Q3',
'Anastasia Potapova','Venus Williams','bye','Diana Shnaider',
'Naomi Osaka','bye','Katie Boulter','Ashlyn Krueger',
'Clara Tauson','Elisabetta Cocciaretto','Emma Navarro','Sofia Kenin',
'Leylah Fernandez','Magda Linette','Alexandra Eala','Zheng Qinwen',
'Cristina Bucsa','Q4','bye','Elina Svitolina']
men=pre['men'].copy()
men.pop('Rinderknech')
men['Shang']=1865
men['Tsitsipas']=1918 # better results recently, Gstaad title
atpdraw=[
'Alex de Minaur','Tsitsipas','Q1','Q2','Nakashima','Etcheverry','Jakub Mensik','X1',
'Taylor Fritz','Bergs','Tommy Paul','X2','Jack Draper','Michelsen','Learner Tien','Mannarino',
'Arthur Fils','Jodar','X3','X4','X5','X6','Lorenzo Musetti','Arnaldi',
'Frances Tiafoe','Atmane','X7','X8','Humbert','Q3','Quinn','Ben Shelton']
def sample(m,scale,n=60000):
 f=men if m else women
 draw=atpdraw if m else wtadraw
 names=list(f)
 ix={k:i for i,k in enumerate(names)}
 r=np.array(list(f.values()))
 a=np.array([ix.get(k,-1) for k in draw])
 a=np.tile(a,(n,1))
 def swap_rows(col1,col2,p):
  pick=rng.random(n)<p
  for i,j in zip(col1,col2): a[pick,i],a[pick,j]=a[pick,j],a[pick,i]
 if m:
  # unknown ordering within Fritz quarter and of Griekspoor/Tabilo match
  swap_rows([10,11],[12,13],.50)
  unknown=['Nishikori','Shang','Majchrzak','Q4','Q5','Q6']
  a[:,[18,19]]=np.array([ix['Tabilo'],ix['Griekspoor']])
  a[a==-1]=rng.permuted(np.tile([ix[k] for k in unknown],(n,1)),axis=1).ravel()
  pick=rng.integers(3,size=n)
  for z,pos in [(1,20),(2,26)]:
   for i in [0,1]:
    a[pick==z,18+i],a[pick==z,pos+i]=a[pick==z,pos+i],a[pick==z,18+i]
  swap_rows([18,19],[20,21],.5)
 # mix qualifier strengths across allocated spots
 qids=[ix[k] for k in f if k.startswith('Q') and k[1:].isdigit()]
 a[np.isin(a,qids)]=rng.permuted(np.tile(qids,(n,1)),axis=1).ravel()
 assert (a>=0).all() and (np.sort(a)==np.array(sorted(list(range(len(names)))+([] if m else [ix['bye']]*3)))).all()
 for rd in range(5):
  x,y=a[:,::2],a[:,1::2]
  diff=r[x]-r[y]
  if m and rd==0:diff[:,0]-=40 # 1–12 history. Moderate the effect for recency.
  p=1/(1+10**(-diff/scale))
  a=np.where(rng.random(p.shape)<p,x,y)
 return np.bincount(a[:,0],minlength=len(f))/n
if __name__=='__main__':
 for m,f in [(1,men),(0,women)]:
  sims=[sample(m,k) for k in [385,420,455]]
  p=np.mean(sims,axis=0)
  assert np.isclose(p.sum(),1)
  print(sorted(zip(f,np.round(p,4)),key=lambda t:-t[1])[:9])
