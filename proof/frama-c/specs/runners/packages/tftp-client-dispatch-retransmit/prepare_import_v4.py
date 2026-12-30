"""Resolve fifteen source-backed package interfaces and reimport into actual C/H."""
from pathlib import Path
import sys,json,argparse,shlex,subprocess,os,signal,time,hashlib,shutil,re
sys.dont_write_bytecode=True
R=Path.cwd();sys.path.insert(0,str(R/'proof/frama-c/codebase'));import verify_response_body as v
sys.path.insert(0,str(R/'proof/frama-c/specs/tools'));import import_contracts as ic
import original_spelling as osp
p=argparse.ArgumentParser();p.add_argument('--run',type=Path,required=True);p.add_argument('--assets',type=Path,required=True);p.add_argument('--out',type=Path,required=True);z=p.parse_args();A=z.assets.resolve();B=z.run.resolve();O=z.out.resolve();assert not O.exists() and R/'proof/frama-c/specs' not in O.parents;O.mkdir()
J=lambda p:json.loads(p.read_text());M=J(A/'source-lineage.json');names=set(M['contracts']);assert len(names)==15
prof=B/'tftp__tftp_client_misc.c';base=shlex.split((prof/'tftpClientProcessPacket/command.txt').read_text());base=base[:base.index('-then')];strategies=[str((R/x).resolve()) for x in base if x.endswith('.c') and 'strategies.c' in x];base=[x for x in base if not x.endswith('.c')];ci=next(i for i,x in enumerate(base) if x.startswith('-cpp-extra-args='));cpp=base[ci].split('=',1)[1]
def front(view):
 c=base.copy();c[ci]='-cpp-extra-args='+shlex.join(['-include',str(prof/'config/net_config.h'),'-iquote',str(view),'-I'+str(view),'-I'+str(view/'Common')])+' '+cpp;return c
units=lambda view:[str(view/f.replace('.c','-unit.c')) for f in M['units']]
models={p for d in ['/opt/frama-c/share/frama-c','/opt/frama-c/share/why3','/home/moy/.opam/default/share/why3'] for p in Path(d).rglob('*') if p.is_file()};extra=models|{p for p in A.rglob('*') if p.is_file()}|{p for p in B.rglob('*') if p.is_file() and p.suffix in('.c','.h','.conf','.json','.txt')}|{p for p in (R/'proof/frama-c/specs').rglob('*') if p.is_file()}
witness_paths={A/'candidate/core/ip.h',R/'ipv6/ipv6.h',R.parent/'Common/compiler_port.h'};extra|=witness_paths|{Path(osp.__file__).resolve()}
before=v.inputs(extra);v.write_json(O/'inputs-before.json',before);v.write_json(O/'models-before.json',{str(p):before[str(p)] for p in sorted(models)});v.write_json(O/'invocation.json',{'argv':[sys.executable,*sys.argv],'cwd':str(R)})
env=dict(os.environ);env['PATH']=str(R.parent/'.proof-tools/bin')+':/home/moy/.opam/default/bin:'+env['PATH'];records=[]
def execute(name,command):
 d=O/name;d.mkdir();v.write_json(d/'argv.json',command);start=time.time();timed=False
 with (d/'command.log').open('w') as f:
  q=subprocess.Popen(command,cwd=R,env=env,stdout=f,stderr=subprocess.STDOUT,start_new_session=True)
  try:code=q.wait(timeout=120)
  except subprocess.TimeoutExpired:timed=True;os.killpg(q.pid,signal.SIGKILL);code=q.wait()
 row={'name':name,'argv':command,'exit':code,'timeout':timed,'seconds':time.time()-start};records.append(row);v.write_json(d/'status.json',row);v.write_json(O/'commands.json',records);print(name,code,flush=True);assert code==0 and not timed
try:
 execute('resolve',front(A/'candidate')+units(A/'candidate')+strategies+['-print-libc','-print','-ocode',str(O/'resolved.c')])
 parsed=ic.extract((O/'resolved.c').read_text());selected=[e for e in parsed if e['function'] in names];assert len(selected)==15 and {e['function'] for e in selected}==names
 witness_texts={str(p):p.read_text()for p in sorted(witness_paths)}
 concrete_raw='\n'.join('function '+e['function']+':\n  contract:\n'+e['body']+'\n' for e in selected);(O/'contracts-normalized.acsl').write_text(concrete_raw)
 concrete,projection=osp.project_with_audit(concrete_raw,(O/'resolved.c').read_text(),witness_texts);(O/'contracts.acsl').write_text(concrete);v.write_json(O/'original-spelling.json',projection)

 false='\n'.join('function '+e['function']+':\n  contract:\n'+(e['body'].replace('behavior ', 'ensures false_post: \\false;\n behavior ',1) if e['function'] in M['targets'] else e['body'])+'\n' for e in selected);(O/'false-contracts-normalized.acsl').write_text(false);false,false_projection=osp.project_with_audit(false,(O/'resolved.c').read_text(),witness_texts);(O/'false-contracts.acsl').write_text(false);v.write_json(O/'false-original-spelling.json',false_projection)
 view=O/'imported';shutil.copytree(A/'candidate',view);stripped=[]
 for f in view.rglob('*'):
  if f.suffix not in ('.c','.h'):continue
  s=f.read_text();old=s;edits=[e for e in ic.extract(s) if e['function'] in names]
  for e in reversed(edits):s=s[:e['start']]+'\n'*s[e['start']:e['end']].count('\n')+s[e['end']:]
  assert ic.c_tokens(s)==ic.c_tokens(old),str(f);f.write_text(s);stripped+= [{'path':str(f),'function':e['function'],'raw_sha256':e['raw_sha256']} for e in edits]
 command=front(view)+['-acsl-import-keep-unused-symbols','-acsl-import',str(O/'contracts.acsl')]+units(view)+strategies+['-then','-print-libc','-print','-ocode',str(O/'imported-parsed.c')]
 execute('import-parse',command)
 actual=[e for e in ic.extract((O/'imported-parsed.c').read_text()) if e['function'] in names];assert len(actual)==15
 # Literal normalized interface equality, apart from whitespace outside literals.
 compact=lambda text:''.join(t[0] for t in ic.TOKENS.finditer(text) if not t[0].isspace())
 before_text=(O/'resolved.c').read_text();after_text=(O/'imported-parsed.c').read_text()
 # Only sizeof aliases witnessed by identical typedefs AND complete definitions
 # in both effective parse outputs may be normalized for comparison.
 typedef_a=dict((alias,tag) for tag,alias in re.findall(r'typedef struct (\w+) (\w+);',before_text))
 typedef_b=dict((alias,tag) for tag,alias in re.findall(r'typedef struct (\w+) (\w+);',after_text))
 alias_audit={}
 def definition(text,tag):
  match=re.search(r'struct '+re.escape(tag)+r'\s*\{',text);assert match,tag
  start=text.index('{',match.start());level=1;end=start+1
  while level:level+=(text[end]=='{')-(text[end]=='}');end+=1
  return text[match.start():end]
 # Importer expands the scalar typedef in casts. Compare only after both
 # actual parsed translation units independently witness the exact same typedef.
 scalar_cast_audit={};pointer_cast_audit={}
 def scalar_casts(text):
  for alias,underlying in [('size_t','unsigned long'),('uint16_t','unsigned short')]:
   if re.search(r'\(\s*'+alias+r'\s*\)',text):
    witness='typedef '+underlying+' '+alias+';'
    assert re.search(r'(?m)^'+re.escape(witness)+'$',before_text) and re.search(r'(?m)^'+re.escape(witness)+'$',after_text)
    scalar_cast_audit[alias]={'before':witness,'after':witness,'scope':'Cast type spelling only; same measured frontend type, no width/equality assumption or source rewrite.'}
    text=re.sub(r'\(\s*'+alias+r'\s*\)','('+underlying+')',text)
  return text
 # The original-body sidecar projection is already source-witnessed. Effective
 # parsed contracts retain their generated member selectors for literal comparison;
 # do not reproject sizeof(struct __anon...) printed by the successful reparse.
 projection_comparisons=[]
 def composite(text,tag):
  m=re.search(r'(?:struct|union) '+re.escape(tag)+r'\s*\{',text);assert m,tag
  start=text.index('{',m.start());depth=1;end=start+1
  while depth:depth+=(text[end]=='{')-(text[end]=='}');end+=1
  return text[m.start():end]
 for generated,meta in projection['generated_fields'].items():
  audit={'generated_field':generated,'composites':{}}
  for tag in [meta['parent_tag'],meta['child_tag']]:
   left=composite(before_text,tag);right=composite(after_text,tag);assert compact(left)==compact(right),(generated,tag,'effective type changed')
   audit['composites'][tag]={'before':left,'after':right,'equal':True}
  projection_comparisons.append(audit)
 scalar_sizeof_audit={}
 def expand(text,normalized):
  text=scalar_casts(text)
  if re.search(r'sizeof\(\s*Ipv4Addr\s*\)',text):
   witness='typedef uint32_t Ipv4Addr;'
   assert re.search(r'(?m)^'+re.escape(witness)+'$',before_text) and re.search(r'(?m)^'+re.escape(witness)+'$',after_text)
   scalar_sizeof_audit['Ipv4Addr']={'before':witness,'after':witness,'scope':'Same declared scalar typedef, sizeof spelling only; no integer-width or value assumption.'}
   text=re.sub(r'sizeof\(\s*Ipv4Addr\s*\)','sizeof(uint32_t)',text)
  def witness(alias):
   tag=typedef_a[alias];assert typedef_b.get(alias)==tag,(alias,'typedef differs')
   left=definition(before_text,tag);right=definition(after_text,tag);assert compact(left)==compact(right),(alias,'definition differs')
   alias_audit[alias]={'tag':tag,'before_definition':left,'after_definition':right,'equal':True,'scope':'sizeof/pointer-cast typedef spelling only; no source or clause rewrite'}
   return tag
  def replace(match):
   alias=match[1]
   return 'sizeof(struct '+witness(alias)+')' if alias in typedef_a else match[0]
  text=re.sub(r'sizeof\(\s*(\w+)\s*\)',replace,text)
  def pointer(match):
   alias=match[1]
   if alias not in typedef_a:return match[0]
   tag=witness(alias);pointer_cast_audit[alias]={'tag':tag,'scope':'Equivalent pointer cast through identical typedef/struct definition'}
   return '(struct '+tag+' *)'
  text=re.sub(r'\(\s*(\w+)\s*\*\s*\)',pointer,text)
  # The importer drops grouping around this exact address operand. No arithmetic
  # parentheses or string contents are normalized. Both spell the same lvalue.
  text=re.sub(r'\(\s*&\s*\(\s*(\\old\(context\)->outPacket\[0\])\s*\)\s*\)',r'(&\1)',text)
  return text
 comparisons=[]
 for e in selected:
  a=next(x for x in actual if x['function']==e['function']);raw_same=compact(e['body'])==compact(a['body']);same=compact(expand(e['body'],before_text))==compact(expand(a['body'],after_text));comparisons.append({'function':e['function'],'before':e['body'],'after':a['body'],'normalized_interface_equal':same,'literal_normalized_interface_equal':raw_same});assert same,e['function']
 v.write_json(O/'consumption.json',{'original_spelling':{'projector':str(Path(osp.__file__).resolve()),'projector_sha256':v.digest(Path(osp.__file__)), 'sidecar':projection,'false_sidecar':false_projection,'comparison_audits':projection_comparisons},'source_catalog_sha256':v.digest(A/'catalog.json'),'contracts_sha256':v.digest(O/'contracts.acsl'),'matched':comparisons,'sizeof_typedef_audit':alias_audit,'scalar_sizeof_audit':scalar_sizeof_audit,'scalar_cast_audit':scalar_cast_audit,'pointer_cast_audit':pointer_cast_audit,'exact_address_grouping':'(&(' + r'\old(context)->outPacket[0]' + ')) versus (&' + r'\old(context)->outPacket[0]' + ')','stripped':stripped,'source_body_tokens_unchanged':True,'view_inputs':{str(f):v.digest(f) for f in view.rglob('*') if f.is_file()},'reviewed':False,'accepted':False,'certified':False})
finally:
 after=v.inputs(extra);v.write_json(O/'inputs-after.json',after);v.write_json(O/'models-after.json',{str(p):after[str(p)] for p in sorted(models)});v.write_json(O/'status.json',{'commands':len(records),'inputs_unchanged':before==after,'consumption_completed':(O/'consumption.json').exists(),'reviewed':False,'accepted':False,'certified':False});assert before==after
 for f in O.rglob('*'):
  if f.is_file():
   with f.open('rb') as stream:os.fsync(stream.fileno())
