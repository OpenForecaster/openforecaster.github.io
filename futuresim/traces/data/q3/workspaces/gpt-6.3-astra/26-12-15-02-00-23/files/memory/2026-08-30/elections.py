"""August 30. Reported 45.5-41.1-6 poll predates Shimoji endorsement. Vary the net transfer and ongoing swing to Koja given local opposition to the national deal."""
from statistics import NormalDist,mean
for sd in [5,6.7,8]:
    p=mean(NormalDist(0,sd).cdf(4.4-drift-6*transfer) for drift in [0,2.4,4.8] for transfer in [.08,.40,.70])
    print(sd, 'Tamaki',p*.997,'Koja',(1-p)*.997)
