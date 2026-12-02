import json
# Arithmetic on reported peak positions; this does not simulate fragmentation or identify molecules.
peaks={'a':232.0283,'b':196.0511,'c':189.0238,'d':153.0453}
out={'source_url':'https://deepmind.google/blog/interpreting-mass-spectra-with-google-antigravity','scope':'arithmetic check of published rounded peaks, not chemical validation','matched_peak_fraction':14/19,'reported_intensity_fraction':0.977,'losses_mz':{'a_to_b':round(peaks['a']-peaks['b'],4),'b_to_d':round(peaks['b']-peaks['d'],4),'a_to_c':round(peaks['a']-peaks['c'],4),'c_to_d':round(peaks['c']-peaks['d'],4)},'total_loss_b_path':round((peaks['a']-peaks['b'])+(peaks['b']-peaks['d']),4),'total_loss_c_path':round((peaks['a']-peaks['c'])+(peaks['c']-peaks['d']),4)}
assert out['total_loss_b_path']==out['total_loss_c_path']
print(json.dumps(out,indent=2))
