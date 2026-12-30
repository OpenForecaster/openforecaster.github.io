"""One local screen for the remaining dates. Check each topic against new evidence."""
import sys,re
sys.path.insert(0,'memory')
from today import *
patterns={
 'rackets':r'\bsindhu\b|chiu pin|pin.chian|chen yu.?fei|watanabe|sivasangari|siva sangari|muhammad irfan|irfan muhammad|ashab irfan|eain yow|noor zaman|alex lau|rachel arnold|anahat|abhay singh|squash (?:men|women|single|semi|final)|(?:asian games|asiad).{0,55}(?:squash|badminton)|(?:badminton|squash).{0,65}(?:singles|asiad|asian games)',
 'bracket':r'\bu[ -]?23\b|(?:asian games|asiad).{0,80}(?:soccer|football)|(?:quarter.?final|last.?eight|semifinal|semi-final).{0,60}(?:china|south korea|thailand|uzbekistan|vietnam|japan)|(?:china|thailand|korea|uzbekistan|japan).{0,55}(?:soccer|football|quarter.?finals?|last.?eight|semi.?finals?)|javelin|pathirage|arshad nadeem|rohit yadav|yash.?vir singh',
 'nations':r'abu far[ck]h?i|knight.{0,30}israel|troy parrott|debrecen|hallgrimsson|mbappe|lukebakio|van bommel|de bruyne|mika godts|kounde|maignan|zidane|dembele|nations league|(?:belgium|france|israel|ireland).{0,46}(?:injury|squad|withdrawal|absence|football|training|lineup|player|coach|team)',
 'foreign':r'ramallah|representative office|diplomatic status|revoke.{0,20}diplomat|(?:dutch|netherlands|ireland|canada|britain|belgi\w+|france).{0,50}(?:jerusalem|consulate|sanction.{0,30}israel|settlement (?:good|produce|import|trade|ban)|israel.{0,25}sanction)|(?:foreign ministry|envoy|ramallah|settlement goods|consulate|israel.{0,10}diplomat).{1,40}(?:dutch|britain|netherlands|canada|ireland|belgi\w+)|dutch.{0,19}(?:ban|ramallah)|lekjaa|lakjaa|fouzi|mansouri|bensaid|king mohammed|pam party|istiqlal|authenticity and modernity|benkirane|morocc\w+.{0,55}(?:prime minister|election|votes|coalition|palace|seat)',
 'law':r'\bchrista\b|\bpike\b|tennessee.{0,45}(?:execution|death row|lethal injection|court rules)|uthmeier|chatgpt|openai.{0,100}(?:safety|suit|suicid|complaint|lawsuit|injunction|court|sued|development)|(?:attorney general|petition|state|sues|lawsuit|filing|complaint).{0,75}openai',
 'f1':r'fernando alonso|aston martin|tsunoda|ocon\b|jak crawford|lance stroll|f1.{0,52}2027'
}
p={k:re.compile(v) for k,v in patterns.items()}
for i,a in unique():
    b=norm((a['title'] or '')+' '+(a['content'] or '').replace('\n',' '))
    for k,q in p.items():
        m=q.search(b)
        if m:print(i,k,m.group()[:33],(a['title'] or '')[:85])
