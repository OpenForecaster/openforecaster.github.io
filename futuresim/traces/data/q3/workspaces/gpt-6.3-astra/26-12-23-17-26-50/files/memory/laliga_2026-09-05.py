"""Question 180. Athletic 3–0 Atletico Sep 5, query 180 #1–5.
 Betis 1–0 Real Madrid confirmed Sep 4, local #635.
 AP, Europa Press and Mundo Deportivo on Aug 31, query 180.
Mundo's inline table was live during the match. Apply final 5-2 per text.
Schedule from Aug 23 queries 180 and 180r. The market date and actual fixture
indicate Sept 6 at 16:15 CEST despite the title. Points, overall goal difference,
then goals scored. For exact ties use approximate fair play points given the
1 to 4 yellow card advantage reported for Barcelona over Real. The five
fixtures below precede or include the cutoff. Neither Alaves nor Osasuna
will play before the cut and they cannot overtake the nine-point leaders.
"""
import numpy as np
n=150000
rng=np.random.default_rng(20260905)
table={'BAR':(9,12,2),'RMA':(9,10,2),'ATM':(7,7,3),'ALA':(7,5,1),'OSA':(7,3,1),
 'SEV':(6,6,5),'BET':(6,4,5),'DEP':(5,5,3),'LEV':(4,5,5),'RAC':(4,5,5),
 'ESP':(3,5,4),'ATH':(3,3,5),'RSO':(3,3,6),'GET':(3,1,4),'VIL':(2,4,5),
 'RAY':(1,4,8),'VAL':(1,1,4),'CEL':(1,1,4),'ELC':(1,3,9),'MAL':(1,1,7)}
fixtures=[('RSO','CEL',1.45,1.14),
 ('BET','RMA',1.14,2.19),('ATH','ATM',1.21,1.53),('RAY','RAC',1.54,.99),
 ('VAL','BAR',.97,2.4)]
played={('BET','RMA'):(1,0),('ATH','ATM'):(3,0)}
def simulate(scale):
 state={k:np.tile(np.int32(v)[:,None],(1,n)) for k,v in table.items()}
 form={k:rng.normal(0,.098,n) for k in table}
 for h,a,hx,ax in fixtures:
  if (h,a) in played:
   x,y=map(np.int32,played[h,a])
  else:
   shift=(form[h]-form[a])*.67+scale*(int(h in ['BAR','RMA'])-int(a in ['BAR','RMA']))
   x=rng.poisson(hx*np.exp(shift));y=rng.poisson(ax*np.exp(-shift))
  for team,f,b in [(h,x,y),(a,y,x)]:
   state[team][0]+=3*(f>b)+(f==b)
   state[team][1]+=f
   state[team][2]+=b
 assert max(row[0].max() for row in state.values())<=12
 card={'BAR':1,'RMA':4}
 scores=np.array([pt*10000+(f-b)*100+f+(rng.random(n)-card.get(k,6)-rng.poisson(2.1,n))*.02 for k,(pt,f,b) in state.items()])
 assert np.all(scores.max(axis=0)>=state["SEV"][0]*10000-5000)
 out=np.bincount(scores.argmax(0),minlength=len(table))/n
 assert abs(out.sum()-1)<1e-8
 return out
if __name__=='__main__':
 scenarios=np.array([simulate(d) for d in (-.11,0,.11)])
 print('Adjust big two +-11% scoring strength in opposite directions to opponents')
 for i in np.argsort(-scenarios.mean(0))[:9]:
  print(list(table)[i],scenarios[:,i].round(4),round(np.average(scenarios[:,i],weights=[.22,.56,.22]),4))
