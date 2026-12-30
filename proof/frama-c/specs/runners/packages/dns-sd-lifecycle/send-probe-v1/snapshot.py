"""Copy current source/contract/runner inputs, retaining read-only baseline Git objects."""
from pathlib import Path
import argparse,hashlib,importlib.util,json,os,subprocess
SUFFIXES={'.c','.h','.py','.json','.md','.patch','.conf','.yml','.yaml','.acsl','.in','.txt','.mli','.ml'}
def h(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def save(p,x):
 with p.open('x') as f:json.dump(x,f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
def main():
 p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);p.add_argument('--git-source',type=Path,required=True);p.add_argument('--tools',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();assert not a.out.exists();a.out.mkdir(parents=True);files={}
 for repo in ['CycloneTCP','Common','CycloneCRYPTO','CycloneSSL']:
  root=a.root.parent/repo
  for directory,dirs,names in os.walk(root):
   dirs[:]=[n for n in dirs if not n.startswith('out') and n not in ['.git','.frama-c','__pycache__','fixes','node_modules']]
   for name in names:
    source=Path(directory)/name
    if source.suffix in SUFFIXES:files[str(source.resolve())]=str(Path(repo)/source.relative_to(root))
 payload=a.root/'proof/frama-c/specs/runners/payloads/approved_baseline.py';spec=importlib.util.spec_from_file_location('snapshot_baseline_metadata',payload);module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
 for rel in module.INPUTS:
  source=a.root/rel;assert source.is_file(),source;files[str(source.resolve())]=str(Path('CycloneTCP')/rel)
 before={p:h(p) for p in sorted(files)};save(a.out/'inputs-before.json',before)
 for source,rel in files.items():
  target=a.out/'project'/rel;target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(Path(source).read_bytes());assert h(target)==before[source]
 after={p:h(p) for p in sorted(files)};save(a.out/'inputs-after.json',after);assert before==after
 git=a.git_source/'.git';assert git.is_dir();(a.out/'project/CycloneTCP/.git').symlink_to(git.resolve(),target_is_directory=True);(a.out/'project/.proof-tools').symlink_to(a.tools.resolve(),target_is_directory=True)
 target=a.out/'project/CycloneTCP';record=[]
 for args in [['git','rev-parse','--show-toplevel'],['git','cat-file','-t',module.BASE],['git','rev-parse',module.BASE+'^{commit}']]:
  r=subprocess.run(args,cwd=target,capture_output=True,text=True);assert r.returncode==0;record.append({'argv':args,'cwd':str(target),'stdout':r.stdout,'stderr':r.stderr,'returncode':r.returncode})
 assert Path(record[0]['stdout'].strip())==target and record[1]['stdout'].strip()=='commit';save(a.out/'git-read-only-binding.json',record)
 source=target/'dns_sd/dns_sd_responder_misc.c';assert h(source)=='9cd13d3b05d34504ab5f3eb811453ac27e7028798cc2b5497ae69605b979e1ae'
 save(a.out/'READY.json',{'project_root':str(target),'copied_files':len(files),'inputs_before_sha256':h(a.out/'inputs-before.json'),'inputs_after_sha256':h(a.out/'inputs-after.json'),'stable':True,'target_source_sha256':h(source),'baseline_base_commit':module.BASE,'git_object_source':str(git.resolve()),'git_scope':'read-only git show/cat-file baseline reconstruction; no commit/reset/index/write requested','no_inherited_candidate_interfaces':True,'reviewed':False,'accepted':False,'certified':False})
 print(json.dumps({'project_root':str(target),'files':len(files),'stable':True}))
if __name__=='__main__':main()
