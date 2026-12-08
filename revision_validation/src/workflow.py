import sys,pathlib,subprocess,json,time,os,hashlib,argparse
BASE=pathlib.Path(__file__).resolve().parents[1]
def run(script,args=()):
 command=[sys.executable,str(BASE/'src'/script),*args];log=BASE/'logs'/('workflow_'+script+'.log')
 print('Running',script,*args,flush=True)
 t=time.time()
 with log.open('w') as f:proc=subprocess.run(command,stdout=f,stderr=subprocess.STDOUT)
 record={'command':command,'returncode':proc.returncode,'seconds':time.time()-t,'script_sha256':hashlib.sha256((BASE/'src'/script).read_bytes()).hexdigest()}
 with (BASE/'logs/workflow_runs.jsonl').open('a') as f:f.write(json.dumps(record)+'\n')
 if proc.returncode:raise SystemExit('Failed '+script+'; inspect '+str(log))
def main():
 p=argparse.ArgumentParser();p.add_argument('mode',choices=['verify','full']);p.add_argument('--rebuild',action='store_true');args=p.parse_args()
 os.environ.update(OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS='1',MPLCONFIGDIR=str(BASE/'.mpl-cache'))
 if args.rebuild or not list((BASE/'01_reproduction/archive_copy/.repro_build/pyradiomics_paper_overlay/radiomics').glob('_cmatrices*.so')):run('rebuild_and_reproduce.py')
 run('verify_reference.py');run('mathematical_analysis.py')
 if args.mode=='verify':run('run_tests.py');return
 run('regression.py',['A']);run('regression.py',['B']);run('benchmark.py',['pilot.json'])
 # full.json is already frozen; do not refreeze or optimize on reruns.
 run('benchmark.py',['full.json']);run('continuity_weighting.py');run('supplemental.py');run('profile_methods.py');run('profile_expansion.py');run('statistics_analysis.py');run('supplemental_analysis.py');run('validate_benchmark.py');run('run_tests.py');run('make_figures.py')
if __name__=='__main__':main()
