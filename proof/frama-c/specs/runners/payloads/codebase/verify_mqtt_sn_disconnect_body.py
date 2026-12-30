"""Diagnose DISCONNECT using the actual swapInt16 body without its statement contract."""
import argparse,pathlib,json,sys,shlex,subprocess,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v,inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();view=out/'view';view.mkdir();mapping={}
for suffix in ['h','c']:
 original=r.parent/'Common'/('cpu_endian.'+suffix);s=original.read_text();i=s.index('uint16_t swapInt16(');start=s.rfind('/*@',0,i);end=s.index('*/',start)+2;assert not s[end:i].strip();changed=s[:start]+s[end:];assert v.verify.tokens(s)==v.verify.tokens(changed);destination=view/original.name;destination.write_text(changed);mapping[str(original)]={'view':str(destination),'original_sha256':v.digest(original),'view_sha256':v.digest(destination),'removed_contract':s[start:end],'tokens_identical':True}
v.write_json(out/'view-map.json',mapping);fn='mqttSnParseDisconnect';profile=run/'mqtt_sn__mqtt_sn_message.c';d=profile/fn;src=d/'command.txt';a=shlex.split(src.read_text());a=[str(view/'cpu_endian.c') if pathlib.Path(x).resolve()==(r.parent/'Common/cpu_endian.c') else x for x in a];i=next(i for i,x in enumerate(a) if x.startswith('-cpp-extra-args='));a[i]=a[i].replace('-cpp-extra-args=','-cpp-extra-args=-iquote'+str(view)+' ');a[1:1]=['-cpp-command','gcc -C -E','-cpp-frama-c-compliant'];i=a.index('-then');a[i:i]=['-inline-calls','swapInt16'];assert '-inline-stmt-contracts' not in a;a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-report-json')+1]=str(out/'report.json');a[a.index('-wp-session')+1]=str(out/'session');extra={src,run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt',pathlib.Path(__file__).resolve()}|set(view.glob('*'));before=v.inputs(extra);v.write_json(out/'inputs-before.json',before);status={}
try:
 v.command_run(a[:a.index('-then')]+['-print','-ocode',str(out/'parsed.c')],out,'parse');s=(out/'parsed.c').read_text();f=next(x for x in inventory.definitions(s) if x['name']==fn);body=s[f['body_start']:f['end']];assert not re.search(r'\bswapInt16\s*\(',body);assert not any(x in body for x in ['requires','ensures','assigns']);v.write_json(out/'parsed-check.json',{'actual_swap_body_inlined':True,'callee_call_absent':True,'callee_statement_contracts_absent':True})
 n=shlex.split((profile/'native-command.txt').read_text());n.remove('-fsyntax-only');n[1:1]=['-E','-P'];comparisons=[]
 for original,changed in [(r/'mqtt_sn/mqtt_sn_message.c',r/'mqtt_sn/mqtt_sn_message.c'),(r.parent/'Common/cpu_endian.c',view/'cpu_endian.c')]:
  first=n.copy();first[-1]=str(original);second=n.copy();second[1:1]=['-iquote'+str(view)];second[-1]=str(changed);one=subprocess.check_output(first,cwd=r);two=subprocess.check_output(second,cwd=r);assert one==two;comparisons.append({'original':str(original),'view':str(changed),'commands':[first,second],'preprocessing_identical':True})
 v.write_json(out/'native.json',comparisons);v.command_run(a,out)
except (RuntimeError,subprocess.TimeoutExpired) as e:status['error']=str(e)
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(out/'status.json',status)
assert before==after
if (out/'report.json').exists():
 goals=json.load((out/'report.json').open());v.write_json(out/'result.json',{'goals':goals,'scope':'Actual Common swapInt16 body inlined after annotation-only removal of declaration/definition contracts; target contract unchanged; packed byte/word modeling remains a separate issue.'});print(len(goals),sum(x['passed'] for x in goals),[x['goal'] for x in goals if not x['passed']])
print(status)
