"""Recreate the archived post hoc input selection and execute its diagnostic chain."""
from pathlib import Path
import sys,subprocess,pandas as pd
B=Path(sys.argv[1]);A=B/'07_statistics/ngtdm_extreme_value_audit';A.mkdir(parents=True,exist_ok=True);(A/'checkpoints').mkdir(exist_ok=True)
parts=[]
for c in pd.read_csv(B/'07_statistics/all_feature_errors.csv',chunksize=100000):parts.append(c[c.family=='ngtdm'])
pd.concat(parts,ignore_index=True).to_csv(A/'ngtdm_existing_observations.csv',index=False)
for name in ['diagnose','diagnose_additional_extremes','analyze','verify_fixtures','isolated_sensitivity','extra_summaries']:
 print('Post hoc NGTDM:',name,flush=True);subprocess.run([sys.executable,A/'src'/f'{name}.py'],check=True)
