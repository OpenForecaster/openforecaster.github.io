"""Simulate the incremental effect of the Sep 20 news. All scenario weights and
time deltas are estimates. PR refers to personal improvement in 200 fly only."""
from pathlib import Path
import numpy as np
import math
past=Path(__file__).parent.parent
b=(past/'2026-09-17/updates.py').read_text()
exec(b[b.index('def model('):b.index('# AFP says Ohashi')])
rng=np.random.default_rng(20260920)
n=320000
# Yu Zidi 2:05.08, reported 0.9s improvement in the butterfly, winning by 3.36s.
# Partial transfer from the butterfly leg and general conditioning. For the IM
# vary performance around the previous model with fatigue previously included.
# Three cases from stroke-specific gain to substantial across-the-board progress.
model('Yiting Zidi Matsumoto Narita Ke',[.718,.245,.019,.012,.002],
      [127.39,128.31,130.26,130.57,130.48],[.86,1.11,1.12,1.09,1.13],
      [.978,.992,.96,.96,.37],[[.978,.995,.96,.96,.37]]*3,
      [[0,x,0,0,0] for x in [-.20,-.61,-1.03]],[.32,.46,.22],(0,1,4))
model('Zidi Ke Narita Kobori Yiting',[.795,.142,.033,.018,.007],
      [271.26,274.20,276.91,277.64,273.3],[2.1,2.15,2.5,2.45,1.87],
      [.992,.948,.964,.94,.49],[[.994,.948,.964,.94,.49]]*3,
      [[x,0,0,0,0] for x in [-.42,-1.17,-2.05]],[.32,.46,.22],(0,1,4))
# Al Jazeera confirms a group strike and the duration. Naouar prominent
# in coverage with a reported loss of over 20kg and episodes of fainting.
# Separate concern about Henchiri needing surgery. Allow for a coordinated
# suspension where more than one person could be named in the coverage.
multi=np.array([.624,.134,.125,.117])
cases=multi*np.array([[1.25,1.43,1,1],[1.96,1.36,1,1],[3.3,1.13,1,1]])
print('Naouar Henchiri Boughdiri Channoufi',np.average(
    cases/cases.sum(axis=1,keepdims=True),weights=[.23,.54,.23],axis=0).round(4))
# Irish Times, two new midfield injury doubts, offset by Parrott rested,
# Moylan two goals and assist, Kelleher clean sheet. Earlier Lawal injury
# already modeled. Change in xG for marginal players, no change to starters.
b=(past/'2026-09-06/sport.py').read_text()
exec(b[b.index('def soccer'):b.index('for label,prior')])
prematch=np.array([.393,.342,.265])
p=prematch+soccer(1.411+.01-.006,1.267-.022+.015)-soccer(1.411,1.267)
print('Israel Ireland draw',p.round(4))
# Recondition on Turkey being signatory #71. Leave mass for unlisted countries.
print('Kenya Vietnam Costa Rica Indonesia', (np.array([.049,.044,.037,.036])/(1-.064)).round(4))
