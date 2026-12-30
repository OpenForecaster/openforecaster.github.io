"""Asian Games swimming. Times and start risks are estimates, in seconds.
Anchors are Chinese and Japanese selection results plus the Aug 12-15 Pan Pacs.
Each country gets at most two swimmers in the final, with a fallback if a leading entrant does not start.
"""
import numpy as np
rng=np.random.default_rng(20260816)
n=180000
def race(title,athletes,shifts=None):
    draws=[]
    for name,mean,sd,p in athletes:
        a=rng.standard_t(7,n)*sd*.86+mean
        draws.append(np.where(rng.random(n)<p,a,1.e5))
    if shifts:shifts(draws)
    print(title)
    for noise in [.9,1,1.15]:
        matrix=np.array([row[1]+(time-row[1])*noise for row,time in zip(athletes,draws)])
        win=matrix.argmin(0)
        print(noise,{row[0]:round(np.mean(win==i),4) for i,row in enumerate(athletes)})
def china_sub(draws):
    draws[4][(draws[0]<1000)&(draws[1]<1000)]=1.e5
# Yu Yiting 126.82 and 127.45. Zidi 127.41 in Nov then 129.33 in June, young enough for a large improvement.
race('200 IM',[('Yu Yiting',127.39,.86,.978),('Yu Zidi',128.27,1.11,.969),('Matsumoto',130.26,1.12,.96),('Narita',130.57,1.09,.96),('Ke Wenxi',130.48,1.13,.37)],china_sub)
# Yu Zidi 270.79, Ke Wenxi 273.59. Japan 279.23 and 279.49 at Pan Pacs, expect improvement at home.
race('400 IM',[('Yu Zidi',271.25,2.1,.974),('Ke Wenxi',274.20,2.15,.948),('Narita',276.91,2.5,.964),('Kobori',277.64,2.45,.94),('Yu Yiting',273.3,1.87,.49)],china_sub)
# Ohashi 126.59, 127.31 and 128.27, Watanabe 128.57 at trials. Mak 129.33, Wang 130.52.
# Qin withdrew from trials for this event, Dong missed the final. Both on national roster across events.
def conditional(draws):
    draws[3][(draws[4]<1.e4)&(draws[5]<1.e4)]=1.e5
race('200 breast',[('Ohashi',127.51,1.04,.974),('Watanabe',128.74,1.05,.94),('Mak',129.65,1.16,.94),('Wang',130.57,1.07,.786),('Qin',128.32,1.35,.098),('Dong',129.13,1.20,.085)],conditional)
