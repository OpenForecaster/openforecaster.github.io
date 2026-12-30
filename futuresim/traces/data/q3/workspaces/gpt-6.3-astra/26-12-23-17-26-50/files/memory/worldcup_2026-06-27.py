"""June 27 bracket. Groups A-I and L, match 81, France vs Sweden and Germany vs Paraguay confirmed. The remaining opponents vary with unresolved games in J and K."""
import numpy as np
rng=np.random.default_rng(20260627)
n=180000
# Approximate Elo-scale knockout ratings, with host support for CONCACAF.
rt={'France':2151,'Spain':2124,'Argentina':2112,'England':2088,'Portugal':2050,'Brazil':2054,'Germany':2038,'Netherlands':2023,'Norway':1994,'Colombia':2000,'Japan':1941,'Mexico':1946,'Morocco':1930,'United States':1932,'Belgium':1930,'Switzerland':1931,'Croatia':1910,'Uruguay':1888,'Senegal':1889,'Ecuador':1853,'Canada':1857,'Austria':1866,'Paraguay':1810,'South Korea':1818,'Sweden':1820,'Egypt':1819,'Iran':1790,'Australia':1787,'Ivory Coast':1831,'Scotland':1777,'Cape Verde':1750,'Saudi Arabia':1696,'Algeria':1800,'Ghana':1794,'New Zealand':1692,'Czechia':1791,'South Africa':1717,'Bosnia and Herzegovina':1759,'DR Congo':1765}
names=list(rt)
ratings=np.array(list(rt.values()))
ix=names.index
def draw(d):
 return rng.choice([ix(v) for v in d],size=n,p=list(d.values()))
def pair(a,b,p):
 s=rng.random(n)<p
 return np.where(s,ix(a),ix(b)),np.where(s,ix(b),ix(a))
def joint(scenarios):
 t=rng.choice(len(scenarios),n,p=[z[0] for z in scenarios])
 return [np.array([ix(z[j]) for z in scenarios])[t] for j in [1,2]]
A1=ix("Mexico"); A2=ix('South Africa')
B1=ix("Switzerland"); B2=ix("Canada")
C1,C2=ix('Brazil'),ix('Morocco')
D1=ix('United States'); D2=ix('Australia')
E1=ix('Germany'); E2=ix('Ivory Coast')
F1,F2=ix('Netherlands'),ix('Japan')
G1,G2=ix('Belgium'),ix('Egypt')
H1,H2=ix('Spain'),ix('Cape Verde')
I1,I2=ix('France'),ix('Norway')
J1=ix('Argentina')
# Austria advances as the second-place team with a win or draw.
J2,J3=pair("Austria","Algeria",.73)
# Portugal need to win and were level after 24 minutes.
K1,K2=pair("Portugal","Colombia",.363)
L1,L2=ix("England"),ix("Croatia")
# Remaining third-place permutations. Approximate the rare tie scenarios.
k_adv=rng.random(n)<.488
j_draw=(J2==ix("Austria")) & (rng.random(n)<.40)
j_adv=j_draw | ((~k_adv) & (J3==ix("Austria")) & (rng.random(n)<.53))
eng_opp=np.where(k_adv,ix("DR Congo"),ix("Senegal"))
swiss_opp=np.where(k_adv & j_adv,J3,ix("Iran"))
bel_opp=np.where(k_adv,ix("Senegal"),np.where(j_adv,J3,ix("South Korea")))
# Mexico gets Ecuador once Scotland is out, and Ghana can only play the K winner.
rating=ratings
def game(a,b,scale=410):
 p=1/(1+10**((rating[b]-rating[a])/scale))
 win=rng.random(n)<p
 return np.where(win,a,b),np.where(win,b,a)
m=[(A2,B2),(E1,ix("Paraguay")),(F1,C2),(C1,F2),(I1,ix('Sweden')),(E2,I2),(A1,ix('Ecuador')),(L1,eng_opp),(D1,ix('Bosnia and Herzegovina')),(G1,bel_opp),(K2,L2),(H1,J2),(B1,swiss_opp),(J1,H2),(K1,ix('Ghana')),(D2,G2)]
for a in {0,500,5000,n-1}:
 def entrant(t):return t if isinstance(t,int) else t[a]
 assert len({entrant(t) for match in m for t in match})==32
w={};los={}
for i,(a,b) in enumerate(m,73):w[i],los[i]=game(a,b)
for i,(a,b) in enumerate([(74,77),(73,75),(76,78),(79,80),(83,84),(81,82),(86,88),(85,87),(89,90),(93,94),(91,92),(95,96),(97,98),(99,100)],89):
 w[i],los[i]=game(w[a],w[b])
w[103],los[103]=game(los[101],los[102],520)
w[104],los[104]=game(w[101],w[102])
for i in range(97,105):
 freq=np.bincount(w[i])/n
 print(i, {names[x]:round(freq[x],3) for x in np.argsort(-freq)[:9]})
