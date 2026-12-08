from pathlib import Path
import sys,importlib.util,json
import pandas as pd,numpy as np
B=Path(sys.argv[1]);p=B/'01_reproduction/archive_copy/rerun_experiments.py';spec=importlib.util.spec_from_file_location('legacy',p);m=importlib.util.module_from_spec(spec);sys.modules[spec.name]=m;spec.loader.exec_module(m)
a=m.BuildInfo('upstream',m.BUILD_ROOT/'pyradiomics_upstream_original',False,[],Path(sys.executable));b=m.BuildInfo('modified',m.BUILD_ROOT/'pyradiomics_paper_overlay',True,[],Path(sys.executable));worker=m.write_worker();out=m.run_synthetic_validation(a,b,worker,False)
back=pd.read_csv(out/'comparison_backward_compatibility.csv');iso=pd.read_csv(out/'comparison_isotropic_sanity.csv')
assert np.allclose(back.original,back.modified_default,rtol=1e-10,atol=1e-12);assert (iso.abs_diff==0).all()
record=dict(features=len(back),default_mean_abs_difference=float(back.abs_diff.mean()),default_max_abs_difference=float(back.abs_diff.max()),isotropic_features=len(iso),isotropic_max_abs_difference=float(iso.abs_diff.max()),note='Fresh values; historical machine-level roundoff is separately archived; exact zero not required for cross-build default comparison.')
(B/'01_reproduction/fresh_compatibility.json').write_text(json.dumps(record,indent=2));print(json.dumps(record,indent=2))
