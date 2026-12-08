"""Maintain a local integrity manifest and make a deterministic manual-upload ZIP."""
from pathlib import Path
import argparse,csv,hashlib,zipfile,tarfile
ROOT=Path(__file__).resolve().parents[1]
MANIFEST=ROOT/'manifests/release_files.csv'
EXCLUDE={'__pycache__','pytest_cache','__MACOSX','build','dist','venv'}
def files():
 for p in sorted(ROOT.rglob('*')):
  if any(x.startswith('.') or x in EXCLUDE or x.startswith('pytest_cache_') or x.endswith('.egg-info') for x in p.relative_to(ROOT).parts):continue
  if p.is_symlink():raise RuntimeError('Symlinks are not allowed in the archive: '+str(p.relative_to(ROOT)))
  if not p.is_file():continue
  if p.suffix in {'.pyc','.pyo','.so','.dylib','.dll','.o','.a','.pem','.key'}:raise RuntimeError('Compiled artifact found: '+str(p.relative_to(ROOT)))
  if p.name=='upstream-source.tar.gz':
   with tarfile.open(p) as t:
    for member in t.getmembers():
     parts=Path(member.name).parts
     if not member.isfile() or member.name.startswith('/') or '..' in parts or any(x.startswith('.') for x in parts) or member.name.endswith(('.nrrd','.nii','.nii.gz','.dcm','.so','.pyc','.dylib','.dll')):
      raise RuntimeError('Unexpected upstream archive member: '+member.name)
  yield p

def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()

def inventory():
 rows=[dict(file=p.relative_to(ROOT).as_posix(),size_bytes=p.stat().st_size,sha256=sha(p)) for p in files() if p!=MANIFEST]
 with MANIFEST.open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=['file','size_bytes','sha256']);w.writeheader();w.writerows(rows)
 print('Manifest written:',len(rows),'files; the manifest itself is excluded to avoid circular hashes.')

def archive(out):
 out=out.absolute()
 if out.is_relative_to(ROOT):raise ValueError('Place the archive outside the repository')
 if out.exists():raise FileExistsError(out)
 expected={r['file']:r for r in csv.DictReader(MANIFEST.open())}
 actual=list(files());assert set(expected)=={p.relative_to(ROOT).as_posix() for p in actual if p!=MANIFEST},'File inventory changed'
 for p in actual:
  if p!=MANIFEST:assert sha(p)==expected[p.relative_to(ROOT).as_posix()]['sha256'],'Integrity mismatch: '+str(p)
 with zipfile.ZipFile(out,'x',allowZip64=True) as z:
  for p in actual:
   info=zipfile.ZipInfo(ROOT.name+'/'+p.relative_to(ROOT).as_posix(),date_time=(1980,1,1,0,0,0));info.external_attr=0o100644<<16
   info.compress_type=zipfile.ZIP_STORED if p.suffix in {'.gz','.npz','.png'} else zipfile.ZIP_DEFLATED
   z.writestr(info,p.read_bytes())
 with zipfile.ZipFile(out) as z:assert z.testzip() is None
 digest=sha(out);out.with_suffix(out.suffix+'.sha256').write_text(digest+'  '+out.name+'\n');print('ZIP bytes:',out.stat().st_size,'SHA256:',digest)

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--inventory',action='store_true');p.add_argument('--archive',type=Path);a=p.parse_args()
 if not a.inventory and a.archive is None:p.error('Choose --inventory and/or --archive PATH')
 if a.inventory:inventory()
 if a.archive:archive(a.archive)
