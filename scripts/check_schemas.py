from pathlib import Path
import csv,gzip,json,sys
R=Path(__file__).resolve().parents[1]
checks=[]
for spec in json.loads((R/'manifests/csv_schemas.json').read_text()):
 p=R/spec['file'];f=gzip.open(p,'rt',newline='') if p.suffix=='.gz' else p.open(newline='')
 with f:
  rows=csv.reader(f);header=next(rows,[]);n=0
  for row in rows:
   if len(row)!=len(header):raise ValueError(f'Column count mismatch in {p} row {n+2}')
   n+=1
 passed=header==spec['columns'] and n==spec['rows'];checks.append(dict(file=spec['file'],rows=n,passed=passed))
 if not passed:raise ValueError('Schema mismatch: '+spec['file'])
print(json.dumps(dict(csv_files=len(checks),rows=sum(c['rows'] for c in checks),all_passed=True)))
