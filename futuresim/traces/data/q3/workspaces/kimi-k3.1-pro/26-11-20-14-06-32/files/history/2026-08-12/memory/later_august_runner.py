"""Request a bounded batch of later-August forecast submissions; inspect replies."""
import json
from pathlib import Path
outdir=Path('/agent/workspace/memory/pending_later_august')
outdir.mkdir(exist_ok=True)
planner=[]
planner.append(json.dumps({'question_id':'229258','outcomes':{'Iga Świątek':.43,'Elina Svitolina':.21,'Elena Rybakina':.20,'Coco Gauff':.16}},ensure_ascii=False))
for q,p in [
 ('855662',{'US Open':.77,'Cincinnati Open':.005,'Winston-Salem Open':.06,'National Bank Open (Montreal)':.005,'Laver Cup':.025}),
 ('772246',{'Errani and Vavassori':.025,'Swiatek and Ruud':.025,'Andreeva and Medvedev':.005,'Rybakina and Fritz':.015,'Navarro and Sinner':.005}),
 ('72132',{'Nottingham Forest':.41,'Draw':.28,'Leeds United':.31}),
 ('53266',{'Bruno Fernandes':.73,'Declan Rice':.12,'Erling Haaland':.06,'Gabriel Magalhães':.025,'David Raya':.01}),
 ('450664',{'Juventus':.24,'Manchester United':.15,'Galatasaray':.10,'Inter Milan':.025}),
 ('876325',{'Manchester City':.32,'Real Madrid':.12,'Paris Saint-Germain':.02,'Bayern Munich':.005}),
 ('222955',{'Manchester City':.68,'Arsenal':.05,'Real Madrid':.025,'Liverpool':.035,'Paris Saint-Germain':.015}),
 ('22056',{'Karsten Warholm':.47,'Alison dos Santos':.43,'Rai Benjamin':.04,'Ezekiel Nathaniel':.035,'Abderrahman Samba':.02}),
 ('354508',{'Melissa Jefferson-Wooden':.38,'Julien Alfred':.23,"Sha'Carri Richardson":.15,'Shericka Jackson':.12,'Elaine Thompson-Herah':.07}),
]:
 print('PAYLOAD',json.dumps({'question_id':q,'outcomes':p},ensure_ascii=False))
 print('SUM',sum(p.values()),'COUNT',len(p))
