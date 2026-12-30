async day=>{
const r=await tools.exec_command({cmd:"python memory/check_changes.py "+day+" >/dev/null && cat memory/updates_"+day+".json"}); if(r.exit_code){text(r.output);return}
let changes=JSON.parse(r.output),accepted=[],errors=[];
for(let c of changes){
let t=await tools.mcp__forecast__submit_forecasts(c);let msg=t.structuredContent?.result??t.content[0]?.text;
if(!t.isError&&msg?.startsWith('Prediction recorded for question '+c.question_id+':'))accepted.push(c.question_id);else errors.push([c.question_id,msg])
}text({accepted,errors});
text(await tools.exec_command({cmd:`python memory/check_changes.py ${day} --record && python memory/daily.py ${day} --export && mkdir -p /mnt/data && cp memory/forecasts_${day}.csv /mnt/data/forecasts_${day}.csv && cmp memory/forecasts_${day}.csv /mnt/data/forecasts_${day}.csv`}))}
