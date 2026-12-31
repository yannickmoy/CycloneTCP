"""Reconstruct checked annotations only in a disposable legacy diagnostic frontend."""
from pathlib import Path
import argparse,hashlib,json,os,subprocess,sys
p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();root=a.root.resolve();out=a.out.resolve();assert not out.exists() and not out.is_relative_to(root.parent)
h=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
command=[sys.executable,'-B',str(root/'proof/frama-c/specs/tools/import_contracts.py'),'materialize','--out',str(out)]
r=subprocess.run(command,cwd=root,capture_output=True);assert r.returncode==0,(r.returncode,r.stdout.decode(),r.stderr.decode())
(out/'materialize.stdout').write_bytes(r.stdout);(out/'materialize.stderr').write_bytes(r.stderr)
filled={}
for repo in ['CycloneTCP','Common','CycloneCRYPTO','CycloneSSL']:
 for directory,dirs,names in os.walk(root.parent/repo):
  dirs[:]=[d for d in dirs if d!='.git']
  for name in names:
   src=Path(directory)/name;dst=out/src.relative_to(root.parent)
   if dst.exists() or dst.is_symlink():continue
   dst.parent.mkdir(parents=True,exist_ok=True);dst.write_bytes(src.read_bytes());assert h(dst)==h(src);filled[str(dst.relative_to(out))]=h(src)
 (out/repo/'.git').symlink_to((root.parent/repo/'.git').resolve(),target_is_directory=True)
(out/'.proof-tools').symlink_to((root.parent/'.proof-tools').resolve(),target_is_directory=True)
cat=root/'proof/frama-c/specs/contracts/catalog.json';entries=json.loads(cat.read_text())['entries'];bindings={}
for e in entries:
 src=root.parent/e['repository']/e['source'];dst=out/e['repository']/e['source'];assert h(src)==e['source_sha256'];expected=e.get('annotated_source_sha256',e['source_sha256']);assert h(dst)==expected
 bindings[str(dst.relative_to(out))]={'clean_source':str(src),'clean_sha256':h(src),'annotated_sha256':expected,'template':e['template']}
record={'argv':command,'returncode':r.returncode,'catalog_sha256':h(cat),'bindings':bindings,'copied_support_files':filled,'scope':'Checked temporary annotation reconstruction for legacy profile/baseline tooling only. Catalog remains bound to original clean snapshot, not this compatibility forest; importer analysis must use original clean snapshot. No production inline mirrors restored.'}
with (out/'FRONTEND.json').open('x')as f:json.dump(record,f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
print(json.dumps({'contracts_sources':len(bindings),'copied_support_files':len(filled),'root':str(out/'CycloneTCP')}))
