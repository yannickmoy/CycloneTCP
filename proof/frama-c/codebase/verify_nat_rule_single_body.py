"""Verify the single-port wrapper with the actual range setter and no callee statement contracts."""
import argparse,pathlib,json,sys,shlex,re,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();fn='natSetPortForwardingRule';callee='natSetPortRangeForwardingRule';profile=run/'nat__nat.c';target=profile/fn;view=out/'view';(view/'nat').mkdir(parents=True);transforms=[]
for rel in ['nat/nat.c','nat/nat.h']:
 source=r/rel;s=source.read_text();i=s.index('error_t '+callee+'(');a=s.rfind('/*@',0,i);z=s.index('*/',a)+2;assert not s[z:i].strip();stripped=s[:a]+'\n'*s[a:z].count('\n')+s[z:];assert v.verify.tokens(s)==v.verify.tokens(stripped);dest=view/rel;dest.write_text(stripped);transforms.append({'source':str(source),'source_sha256':v.digest(source),'view':str(dest),'view_sha256':v.digest(dest),'removed_contract':s[a:z]})
extra={r/'nat/nat.c',r/'nat/nat.h',view/'nat/nat.c',view/'nat/nat.h',target/'command.txt',profile/'native-command.txt',profile/'config/net_config.h',run/'run-inputs.json',run/'why3.conf',pathlib.Path(__file__).resolve()}|set((target/'interfaces').glob('*.c'));before=v.inputs(extra);v.write_json(out/'inputs-before.json',before);v.write_json(out/'body-view.json',{'transforms':transforms,'production_changes':False,'planned_callee_contract_removal':True})
status={}
try:
 a=shlex.split((target/'command.txt').read_text());assert '-inline-calls' not in a and '-inline-stmt-contracts' not in a
 a=[arg.replace('-cpp-extra-args=','-cpp-extra-args=-I'+str(view)+' ') if arg.startswith('-cpp-extra-args=') else str(view/'nat/nat.c') if arg.endswith('.c') and (r/arg).resolve()==(r/'nat/nat.c').resolve() else arg for arg in a]
 a[1:1]=['-cpp-command','gcc -E -C -I'+str(view)+' -I.']
 i=a.index('-then');a[i:i]=['-inline-calls',callee];a[a.index('-wp-report-json')+1]=str(out/'report.json');a[a.index('-wp-session')+1]=str(out/'session');parse=a[:a.index('-then')]+['-print','-ocode',str(out/'parsed.c')];v.command_run(parse,out,'parse');text=(out/'parsed.c').read_text();i=text.rindex('error_t '+fn+'(');start=text.index('\n{',i);body=text[start:text.index('\n}',start)+2];assert not re.search(r'\b'+callee+r'\s*\(',body);assert not any(word in body for word in ['requires','ensures','assigns']);v.write_json(out/'parsed-check.json',{'no_residual_call':True,'callee_statement_contracts_absent':True})
 native=shlex.split((profile/'native-command.txt').read_text());native.remove('-fsyntax-only');native[1:1]=['-E','-P'];one=subprocess.check_output(native,cwd=r);native[1:1]=['-I'+str(view)];native[-1]=str(view/'nat/nat.c');two=subprocess.check_output(native,cwd=r);assert one==two;v.write_json(out/'native.json',{'preprocessing_identical':True,'transformed_command':native})
 try:v.command_run(a,out)
 except (RuntimeError,subprocess.TimeoutExpired) as e:status['error']=str(e) if isinstance(e,RuntimeError) else 'TimeoutExpired'
 if (out/'report.json').exists():
  g=json.load((out/'report.json').open());status.update(goals=g,passed=sum(x['passed'] for x in g),scheduled=len(g));print(fn,len(g),status['passed'],flush=True)
  if g and all(x['passed'] for x in g):status['integrity']=json.loads(subprocess.check_output(['python3','/home/moy/framac_by_llm_project/LEANin/scripts/check_wp.py',str(out/'report.json'),str(out/'command.log'),'--functions',fn]))
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;v.write_json(out/'result.json',{'function':fn,**status,'inputs_unchanged':True,'scope':'Actual range setter inlined after removing only its definition/declaration contracts from token-equivalent proof views. Caller contract retained; no inline-stmt-contracts, no residual callee call or statement contract, native preprocessing equality. Actual lock/mutex closure is separately checked. Distinct from ordinary modular evidence.'})
