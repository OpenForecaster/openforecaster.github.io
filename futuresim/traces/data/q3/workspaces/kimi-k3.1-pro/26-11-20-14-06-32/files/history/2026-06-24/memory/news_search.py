#!/usr/bin/env python3
"""Search the local date-capped article corpus without external web access."""
import json, re, argparse, pathlib
p=argparse.ArgumentParser()
p.add_argument('terms',nargs='+')
p.add_argument('--or',dest='any',action='store_true')
p.add_argument('--content',action='store_true')
p.add_argument('--max',type=int,default=20)
p.add_argument('--chars',type=int,default=1400)
p.add_argument('--source')
a=p.parse_args()
arts=[]
for f in pathlib.Path('/agent/workspace/articles').glob('*/*/*/articles.jsonl'):
    arts.extend(json.loads(line) for line in f.open(encoding='utf-8'))
terms=[t.lower() for t in a.terms]
def matches(art):
    txt=(str(art.get('title') or '')+' '+str(art.get('content') or '')).lower()
    op=any if a.any else all
    return op(t in txt for t in terms) and (not a.source or a.source in art.get('source',''))
for art in sorted(filter(matches,arts),key=lambda x:str(x.get('date_publish') or ''),reverse=True)[:a.max]:
    print('\n###',art.get('date_publish'),art.get('source'),art.get('title'))
    print(art.get('url'))
    if a.content: print(str(art.get('content') or '')[:a.chars].replace('\n',' '))
print('\nMATCHES',len(list(filter(matches,arts))))
