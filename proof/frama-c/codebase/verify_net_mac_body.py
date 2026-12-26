"""Prove the MAC setter using the actual conversion body without its disjoint-only contract."""
import argparse,pathlib,sys,json,shlex,re,subprocess,hashlib,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';view.mkdir();target=run/'core__net.c/netSetEui64';profile=target.parent
def remove_contract(s):
 i=s.index('void macAddrToEui64(');start=s.rfind('/*@',0,i);end=s.index('*/',start)+2;return s if s[end:i].strip() else s[:start]+s[end:]
for file in ['net.c','net.h','ethernet.c','ethernet.h']:
 original=(r/'core'/file).read_text();s=remove_contract(original) if file.startswith('ethernet.') else original;assert v.verify.tokens(original)==v.verify.tokens(s)
 for h in ['net.h','ethernet.h']:s=s.replace('#include "core/'+h+'"',f'#include "{view/h}"')
 (view/file).write_text(s)
iface=view/'callee-contracts.c';s=remove_contract((target/'interfaces/callee-contracts.c').read_text())
for h in ['net.h','ethernet.h']:s=s.replace('#include "core/'+h+'"',f'#include "{view/h}"')
iface.write_text(s)
native=shlex.split((profile/'native-command.txt').read_text());native.remove('-fsyntax-only');native[1:1]=['-E','-P']
for file in ['net.c','ethernet.c']:
 native[-1]='core/'+file;orig=subprocess.check_output(native,cwd=r);native[-1]=str(view/file);new=subprocess.check_output(native,cwd=r);assert orig==new;v.write_json(w/(file+'.native.json'),{'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()})
src=target/'command.txt';a=shlex.split(src.read_text());a[a.index('core/net.c')]=str(view/'net.c');a=[str(iface) if x.endswith('/interfaces/callee-contracts.c') else x for x in a];a[a.index('-then'):a.index('-then')]=[str(view/'ethernet.c'),'-inline-calls','macAddrToEui64']
for flag in ['-wp-fct','-rte-initialized']:a[a.index(flag)+1]='netSetMacAddr'
a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'report.json');a[a.index('-wp-session')+1]=str(w/'session');a+=['-wp-print'];extra={src,pathlib.Path(__file__),target/'interfaces/callee-contracts.c',run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.glob('*.[ch]'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:v.command_run(a,w)
except (RuntimeError,subprocess.TimeoutExpired) as e:status['error']=str(e)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(w/'status.json',status);assert before==after
if (w/'report.json').exists():
 g=json.load((w/'report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/'command.log').read_text())==[str(len(g))];assert any('_assert_rte' in x['goal'] for x in g);v.write_json(w/'result.json',{'goals':g,'accepted_general':False,'all_wp_goals_passed':all(x['passed'] for x in g)});print('netSetMacAddr',sum(x['passed'] for x in g),len(g),flush=True)
 for x in g:
  if not x['passed']:print(x['goal'],flush=True)
 if not all(x['passed'] for x in g):raise SystemExit(1)
else:raise RuntimeError(status)
