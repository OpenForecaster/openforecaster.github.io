import sys,re
sys.path.insert(0,'memory')
from today import *
for i,r in unique():
 t=norm(r['title'])
 s=t+' '+norm(r['content'])
 for k,rg in {
 'bank':r'(?:bank of (?:ningbo|china|beijing|singapore|shanghai)|emirates nbd|industrial and commercial bank of china|halkbank|bank muscat|bank of kunlun|banks? (?:over|for) [^.]{0,40}iran|central bank of iraq|banque misr|bessent|ofac\b|iran.{0,50}sanction|sanction.{0,50}iran|sarawak|hazardous.*air quality|fao food|raw sugar|haze emergency|sugar (?:futures|prices)|kalimantan|kuching|serian\b|vegetable oil (?:index|prices))', 
 'politics':r'(?:maga inc\b|donald trump jr\b|tillis|brazilian supreme court|andrei rodrigues|edson fachin|american census|2030 census|noncitizens|judiciary committee[^.]{1,60}trump jr|state filed a complaint against tiktok|suit against tiktok|artemis accords|maga (?:inc|super pac)|netherlands.{0,60}israel|israel.{0,60}netherlands|paxton|talarico|el-sayed|senate ad|statewide ad|ban on israeli|case against tiktok|ramallah.{1,40}office|charges.{0,60}rwand|kalshi|attorney general.{1,65}(openai|chatgpt)|attorney general.{0,36}tiktok|pike.s execution|correctional service|nabih baraka|moroccan election|israeli goods|occupied territories bill|okinawa|immunity.{1,65}hungary|berlin elections|abgeordnetenhaus)',
 'sports':r'(?:sindhu\b|javelin throw|lance stroll|david rudisha|dominic lokinyomo|ingebrigtsen|marcell jacobs|asian games squad|katie douglass|beatrice chebet|wales.*nations league|new shirt sponsor|contract with nike|al nassr star cristiano|baku gp|monza|zverev|tiafoe|nakashima|ben shelton|learner tien|rybakina|alex de minaur|griekspoor|diamond league|alcaraz|mbappe|villa park|nottingham forest|declan rice|us open|nations league|world athletics|valencia|atletico madrid|england squad|ufc 331|at edgbaston|national squash|2026 squash|amina orfi|women.s squash|f1 season|kimi antonelli|grand prix|alexandre pantoja|tsarukyan|sharma.{1,65}world cup|kohli.{1,65}world cup|donnarumma|campeones cup|inter miami\b|champions league final|asian games|deutscher olympischer|shirt deal|\bbetis\b)',
 'diplomacy':r'(?:trilateral talks|peace talks in (?:istanbul|switzerland|geneva|turkey)|peace.{1,40}venue|venue.{1,40}peace|mediation.{1,50}turk|un general assembly.{1,150}aid|peacemaking.{0,40}ukrain|diplomatic status|recognition of palestine|israel.{1,40}diplomat[is]|peace talks|russian.{1,50}ceasefire|humanitarian (?:appeal|conference)|sco summit|ukraine talks|ukraine.{1,45}negotiations|houthi|gulf of aden|north kivu|ituri\b|iran.{1,45}gdp|turk.{1,50}russia|wael (?:nawar|naouar)|boughdiri|naouar|saudi.{1,40}iran|israel.{1,60}ireland|iran.{0,50}economic (?:growth|contraction)|kenya.{0,80}half marathon)',
 'arts':r'(?:emmy awards|primetime emmy|comedy series|the pitt\b|pluribus|venice jury|venice film festival|special jury prize|rhea seehorn|leading actress|comedy emmy)'
 }.items():
  m=re.search(rg,s)
  if m:print(i,k,m.group()[:37],t[:85])
