"""Copy current source/tool baseline without touching old worker captures."""
from pathlib import Path
import argparse,hashlib,json,os,shutil,subprocess
p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);a=p.parse_args();out=a.out.resolve();out.mkdir(exist_ok=False)
main=Path('/home/moy/framac_by_llm_project');old=Path('/home/moy/framac_parallel_repaired_20261228_082231/worker-igmp');copied={};skipped=[]
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
for repo in ['CycloneTCP','Common','CycloneCRYPTO','CycloneSSL']:
 root=main/repo
 for directory,dirs,names in os.walk(root):
  rel=Path(directory).relative_to(root)
  dirs[:]=sorted(n for n in dirs if n not in ['.git','__pycache__','.frama-c','node_modules'] and not n.startswith(('out','parallel-')))
  # Live lane state is dedup metadata, not a production/proof source input.
  if repo=='CycloneTCP' and rel.as_posix()=='proof/frama-c/codebase':
   dirs[:]=[n for n in dirs if n!='continuous-dispatch-state']
  for n in sorted(names):
   source=Path(directory)/n;relative=source.relative_to(root)
   if not source.is_file():continue
   is_source=source.suffix in ['.c','.h','.s','.S']
   is_proof=relative.parts[:2]==('proof','frama-c')
   if is_proof:
    if 'specs' in relative.parts:
     parts=relative.parts;pos=parts.index('specs');tail=parts[pos+1:]
     allowed=(tail[:1]==('contracts',) or tail[:1]==('tools',) or tail[:2] in [('runners','payloads'),('runners','assets')] or tail==('runners','loader.py'))
     if not allowed:continue
    elif any(x.startswith('parallel') or x in ['codebase-results','archive'] for x in relative.parts):continue
    if source.suffix not in ['.c','.h','.py','.patch','.json','.acsl','.in','.txt','.md'] and n not in ['Makefile']:continue
    if source.stat().st_size>4*1024*1024 and relative.as_posix()!='proof/frama-c/specs/contracts/catalog.json':skipped.append(str(source));continue
   elif not is_source and not (repo=='CycloneTCP' and relative.parts[0]=='fixes' and source.suffix=='.patch') and relative.as_posix() not in ['LICENSE','README.md']:continue
   h=sha(source);dest=out/repo/relative;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(source,dest);assert sha(source)==sha(dest)==h
   copied[str(dest.relative_to(out))]={'source':str(source),'sha256':h}
# Preserve fixed upstream object access for automatic baseline source checks only.
for repo in ['CycloneTCP','Common','CycloneCRYPTO','CycloneSSL']:
 git=old/repo/'.git'
 if git.exists():shutil.copytree(git,out/repo/'.git',symlinks=True)
(out/'.proof-tools').symlink_to(main/'.proof-tools',target_is_directory=True)
for rel,row in copied.items():assert sha(Path(row['source']))==sha(out/rel)==row['sha256'],rel
manifest={'files':copied,'count':len(copied),'skipped_large_proof_metadata':skipped,'excluded_live_metadata':['CycloneTCP/proof/frama-c/codebase/continuous-dispatch-state/'],'live_metadata_evidence':'Fresh activation dedup separately captures every lane state hash; source snapshots omit those mutable narrative status files.','qualification':'Source/config/runner/catalog bytes copied and rehashed. Git alternates retain access to fixed upstream objects for diagnostic baseline guards; not a full Git object archive or a proof certificate. Original-body substantive inputs use copied sources.','reviewed':False,'accepted':False,'certified':False}
(out/'SOURCE_SNAPSHOT.json').write_text(json.dumps(manifest,indent=2)+'\n')
for repo in ['CycloneTCP','Common']:
 if (out/repo/'.git').exists():
  r=subprocess.run(['git','rev-parse','HEAD'],cwd=out/repo,capture_output=True,text=True);(out/(repo+'-git.json')).write_text(json.dumps({'argv':['git','rev-parse','HEAD'],'exit':r.returncode,'stdout':r.stdout,'stderr':r.stderr})+'\n')
os.sync();print('SNAPSHOT_READY',len(copied),sha(out/'SOURCE_SNAPSHOT.json'),flush=True)
