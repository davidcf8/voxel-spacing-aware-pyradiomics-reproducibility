"""Offline source rebuild from the archived exact upstream commit; no Git/network required."""
import pathlib,sys,importlib.util,tarfile,hashlib,json
BASE=pathlib.Path(__file__).resolve().parents[1]
path=BASE/'01_reproduction/archive_copy/rerun_experiments.py'
spec=importlib.util.spec_from_file_location('archived_reproducer',path);module=importlib.util.module_from_spec(spec);sys.modules[spec.name]=module;spec.loader.exec_module(module)
archive=BASE/'01_reproduction/upstream_8ed579383.tar.gz'
manifest=BASE/'configs/upstream_archive.json';expected=json.loads(manifest.read_text())['sha256'];assert hashlib.sha256(archive.read_bytes()).hexdigest()==expected
module.obtain_upstream=lambda upstream_source,verbose:archive
original_archive=module.archive_commit_bytes
def unpack(upstream,destination,verbose):
 # Only generated build destinations may be removed/recreated.
 assert destination.resolve().is_relative_to((BASE/'01_reproduction/archive_copy/.repro_build').resolve())
 import shutil
 if destination.exists():shutil.rmtree(destination)
 destination.mkdir(parents=True)
 with tarfile.open(archive,'r:gz') as tar:
  for member in tar.getmembers():
   resolved=(destination/member.name).resolve()
   if not resolved.is_relative_to(destination.resolve()):raise ValueError('Unsafe archive member')
  tar.extractall(destination)
module.archive_commit_bytes=unpack
raise SystemExit(module.main())
