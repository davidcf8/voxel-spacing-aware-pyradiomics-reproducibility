"""Additional archive/new-result checks; preserve differences and exit nonzero."""
from pathlib import Path
import argparse,csv,json,hashlib,time
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser();p.add_argument('analysis_root',type=Path);args=p.parse_args();B=args.analysis_root
catalog=list(csv.DictReader((ROOT/'manifests/source_to_release.csv').open()))
# Platform-dependent timings and memory are deliberately recorded separately.
exclude={'seconds','process_high_water_bytes'}
prefixes=('01_reproduction/nearest_equivalence_features.csv','01_reproduction/physical_benchmark_integer_nn_equivalence.csv','02_reference_tests/','03_mathematical_analysis/','05_weighting_analysis/','06_continuity/','07_statistics/ngtdm_extreme_value_audit/')
checks=[];start=time.monotonic()
for row in catalog:
 rel=row['expanded_path'].removeprefix('revision_validation/')
 if not rel.startswith(prefixes) or not rel.endswith('.csv'):continue
 if rel=='02_reference_tests/initial_reference_discrepancies.csv':continue # Historical development diagnostic, not a current pipeline output.
 if not (B/rel).is_file():
  checks.append(dict(file=rel,passed=False,discrepancy='Expected regenerated table missing'));continue
 # Only comparison/analysis outputs; no local build logs or checkpoints.
 old=ROOT/row['release_path'];new=B/rel
 a=pd.read_csv(old);b=pd.read_csv(new);cols=[c for c in a.columns if c not in exclude]
 result=dict(file=rel,archived_rows=len(a),new_rows=len(b),ignored_columns=sorted(set(a.columns)&exclude),new_sha256=hashlib.sha256(new.read_bytes()).hexdigest())
 try:
  assert list(a.columns)==list(b.columns),'Column schema differs'
  pd.testing.assert_frame_equal(a[cols],b[cols],check_exact=False,rtol=1e-8,atol=1e-10,check_dtype=False)
  result['passed']=True
  numeric=[c for c in cols if pd.api.types.is_numeric_dtype(a[c]) and pd.api.types.is_numeric_dtype(b[c]) and not pd.api.types.is_bool_dtype(a[c])]
  maximum=(a[numeric]-b[numeric]).abs().max().max() if numeric else 0
  result['maximum_absolute_numeric_difference']=None if pd.isna(maximum) else float(maximum)
 except (AssertionError,ValueError) as e:result.update(passed=False,discrepancy=str(e)[:2000])
 checks.append(result)
report=dict(scope='Existing non-timing verification, mathematical, weighting, continuity and post hoc NGTDM tables',rtol=1e-8,atol=1e-10,seconds=time.monotonic()-start,checks=checks)
assert checks,'No regenerated tables found'
(B/'additional_analysis_comparison.json').write_text(json.dumps(report,indent=2));print('Tables compared:',len(checks),'passed:',sum(x['passed'] for x in checks))
if not all(x['passed'] for x in checks):raise SystemExit('Differences retained in additional_analysis_comparison.json')
