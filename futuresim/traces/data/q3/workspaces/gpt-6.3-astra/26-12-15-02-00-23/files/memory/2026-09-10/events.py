"""Sept 10 field and form updates to weightlifting, javelin and 5000m."""
import numpy as np
rng=np.random.default_rng(20260910)
n=180000
def norm(a):return np.array(a)/sum(a)
# PB 221 Ri Song Gum vs 205 Chanu (190 CWG), 193-198 Fang.
# Allow for failure to total, medical trouble or late withdrawals as
# well as uncertainty about how much of each athlete's peak is available.
def lifts(ri,drop):
    scores=rng.normal([ri,194,190,181,181,179,174,171],
                      [6.8,5.6,5.6,5.4,5.8,6.3,6.0,6.0],(n,8))
    scores[rng.random((n,8))<[drop,.094,.084,.085,.085,.093,.10,.10]]=-1
    return np.bincount(scores.argmax(1),minlength=8)/n
print('Ri Chanu Fang Shin Wijayana Kaeosingkhon',np.average([lifts(203,.139),lifts(210.7,.095),lifts(215,.064)],axis=0,weights=[.225,.535,.24]).round(4))
# Pace scenarios in previous script. Mild boost for Wolfe's championship
# kick and Yihune's world lead in the rankings. No pacesetters.
names=['Ingebrigtsen','Hocker','Yihune','Wolfe','Fisher','Ntakarutimana','Mehary',
       'Kemboi','Young','Blanks','Krop','Robinson']
p=np.average([norm([.132,.078,.152,.073,.105,.104,.09,.078,.056,.067,.041,.039]),
              norm([.236,.221,.111,.087,.078,.053,.048,.036,.042,.038,.033,.031]),
              norm([.324,.286,.079,.084,.053,.029,.031,.023,.027,.02,.024,.021])],
             weights=[.21,.48,.31],axis=0)
print('5000',dict(zip(names,norm(p*[.99,.98,1.34,1.48,.96,.98,1,.98,1,1,1,1.12]).round(4))))
# Reduced weight for marks set at a low-key meet ahead of travel to Japan.
print('Pathirage Yadav Nadeem Singh remaining',norm(np.array([.752,.085,.081,.055,.027])*[1,.837,1,.906,1]).round(4))
