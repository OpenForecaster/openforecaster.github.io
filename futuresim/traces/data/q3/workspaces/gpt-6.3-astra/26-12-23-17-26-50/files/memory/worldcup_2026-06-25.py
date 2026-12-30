"""June 25 bracket scenarios. Group A, B, C and E results known. The third-place qualifiers use plausible opponent pools pending confirmed placements."""
import numpy as np
rng=np.random.default_rng(20260625)
n=180000
# Approximate Elo-scale knockout ratings, with host support for CONCACAF.
rt={'France':2145,'Spain':2131,'Argentina':2112,'England':2094,'Portugal':2050,'Brazil':2054,'Germany':2038,'Netherlands':2020,'Norway':1994,'Colombia':1996,'Japan':1941,'Mexico':1946,'Morocco':1930,'United States':1935,'Belgium':1904,'Switzerland':1931,'Croatia':1910,'Uruguay':1888,'Senegal':1889,'Ecuador':1853,'Canada':1857,'Austria':1866,'Paraguay':1810,'South Korea':1818,'Sweden':1837,'Egypt':1819,'Iran':1790,'Australia':1798,'Ivory Coast':1831,'Scotland':1777,'Cape Verde':1708,'Saudi Arabia':1696,'Algeria':1800,'Ghana':1758,'New Zealand':1692,'Czechia':1791,'South Africa':1717,'Bosnia and Herzegovina':1759,'DR Congo':1742}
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
D1=ix('United States'); D2=draw({'Australia':.6,'Paraguay':.4})
E1=ix('Germany'); E2=ix('Ivory Coast')
F1,F2=joint([(.56,'Netherlands','Japan'),(.22,'Netherlands','Sweden'),(.18,'Japan','Netherlands'),(.018,'Japan','Sweden'),(.02,'Sweden','Netherlands'),(.002,'Sweden','Japan')])
G1,G2=joint([(.51,'Egypt','Belgium'),(.094,'Egypt','Iran'),(.045,'Egypt','New Zealand'),(.126,'Belgium','Egypt'),(.156,'Belgium','Iran'),(.055,'Iran','Belgium'),(.014,'Iran','Egypt')])
H1,H2=joint([(.51,'Spain','Cape Verde'),(.24,'Spain','Saudi Arabia'),(.10,'Spain','Uruguay'),(.097,'Uruguay','Spain'),(.026,'Cape Verde','Uruguay'),(.027,'Uruguay','Cape Verde')])
I1,I2=pair("France","Norway",.793)
J1=ix('Argentina'); J2=draw({'Austria':.73,'Algeria':.27})
K1,K2=pair('Portugal','Colombia',.468)
L1,L2=joint([(.607,'England','Croatia'),(.264,'England','Ghana'),(.081,'Ghana','England'),(.046,'Croatia','England'),(.002,'Croatia','Ghana')])
# Approximate the strength of the third-place opposition in each eligible slot.
def third(eligible):
 pools={'A':1818,'B':1759,'C':1777,'D':1805,'E':1853,'F':1865,'G':1799,'H':1800,'I':1882,'J':1812,'K':1742,'L':1800}
 # Treat the outcomes as a field-strength estimate until third-place slots are final.
 weights=dict(zip('ABCDEFGHIJKL',[.3,1,.02,.78,1,.86,.54,.42,.49,.69,.47,.87]))
 avg=np.average([pools[k] for k in eligible],weights=[weights[k] for k in eligible])
 names.append('Third place '+eligible)
 return len(names)-1,avg
def game(a,b,scale=410):
 def skills(x):return x[1] if isinstance(x,tuple) else rating[x]
 p=1/(1+10**((skills(b)-skills(a))/scale))
 win=rng.random(n)<p
 if isinstance(b,tuple):b=b[0]
 return np.where(win,a,b),np.where(win,b,a)
m=[(A2,B2),(E1,third('ABCDF')),(F1,C2),(C1,F2),(I1,third('CDFGH')),(E2,I2),(A1,third('CEFHI')),(L1,third('EHIJK')),(D1,third('BEFIJ')),(G1,third('AEHIJ')),(K2,L2),(H1,J2),(B1,third('EFGIJ')),(J1,H2),(K1,third('DEIJL')),(D2,G2)]
rating=np.r_[ratings,[b[1] for a,b in m if isinstance(b,tuple)]]
w={};los={}
for i,(a,b) in enumerate(m,73):w[i],los[i]=game(a,b)
for i,(a,b) in enumerate([(74,77),(73,75),(76,78),(79,80),(83,84),(81,82),(86,88),(85,87),(89,90),(93,94),(91,92),(95,96),(97,98),(99,100)],89):
 w[i],los[i]=game(w[a],w[b])
w[103],_=game(los[101],los[102],520)
w[104],_=game(w[101],w[102])
for i in range(97,105):
 freq=np.bincount(w[i])/n
 print(i, {names[x]:round(freq[x],3) for x in np.argsort(-freq)[:9]})
