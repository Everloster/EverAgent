import json
from pathlib import Path
# Published table: Nano, Super, Namazu Small. Scores from the 2026-11-25 announcement.
groups={
'web': [('BrowseComp',29.3,36.1,73.5),('BrowseComp-plus',33.,38.2,50.1),('DeepSearchQA',70.7,65.4,84.3),('FRAMES',82.2,86.,85.),('SealQA',37.3,50.1,43.4),('BRIGHT',24.2,30.5,30.8),('HealthBench',47.5,53.7,40.6),('ResearchQA',56.1,57.8,57.5),('Genetic Diseases QA',63.5,73.8,73.9)],
'grounding_instruction': [('LongBench v2',44.3,53.1,45.7),('LLM-jp LongBench',67.,60.,86.),('LongBench-Cite',67.4,68.3,80.2),('ALCE',44.8,47.1,60.2),('TMG-CQA',51.4,54.4,75.8),('FaithEval',51.2,59.1,78.3),('IFBench',73.,75.,75.5),('JFBench',32.2,34.4,35.)],
'knowledge': [('AA-Omniscience',27.3,32.5,44.8),('TruthfulQA',86.1,89.1,88.9),('SimpleQA Verified',9.1,18.1,6.8),('Japanese SimpleQA',9.2,24.9,8.),('MedRECT jp',50.7,65.7,61.1),('MedRECT en',68.5,73.6,72.1),('JMLE',88.,95.2,92.),('lawqa_jp',42.1,63.6,52.1)]}
models=('Nano','Super','Namazu Small')
def means(rows):return {m:round(sum(r[i+1] for r in rows)/len(rows),4) for i,m in enumerate(models)}
allrows=sum(groups.values(),[]);assert len(allrows)==25
out={'source_url':'https://sakana.ai/namazu-small/','scope':'arithmetic reanalysis of published rounded scores; no model execution','equal_benchmark':means(allrows),'by_category':{k:means(v) for k,v in groups.items()},'namazu_wins_over_super':sum(r[3]>r[2] for r in allrows),'namazu_losses_to_super':sum(r[3]<r[2] for r in allrows),'equal_category':{m:round(sum(means(v)[m] for v in groups.values())/3,4) for m in models}}
print(json.dumps(out,ensure_ascii=False,indent=2))
