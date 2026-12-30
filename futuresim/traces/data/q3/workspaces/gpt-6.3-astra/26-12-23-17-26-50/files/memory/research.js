day=>{
const run=async(cmd,max=3200)=>text((await tools.exec_command({cmd,max_output_tokens:max})).output)
const art=async(indices,limit=1100,regex="")=>await run(`python - <<'PY'
import json,re
a=list(map(json.loads,open('articles/${day.replaceAll('-','/')}/articles.jsonl')))
for i in [${indices}]:
 x=a[i]
 if x['date_publish']>'${day}': continue
 raw=x['content'] or ''
 pattern=r"""${regex}"""
 b=raw if not pattern else ' '.join(s for s in re.split(r'(?<=[.!?]) |\\n',raw) if re.search(pattern,s,re.I))
 print(i,x['date_publish'],x['title'][:140],b[:${limit}])
PY`,4800)
const search=async (q,n=5,earliest=day) => {
 let queue=Object.entries(q);
 async function next(){
 while(queue.length){
 let [k,query]=queue.shift();let args={query,max_results:n,to_date:day};if(earliest)args.from_date=earliest;
 let a=await tools.mcp__forecast__search_news(args);let r=a.structuredContent?.result??a.content[0]?.text??'';
 store(day+k,{query,r});text([k,r.slice(0,20),r.slice(-30)]);
 }
 }
 await Promise.all([next(),next()]);
 store(day+'keys',[...new Set([...(load(day+'keys')??[]),...Object.keys(q)])])
}
const part=(k,n=1,chars=2400,start=0)=>text((load(day+k).r.split('HEADLINE: ')[n]??'').split('═══')[0].slice(start,chars+start))
const see=(keys,lim=240,n=4,rg=null)=>{for(let k of keys.toString().split(/[, ]+/)){let r=load(day+k)?.r;if(!r){text('missing '+k);continue}; text('---'+k); let res=r.split('HEADLINE: ').slice(1,n+1); for(let item of res){let title=item.split('\n')[0],dt=item.split('PUBLISHED: ')[1]?.slice(0,10),b=item.split(/URL: [^\n]+\n/)[1]?.split('Searches remaining')[0].split('═══')[0].replace(/\s+/g,' '); if(rg)b=(b?.split(/(?<=[.!?]) /).filter(s=>rg.test(s))||[]).join(' ');text(dt+' '+title+' '+b?.slice(0,lim)+'\n')} }}
const save=async()=>{let sources={};for(let k of load(day+'keys')??[]){let s=load(day+k);if(!s)continue; sources[k]={query:s.query,results:s.r.split("HEADLINE: ").slice(1).map(body=>({title:body.split('\n')[0],url:body.match(/URL: ([^\n]+)/)?.[1],date:body.match(/PUBLISHED: (.*?) \|/)?.[1]}))}};text(Object.keys(sources).length);text(await tools.exec_command({cmd:"cat > memory/sources_"+day+".json <<'JSONDATA'\n"+JSON.stringify(sources,null,1)+"\nJSONDATA"}))}
return {run,art,search,part,see,save}
}
