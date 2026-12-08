from pathlib import Path
import sys,json,gzip,xml.etree.ElementTree as ET
import pandas as pd,numpy as np
ROOT=Path(__file__).resolve().parents[1];B=Path(sys.argv[1]);checks=[]
def counts(p):
 p=Path(p);p=p if p.exists() else p.with_name(p.name+'.gz')
 r=ET.parse(gzip.open(p,'rb') if p.suffix=='.gz' else p).getroot();s=list(r.iter('testsuite'));return {k:sum(int(x.attrib.get(k,0)) for x in s) for k in ['tests','failures','errors','skipped']}
for v in ['A','B']:
 p=f'01_reproduction/regression_{v}.xml';want=counts(ROOT/'revision_validation'/p);got=counts(B/p);checks.append(dict(check='regression_'+v,expected=want,actual=got,passed=want==got))
for f,key,a,b in [('feature_verification.csv',['case','setting','family','feature'],'reference','backend'),('matrix_verification.csv',None,None,None)]:
 d=pd.read_csv(B/'02_reference_tests'/f);src=ROOT/'revision_validation/02_reference_tests'/f
 if not src.exists():src=src.with_name(src.name+'.gz')
 original=pd.read_csv(src);checks.append(dict(check=f,expected_rows=len(original),actual_rows=len(d),passed=len(d)==len(original) and bool(d.passed.all())))
for path in ['03_mathematical_analysis/glszm_analytical_verification.csv','03_mathematical_analysis/physical_volume_verification.csv','01_reproduction/nearest_equivalence_features.csv']:
 d=pd.read_csv(B/path);src=ROOT/'revision_validation'/path
 if not src.exists():src=src.with_name(src.name+'.gz')
 o=pd.read_csv(src);q=d[d.family.isin(['glrlm','gldm','glszm'])] if 'family' in d else d
 checks.append(dict(check=path,expected_rows=len(o),actual_rows=len(d),passed=len(o)==len(d) and bool(q.passed.all())))
(B/'01_reproduction/release_software_checks.json').write_text(json.dumps(checks,indent=2));assert all(c['passed'] for c in checks),checks
print(json.dumps(checks,indent=2))
