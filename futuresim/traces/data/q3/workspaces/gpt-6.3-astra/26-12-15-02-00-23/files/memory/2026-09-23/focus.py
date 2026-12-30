"""Updated local screen after Sep 23. Include short title matches like
'Saudi U-23 lose to South Korea' even when the sport isn't named."""
from pathlib import Path
src=(Path(__file__).parent.parent/'2026-09-22/remaining.py').read_text()
extra=r"""patterns.update({
 'bracket':r'\bu[ -]?23\b|(?:asian games|asiad).{0,80}(?:soccer|football)|(?:group [abcd]|quarter.?final|last.?eight|semifinal|semi-final).{0,60}(?:china|south korea|saudi arabia|uzbekistan|vietnam|japan)|(?:china|uae|iran|south korea|uzbekistan|vietnam|japan).{0,47}(?:group [abcd]|soccer|quarter.?finals?|last.?eight|semi.?finals?)',
 'extra':r'kalshi|tilt.{0,30}olympic|olympic.{0,30}(?:bid|munich|dosb)|berlin withdraw|cologne.{0,37}(?:bid|olympic)|boonson|puripol|thepbiw|xie zhen|tada shuhei|shuhei tada|nishioka|sani.brown|nigerian sprinter|sprinter.{0,32}asian games|100 m heats|puyo|kurihara|tzu.ang|paritosh.{0,50}(?:japan|esport)|mbappe|stroll.{0,22}(?:teammate|aston martin)|formula (?:1|one)|branthwaite|dunne.{0,35}injur|(?:lekjaa|lakjaa|pam |rni |morocc.{1,55}seat|baraka|mansouri|chaouki|istiqlal|benkirane)|ramallah|banning.{0,20}settlement|settlement (?:trade|imports|goods)|anahat|eain yow|noor zaman|squash (?:men|women|single)|sharm[aā].{0,37}(?:last|2027)|kohli.{0,37}(?:last|2027)'
})
"""
exec(src.replace('data=[(i,a,norm',extra+'data=[(i,a,norm'))
