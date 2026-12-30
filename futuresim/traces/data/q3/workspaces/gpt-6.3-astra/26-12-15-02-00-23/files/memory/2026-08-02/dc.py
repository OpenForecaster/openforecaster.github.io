"""Pegula live (6-4, 1-2, on serve). Model chance of winning each game using
estimated hold rates consistent with our pre-match 66% match forecast.
"""
from functools import lru_cache
def tennis_hold(pa,pb,tb):
    @lru_cache(None)
    def game(a,b,serve):
        if a==b==6:return tb
        if a>=6 and a>=b+2:return 1.
        if b>=6 and b>=a+2:return 0.
        p=pa if serve else (1-pb)
        return game(a+1,b,not serve)*p+game(a,b+1,not serve)*(1-p)
    s=game(0,0,True)
    now=game(1,2,True)
    print(pa,pb,tb,'pre-match',round(s**2*(3-2*s),4),'pre-set',round(s,4),'second',round(now,4),'live',round(now+(1-now)*s,4))
for x in [(.745,.68,.55),(.78,.70,.555),(.71,.645,.55),(.725,.695,.525)]:
    tennis_hold(*x)
print('Fritz no-vig market prices',[round(b/(a+b),4) for a,b in [(1.67,2.18),(1.73,2.3)]])
