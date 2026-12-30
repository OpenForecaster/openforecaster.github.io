"""Question 180. Current table 180t #2 confirmed by ESPN #1, local 308.
MAL is Málaga. Remainder until Valencia v Barcelona, 16:15 CEST Sept 6. The market date
and actual match identify this event, despite a date error in question.
Schedule 180 #1,4,180r #1,3. Subjective Poisson goals. Use overall goal
difference then goals scored for the in-season table. Earlier results can
replace estimates by adding the final score to the played dictionary.
"""
import numpy as np
n=150000
rng=np.random.default_rng(20260823)
# points, goals scored, goals allowed
table={'SEV':(6,5,2),'ALA':(4,4,1),'ATM':(4,4,2),'BAR':(3,5,0),'ESP':(3,4,2),
 'RMA':(3,2,1),'BET':(3,1,0),'GET':(3,1,3),'VIL':(2,4,4),'RAC':(2,2,2),
 'DEP':(1,1,1),'VAL':(1,0,0),'CEL':(1,0,0),'RAY':(1,2,3),'ELC':(1,1,6),
 'OSA':(0,0,0),'RSO':(0,0,1),'ATH':(0,1,3),'MAL':(0,0,2),'LEV':(0,0,3)}
fixtures=[
 ('OSA','LEV',1.64,.85),('MAL','DEP',1.42,1.08),
 ('VAL','BET',1.19,1.45),('RMA','RSO',2.52,.83),('BAR','ATH',2.70,.89),
 ('RAC','ELC',1.33,1.17),('LEV','BET',1.08,1.68),
 ('RSO','ESP',1.56,1.06),('SEV','ATM',1.09,1.68),('RMA','MAL',3.37,.55),
 ('DEP','VAL',1.26,1.22),('CEL','ATH',1.41,1.21),('OSA','GET',1.26,.84),
 ('BAR','RAY',3.08,.72),('RSO','CEL',1.45,1.14),
 ('BET','RMA',1.14,2.19),('ATH','ATM',1.21,1.53),('RAY','RAC',1.54,.99),
 ('VAL','BAR',.97,2.4)]
# 24 August, results 180 #1–4
played={('OSA','LEV'):(0,0),('MAL','DEP'):(1,1),
        ('VAL','BET'):(0,1), # Aug 25 #265 and Europa Press 180
        ('RMA','RSO'):(4,1), # Aug 26 Al Jazeera #567
        ('BAR','ATH'):(2,0), # Aug 27 Al Jazeera #544
        ('LEV','BET'):(5,2), # Aug 29, Levante UD + Europa Press 180b #1,2
        ('SEV','ATM'):(1,3), # Aug 30 Reuters #159
        ('RMA','MAL'):(4,0)} # Aug 30 Al Jazeera #366. Alaves 7 points, do not play again before cutoff.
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
 scores=np.array([pt*10000+(f-b)*100+f+rng.random(n) for pt,f,b in state.values()])
 assert np.all(scores.max(axis=0)>=state["SEV"][0]*10000-5000)
 out=np.bincount(scores.argmax(0),minlength=len(table))/n
 assert abs(out.sum()-1)<1e-8
 return out
if __name__=='__main__':
 scenarios=np.array([simulate(d) for d in (-.11,0,.11)])
 print('Adjust big two +-11% scoring strength in opposite directions to opponents')
 for i in np.argsort(-scenarios.mean(0))[:9]:
  print(list(table)[i],scenarios[:,i].round(4),round(np.average(scenarios[:,i],weights=[.22,.56,.22]),4))
