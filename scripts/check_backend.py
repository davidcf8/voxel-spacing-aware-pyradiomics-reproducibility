from pathlib import Path
import hashlib,json,sys,platform,subprocess,importlib.metadata
root=Path(sys.argv[1]).resolve();sys.path.insert(0,str(root))
import radiomics
from radiomics import _cmatrices,_cshape
modules={n:Path(m.__file__).resolve() for n,m in [('radiomics',radiomics),('_cmatrices',_cmatrices),('_cshape',_cshape)]}
assert all(p.is_relative_to(root) for p in modules.values()),modules
if sys.argv[2]!='-':
 for p in Path(sys.argv[2]).rglob('*'):
  if not p.is_file():continue
  assert (root/'radiomics'/p.relative_to(sys.argv[2])).read_bytes()==p.read_bytes(),p
versions={n:importlib.metadata.version(n) for n in ['numpy','SimpleITK','PyWavelets','pykwalify','pytest','setuptools']}
print(json.dumps(dict(version=radiomics.__version__,platform=platform.platform(),architecture=platform.machine(),python=sys.version,modules={k:{'path_relative_to_build':str(p.relative_to(root)),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for k,p in modules.items()},dependencies=versions,compiler=subprocess.run(['cc','--version'],capture_output=True,text=True).stdout),indent=2))
