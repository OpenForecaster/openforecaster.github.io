"""September 25. Evidence and assumptions in notes.md. Use a range of
subjective scenarios for uncertain relative strengths and scheduling."""
from pathlib import Path
import numpy as np,math
past=Path(__file__).parent.parent
def norm(p):
    p=np.asarray(p)
    return p/p.sum()
def avg(x,w):
    return np.average(x,weights=w,axis=0)
def adj(name,p,f):
    assert abs(sum(p)-1)<1e-8
    scenarios=[norm(np.array(p)*np.asarray(f)**k) for k in [.35,1,1.51]]
    print(name,avg(scenarios,[.22,.55,.23]).round(4))
# Group A1. Winners of the opening matches play each other. In a draw
# both have 4 points and the head to head is level, overall GD is 2 vs 1.
# Only a French win leaves France first. Vary Mbappe loss, how well the
# Belgian counterattacking game transfers to Brussels and new coach effects.
b=(past/'2026-09-06/sport.py').read_text()
exec(b[b.index('def soccer'):b.index('for label,prior')])
p=[]
for fr,be in [(2100,1926),(2120,1916),(2055,1931)]:
    for loss,boost in [(30,7),(53,18),(74,30)]:
        d=((fr-loss)-(be+boost)-57)*.00178
        p.append(soccer(1.32*math.exp(d),1.32*math.exp(-d)))
r=avg(p,np.outer([.49,.265,.245],[.27,.48,.25]).ravel())
print('France Belgium Draw',r.round(4),'Leader Belgium France',np.round([1-r[0],r[0]],4))
# Baku. Grid information supersedes the older possible penalty. Russell
# fastest twice, second in FP3, ahead of the field by 0.837 in Q3. The
# three scenarios shrink the qualifying gap by different amounts and
# allow for changes of order on the start, the long straight, and stops.
drivers=['Russell','Leclerc','Piastri','Norris','Antonelli','Verstappen','Hamilton','Hadjar','rest']
def finish(a):
    assert abs(sum(a)-1)<1e-7
    return np.array(a)
p=avg([finish([.824,.071,.037,.021,.013,.012,.010,.008,.004]),
       finish([.607,.121,.085,.064,.043,.038,.024,.012,.006]),
       finish([.341,.153,.127,.097,.097,.081,.047,.034,.023])],
       [.435,.343,.222])
print('Baku',dict(zip(drivers,p.round(4))))
# DOSB. 42 federations vote as 3-vote blocks. Six winter federations
# lean to Munich, as do the federation assessments in five categories.
# The executive's own assessments leaned NRW. Three personal members
# expected absent. Allow a national mood or campaign shock across voters.
rng=np.random.default_rng(20260925)
n=250000
swing=rng.normal(0,1,n)
def votes(winter,summer,execs,personal,sd):
    def group(sz,p):
        p=1/(1+np.exp(-math.log(p/(1-p))-sd*swing))
        return rng.binomial(sz,p)
    v=3*(group(6,winter)+group(36,summer))+group(10,execs)+group(5,personal)
    return np.array([(v>70).mean(),v.mean()])
v=avg([votes(.68,.511,.338,.49,.415),votes(.779,.574,.386,.526,.338),
       votes(.892,.647,.44,.574,.311)],[.25,.515,.235])
print('Munich win probability and expected votes',v.round(4))
# China: winner vs Thailand faces S Korea. Other half Uzbekistan v Japan
# or DPRK. Since the listing matches the Sep 30 SF rather than Sep 26 QF
# or Oct 3 final, use a soft timing signal and keep all routes possible.
def china(q,s,j,u1,u2):
    vs_j=j*(1-u1)
    vs_u=j*u1+(1-j)*u2
    vs_n=(1-j)*(1-u2)
    last=q*(1-s)*np.array([vs_j*.66,vs_u*.645,vs_n*.47])
    out=np.r_[q*s,1-q,last, q*(1-s)-last.sum()]
    return out
p=avg([china(.687,.687,.691,.491,.742),china(.76,.777,.78,.443,.766),
       china(.838,.828,.855,.405,.79)],[.21,.525,.265])
p2=norm(p*[1,.104,.063,.063,.063,.032])
print('Korea Thailand Japan Uzbekistan DPRK Gold',p.round(4),(.77*p2+.23*p).round(4))
# Men's squash. Abhay plays Muhammad Irfan in the semi. The other
# finalists are uncertain, with Yow and Noor Zaman leading contenders.
def men(left,abhay,vs_abhay,vs_irfan):
    m=np.array([vs_abhay,vs_irfan]).T
    joint=np.outer(left,[abhay,1-abhay])
    return np.r_[(joint*m).sum(1),(joint*(1-m)).sum(0)]
p=avg([men([.592,.264,.075,.069],.733,[.559,.465,.343,.31],[.744,.666,.532,.452]),
       men([.692,.198,.064,.046],.65,[.655,.584,.383,.35],[.767,.675,.47,.42]),
       men([.498,.276,.109,.117],.807,[.468,.383,.291,.248],[.72,.588,.44,.42])],[.46,.298,.242])
print('Yow Zaman Lau field Abhay Irfan',p.round(4))
# Women's semifinals. Singh through without conceding a game. The confirmed
# Watanabe-Singh match removes risk of either player losing in the quarters.
b=(past/'2026-09-19/updates.py').read_text()
exec(b[b.index('def squash'):b.index('scens=')])
p=avg([squash(.900,.066,.671,.329,.658,.840),
       squash(.852,.092,.777,.223,.558,.801),
       squash(.921,.054,.555,.445,.728,.889)],[.51,.278,.212])
print('Siva Watanabe Anahat Arnold Ho rest',p.round(4))
# Badminton. At 1:30pm IST the second round will be at 17:00 JST, making
# a second women's match the same day less likely, even if some men's
# matches are doubled up. R16 could be on Sep 27 with QF on Sep 27 or 28.
b=(past/'2026-09-16/updates.py').read_text()
exec(b[b.index('def draw('):b.index('s=np.average')])
s=avg([draw(.955,.913,.255,.235),draw(.904,.832,.342,.258),
       draw(.828,.715,.338,.313),draw(.918,.856,.58,.302)],[.32,.40,.16,.12])
q=norm(s*np.array([1.,.254,.202,.083,.192]))
r=norm(s*np.array([.145,1.,.111,.087,.134]))
both=norm(s*np.array([1.,1.,.18,.075,.125]))
print('Sindhu QF R16 SF F R32',s.round(4),avg([s,q,r,both],[.305,.148,.409,.138]).round(4))
# Kang confirmed in quarterfinals, faces Indian outsider Paritosh.
adj('Kurihara Kang Kuo Paritosh Koh plus rest',[.847,.071,.062,.006,.004,.01],[1.,1.227,.97,.72,.95,.89])
# Dutch FM describes a leading role in efforts on settlements. Partly
# reflects yesterday's information, no formal revocation known yet.
adj('Netherlands Canada Ireland UK Belgium plus rest',[.408,.229,.19,.067,.025,.081],[1.146,.985,1.,.98,.97,1.])
# Aston Martin. Team wants Alonso, but no driver commitment at Baku.
# If he retires, there are few uncontracted F1 drivers left. Ocon is
# free to sign a contract, and Aston Martin and Haas have vacancies.
p=avg([[.905,.032,.029,.015,.006,.013],[.788,.078,.061,.042,.016,.015],
       [.518,.15,.142,.103,.039,.048]],[.351,.426,.223])
print('Alonso Crawford Tsunoda Ocon Drugovich field',p.round(4))
