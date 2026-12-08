#!/usr/bin/env python3
"""Public release workflows. Archived evidence is read-only; outputs live under .runs/."""
from pathlib import Path
import argparse,csv,gzip,hashlib,importlib.util,json,os,shutil,subprocess,sys,tarfile,time,urllib.request
ROOT=Path(__file__).resolve().parents[1]
COMMIT='8ed579383b44806651c463d5e691f3b2b57522ab'
os.environ.update(OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS='1',PYTHONNOUSERSITE='1',MPLBACKEND='Agg')
os.environ.pop('PYTHONPATH',None)
def sha(p):
 h=hashlib.sha256()
 with Path(p).open('rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
def record(run,event):
 (run/'logs').mkdir(parents=True,exist_ok=True)
 with (run/'logs/execution.jsonl').open('a') as f:f.write(json.dumps(event)+'\n')
def command(run,args,label,cwd=None,timeout=None):
 print(label,flush=True);start=time.monotonic();log=run/'logs'/f'{label}.log';log.parent.mkdir(parents=True,exist_ok=True)
 env=os.environ.copy();env['MPLCONFIGDIR']=str(run/'.mpl-cache')
 import psutil,signal
 peak=0;limit=int(os.environ.get('VS_MAX_RSS_MIB','8192'))*1024**2;reason=None
 with log.open('w') as f:
  p=subprocess.Popen([str(x) for x in args],cwd=cwd or ROOT,env=env,stdout=f,stderr=subprocess.STDOUT,start_new_session=True)
  while p.poll() is None:
   try:
    process=psutil.Process(p.pid);rss=sum(q.memory_info().rss for q in [process]+process.children(recursive=True) if q.is_running());peak=max(peak,rss)
   except (psutil.NoSuchProcess,psutil.AccessDenied):rss=0
   if rss>limit or (timeout is not None and time.monotonic()-start>timeout):
    reason='RSS ceiling exceeded' if rss>limit else 'timeout';os.killpg(p.pid,signal.SIGTERM)
    try:p.wait(timeout=3)
    except subprocess.TimeoutExpired:os.killpg(p.pid,signal.SIGKILL);p.wait()
    break
   time.sleep(.25)
  code=p.wait() if reason is None else 124
 record(run,dict(stage=label,command=[str(x) for x in args],returncode=code,seconds=time.monotonic()-start,supervisor_peak_process_tree_rss_bytes=peak,rss_ceiling_bytes=limit,termination_reason=reason))
 if code:raise RuntimeError(f'{label} failed ({code}); see {log}')
def integrity():
 p=ROOT/'manifests/release_files.csv'
 if not p.exists():raise RuntimeError('Release file manifest is missing')
 rows=list(csv.DictReader(p.open()));bad=[]
 for r in rows:
  f=ROOT/r['file']
  if not f.is_file() or sha(f)!=r['sha256']:bad.append(r['file'])
 if bad:raise RuntimeError('Integrity mismatches: '+', '.join(bad))
 return dict(files_checked=len(rows),mismatches=bad)
def prepare(name,archived=False):
 if not name or Path(name).name!=name:raise ValueError('Run name must be a single directory name')
 run=ROOT/'.runs'/name;base=run/'revision_validation';base.mkdir(parents=True,exist_ok=True)
 marker=run/'run_kind.json';kind='archived-analysis' if archived else 'new-execution'
 if marker.exists() and json.loads(marker.read_text())['kind']!=kind:raise RuntimeError('Use a distinct --run name for archived analysis and new execution')
 catalog=list(csv.DictReader((ROOT/'manifests/source_to_release.csv').open()))
 scientific=[r for r in catalog if r['expanded_path'].endswith('.py') or '/configs/' in r['expanded_path'] or r['expanded_path'].startswith('implementation/')]
 fingerprint=hashlib.sha256(json.dumps([(r['expanded_path'],r['expanded_sha256']) for r in scientific],sort_keys=True).encode()+b''.join(p.read_bytes() for p in sorted((ROOT/'scripts').glob('*.py')))+(ROOT/'manifests/upstream_source.json').read_bytes()).hexdigest()
 if marker.exists():
  previous=json.loads(marker.read_text())
  if previous.get('fingerprint') not in [None,fingerprint]:raise RuntimeError('Source/configuration changed; use a new --run directory to avoid stale checkpoints')
 marker.write_text(json.dumps(dict(kind=kind,fingerprint=fingerprint)))
 for d in ['logs','01_reproduction','02_reference_tests','03_mathematical_analysis','04_physical_phantoms','05_weighting_analysis','06_continuity/checkpoints','07_statistics','09_profiling','10_figures','11_tables','13_final_results_consolidation/logs','13_final_results_consolidation/checkpoints','07_statistics/ngtdm_extreme_value_audit/checkpoints']:(base/d).mkdir(parents=True,exist_ok=True)
 for r in csv.DictReader((ROOT/'manifests/source_to_release.csv').open()):
  rel=Path(r['expanded_path'])
  if rel.parts[0]!='revision_validation':continue
  local=Path(*rel.parts[1:]);iscode=(local.parts[0] in ['src','configs','tests'] or ('src' in local.parts and local.suffix=='.py') or ('analysis_scripts' in local.parts and local.suffix=='.py'))
  if not archived and not iscode:continue
  dst=base/local
  if dst.exists():continue
  dst.parent.mkdir(parents=True,exist_ok=True)
  src=ROOT/r['release_path']
  if r['compression']=='gzip':
   with gzip.open(src,'rb') as fi,dst.open('wb') as fo:shutil.copyfileobj(fi,fo)
  else:shutil.copy2(src,dst)
  if sha(dst)!=r['expanded_sha256']:raise RuntimeError('Expanded checksum mismatch '+str(local))
 # Legacy architecture is reconstructed without storing duplicate implementation snapshots.
 legacy=base/'01_reproduction/archive_copy';legacy.mkdir(parents=True,exist_ok=True)
 for r in csv.DictReader((ROOT/'manifests/source_to_release.csv').open()):
  if r['origin']!='published':continue
  rel=Path(r['source']);dst=legacy/rel
  if not dst.exists():
   dst.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(ROOT/r['release_path'],dst)
 return run,base

def load_legacy(base):
 p=base/'01_reproduction/archive_copy/rerun_experiments.py';spec=importlib.util.spec_from_file_location('release_legacy_builder',p);m=importlib.util.module_from_spec(spec);sys.modules[spec.name]=m;spec.loader.exec_module(m);return m

def build(run,base):
 m=load_legacy(base);spec=json.loads((ROOT/'manifests/upstream_source.json').read_text());archive=ROOT/'environment/upstream-source.tar.gz'
 if sha(archive)!=spec['distributed_source_archive_sha256']:raise RuntimeError('Upstream archive checksum mismatch')
 for variant,name in [('A','pyradiomics_upstream_original'),('B','pyradiomics_paper_overlay')]:
  dest=base/'01_reproduction/archive_copy/.repro_build'/name;marker=dest/'release_build_complete.json'
  if marker.exists():
   saved=json.loads(marker.read_text())
   if saved.get('source_archive_sha256')!=spec['distributed_source_archive_sha256']:raise RuntimeError('Build source archive changed; use a new --run')
   if saved['python']!=sys.executable:raise RuntimeError('Build belongs to a different interpreter; use a new --run')
  else:
   if dest.exists():shutil.rmtree(dest) # Only a generated incomplete build in .runs.
   dest.mkdir(parents=True)
   with tarfile.open(archive) as t:
    for member in t.getmembers():
     if not member.isfile() or not (dest/member.name).resolve().is_relative_to(dest.resolve()):raise RuntimeError('Unsafe source archive')
    t.extractall(dest)
   for r in spec['files']:
    if sha(dest/r['file'])!=r['sha256']:raise RuntimeError('Upstream source differs before overlay')
   if variant=='B':m.overlay_implementation(dest)
   m.write_build_helpers(dest) # Historical packaging/version helper only; scientific Python/C is untouched.
   command(run,[sys.executable,'setup.py','build_ext','--inplace'],'build_'+variant,cwd=dest)
   marker.write_text(json.dumps(dict(python=sys.executable,upstream_commit=COMMIT,source_archive_sha256=spec['distributed_source_archive_sha256'])))
  command(run,[sys.executable,ROOT/'scripts/check_backend.py',dest,ROOT/'implementation/radiomics' if variant=='B' else '-'],'backend_'+variant)
 return base/'01_reproduction/archive_copy/.repro_build/pyradiomics_paper_overlay'

def fixtures(run,base):
 out=base/'01_reproduction/upstream_fixtures';out.mkdir(exist_ok=True)
 rows=json.loads((ROOT/'environment/upstream_test_fixtures.json').read_text())
 for r in rows:
  dst=out/r['file']
  if dst.exists() and sha(dst)==r['sha256']:continue
  print('Fetching official regression fixture',r['file'],flush=True)
  tmp=dst.with_suffix('.download')
  with urllib.request.urlopen(r['official_url'],timeout=120) as fi,tmp.open('wb') as fo:shutil.copyfileobj(fi,fo)
  if sha(tmp)!=r['sha256']:raise RuntimeError('Fixture checksum mismatch: '+r['file'])
  tmp.replace(dst)
 record(run,dict(stage='official_regression_fixtures',count=len(rows),all_sha256_verified=True))

def script(run,base,name,label=None):command(run,[sys.executable,base/name],label or Path(name).stem)

def regression(run,base,variant):
 command(run,[sys.executable,base/'src/regression.py',variant],'regression_'+variant)
 import xml.etree.ElementTree as ET
 def counts(path):
  path=path if path.exists() else path.with_name(path.name+'.gz')
  tree=ET.parse(gzip.open(path,'rb') if path.suffix=='.gz' else path)
  return {k:sum(int(x.attrib.get(k,0)) for x in tree.iter('testsuite')) for k in ['tests','failures','errors','skipped']}
 rel=f'01_reproduction/regression_{variant}.xml';actual=counts(base/rel);expected=counts(ROOT/'revision_validation'/rel)
 record(run,dict(stage='regression_count_'+variant,actual=actual,expected=expected,passed=actual==expected))
 if actual!=expected:raise RuntimeError(f'Regression suite coverage differs: {actual} versus archived {expected}')

def software(run,base):
 build(run,base);fixtures(run,base)
 command(run,[sys.executable,ROOT/'scripts/compatibility.py',base],'fresh_default_isotropic_compatibility')
 for variant in ['A','B']:regression(run,base,variant)
 script(run,base,'src/verify_reference.py');script(run,base,'src/mathematical_analysis.py')
 # Supplementary algebra/isotropy checks consume existing supplementary data only; never claim re-extraction here.
 for r in csv.DictReader((ROOT/'manifests/source_to_release.csv').open()):
  rel=Path(r['expanded_path']);s=str(rel)
  if s.startswith('revision_validation/') and any(x in s for x in ['controlled_noise_boundary.csv','normalization_scales.csv','full_benchmark_glszm_equivalence.csv','physical_benchmark_integer_nn_equivalence.csv']):
   dst=base/Path(*rel.parts[1:]);dst.parent.mkdir(parents=True,exist_ok=True)
   if not dst.exists():
    fi=gzip.open(ROOT/r['release_path'],'rb') if r['compression']=='gzip' else (ROOT/r['release_path']).open('rb')
    with fi,dst.open('wb') as fo:shutil.copyfileobj(fi,fo)
 script(run,base,'src/supplemental_analysis.py');script(run,base,'src/run_tests.py')
 script(run,base,'07_statistics/ngtdm_extreme_value_audit/src/verify_fixtures.py','NGTDM_independent_fixtures')
 command(run,[sys.executable,ROOT/'scripts/compare_software.py',base],'software_comparison')

def review(run,base):
 record(run,dict(stage='integrity',**integrity()))
 command(run,[sys.executable,ROOT/'scripts/check_schemas.py'],'archived_schemas')
 script(run,base,'13_final_results_consolidation/analysis_scripts/common.py','raw_reconciliation')
 script(run,base,'13_final_results_consolidation/analysis_scripts/bootstrap.py','paired_bootstrap')
 script(run,base,'13_final_results_consolidation/analysis_scripts/run_analyses.py','four_analyses')
 script(run,base,'13_final_results_consolidation/analysis_scripts/numerical_audit.py','numerical_audit')
 script(run,base,'13_final_results_consolidation/analysis_scripts/delivery.py','booktabs_tables')
 command(run,[sys.executable,ROOT/'scripts/verify_claims.py',base],'manuscript_claims')
 command(run,[sys.executable,ROOT/'scripts/figures_from_archive.py',base],'figures_from_archived_results')

def full(run,base):
 build(run,base);fixtures(run,base)
 for v in ['A','B']:regression(run,base,v)
 for name in ['verify_reference','mathematical_analysis']:script(run,base,f'src/{name}.py')
 for cfg in ['pilot.json','full.json']:
  command(run,[sys.executable,base/'src/benchmark.py',cfg],'benchmark_'+Path(cfg).stem)
  conf=json.loads((base/'configs'/cfg).read_text());paths=list((base/conf['output']/'checkpoints').glob('*.json'))
  expected=len(conf['types'])*len(conf['seeds'])*len(conf['spacings_zyx'])*len(conf['discretization'])
  if len(paths)!=expected or any(json.loads(p.read_text()).get('status')!='ok' for p in paths):raise RuntimeError('Incomplete benchmark; failed checkpoints are not silently skipped')
 for name in ['continuity_weighting','supplemental','profile_methods','profile_expansion','statistics_analysis','supplemental_analysis','validate_benchmark','run_tests','make_figures']:script(run,base,f'src/{name}.py')
 command(run,[sys.executable,ROOT/'scripts/ngtdm_pipeline.py',base],'posthoc_NGTDM_audit')
 for name in ['common','bootstrap','run_analyses','numerical_audit','delivery']:script(run,base,f'13_final_results_consolidation/analysis_scripts/{name}.py','consolidation_'+name)
 command(run,[sys.executable,ROOT/'scripts/compare_full.py',base],'complete_reproduction_comparison')

def main():
 p=argparse.ArgumentParser();p.add_argument('level',choices=['integrity','review','software','demo','subset','full','prepare']);p.add_argument('--run',default=None);a=p.parse_args()
 if a.level=='integrity':print(json.dumps(integrity(),indent=2));return
 archived=a.level in ['review','prepare'];run,base=prepare(a.run or a.level,archived)
 if a.level=='review':review(run,base)
 elif a.level=='software':software(run,base)
 elif a.level in ['demo','subset']:
  dest=build(run,base)
  command(run,[sys.executable,ROOT/'scripts'/('quickstart.py' if a.level=='demo' else 'reproduce_subset.py'),base,dest],a.level)
 elif a.level=='full':full(run,base)
 print('PASS:',a.level,'outputs:',run)
if __name__=='__main__':main()
