"""Sensitivity checks for September 28, see daily note for sources.
Numerical assumptions reflect judgment, not measured frequencies."""
import numpy as np
# 249. Sep 24 AFP called Lekjaa a prominent candidate, and today AFP
# now calls him likely. The earlier forecast counted Sep 24, as well
# as a discount for delayed confirmation of local weekend reports.
# Update only for an additional day of silence and stronger AFP language.
p=np.array([.611,.352,.037])
post=[]
for delay,afp in [(1.02,1.08),(1.17,1.52),(1.3,2.38)]:
 x=p*np.array([1.,delay*afp,delay])
 post.append(x/x.sum())
print("Mansouri, Lekjaa, remaining",np.round(post,4))
print("Weighted",np.round(np.average(post,weights=[.33,.47,.20],axis=0),4))
# 251. Korea vs China on listed date Sep 30. Final on Oct 3.
# Begin with an independent estimate of South Korea's chance of
# advancing. Vary how often the date does not identify the decisive
# game. Only if the date fails to identify the relevant match do we
# need to consider final opponents or a China win in the final.
values=[]
for advance,err in [(.68,.15),(.77,.046),(.85,.012)]:
 values.append(1-err*(1-advance))
print("Korea",np.round(values,4),round(np.average(values,weights=[.15,.55,.30]),4))
