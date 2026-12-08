"""Compare a new full extraction with archived values, excluding platform timings."""
from pathlib import Path
import json,sys
import pandas as pd,numpy as np
R=Path(__file__).resolve().parents[1];B=Path(sys.argv[1]);checks=[]
for rel,keys,cols in [('04_physical_phantoms/full/features.csv',['object','sz','sy','sx','bin_width','discretization','method','feature'],['value']),('07_statistics/paired_bootstrap_feature_effects.csv',['feature','method'],['delta_mae','ci_low','ci_high'])]:
 src=R/'revision_validation'/rel
 if not src.exists():src=src.with_name(src.name+'.gz')
 if rel.endswith('features.csv'):
  # Both consolidators preserve deterministic sorted checkpoint/method order.
  old=pd.read_csv(src,chunksize=100000);new=pd.read_csv(B/rel,chunksize=100000);count=0
  from itertools import zip_longest
  for a,b in zip_longest(old,new):
   assert a is not None and b is not None
   assert a[keys].equals(b[keys]),'Feature key ordering differs; inspect before comparison'
   np.testing.assert_allclose(a[cols],b[cols],rtol=1e-8,atol=1e-10,equal_nan=True);count+=len(a)
 else:
  a=pd.read_csv(src).sort_values(keys);b=pd.read_csv(B/rel).sort_values(keys);assert a[keys].reset_index(drop=True).equals(b[keys].reset_index(drop=True));np.testing.assert_allclose(a[cols],b[cols],rtol=1e-8,atol=1e-10,equal_nan=True);count=len(a)
 checks.append(dict(file=rel,rows=count,passed=True))
(B/'full_comparison.json').write_text(json.dumps(checks,indent=2));print(checks)
