"""Investigate link-state updates, with a separate unchanged-state theorem and actual no-RTOS locks."""
import argparse,pathlib,json,sys,shlex,re,subprocess,hashlib,csv,collections,shutil
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--scope',choices=['baseline','unchanged'],required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();target=run/'core__net.c/netSetMacAddr';profile=target.parent;fn='netSetLinkState';view=w/'view';view.mkdir();spec=r'''/*@
 requires interface!=\null ==> \valid_read(&interface->netContext);
 requires interface!=\null ==> \initialized(&interface->netContext);
 requires interface!=\null ==> \valid_read(interface->netContext);
 requires interface!=\null ==> \valid_read(&interface->linkState);
 requires interface!=\null ==> \initialized(&interface->linkState);
 requires interface!=\null ==> interface->linkState==linkState;
 terminates \true;
 exits \false;
 assigns \result \from indirect:interface;
 ensures \result==(interface==\null ? ERROR_INVALID_PARAMETER : NO_ERROR);
*/'''
for file in ['net.c','net.h','net_misc.c']:
 original=(r/'core'/file).read_text();s=original
 if args.scope=='unchanged' and file in ['net.c','net.h']:
  i=s.index('error_t '+fn+'(');start=s.rfind('/*@',0,i);end=s.index('*/',start)+2;assert not s[end:i].strip();s=s[:start]+spec+'\n'+s[i:]
 if args.scope=='unchanged' and file=='net.c':
  mark='      //Update link state\n';k=s.index(mark,s.index('error_t netSetLinkState('));s=s[:k]+r'      /*@ assert scope_no_dispatch: \false; */'+'\n'+s[k:]
 assert v.verify.tokens(original)==v.verify.tokens(s);s=s.replace('#include "core/net.h"',f'#include "{view/"net.h"}"');(view/file).write_text(s)
native=shlex.split((profile/'native-command.txt').read_text());native.remove('-fsyntax-only');native[1:1]=['-E','-P'];native[-1]='core/net.c';old=subprocess.check_output(native,cwd=r);native[-1]=str(view/'net.c');new=subprocess.check_output(native,cwd=r);assert old==new;v.write_json(w/'native.json',{'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()})
native[-1]='core/net_misc.c';old_misc=subprocess.check_output(native,cwd=r);native[-1]=str(view/'net_misc.c');new_misc=subprocess.check_output(native,cwd=r);assert old_misc==new_misc;v.write_json(w/'net_misc.native.json',{'preprocessing_identical':True,'sha256':hashlib.sha256(new_misc).hexdigest()})
entry=w/'entry.c';s=f'''#include "{view/'net.c'}"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {{
 NetContext ctx;NetInterface iface;error_t e;int state=Frama_C_interval(INT32_MIN,INT32_MAX);
 e=netSetLinkState(NULL,state);
 /*@ assert null_result: e==ERROR_INVALID_PARAMETER; */
 iface.netContext=&ctx;iface.linkState=state;iface.id=42;
 e=netSetLinkState(&iface,iface.linkState);
 /*@ assert unchanged: e==NO_ERROR && iface.linkState==state && iface.id==42; */
 /*@ assert partial_context: !\\initialized(&ctx.mutex); */
 static const NetContext readonly_context={{0}};
 const NetInterface readonly_interface={{.netContext=(NetContext *)&readonly_context,.linkState=-17,.id=43}};
 e=netSetLinkState((NetInterface *)&readonly_interface,-17);
 /*@ assert readonly: e==NO_ERROR && readonly_interface.linkState==-17 && readonly_interface.id==43; */
'''
if args.scope=='baseline':s+=' NetContext changed_context={0};NetInterface changed_interface={.netContext=&changed_context,.linkState=0};\n e=netSetLinkState(&changed_interface,1);\n /*@ assert changed_return: e==NO_ERROR; */\n'
s+=' /*@ assert deliberately_false: e==17; */\n}\n';entry.write_text(s)
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index('core/net.c')]=str(view/'net.c');a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c')];a[a.index('-then'):a.index('-then')]=[str(view/'net_misc.c')]
for flag in ['-wp-fct','-rte-initialized']:a[a.index(flag)+1]=fn
a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session');a+=['-wp-print']
eva_src=target/'eva/netSetMacAddr/command.txt';ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c') and x!='core/ethernet.c'];ev[ev.index('-main'):ev.index('-main')]=[str(view/'net_misc.c')]
for flag in ['-rte-select','-rte-initialized']:ev[ev.index(flag)+1]=fn
ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns','-eva-domains','cvalue,equality','-eva-equality-through-calls','all']
extra={wp_src,eva_src,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.glob('*.[ch]'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 jobs=[('eva',ev),('independent',a)]
 if args.scope=='unchanged':
  c=['-no-eva']+a[a.index('-wp'):];c.remove('-wp-rte');c.remove('-wp-print');c[c.index('-wp-fct')+1]=fn+',proofEvaGeneratedEntry';c[c.index('-wp-report-json')+1]=str(w/'combined/report.json');c[c.index('-wp-session')+1]=str(w/'combined/session');c+=['-then','-report','-report-csv',str(w/'combined/properties.csv')];jobs.append(('combined',ev+['-then']+c))
 for mode,cmd in jobs:
  try:v.command_run(cmd,w/mode)
  except (RuntimeError,subprocess.TimeoutExpired) as e:status[mode]=str(e)
  if mode=='eva' and (w/'eva/properties.csv').exists():
   rs=[x for x in csv.DictReader((w/'eva/properties.csv').open(),delimiter='\t') if x['function'] in [fn,'netProcessLinkChange','proofEvaGeneratedEntry']];v.write_json(w/'eva/result.json',{'checks':rs});print('Eva',collections.Counter(x['status'] for x in rs),flush=True)
 if (w/'independent/report.json').exists():
  g=json.load((w/'independent/report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/'independent/command.log').read_text())==[str(len(g))];assert any('_assert_rte' in x['goal'] for x in g);v.write_json(w/'independent/result.json',{'goals':g,'accepted_general':False});print(args.scope,sum(x['passed'] for x in g),len(g),flush=True)
  for x in g:
   if not x['passed']:print(x['goal'],flush=True)
 if args.scope=='unchanged' and (w/'combined/report.json').exists():
  g=json.load((w/'combined/report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/'combined/command.log').read_text())==[str(len(g))];rs=[x for x in csv.DictReader((w/'combined/properties.csv').open(),delimiter='\t') if x['function'] in [fn,'netProcessLinkChange','proofEvaGeneratedEntry']];v.write_json(w/'combined/result.json',{'goals':g,'checks':rs});print('Combined',sum(x['passed'] for x in g),len(g),collections.Counter(x['status'] for x in rs),flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(w/'status.json',status);assert before==after
