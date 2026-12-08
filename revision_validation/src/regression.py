import sys,pathlib,json,types
# Avoid macOS Conda readline/libedit import crash in pytest capture; not radiomics.
sys.modules["readline"]=types.ModuleType("readline")
base=pathlib.Path(__file__).resolve().parents[1]
variant=sys.argv[1];root=base/'01_reproduction/archive_copy/.repro_build'/('pyradiomics_upstream_original' if variant=='A' else 'pyradiomics_paper_overlay')
sys.path.insert(0,str(root))
import radiomics,pytest,shutil
fixture=base/'01_reproduction/upstream_fixtures'
for p in fixture.glob('*.nrrd'):shutil.copy2(p,root/'data'/p.name)
original_get=radiomics.getTestCase
def local_get(name,dataDirectory=None):
 return original_get(name, str(fixture) if dataDirectory is None else dataDirectory)
radiomics.getTestCase=local_get
# Build runner produces in-place C extensions, not wheel metadata. Register its exact declared version locally.
metadata=root/('pyradiomics-'+radiomics.__version__+'.dist-info');metadata.mkdir(exist_ok=True)
(metadata/'METADATA').write_text('Metadata-Version: 2.1\nName: pyradiomics\nVersion: '+radiomics.__version__+'\n')
assert pathlib.Path(radiomics.__file__).is_relative_to(root)
assert pathlib.Path(radiomics.cMatrices.__file__).is_relative_to(root)
(base/f'01_reproduction/import_provenance_{variant}.json').write_text(json.dumps({'scenario':variant,'python':sys.executable,'radiomics':radiomics.__file__,'cmatrices':radiomics.cMatrices.__file__,'settings':'upstream test defaults; spacing-aware disabled'},indent=2))
raise SystemExit(pytest.main([str(root/'tests'),'-q',f'--junitxml={base}/01_reproduction/regression_{variant}.xml','-o',f'cache_dir={base}/01_reproduction/pytest_cache_{variant}']))
