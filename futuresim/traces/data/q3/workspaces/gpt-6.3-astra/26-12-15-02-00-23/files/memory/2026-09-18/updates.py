"""September 18 forecasts. Published odds, questionnaires and roster changes
are evidence. Participant shares and performance adjustments are assumptions."""
import math
from pathlib import Path
import numpy as np
from statistics import NormalDist
folder=Path(__file__).parent
past=folder.parent
def norm(a):return np.array(a)/sum(a)
def favorite(f,d):
    a=f/(f+100.)
    b=100./(100.+d)
    return a/(a+b)
# Real Combat Media range, BetMGM, MMA Mania. Sherdog and MMA Mania
# quote the co-main. Earlier price and form estimate get limited weight.
van=np.average([favorite(133,108),favorite(140,115),favorite(130,100)],weights=[.32,.48,.20])
arman=np.average([favorite(320,245),favorite(290,235),favorite(310,250)],weights=[.43,.26,.31])
print('Joshua Van',van,round(.88*van+.12*.49/.991,4))
print('Arman Tsarukyan',arman,round(.83*arman+.17*.738/.965,4))
# Basketball. Allow more variance for bronze games than in earlier rounds.
# Common opponent Bahrain provided one massive spread in China's favor.
# Test sensitivity to capping the effect of this and other group routs.
import basketball as bb
def medal(china_margin=-20):
    bb.played.update({(8,0):china_margin,(1,4):26})
    ans=[]
    for tests in [bb.tests,[(strength,d,sd+1.6,q,min(cap,15)) for strength,d,sd,q,cap in bb.tests]]:
        model=[]
        for strength,disp,sd,q,cap in tests:
            mu,cov=bb.posterior(bb.mus+strength,disp,sd,q,cap)
            diff=mu[8]-mu[4]-.56
            sigma=(sd**2+cov[8,8]+cov[4,4]-2*cov[8,4]+.83)**.5
            # 3pt swings, motivation, lineup availability.
            model.append([NormalDist().cdf(diff/(s*sigma)) for s in [1,1.20]])
        ans.append(np.average(model,axis=0,weights=[.43,.28,.24,.05]))
    print('China margin, standard and clipped',china_margin,np.array(ans).round(4))
    return np.average(np.average(ans,axis=0,weights=[.63,.37]),weights=[.60,.40])
print('China',.9*medal()+.1*medal(-19))
# Berlin. ZDF 14-17 Sept, INSA 10-16 Sept, Civey 3-17 Sept,
# earlier FGW and RBB polls. Avoid overweighting sources with overlap.
parties=['CDU','Linke','AfD','Greens','SPD']
polls=np.array([[20,22,18,15,12],[20,21,18,15,12],[20,21,18,16,12],
                [21,23,17,16,10],[20,21,18,16,12]])
rng=np.random.default_rng(20260918)
mu=np.average(polls,axis=0,weights=[.415,.28,.175,.038,.092])
print('Berlin mean',mu)
cases=[]
for transfer in [0,.055,.137]:
    shifts=np.array([-4.5,0.,4.25,.2,-.15])*transfer
    results=[]
    for drift in [[0,0,0,0,0],[.1,.75,0,-.33,-.55],[.94,-.39,-.25,-.1,-.12]]:
        x=rng.normal(mu+shifts+drift,[2.08,2.14,2.22,2.02,2.09],(160000,5))
        results.append(np.bincount(x.argmax(axis=1),minlength=5)/len(x))
    cases.append(np.average(results,axis=0,weights=[.47,.24,.29]))
model=np.average(cases,axis=0,weights=[.48,.37,.15])
print('Berlin',parties,model.round(5),(.90*model+.10*np.array([.36,.541,.079,.0195,.0005])).round(5))
# Group A1. Courtois already accounted for as of Sep 9. Missing Doku and
# Onana in Belgium, Tchouameni, Thuram and Saliba in France. Turkey list
# omits Yildiz and Calhanoglu, Italy omits Retegui in Mancini's rebuild.
src=(past/'2026-07-24/nations.py').read_text()
exec(src[:src.index('    print(elos')].replace('20260724','20260918')+'    return np.bincount(raw.argmax(axis=1))/n')
base=np.array([.433,.183,.196,.188])
revisions=[]
for r in [[2115,1870,1900,1947],[2135,1895,1910,1937],[2070,1870,1910,1952]]:
    prev=uefa(r)
    moves=[uefa(np.array(r)+delta)-prev for delta in [
        [-10,-28,-5,-26],[-16,-19,-10,-20],[-23,-7,-15,-10]]]
    revisions.append(np.average(moves,axis=0,weights=[.33,.47,.2]))
print('France Turkey Italy Belgium',(base+np.mean(revisions,axis=0)).round(4))
# England vs Spain. Rice and Kane available. Palmer and Alexander-Arnold
# return. Spain retain the bulk of their World Cup squad, Gavi unavailable.
src=(past/'2026-09-06/sport.py').read_text()
exec(src[src.index('def soccer'):src.index('for label,prior')])
p=np.array([.42,.302,.278])
print('Spain England draw',(p+soccer(1.386,1.23)-soccer(1.402,1.191)).round(4))
# Portugal vs Wales. Ronaldo recalled, selection is performance-dependent.
# Estimate scorer shares under three possible starting forwards, plus
# the contribution of substitutes. Each share is conditional on a win.
p=soccer(2.149,.681)
# Small draw uplift retained from earlier forecast.
print('Portugal Wales draw',p)
share=np.array([[.34,.154,.042,.087],[.086,.199,.274,.087],[.095,.202,.087,.10]])
scorers=(p[0]-.004)*np.average(share,axis=0,weights=[.747,.185,.068])
print('Ronaldo Fernandes Ramos Leao',scorers.round(4))
print('Portugal blend',(.78*scorers+.22*np.array([.186,.122,.074,.059])).round(4))
# Asian squash. Seed 3 confirmed and World Junior Championship form.
print('Sivasangari Watanabe Anahat Arnold Ho rest',norm([.671,.183,.065*1.35,.043,.013,.025]).round(4))
# Sharma back in the conversation as selector seeks to leave. Agarkar,
# not a player, was the subject of today's story, so only slight impact.
print('Kohli Sharma Jadeja Bumrah Shami rest',norm([.444,.368*1.092,.131,.024,.012,.021]).round(4))
