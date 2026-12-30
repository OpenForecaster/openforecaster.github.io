"""Sensitivity checks for September 13. Constructed assumptions are subjective.
Prices from 203 #4 and aggregate expert weights from 203 #2, see sources.
"""
import numpy as np
from math import exp,factorial
from pathlib import Path
rng=np.random.default_rng(20260913)
# A UK or US newspaper's pick can overlap with the Gold Derby panel, so only
# combine the panel and market, keeping a weight on the earlier analysis.
for label,previous,gd,price in [
 ('Widows Bay, Hacks',[.725,.252],[.678,.311],[.81,.18]),
 ('Seehorn, Russell, Zendaya',[.852,.095,.040],[.845,.131,.020],[.84,.12,.04]),
 ('The Pitt, Pluribus',[.832,.15],[.943,.049],[.94,.06])]:
 p=.35*np.array(previous)+.30*np.array(gd)+.35*np.array(price)
 print(label,p.round(4))
# 206: scheduled event is a clue, no statement in hand. Vary the likelihood
# ratio that the listed date lines up with a US air and space conference.
for mult in (2,4,7):
 p=np.array([.468*mult,.307,.164,.032,.018,.011])
 print('US Russia China UK France rest',mult,(p/p.sum()).round(3))
# 240 captain Collins is unlikely to play. 211 Nashville late equaliser and
# Messi scoring, vs Eastern Conference leaders. Apply Poisson increments.
def wd(a,b):
 def pmf(r):return np.array([exp(-r)*r**i/factorial(i) for i in range(19)])
 scores=np.outer(pmf(a),pmf(b))
 return np.array([np.tril(scores,-1).sum(),np.trace(scores),np.triu(scores,1).sum()])
for k,wgt,left,right,dx,dy in [
 ('Ireland D Israel',[.393,.266,.341],1.387,1.275,-.016,.082),
 ('Miami vs Cruz Azul',[.527,.473],1.58,1.5,.039,.009)]:
 for mult in [.5,1,1.5]:
  d=wd(left+mult*dx,right+mult*dy)-wd(left,right)
  if len(wgt)==2:d=np.array([d[0]+d[1]/2,d[2]+d[1]/2])
  print(k,mult,(d+wgt).round(3))
# 236 Baku: limited adjustment for Madrid due to much longer straight.
# NOR controlled the first stint and VER had actual pace. HAM brakes.
prior=np.array([.296,.174,.17,.154,.110,.064,.032])
for mult in (.5,1,1.5):
 p=prior*np.array([1.088,1.154,.941,.973,.876,1.255,1.02])**mult
 print('ANT NOR LEC RUS HAM VER rem',mult,(p/p.sum()).round(3))
# 246: six attempts, 91.09 Budapest by Pathirage, Nadeem missed top four.
# Same Asian Games field model as Aug 29. Allow 4% for a loss of fitness
# before or during competition, with Pathirage absent in that scenario.
ns={'__name__':'javelin'}
exec(Path(__file__).with_name('javelin_2026-08-29.py').read_text(),ns)
ns['rng']=rng
for shift in (-.1,.55,1.15):
 names,p=ns['meet'](False,shift,165000)
 q=p.copy()
 q[0]=0
 print('Pathirage Rohit Nadeem Yashvir + field',shift,p.round(3),(.96*p+.04*q/q.sum()).round(3))
# 220. Bronze requires a QF win, SF loss and classification win.
# The complete bracket was absent in 362 and 388. Approximate with
# permutations of other qualified teams. Keep Korea/Japan separated
# through the QF. Vary top seed strength and the chance of China and
# Korea getting opposite halves. Residual berths are weaker on average.
names=['South Korea','Japan','China','Philippines','Qatar','Chinese Taipei','slot7','slot8']
n=130000
def bronze(kor,jpn,sep):
 ratings=rng.normal([kor,jpn,12,3,1.8,1.4,-1.7,-5],[4,4,4.7,6,6,5.5,6.6,6.4],(n,8))
 rows=np.arange(n)[:,None]
 # First scenario Korea-China opposite halves vs first-pass random draw
 # without a rematch for Japan or a pairing of group winners.
 seeds=rng.random(n)<sep
 grid=np.empty((n,8),int)
 grid[:,0]=0
 grid[:,4]=2
 grid[:,[1,5]]=rng.permuted(np.broadcast_to([6,7],(n,2)),axis=1)
 grid[:,[2,3,6,7]]=rng.permuted(np.broadcast_to([1,3,4,5],(n,4)),axis=1)
 locs=np.argwhere(~seeds).ravel()
 # Alternate path, China and Korea could meet in SF and Japan
 # plays either China or one of Group B's qualifiers in the QF.
 alt=rng.permuted(np.broadcast_to([1,2,3,4,5,6],(len(locs),6)),axis=1)
 grid[locs,2:]=alt
 grid[locs,1]=7
 def play(g):
  a,b=g[:,::2],g[:,1::2]
  result=ratings[rows,a]-ratings[rows,b]>rng.normal(0,12.4,a.shape)
  return np.where(result,a,b),np.where(result,b,a)
 sf,_=play(grid)
 f,b=play(sf)
 bronze,_=play(b)
 def prob(g):return np.bincount(g.ravel(),minlength=8)/n
 print('Korea,Japan strength and seed separation',kor,jpn,sep)
 print('SF',prob(sf).round(3),'F',prob(f).round(3))
 print('bronze',dict(zip(names,prob(bronze).round(3))))
for parms in [(10,10,.65),(12,8,.65),(12,8,.35),(14,7,.8)]: bronze(*parms)
