"""Women's round of 16 on July 4. Subjective grass strengths, checked against DraftKings
prices for Sunday in the July 4 RotoWire preview. Pairs in draw order per SI and WTA.
"""
import numpy as np
field={'Aryna Sabalenka':2170,'Naomi Osaka':2050,'Karolína Muchová':2056,'Barbora Krejčíková':2024,
  'Jessica Pegula':2101,'Iva Jovic':1992,'Belinda Bencic':2015,'Coco Gauff':2020,
  'Alexandra Eala':1945,'Jasmine Paolini':1982,'Marta Kostyuk':2035,'Ashlyn Krueger':1875,
  'Linda Noskova':2032,'Madison Keys':2065,'Marie Bouzková':1946,'Elise Mertens':1980}
r=np.array(list(field.values()))
for scale in [365,400,440]:
 p=1/(1+10**((r[None,:]-r[:,None])/scale))
 a=np.eye(len(r))
 for i in range(4):
  x,y=a[0::2],a[1::2]
  a=x*(y@p.T)+y*(x@p.T)
  assert np.allclose(a.sum(axis=1),1)
  if i==0 and scale==400:print('round of 16',np.round(a.sum(axis=0),3))
 print(scale,sorted(zip(field,np.round(a[0],4)),key=lambda x:-x[1])[:10])
