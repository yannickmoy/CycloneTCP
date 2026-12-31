"""Read-only source, import, native and complete final-capture audit."""
import argparse,pathlib,json,hashlib,importlib.util,difflib,os
p=argparse.ArgumentParser();p.add_argument('--evidence',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);a=p.parse_args();e=a.evidence.resolve();out=a.out.resolve();assert not out.exists() and 'specs' not in out.parts;out.mkdir();rp=pathlib.Path(__file__).resolve().parent.parent
sp=importlib.util.spec_from_file_location('lane',rp/'original-body-adapter-continuous-v1/lane_importer.py');m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);u=m.upstream()
sha=lambda p:hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
info=json.loads((e/'candidate2/preparation.json').read_text());root=pathlib.Path(info['original_root']);proj=pathlib.Path(info['project_root']).parent;manifest=pathlib.Path(info['interfaces']);interfaces=json.loads(manifest.read_text());texts={};source_audit=[]
for row in interfaces['interfaces']:
 t=manifest.parent/row['template'];raw=t.read_text();prefix='function '+row['function']+':\n  contract:\n';assert raw.startswith(prefix);contract='/*@\n'+raw[len(prefix):].rstrip()+'\n*/'
 for rel,action in row['sites'].items():
  old=texts.get(rel,(root.parent/rel).read_text());new=m.replace_contract(u,old,row['function'],contract,action=='remove');assert u.c_tokens(old)==u.c_tokens(new);texts[rel]=new
for row in interfaces.get('annotation_edits',[]):
 rel=row['path'];before=texts.get(rel,(root.parent/rel).read_text());assert before.count(row['before'])==1;after=before.replace(row['before'],row['after']);assert u.c_tokens(before)==u.c_tokens(after);texts[rel]=after
for rel,text in texts.items():
 actual=proj/rel;assert actual.read_text()==text,rel
 original=root.parent/rel;assert u.c_tokens(original.read_text())==u.c_tokens(text)
 patch=''.join(difflib.unified_diff(original.read_text().splitlines(True),text.splitlines(True),fromfile='captured/'+rel,tofile='candidate/'+rel));(out/rel.replace('/','__')).write_text(patch)
 source_audit.append({'source':rel,'original_sha256':sha(original),'candidate_sha256':sha(actual),'executable_tokens_equal':True,'exact_contract_reconstruction':True})
for row in interfaces['extra_sources']:
 src=(manifest.parent/row['source']).resolve();assert (proj/row['destination']).read_bytes()==src.read_bytes()
assert sha(manifest)==info['interfaces_sha256'];assert sha(e/'candidate2/candidate-catalog/catalog.json')==info['candidate_catalog_sha256']
# Effective interfaces on original-body imported definitions, not an inline provider.
effective=(e/'setup2/parse/effective.c').read_text();rows=u.extract(effective);bindings={}
for row in interfaces['interfaces']:
 hit=[x for x in rows if x['function']==row['function']];assert len(hit)==1 and hit[0]['definition'];bindings[row['function']]={'raw':hit[0]['raw'],'sha256':hashlib.sha256(hit[0]['raw'].encode()).hexdigest()}
assert 'context_settings_separation' in bindings['slaacInit']['raw'] and 'initialized_config' in bindings['slaacInit']['raw']
assert 'writable_running' in bindings['slaacStop']['raw'] and 'containing_context' in bindings['netLock']['raw']
consumption=json.loads((e/'setup2/parse/resolved/project-consumption.json').read_text());assert consumption['body_source']=='original profile-resolved C, not a normalized-C reparse'
# All imported successful stages retain exact original-body and unchanged inputs.
stages=[]
for phase in ['assess1','final1','controls1','callers1']:
 for stage in json.loads((e/phase/'stages.json').read_text()):
  d=e/phase/stage['name'];run=d/'run.json'
  if run.exists():
   meta=json.loads(run.read_text());assert meta['accepted'] is False and meta['reviewed'] is False
   for stem in ['inputs','analysis-inputs']:
    assert json.loads((d/(stem+'-before.json')).read_text())==json.loads((d/(stem+'-after.json')).read_text())
  record=json.loads((d/'analysis.argv.json').read_text()) if (d/'analysis.argv.json').exists() else None
  if record is not None:assert isinstance(record,dict) and set(record)=={'argv','cwd'} and isinstance(record['cwd'],str)
  argv=record['argv'] if record is not None else [];assert isinstance(argv,list) and all(isinstance(x,str) for x in argv)
  assert '-inline-calls' not in argv and '-wp-no-filter-init' not in argv
  if argv:assert '-no-variadic-translation' in argv
  if '-wp' in argv:
   for option,value in [('-wp-model','Typed'),('-wp-par','1'),('-wp-timeout','1')]:assert argv[argv.index(option)+1]==value
  stages.append({'phase':phase,'name':stage['name'],'exit':stage['exit'],'analysis_argv_sha256':sha(d/'analysis.argv.json') if argv else None,'completed_import':run.exists()})
# Final outer wrapper explicitly pins the actual plugin installations.
f=e/'final1-full';before=json.loads((f/'inputs-before.json').read_text());after=json.loads((f/'inputs-after.json').read_text());assert before==after
plugins=[x for x in before if x.endswith('.cmxs')];assert all(any(x.endswith('/core/'+name+'.cmxs') for x in plugins) for name in ['wp','eva','from']);assert any('acsl-importer' in x for x in plugins)
for path,digest in after.items():assert sha(path)==digest,path
scope=json.loads((f/'capture-scope.json').read_text());assert len(scope['share_roots'])==3 and len(scope['native_header_roots'])>=3
assert any(x.endswith('/why3/why3.cmxs') for x in plugins) and any(x.endswith('/qed/qed.cmxs') for x in plugins)
assert any('python' in x for x in scope['runtime_roots'])
for name in ['cc1','collect2','as','ld','lto-wrapper']:
 hit=[x for x in scope['compiler'] if x['kind']=='program' and x['name']==name];assert len(hit)==1 and hit[0]['resolved'] in before
 assert any(pathlib.Path(hit[0]['resolved']).is_relative_to(pathlib.Path(x)) for x in scope['runtime_roots'])
assert any(x.endswith('.pyc') and 'python' in x for x in before)
share_files={str(p.resolve()):sha(p) for base in scope['share_roots'] for p in pathlib.Path(base).rglob('*') if p.is_file()}
assert len(share_files)>=751
for path,digest in share_files.items():assert before.get(path)==digest,path
# Native bodies/prefixes/full preprocessing are reconstructed without trusting flags.
n=e/'native1';identity=json.loads((n/'native-identity.json').read_text());native=[]
for source,functions in identity['selection'].items():
 stem=source.replace('/','_');pps={}
 for variant in ['original','candidate']:
  pp=n/(variant+'-pp-'+stem)/'stdout.log';text=pp.read_text();pps[variant]=text;pieces=[];prefix_sha=None
  for fn in functions:
   row=identity['definitions'][variant+'/'+fn];assert row['full_preprocessing_sha256']==sha(pp)
   hits=list(__import__('re').finditer(r'(?m)^[A-Za-z_][^\n;{}]*\b'+fn+r'\s*\([^;{}]*\)\s*\{',text));assert len(hits)==1
   start=hits[0].start();brace=hits[0].end()-1;depth=0;end=None
   for token in __import__('re').finditer(r'"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'|/\*[\s\S]*?\*/|//[^\n]*|[{}]',text[brace:]):
    if token.group()=='{':depth+=1
    elif token.group()=='}':
     depth-=1
     if depth==0:end=brace+token.end();break
   assert end;body=text[start:end];assert hashlib.sha256(body.encode()).hexdigest()==row['definition_sha256']
   pieces.append((start,body));prefix_sha=row['prefix_sha256']
   native.append({'variant':variant,'function':fn,'source':source,'full_preprocessing_sha256':sha(pp),'actual_definition_sha256':row['definition_sha256']})
  unit=n/(variant+'-'+stem+'.i');unit_text=unit.read_text()
  # Prefix ends at the original TU's first definition, which may be unselected.
  original=(root.parent/source).read_text();first=__import__('re').search(r'(?m)^[A-Za-z_][A-Za-z_0-9 *]*\b([A-Za-z_][A-Za-z_0-9]*)\s*\([^;{}]*\)\s*\{',original);assert first
  match=list(__import__('re').finditer(r'(?m)^[A-Za-z_][^\n;{}]*\b'+first.group(1)+r'\s*\([^;{}]*\)\s*\{',text));assert len(match)==1
  prefix=text[:match[0].start()]
  if functions:assert hashlib.sha256(prefix.encode()).hexdigest()==prefix_sha
  assert unit_text==prefix+'\n'+'\n'.join(x[1] for x in sorted(pieces))+'\n'
 assert u.c_tokens(pps['original'])==u.c_tokens(pps['candidate'])
 difference=''.join(difflib.unified_diff(pps['original'].splitlines(True),pps['candidate'].splitlines(True),fromfile='original',tofile='candidate'));assert (n/(stem+'-preprocessing.diff')).read_text()==difference
result={'reviewed':False,'accepted':False,'certified':False,'sources':source_audit,'bindings':bindings,'consumption':consumption,'stages':stages,'native':native,'final_plugins':{x:before[x] for x in plugins},'final_capture_count':len(before),'installed_share_files_rechecked':len(share_files),'runtime_scope':scope,'final_phase_same_clauses':True,'preparation_history':json.loads((e/'native-fixture-correction.json').read_text()),'baseline_scope':json.loads((e/'baseline2-profile-qualification.json').read_text()),'general_API_closed':False,'original_body_macro_adapter':{'private_version':'continuous-v1','canonical_override_manifest':str(e/'candidate2/preparation.json'),'all_source_tokens_unchanged':True}}
(out/'audit.json').write_text(json.dumps(result,indent=2)+'\n');os.sync();print('Source/import/native/final-plugin audit passed')
