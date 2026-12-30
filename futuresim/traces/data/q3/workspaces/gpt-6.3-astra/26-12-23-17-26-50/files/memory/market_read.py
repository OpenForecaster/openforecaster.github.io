import csv,re,html,sys,json
# Keep June 24 research indices stable when the market reorders.
byid={r["qid"]:r for r in csv.DictReader(open("market.csv"))}
m=[byid[r["Question ID"]] for r in csv.DictReader(open("memory/forecasts_2026-06-24.csv",encoding="utf-8-sig")) if r["Question ID"] in byid]
def clean(s):return re.sub(r'\s+',' ',html.unescape(re.sub('<.*?>','',s)))
if __name__=="__main__":
 for r in sys.argv[1:]:
  a,b=map(int,r.split('-')) if '-' in r else [int(r)]*2
  for i in range(a,b+1):
   x=m[i]
   print(i,x['qid'],x['title'],x['background'],clean(x['resolution_criteria']))
