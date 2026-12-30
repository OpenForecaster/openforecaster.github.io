"""Golden Boot after both semifinals, July 15.
Use a minutes distribution for rotation in third place and an approximate
minutes tiebreaker. England and France play Saturday. Messi and Spain play
Sunday. Goal counts and assists exclude shootouts. Do not mix in season awards.
"""
import contextlib,runpy,io
from pathlib import Path
with contextlib.redirect_stdout(io.StringIO()):
 data=runpy.run_path(str(Path(__file__).with_name('worldcup_2026-07-15.py')))
np=data['np']; n=data['n']; ix=data['ix']; w=data['w']; los=data['los']; rng=data['rng']
assert set(data['known'])==set(range(73,103))
# Player, team, goals, assists, minutes to date (est), goals, assists rates
# per 90 conditional on this opponent, start chance, substitute chance.
candidates=[
('Messi','Argentina',8,4,671,.50,.30,.996,.003),
('Mbappe','France',8,3,649,.825,.27,.68,.21),
('Kane','England',6,1,686,.69,.19,.57,.27),
('Bellingham','England',6,1,589,.393,.24,.50,.30),
('Dembele','France',5,2,491,.50,.31,.38,.38),
('Oyarzabal','Spain',5,1,517,.5,.18,.94,.055),
('Martinez','Argentina',3,0,165,.425,.15,.19,.74),
('Lamine Yamal','Spain',1,1,605,.31,.32,.96,.035),
('Olise','France',1,5,521,.31,.33,.41,.35)]
scores=[];time={}
ot={m:(rng.random(n)<prob) for m,prob in [(103,.21),(104,.316)]}
for name,team,goals,assists,mins,rate,ast,ps,pb in candidates:
 match=103 if team in ('England','France') else 104
 win=w[match]==ix(team)
 assert np.all(win|(los[match]==ix(team)))
 z=rng.random(n)
 if name=='Messi':reg=np.clip(rng.normal(93,4,n),60,90)
 elif name=='Mbappe':reg=np.clip(rng.normal(87,13,n),45,90)
 elif name=='Kane':reg=np.clip(rng.normal(81,14,n),45,90)
 else:reg=np.clip(rng.normal(73,14,n),45,90)
 minutes=np.where(z<ps,reg,np.where(z<ps+pb,np.clip(rng.normal(29,13,n),3,70),0))
 minutes+=ot[match]*np.where((minutes>=87)|((z>=ps)&(minutes>0)),28,0)
 time[name]=minutes
 # Tie goals and assists to winner while keeping expectations near quoted game totals.
 factor=np.where(win,1.32,.68)
 exp=minutes/90*factor
 g=goals+rng.poisson(rate*exp)
 a=assists+rng.poisson(ast*exp)
 m=mins+minutes+rng.normal(0,8,n)
 scores.append(g*100 + a - m/1000)
winners=np.argmax(scores,axis=0)
for label,mask in [('Overall',np.ones(n,bool)),('Mbappe 60+ min',time['Mbappe']>=60),('Mbappe sub', (time['Mbappe']<60)&(time['Mbappe']>0)),('Mbappe out',time['Mbappe']==0)]:
 p=np.bincount(winners[mask],minlength=len(scores))/mask.sum()
 print(label, round(mask.mean(),3),{candidates[i][0]:round(p[i],4) for i in np.argsort(-p)[:6]})
