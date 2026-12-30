(day,ids)=>{
const key='forecast'+day,put=(k,v)=>store(key+k,v),get=k=>load(key+k)
return {
search:async(queries,nres=5,from=day)=>{
let ar=Object.entries(queries);
for(let j=0;j<ar.length;j+=4){
await Promise.all(ar.slice(j,j+4).map(async([k,q])=>{
let args={max_results:nres,from_date:from,to_date:day,...(typeof q=='string'?{query:q}:q)}
let r=await tools.mcp__forecast__search_news(args);let s=r.structuredContent?.result??r.content[0]?.text;put('r'+k,s);
let items=s.split(/═══ \[\d+\] ═+/).slice(1).map(a=>[a.match(/HEADLINE: (.+)/)?.[1]?.trim(),a.match(/SOURCE: ([^\n]+)/)?.[1],a.match(/PUBLISHED: (.{10})/)?.[1],(a.split(/\nURL: [^\n]+/)[1]||'').trim().replace(/\s+/g,' '),a.match(/URL: (.+)/)?.[1]]);
put('i'+k,items);put('a'+k,args);put('keys',[...(get('keys')||[]),k]);text(k+' '+(items.length?items.map(([t,h,p,b],i)=>i+' '+h+' '+p.slice(5)+' '+t?.slice(0,89)).join('\n'):s.slice(0,37))+' '+s.slice(-43))
}))}},
sel:(obj,n=700)=>{for(let [k,ii] of Object.entries(obj))for(let i of ii){let o=get('i'+k)?.[i]; if(o)text(k+'#'+i+' '+o[1]+' '+o[3].slice(0,n))}},
hits:k=>get('i'+k), src:(k,i=0)=>get('i'+k)?.[i]?.[3]||'',
save:async()=>{let keys=get('keys')||[],sources=Object.fromEntries(keys.map(k=>[k,{...get('a'+k),hits:get('i'+k).map(([headline,source,published,body,url])=>({headline,source,published,url}))}]))
text([keys.length+' searches',Object.values(sources).map(o=>o.hits.length).reduce((a,b)=>a+b,0)+' results'])
let r=await tools.exec_command({cmd:"mkdir -p memory/"+day+"; cat > memory/"+day+"/sources.json <<'EOF'\n"+JSON.stringify(sources,null,1)+"\nEOF"});if(r.exit_code)text(r)},
submit:async preds=>{let done=get('done')||{},cnt=0
for(let [i,p] of Object.entries(preds)){let q=ids[i],s=Object.values(p).reduce((a,b)=>a+b,0);if(!q||q==='126882'||!Object.keys(p).length||Object.keys(p).length>5||s>1.00000001||Math.min(...Object.values(p))<=0||Object.keys(p).some(x=>['unknown','other','tbd','n/a'].includes(x.toLowerCase())))throw Error(i+' '+q+' '+s);
if(s>1){let k=Object.keys(p).pop();p[k]=+(p[k]-.000001).toFixed(6)}
let r=await tools.mcp__forecast__submit_forecasts({question_id:q,outcomes:p});let t=r.structuredContent?.result??r.content[0]?.text;
if(!t?.includes('Prediction recorded for question '+q+':'))text([q,t]);else{done[q]=p;cnt++}
}
put('done',done);text(['accepted',cnt,'total',Object.keys(done).length]);let t=await tools.exec_command({cmd:"mkdir -p memory/"+day+"; cat > memory/"+day+"/changes.json <<'EOF'\n"+JSON.stringify(done,null,1)+"\nEOF"});if(t.exit_code)text(t)}
}}
