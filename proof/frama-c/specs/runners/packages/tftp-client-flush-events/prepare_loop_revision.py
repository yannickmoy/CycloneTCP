"""One annotation-only guarded Flush loop refinement; never edits source inputs."""
from pathlib import Path
import argparse,json,hashlib,shutil,difflib,sys
sys.dont_write_bytecode=True
from source_span import function_span
p=argparse.ArgumentParser();p.add_argument('--assets',type=Path,required=True);p.add_argument('--annotation',type=Path,required=True);p.add_argument('--out',type=Path,required=True);z=p.parse_args();A=z.assets.resolve();O=z.out.resolve();R=Path.cwd();assert not O.exists()and not O.is_relative_to(R/'proof/frama-c/specs');H=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();J=lambda p:json.loads(p.read_text());M=J(A/'source-lineage.json');ann=z.annotation.read_text();assert ann.lstrip().startswith('/*@')and ann.rstrip().endswith('*/');sys.path.insert(0,str(R/'proof/frama-c/specs/tools'));import import_contracts as ic
before={str(p.relative_to(A)):H(p)for p in A.rglob('*')if p.is_file()};shutil.copytree(A,O);diffs={}
for view in ['candidate','false']:
 for rel in ['tftp/tftp_client.c','tftp/tftp_client-unit.c']:
  f=O/view/rel;text=f.read_text();lo,hi=function_span(text,'tftpClientFlushFile');lines=text.splitlines(True);body=''.join(lines[lo-1:hi]);assert body.count('   while(!error)')==1;newbody=body.replace('   while(!error)',ann+'\n   while(!error)');new=''.join(lines[:lo-1])+newbody+''.join(lines[hi:]);assert ic.c_tokens(text)==ic.c_tokens(new);f.write_text(new);diffs[str(f.relative_to(O))]=''.join(difflib.unified_diff(text.splitlines(True),new.splitlines(True),fromfile='initial/'+view+'/'+rel,tofile='refined/'+view+'/'+rel))
assert set(diffs)=={'candidate/tftp/tftp_client.c','candidate/tftp/tftp_client-unit.c','false/tftp/tftp_client.c','false/tftp/tftp_client-unit.c'}
assert J(O/'source-lineage.json')==M and J(O/'catalog.json')==J(A/'catalog.json')
for rel,sha in before.items():
 if rel not in diffs:assert H(O/rel)==sha,rel
patch=''.join(''.join(difflib.unified_diff((O/'original'/f).read_text().splitlines(True),(O/'candidate'/f).read_text().splitlines(True),fromfile='a/'+f,tofile='b/'+f))for f in sorted(M['files']));(O/'candidate.patch').write_text(patch)
record={'initial_assets':str(A),'annotation':str(z.annotation.resolve()),'annotation_sha256':H(z.annotation),'initial_files':before,'diffs':diffs,'changed_files':sorted(diffs),'interfaces_unchanged':True,'helper_bodies_and_annotations_unchanged':True,'executable_tokens_unchanged':True,'qualification':'The invariant and behavior-qualified loop frame are proof obligations, not assumed helper guarantees. No active-path progress or write/frame restriction is introduced. Native preprocessing identity must still be checked.','reviewed':False,'accepted':False,'certified':False};(O/'body-refinement.json').write_text(json.dumps(record,indent=2)+'\n');print(O)
