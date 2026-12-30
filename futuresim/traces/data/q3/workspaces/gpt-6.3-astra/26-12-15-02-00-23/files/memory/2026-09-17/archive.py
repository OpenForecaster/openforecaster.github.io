"""Look for overlooked developments in the local archive through the 17th."""
import json,re
from pathlib import Path
terms={
'senate':(r'Kremlev|Trump Jr|Trump Junior|Don Jr|Bettina Anderson',r'Tillis|Senate Judiciary|Murkowski|Cornyn|Grassley|Cassidy|Paul, R|Collins, R|Lindsey Graham|Hawley|McConnell|Blumenthal|Sen. Kennedy|Senate Republican'),
'squash':(r'Orfi|Hammamy|Sivasan[gk]ar[iy]|Watanabe|Anahat Singh|Abhay Singh|Eain Yow|Noor Zaman',r'squash|PSA (?:[Ww]orld|[Tt]our)'),
'track':(r'Agnes (?:Jebet|Ngetich)|Lilian Kasait|Fotyen Tesfay|Ngetich|Loleo|Gebreselama|Tsigie|Rengeruk|Puripol|Shuhei Tada|Kiryu|Deng Zhijian|Nishioka',r'[Cc]openhagen|[Rr]oad [Rr]unning|[Aa]sian [Gg]ames|[Ss]print|[Hh]alf [Mm]arathon|[0-9]\.9[0-9]|[0-9]0\.0[0-9]'),
'swim':(r'Yu Yiting|Yu Zidi|Ke Wenxi|Ohashi|Ippei Watanabe|Qin Haiyang|Mak Sai Ting|Matsumoto|Mio Narita',r'IM\b|[Mm]edley|[Bb]reaststroke|[Ss]wimmer'),
'soccer':(r'Khalaili|Ferguson|Parrott|Ogbene|Gloukh|Solomon|Ben.Shimon|Hallgr.msson',r'[Dd]ebrecen|[Ii]srael (?:squad|player|coach|manager)|[Ii]reland (?:squad|coach|manager)|Nations League'),
'odi':(r'Kohli|Rohit Sharma|Jadeja|Bumrah|Shami|Rahul',r'(?:last|final|not another|retire|goodbye|sign off).{0,55}(?:world cup|2027)|(?:2027|world cup).{0,55}(?:last|final tournament|retire|sign off|last hurrah)')}
fast=re.compile('|'.join(v[0] for v in terms.values()).encode())
ps={k:[re.compile(e,re.I) for e in v] for k,v in terms.items()}
found=set()
for f in sorted(Path('articles/2026').glob('??/??/articles.jsonl')):
    date='-'.join(f.parts[-4:-1])
    if not '2026-08-15'<=date<='2026-09-17':continue
    for i,ln in enumerate(f.open('rb')):
        if not fast.search(ln):continue
        row=json.loads(ln)
        title=row['title'] or ''
        if title in found:continue
        b=title+' '+(row['content'] or '').replace('\n',' ')
        for k,(p,q) in ps.items():
            first=p.search(b)
            if not first:continue
            second=q.search(b)
            if not second:continue
            m=second if k in ['senate','odi'] else first
            print(k,date[5:],i,title[:65],b[max(m.start()-80,0):m.end()+130])
            found.add(title)
