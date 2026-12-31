"""Read-only binding check after runtime-only zero-goal regeneration."""
from pathlib import Path
import argparse,json,hashlib,os
p=argparse.ArgumentParser();p.add_argument('--evidence',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();e=a.evidence.resolve();a.out.mkdir();h=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
for name in ['runtime-recovery1','setup4']:
 assert json.loads((e/(name+'-full/freeze.json')).read_text())['unchanged']
 assert json.loads((e/(name+'-full/status.json')).read_text())['exit']==0
old=e/'setup3';new=e/'setup4';bindings=json.loads((old/'effective-bindings.json').read_text());assert len(bindings)==10 and bindings==json.loads((new/'effective-bindings.json').read_text())
assert (old/'parse/resolved/project.acsl').read_bytes()==(new/'parse/resolved/project.acsl').read_bytes()
cmd1=json.loads((old/'parse/analysis.argv.json').read_text());cmd2=json.loads((new/'parse/analysis.argv.json').read_text());normalized={'argv':[x.replace(str(old),str(new)) for x in cmd1['argv']],'cwd':cmd1['cwd'].replace(str(old),str(new))};assert normalized==cmd2
assert '-wp' not in cmd2['argv'] and '-eva' not in cmd2['argv']
strict=json.loads((new/'strict-status.json').read_text());assert len(strict)==2 and all(x['exit']==0 for x in strict)
transition=json.loads((e/'runtime-recovery1/transition.json').read_text());lib=transition['library']
before=json.loads((e/'setup4-full/inputs-before.json').read_text());assert before[lib]==transition['new_sha256']==h(lib)
source_pairs=[]
for src in sorted((old/'parse/source-view').rglob('*')):
 if src.is_file() and src.suffix in {'.c','.h'}:
  rel=src.relative_to(old/'parse/source-view');dst=new/'parse/source-view'/rel;assert dst.is_file() and src.read_bytes()==dst.read_bytes(),str(rel);source_pairs.append({'path':str(rel),'sha256':h(src)})
record={'reviewed':False,'accepted':False,'certified':False,'ten_merged_bindings_byte_equal':True,'project_acsl_byte_equal':True,'old_acsl_sha256':h(old/'parse/resolved/project.acsl'),'new_acsl_sha256':h(new/'parse/resolved/project.acsl'),'original_source_view_pairs':source_pairs,'only_argv_relocation':{'old':cmd1,'new':cmd2},'strict':strict,'runtime_transition':transition,'effective_exports':{'old_sha256':h(old/'parse/effective.c'),'new_sha256':h(new/'parse/effective.c')},'qualification':'No proof acceptance transferred across runtimes. Actual source-view C/H bytes and imported contracts are identical; raw printed AST hashes retained without asserting whole printed text identity. Prefix paths relocate explicitly; no C literal normalization.'}
(a.out/'binding.json').write_text(json.dumps(record,indent=2)+'\n');os.sync();print('Binding check passed',len(source_pairs))
