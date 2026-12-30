"""3-0 lead with the second leg away in Linz. Conventional extra time and penalties.
The 18 August market fit gave 1.856 to .922 goals at home. Move .49 either way
for the venue, then allow for a different style due to the aggregate score."""
from scipy.stats import skellam
def progress(a,b):
    et=skellam.sf(0,a/3,b/3)+.50*skellam.pmf(0,a/3,b/3)
    return skellam.sf(-3,a,b)+et*skellam.pmf(-3,a,b)
p=0
for a,b,w in [(1.43,1.55,.4),(1.19,1.78,.32),(1.66,1.69,.2),(.98,2.16,.08)]:
    p+=progress(a,b)*w
    print(a,b,progress(a,b))
print('Champions League',p)
