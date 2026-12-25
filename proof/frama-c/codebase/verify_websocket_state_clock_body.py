"""Replay WebSocket state/time/substate resets with the actual clock body and no callee statement contract."""
import pathlib,shlex,sys,json,argparse,subprocess,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();header=r/'proof/frama-c/models/snmp_boot_clock.h';s=header.read_text();i=s.index('systime_t osGetSystemTime(');a=s.rfind('/*@',0,i);z=s.index('*/',a)+2;assert not s[z:i].strip();stripped=s[:a]+'\n'*s[a:z].count('\n')+s[z:];assert v.verify.tokens(s)==v.verify.tokens(stripped);view=out/'clock-body-view.h';view.write_text(stripped);v.write_json(out/'body-view.json',{'original':str(header),'sha256':v.digest(header),'view_sha256':v.digest(view),'removed_contract':s[a:z],'planned_clock_contract_removal':True,'production_changes':False})
items=json.load((b/'websocket-state-clock-contexts.json').open());extra={header,view,pathlib.Path(__file__).resolve(),b/'websocket-state-clock-contexts.json',run/'run-inputs.json',run/'why3.conf'}
for item in items:
 profile=run/item['file'].replace('/','__');target=profile/item['fn']
 extra.update({target/'command.txt',profile/'native-command.txt',profile/'config/net_config.h'})
 extra.update((target/'interfaces').glob('*.c'))
before=v.inputs(extra);v.write_json(out/'inputs-before.json',before);records=[]
try:
 for x in items:
  fn=x['fn'];d=run/x['file'].replace('/','__')/fn;work=out/fn;work.mkdir();a=shlex.split((d/'command.txt').read_text());assert '-inline-calls' not in a and '-inline-stmt-contracts' not in a;a=[arg.replace(str(header),str(view)) for arg in a];i=a.index('-then');a[i:i]=['-inline-calls','osGetSystemTime'];a[a.index('-wp-report-json')+1]=str(work/'report.json');a[a.index('-wp-session')+1]=str(work/'session');parse=a[:a.index('-then')]+['-print','-ocode',str(work/'parsed.c')];v.command_run(parse,work,'parse');text=(work/'parsed.c').read_text();i=text.rindex('void '+fn+'(');start=text.index('\n{',i);body=text[start:text.index('\n}',start)+2];assert not re.search(r'\bosGetSystemTime\s*\(',body);assert not any(word in re.sub(r'\bloop\s+assigns', '', body) for word in ['requires','ensures','assigns']);v.write_json(work/'parsed-check.json', {'callee_call_absent':True,'callee_statement_contracts_absent':True,'loop_frames_retained':True});status={}
  try:v.command_run(a,work)
  except (RuntimeError,subprocess.TimeoutExpired) as e:status['error']=str(e) if isinstance(e,RuntimeError) else 'TimeoutExpired'
  if (work/'report.json').exists():
   g=json.load((work/'report.json').open());status.update(goals=g,passed=sum(vv['passed'] for vv in g),scheduled=len(g));print(fn,len(g),status['passed'],flush=True)
  v.write_json(work/'result.json',status);records.append({'function':fn,**status})
 profiles=[]
 for x in items:
  profile=run/x['file'].replace('/','__');a=shlex.split((profile/'native-command.txt').read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P'];outputs=[]
  for h in [header,view]:outputs.append(subprocess.check_output(a[:1]+['-include',str(h)]+a[1:],cwd=r))
  assert outputs[0]==outputs[1];profiles.append(x['file'])
 v.write_json(out/'native.json',{'preprocessing_identical':True,'profiles':profiles})
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;v.write_json(out/'result.json',{'functions':records,'inputs_unchanged':True,'scope':'Actual clock body inlined after removing only its declaration contract; caller contract retained, no inline-stmt-contracts, native preprocessing equality. Distinct from ordinary modular evidence.'})
