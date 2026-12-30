"""Fresh source-identical copy adding missing read-only sibling Git provenance."""
from pathlib import Path
import argparse,hashlib,json,shutil,subprocess

def h(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def main():
 p=argparse.ArgumentParser();p.add_argument('--before',type=Path,required=True);p.add_argument('--git-root',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();assert not a.out.exists();a.out.mkdir(parents=True);shutil.copytree(a.before/'project',a.out/'project',symlinks=True)
 rows=[]
 for repo in ['Common','CycloneCRYPTO','CycloneSSL']:
  source=a.git_root/repo/'.git';target=a.out/'project'/repo/'.git';assert source.is_dir() and not target.exists();target.symlink_to(source.resolve(),target_is_directory=True)
  for argv in [['git','rev-parse','--show-toplevel'],['git','rev-parse','HEAD']]:
   r=subprocess.run(argv,cwd=target.parent,capture_output=True,text=True);assert r.returncode==0;rows.append({'argv':argv,'cwd':str(target.parent),'stdout':r.stdout,'stderr':r.stderr,'returncode':r.returncode})
 files={}
 for p in (a.before/'project').rglob('*'):
  if p.is_file() and '.git' not in p.parts and '.proof-tools' not in p.parts:
   rel=p.relative_to(a.before/'project');q=a.out/'project'/rel;assert h(p)==h(q);files[str(rel)]=h(q)
 record={'source_identical_to':str(a.before),'source_files':len(files),'source_hashes':files,'git_binding':rows,'qualification':'Adds only three missing read-only provenance Git links after baseline01 setup failed. Source/contract/model/config bytes unchanged. Git HEAD identifies reference object repositories, not a clean-tree claim; actual copied main source hashes identify the snapshot. No analysis ran in baseline01.'};(a.out/'READY.json').write_text(json.dumps(record,indent=2)+'\n');print(json.dumps({'sources':len(files),'added_git_links':3}))
if __name__=='__main__':main()
