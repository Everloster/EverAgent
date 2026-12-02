import json
# Conditional arithmetic, not a model or wet-lab replication.
p=0.16;n=20
out={'source_url':'https://www.chaidiscovery.com/news/introducing-chai-2','scope':'illustrate why aggregate design hit rate cannot be used as an independent constant per-target probability','hypothetical_iid_per_design_p':p,'hypothetical_designs_per_target':n,'hypothetical_at_least_one_hit':1-(1-p)**n,'announced_fraction_of_52_targets_with_a_hit':0.50,'announced_designs_per_target':'up to 20, not necessarily 20 for each target'}
print(json.dumps(out,indent=2))
