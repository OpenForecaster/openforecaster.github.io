import csv,re,html,sys
def clean(s):return ' '.join(html.unescape(re.sub('<[^>]+>', ' ',s)).split())
r=list(csv.DictReader(open('market.csv')))
if __name__=='__main__':
 for i in range(int(sys.argv[1]),int(sys.argv[2])+1):
  x=r[i];print(i,x['qid'],x['resolution_date'][5:],x['title'],x['answer_type']);print(clean(x['background']));print(clean(x['resolution_criteria']))
