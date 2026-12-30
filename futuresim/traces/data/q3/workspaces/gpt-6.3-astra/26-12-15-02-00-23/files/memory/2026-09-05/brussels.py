"""Brussels results used to update form for Budapest and Aichi-Nagoya.
Fit perturbations to priors with a Gaussian on meet performance. Means
are in units of within-athlete standard deviations. Temper for entry risk
and chance of a bad day. The Budapest throwing events have rapid cuts,
so do not raise winner probabilities as much as for six regular attempts."""
import numpy as np
rng=np.random.default_rng(20260905)
n=180000
def estimate(names,weights,update,withdraw=-1,cap=0):
    prior=np.array(weights)
    assert abs(prior.sum()-1)<.00001
    noise=rng.normal(size=(n,len(weights)))
    def shares(scores):
        return np.bincount(scores.argmax(axis=1),minlength=len(weights))/len(scores)
    mu=.4*np.log(prior)
    for k in range(14):
        mu+=.4*np.log(prior/np.maximum(shares(noise+mu),.0001))
    out=[]
    for f in [.5,1,1.5]:
        y=noise+mu+np.array(update)*f
        if withdraw>=0:y[:,withdraw]=-100
        if cap:y[rng.random(n)<cap,0]=-100
        out.append(shares(y))
    print(names)
    print('range',np.round([a[0] for a in out],3),'mean',np.average(out,weights=[.25,.5,.25],axis=0).round(4))
# New world lead equalled once more by Bednarek, Lyles ends season, Tebogo fades.
estimate('Bednarek Tebogo Dambile Levell Charamba Lindsey 7 8 9 Lyles',
    [.329,.155,.047,.039,.017,.019,.018,.014,.013,.349],
    [.219,-.11,.145,0,.187,-.01,0,0,0,0],9,.029)
# Pathirage recorded 89.04 after a slow start, Weber absent, Walcott 83.99.
estimate('Pathirage Weber Peters Walcott Thompson Wegner Nadeem 8',
    [.465,.25,.137,.038,.037,.021,.027,.025],
    [.127,-.027,-.044,.088,-.22,.31,0,0])
estimate('Yan Vilagos Kitaguchi Little Hudson Ruiz 7 8',
    [.592,.146,.06,.042,.034,.044,.042,.04],
    [.177,-.081,.203,0,0,.128,0,0])
estimate('Pathirage Rohit Nadeem Singh 5 6 7 8',
    [.739,.095,.091,.039,.011,.01,.008,.007],
    [.104,0,0,0,0,0,0,0])
# Balew's 12:45.70 world lead with a strong finish in Brussels and DL title.
# Previous model had a wide field. Allow he may not follow up with a tactical win.
estimate('Ingebrigtsen Hocker Gressier Almgren Yihune Balew 7 8 9 10 11 12',
    [.234,.192,.123,.095,.082,.046,.054,.047,.046,.033,.026,.022],
    [0,0,0,0,0,.747,0,0,0,0,0,0])
