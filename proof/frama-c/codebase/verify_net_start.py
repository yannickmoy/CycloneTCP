"""Verify netStart flags/results/frames using the actual no-RTOS task backend."""
import argparse,pathlib,json,sys,shlex,re,subprocess,hashlib,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--baseline-tree',type=pathlib.Path);p.add_argument('--scope',choices=['baseline','general'],required=True);p.add_argument('--implementation',choices=['modular','inlined'],default='modular');args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'core').mkdir(parents=True);target=run/'core__net.c/netSetMacAddr';profile=target.parent;fn='netStart';checked=args.scope=='general';N=r'context!=\null';A='('+N+' && context->running==0)';oldA='('+N+r' && \old(context->running)==0)';read='context[0 .. ('+N+'?0:-1)].running';region='context[0 .. ('+A+'?0:-1)]'
lines=[' requires '+N+r' ==> \valid_read(&context->running);',' requires '+N+r' ==> \initialized(&context->running);']
for field in ['running','stop','taskId']:lines+=[' requires '+A+r' ==> \valid(&context->'+field+');']
lines+=[' requires '+A+r' ==> \object_pointer(&context->taskParams);',r' terminates \true;',r' exits \false;',r' assigns \result \from indirect:context,indirect:'+read+';',' assigns '+','.join(region+'.'+x for x in ['running','stop','taskId'])+' \\from indirect:context,indirect:'+read+';',r' ensures context==\null ==> \result==ERROR_INVALID_PARAMETER;',' ensures '+N+r' && \old(context->running)!=0 ==> \result==ERROR_ALREADY_RUNNING;',' ensures '+oldA+r' ==> \result==NO_ERROR;']
for field,value in [('running','TRUE'),('stop','FALSE'),('taskId','1')]:lines+=[' ensures '+oldA+' ==> context->'+field+'=='+value+';',' ensures '+oldA+r' ==> \initialized(&context->'+field+');']
spec='/*@\n'+'\n'.join(lines)+'\n*/\n'
for file in ['core/net.c','core/net.h']:
 old=((args.baseline_tree.resolve() if args.scope=='baseline' and args.baseline_tree else r)/file).read_text();s=old
 if checked:
  i=s.index('error_t '+fn+'(');start=s.rfind('/*@',0,i);end=s.index('*/',start)+2;assert not s[end:i].strip();s=s[:start]+spec+s[i:]
 assert v.verify.tokens(old)==v.verify.tokens(s);s=s.replace('#include "core/net.h"','#include "'+str(view/'core/net.h')+'"');(view/file).write_text(s)
helper=r'''/*@
 terminates \true;
 exits \false;
 assigns \result \from \nothing;
 ensures \result==1;
*/
OsTaskId osCreateTask(const char_t *name,OsTaskCode taskCode,void *arg,const OsTaskParameters *params);
'''
(view/'profile.h').write_text('#include "'+str(view/'core/net.h')+'"\n'+(helper if checked else ''))
a=shlex.split((profile/'native-command.txt').read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P'];a[-1]='core/net.c';old=subprocess.check_output(a);a[-1]=str(view/'core/net.c');new=subprocess.check_output(a);assert old==new;v.write_json(w/'native.json',{'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()});a.remove('-P');a.insert(1,'-dM');macros=subprocess.check_output(a,text=True);(w/'native-macros.txt').write_text(macros);assert '#define NET_RTOS_SUPPORT DISABLED' in macros and '#define _OS_PORT_NONE_H' in macros
entry=w/'entry.c';body=r'''NetContext context;error_t result;
 result=netStart(NULL);
 /*@ assert null_result: result==ERROR_INVALID_PARAMETER; */
 context.running=0;result=netStart(&context);
 /*@ assert start_result: result==NO_ERROR; */
 /*@ assert started: context.running==1 && context.stop==0 && context.taskId==1; */
 /*@ assert params_unwritten: !\initialized(&context.taskParams.stackSize) && !\initialized(&context.taskParams.priority); */
 result=netStart(&context);
 /*@ assert second_result: result==ERROR_ALREADY_RUNNING; */
 /*@ assert second_frame: context.running==1 && context.stop==0 && context.taskId==1; */
 {
 NetContext another;another.running=Frama_C_interval(INT32_MIN,-1);
 int_t before=another.running;
 result=netStart(&another);
 /*@ assert negative_result: result==ERROR_ALREADY_RUNNING && another.running==before; */
 /*@ assert negative_unwritten: !\initialized(&another.stop) && !\initialized(&another.taskId); */
 }
 {
 NetContext another;another.running=Frama_C_interval(1,INT32_MAX);
 int_t before=another.running;
 result=netStart(&another);
 /*@ assert positive_result: result==ERROR_ALREADY_RUNNING && another.running==before; */
 /*@ assert positive_unwritten: !\initialized(&another.stop) && !\initialized(&another.taskId); */
 }
 /*@ assert entropy_unwritten: !\initialized(&context.entropy); */
 /*@ assert deliberately_false: \false; */
'''
entry.write_text('#include "'+str(view/'core/net.c')+'"\n#include <__fc_builtin.h>\n#include <stdint.h>\n_Static_assert(NET_RTOS_SUPPORT==DISABLED && OS_INVALID_TASK_ID==0,"Reviewed no-RTOS task configuration");\nvoid proofEvaGeneratedEntry(void) {\n'+body+'\n}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index('core/net.c')]=str(view/'core/net.c');a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c')]
for flag in ['-wp-fct','-rte-initialized']:a[a.index(flag)+1]=fn
a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5' if checked else 'qed';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session');a+=['-wp-no-filter-init','-wp-print','-wp-no-split-switch','-wp-alias-vars','systemTicks,NET_DEFAULT_TX_ANCILLARY']
eva_src=target/'eva/netSetMacAddr/command.txt';ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c') and x!='core/ethernet.c'];chain=[fn,'osCreateTask']
for flag in ['-rte-select','-rte-initialized']:ev[ev.index(flag)+1]=','.join(chain)
ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns','-eva-domains','cvalue,equality','-eva-equality-through-calls','all']
a=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in a];ev=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in ev]
if args.implementation=='inlined':a[a.index('-then'):a.index('-then')]=['-inline-calls','osCreateTask'];ev[ev.index('-main'):ev.index('-main')]=['-inline-calls','osCreateTask']
extra={wp_src,eva_src,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.rglob('*.[ch]'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 jobs=[('eva',ev),('independent',a)]
 if checked:
  helpers=list(a)
  for flag in ['-wp-fct','-rte-initialized']:helpers[helpers.index(flag)+1]='osCreateTask'
  helpers[helpers.index('-wp-report-json')+1]=str(w/'helper/report.json');helpers[helpers.index('-wp-session')+1]=str(w/'helper/session');jobs.append(('helper',helpers))
  c=['-no-eva','-lib-entry']+a[a.index('-wp'):];c.remove('-wp-rte');c.remove('-wp-print');c[c.index('-wp-fct')+1]=','.join(chain+['proofEvaGeneratedEntry']);c[c.index('-wp-report-json')+1]=str(w/'combined/report.json');c[c.index('-wp-session')+1]=str(w/'combined/session');c+=['-then','-report','-report-csv',str(w/'combined/properties.csv')];jobs.append(('combined',ev+['-then']+c))
 for mode,cmd in jobs:
  try:v.command_run(cmd,w/mode)
  except (RuntimeError,subprocess.TimeoutExpired) as e:status[mode]=str(e)
  if (w/mode/'properties.csv').exists():
   rs=[x for x in csv.DictReader((w/mode/'properties.csv').open(),delimiter='\t') if x['function'] in chain+['proofEvaGeneratedEntry']];v.write_json(w/mode/'properties.json',rs);print(mode,collections.Counter(x['status'] for x in rs),flush=True)
  if (w/mode/'report.json').exists():
   g=json.load((w/mode/'report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/mode/'command.log').read_text())==[str(len(g))];print(mode,sum(x['passed'] for x in g),len(g),flush=True)
   for x in g:
    if not x['passed']:print(x['goal'],flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(w/'status.json',status);assert before==after
