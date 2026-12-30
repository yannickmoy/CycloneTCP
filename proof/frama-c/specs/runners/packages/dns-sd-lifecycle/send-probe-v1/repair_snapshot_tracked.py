"""Restore omitted tracked files in a new private snapshot; never alter existing bytes."""
from pathlib import Path
import argparse,hashlib,json,shutil,subprocess

def h(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def main():
 p=argparse.ArgumentParser();p.add_argument('--before',type=Path,required=True);p.add_argument('--source-root',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();assert not a.out.exists();a.out.mkdir(parents=True);shutil.copytree(a.before/'project',a.out/'project',symlinks=True)
 added=[];commands=[]
 for repo in ['CycloneTCP','Common','CycloneCRYPTO','CycloneSSL']:
  target=a.out/'project'/repo
  argv=['git','ls-files','-z'];r=subprocess.run(argv,cwd=target,capture_output=True);assert r.returncode==0;commands.append({'argv':argv,'cwd':str(target),'returncode':r.returncode,'stdout_sha256':hashlib.sha256(r.stdout).hexdigest()})
  for name in r.stdout.decode().split('\0'):
   if not name or (target/name).exists():continue
   src=a.source_root/repo/name
   if not src.is_file():continue
   dst=target/name;dst.parent.mkdir(parents=True,exist_ok=True);before=h(src);shutil.copy2(src,dst);assert before==h(src)==h(dst);added.append({'path':str(dst),'source':str(src),'sha256':before})
 existing={}
 for src in (a.before/'project').rglob('*'):
  if src.is_file() and '.git' not in src.parts and '.proof-tools' not in src.parts:
   rel=src.relative_to(a.before/'project');assert h(src)==h(a.out/'project'/rel);existing[str(rel)]=h(src)
 record={'source_identical_existing':existing,'added_tracked_files':added,'commands':commands,'qualification':'Restores missing tracked non-source inputs from actual main working tree. Existing source/contract/config/model bytes unchanged; baseline01 and02 failed setup before analysis. No guard changes.'};(a.out/'READY.json').write_text(json.dumps(record,indent=2)+'\n');print(json.dumps({'unchanged_existing':len(existing),'added':len(added),'ready_sha256':h(a.out/'READY.json')}))
if __name__=='__main__':main()
