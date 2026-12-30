"""Second/final Flush refinement: guarded local-error loop invariants only."""
from pathlib import Path
import argparse,json,hashlib,shutil,difflib,sys
sys.dont_write_bytecode=True
from source_span import function_span
p=argparse.ArgumentParser();p.add_argument('--assets',type=Path,required=True);p.add_argument('--previous',type=Path,required=True);p.add_argument('--annotation',type=Path,required=True);p.add_argument('--out',type=Path,required=True);z=p.parse_args();A=z.assets.resolve();O=z.out.resolve();R=Path.cwd();assert not O.exists()and not O.is_relative_to(R/'proof/frama-c/specs');H=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();J=lambda p:json.loads(p.read_text());M=J(A/'source-lineage.json');old=z.previous.read_text();new=z.annotation.read_text();assert old!=new and new.count('loop invariant')==3 and old.count('loop invariant')==1;sys.path.insert(0,str(R/'proof/frama-c/specs/tools'));import import_contracts as ic
before={str(p.relative_to(A)):H(p)for p in A.rglob('*')if p.is_file()};shutil.copytree(A,O);diffs={}
for view in ['candidate','false']:
 for rel in ['tftp/tftp_client.c','tftp/tftp_client-unit.c']:
  f=O/view/rel;text=f.read_text();lo,hi=function_span(text,'tftpClientFlushFile');lines=text.splitlines(True);body=''.join(lines[lo-1:hi]);assert body.count(old)==1;body2=body.replace(old,new);s=''.join(lines[:lo-1])+body2+''.join(lines[hi:]);assert ic.c_tokens(text)==ic.c_tokens(s);f.write_text(s);diffs[str(f.relative_to(O))]=''.join(difflib.unified_diff(text.splitlines(True),s.splitlines(True),fromfile='v2/'+view+'/'+rel,tofile='v3/'+view+'/'+rel))
for rel,sha in before.items():
 if rel not in diffs:assert H(O/rel)==sha,rel
patch=''.join(''.join(difflib.unified_diff((O/'original'/f).read_text().splitlines(True),(O/'candidate'/f).read_text().splitlines(True),fromfile='a/'+f,tofile='b/'+f))for f in sorted(M['files']));(O/'candidate.patch').write_text(patch)
record={'previous_assets':str(A),'previous_files':before,'annotation':str(z.annotation.resolve()),'annotation_sha256':H(z.annotation),'diffs':diffs,'changed_files':sorted(diffs),'interfaces_unchanged':True,'helper_bodies_and_annotations_unchanged':True,'executable_tokens_unchanged':True,'qualification':'Two guarded local-error invariants expose actual quiet branch transitions. No requires/ensures/assigns/termination change, no active progress variant, no helper guarantee. Each new invariant establishment/preservation must be independently checked.','reviewed':False,'accepted':False,'certified':False};(O/'error-refinement.json').write_text(json.dumps(record,indent=2)+'\n');print(O)
