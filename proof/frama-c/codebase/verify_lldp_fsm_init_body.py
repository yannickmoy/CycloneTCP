"""Inline actual LLDP initial-state transition bodies without their contracts."""
import argparse,pathlib,json,sys,shlex,subprocess,csv,collections,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v,inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--context',action='store_true');args=p.parse_args();run=args.run.resolve();work=args.out.resolve();work.mkdir();failures=[]
for item in json.load((b/'lldp-fsm-init-contexts.json').open()):
 file,fn,helpers=item['file'],item['fn'],item['helpers'];out=work/fn;out.mkdir();profile=run/file.replace('/','__');d=profile/fn;src=d/'command.txt';view=out/'view';view.mkdir();mapping={};replacements={}
 fp=json.load((run/'run-inputs.json').open())['fingerprint'];assert all(v.digest(r/x)==fp['sha256'][x] for x in [file,file[:-2]+'.h'])
 originals=[(r/file,view/file),(r/(file[:-2]+'.h'),view/(file[:-2]+'.h'))]
 if item['tx']:originals += [(r/'lldp/lldp_procedures.c',view/'lldp/lldp_procedures.c'),(r/'lldp/lldp_procedures.h',view/'lldp/lldp_procedures.h')]
 originals += [(x,view/'interfaces'/x.name) for x in (d/'interfaces').glob('*.c')]
 for original,destination in originals:
  s=original.read_text();modified=s;removed=[]
  for name in helpers:
   m=re.search(r'\bvoid\s+'+re.escape(name)+r'\s*\(',modified)
   if not m:continue
   i=m.start();start=modified.rfind('/*@',0,i)
   if start>=0 and not modified[modified.index('*/',start)+2:i].strip():
    removed.append({'function':name,'contract':modified[start:i]});modified=modified[:start]+modified[i:]
  exclusions=[]
  if original.resolve()==(r/file).resolve():
   f=next(x for x in inventory.definitions(modified) if x['name']==item['helper']);body=modified[f['body_start']:f['end']]
   def exclude(match):
    if match.group(1)==item['initial']:return match.group(0)
    label='initial_only_'+str(len(exclusions)+1);exclusions.append({'label':label,'case':match.group(1) or 'default'})
    return match.group(0)+'\n      /*@ assert '+label+': \\false; */'
   body=re.sub(r'\bcase\s+(\w+)\s*:|\bdefault\s*:',exclude,body);modified=modified[:f['body_start']]+body+modified[f['end']:]
   assert len(exclusions)==(4 if item['tx'] else 7)
  assert v.verify.tokens(s)==v.verify.tokens(modified);destination.parent.mkdir(parents=True,exist_ok=True);destination.write_text(modified);replacements[original.resolve()]=destination;mapping[str(original)]={'original_sha256':v.digest(original),'view':str(destination),'view_sha256':v.digest(destination),'removed_contracts':removed,'checked_unreachable_assertions':exclusions,'c_tokens_identical':True}
 v.write_json(out/'view-map.json',mapping)
 extra={run/'run-inputs.json',src,run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt',pathlib.Path(__file__).resolve()}|set(view.rglob('*.c'))|set(view.rglob('*.h'))
 def adapt(a):
  i=next(i for i,x in enumerate(a) if x.startswith('-cpp-extra-args='));a[i]=a[i].replace('-cpp-extra-args=','-cpp-extra-args=-iquote'+str(view)+' ')
  for i,x in enumerate(a):
   if x.endswith('.c') and pathlib.Path(x).resolve() in replacements:a[i]=str(replacements[pathlib.Path(x).resolve()])
  a[1:1]=['-cpp-command','gcc -C -E','-cpp-frama-c-compliant'];i=a.index('-then');a[i:i]=['-inline-calls',','.join(helpers)];assert '-inline-stmt-contracts' not in a;return a
 a=adapt(shlex.split(src.read_text()));a[a.index('-wp-prover')+1]='tip,alt-ergo,z3,cvc5';a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(out/'report.json');a[a.index('-wp-session')+1]=str(out/'session');names=[fn]
 if args.context:
  es=d/'eva'/fn/'command.txt';entry=d/'eva'/fn/'entry.c';extra|={es,entry};e=adapt(shlex.split(es.read_text()));e[e.index('-report-csv')+1]=str(out/'eva-properties.csv');e[e.index('-save')+1]=str(out/'eva.sav');i=e.index('-eva');e[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns'];c=['-no-eva']+a[a.index('-wp'):];c.remove('-wp-rte');names+=['proofEvaGeneratedEntry'];c[c.index('-wp-fct')+1]=','.join(names);c[c.index('-wp-script')+1]='init';c+=['-then','-report','-report-csv',str(out/'properties.csv')];a=e+['-then']+c
 before=v.inputs(extra);v.write_json(out/'inputs-before.json',before);status={}
 try:
  v.command_run(a[:a.index('-then')]+['-print','-ocode',str(out/'parsed.c')],out,'parse');s=(out/'parsed.c').read_text();f=next(x for x in inventory.definitions(s) if x['name']==fn);body=s[f['body_start']:f['end']];assert all(not re.search(r'\b'+re.escape(name)+r'\s*\(',body) for name in helpers);assert 'requires' not in body and 'ensures' not in body;v.write_json(out/'body-view.json',{'helpers_inlined':helpers,'callee_statement_contracts_absent':True,'caller_contract_retained':True,'scope':'Only the initial-state paths are certified; general transition functions retain unproved branches.'})
  n=shlex.split((profile/'native-command.txt').read_text());native=[]
  for original,destination in originals:
   if original.suffix!='.c' or 'interfaces' in original.parts:continue
   first=list(n);first[-1]=str(original);v.command_run(first,out,'native-'+original.stem);first.remove('-fsyntax-only');first[1:1]=['-E','-P'];one=subprocess.check_output(first,cwd=r);second=list(first);second[1:1]=['-iquote'+str(view)];second[-1]=str(destination);two=subprocess.check_output(second,cwd=r);assert one==two;native.append({'source':str(original),'view':str(destination),'preprocessing_identical':True,'commands':[first,second]})
  v.write_json(out/'native.json',native);v.command_run(a,out)
 except (Exception,subprocess.TimeoutExpired) as exc:status['error']=str(exc)
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(out/'status.json',status);assert before==after
 if status.get('error'):failures.append(fn);print(fn,status,flush=True);continue
 g=json.load((out/'report.json').open());rows=[]
 if args.context:rows=[x for x in csv.DictReader((out/'properties.csv').open(),delimiter='\t') if x['function'] in names]
 exclusion_goals=[x for x in g if '_assert_initial_only_' in x['goal']];v.write_json(out/'exclusion-goals.json',exclusion_goals);
 if not args.context:assert len(exclusion_goals)==(4 if item['tx'] else 7) and all(x['passed'] for x in exclusion_goals)
 v.write_json(out/'result.json',{'inputs_unchanged':True,'goals':g,'properties':rows,'context':args.context,'scope':'Actual helper C inlined without statement contracts; independent initializer contract retained. Dead context properties require separate review and are not counted as positive evidence.'});print(fn,'actual-body',args.context,len(g),sum(x['passed'] for x in g),dict(collections.Counter(x['status'] for x in rows)),flush=True)
 if not g or not all(x['passed'] for x in g) or any(x['status'] not in ['Valid','Dead'] for x in rows):failures.append(fn)
v.write_json(work/'summary.json',{'unresolved':failures})
if failures:raise SystemExit(1)
