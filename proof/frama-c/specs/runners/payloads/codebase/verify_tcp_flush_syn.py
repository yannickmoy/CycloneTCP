"""Investigate empty/single-item SYN queue release with the actual heap-backed no-RTOS allocator."""
import argparse,pathlib,json,sys,shlex,re,subprocess,hashlib,csv,collections,shutil
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--scope',choices=['baseline','empty','single'],required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();target=run/'core__net.c/netSetMacAddr';profile=target.parent;fn='tcpFlushSynQueue';view=w/'view';view.mkdir();q='socket->synQueue';has=q+r'!=\null'
lines=[r' requires \valid(&socket->synQueue);',r' requires \initialized(&socket->synQueue);']
if args.scope=='empty':lines+=[' requires '+q+r'==\null;']
else:
 lines+=[' requires '+q+r'==\null || \object_pointer('+q+');',' requires '+has+r' ==> \valid_read(&'+q+'->next);',' requires '+has+r' ==> \initialized(&'+q+'->next);',' requires '+has+' ==> '+q+r'->next==\null;',' requires '+has+r' ==> \freeable('+q+');',' requires '+has+r' ==> \separated('+q+',&socket->synQueue);']
lines += [r' terminates \true;',r' exits \false;']
if args.scope=='empty':lines += [r' assigns socket->synQueue \from indirect:socket,indirect:socket->synQueue;']
else:lines += [r' assigns socket->synQueue,__fc_heap_status \from __fc_heap_status,socket->synQueue,socket->synQueue->next,indirect:socket,indirect:socket->synQueue,indirect:socket->synQueue->next;']
lines += [r' ensures socket->synQueue==\null;',r' ensures \initialized(&socket->synQueue);'];spec='/*@\n'+'\n'.join(lines)+'\n*/'
for file in ['tcp_misc.c','tcp_misc.h']:
 old=(r/'core'/file).read_text();s=old
 if args.scope!='baseline':
  i=s.index('void '+fn+'(');start=s.rfind('/*@',0,i);end=s.index('*/',start)+2;assert not s[end:i].strip();s=s[:start]+spec+'\n'+s[i:]
  if file.endswith('.c'):
   i=s.index('void '+fn+'(');k=s.index('   while(queueItem != NULL)',i)
   if args.scope=='empty':ann=r'   /*@ loop invariant queueItem==\null; loop assigns queueItem; loop variant 0; */'+'\n'
   else:ann='   /*@\n      loop invariant queueItem=='+q+r' || queueItem==\null;'+'\n      loop assigns queueItem,__fc_heap_status;\n      loop variant queueItem==\\null?0:1;\n   */\n'
   s=s[:k]+ann+s[k:]
   if args.scope=='empty':
    k=s.index('{',s.index('   while(queueItem != NULL)',i))+1;s=s[:k]+'\n'+r'      /*@ assert scope_empty_queue: \false; */'+s[k:]
 assert v.verify.tokens(old)==v.verify.tokens(s)
 if file.endswith('.c'):s=s.replace('#include "core/tcp_misc.h"',f'#include "{view/"tcp_misc.h"}"')
 (view/file).write_text(s)
native=shlex.split((profile/'native-command.txt').read_text());native.remove('-fsyntax-only');native[1:1]=['-E','-P'];native[-1]='core/tcp_misc.c';old=subprocess.check_output(native,cwd=r);native[-1]=str(view/'tcp_misc.c');new=subprocess.check_output(native,cwd=r);assert old==new;v.write_json(w/'native.json',{'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()})
entry=w/'entry.c';body=r"""Socket empty;empty.synQueue=NULL;tcpFlushSynQueue(&empty);
 /*@ assert empty_null: empty.synQueue==\null; */
 /*@ assert untouched_state: !\initialized(&empty.state); */
"""
if args.scope!='empty':body+=r"""Socket socket;TcpSynQueueItem *node=malloc(sizeof(TcpSynQueueItem));socket.synQueue=node;
 if(node!=NULL)node->next=NULL;
 tcpFlushSynQueue(&socket);
 /*@ assert released_head: socket.synQueue==\null; */
 /*@ assert released_storage: node==\null || !\valid(node); */
 /*@ assert untouched_events: !\initialized(&socket.eventFlags); */
"""
body+=r'/*@ assert deliberately_false: \false; */';entry.write_text('#include "'+str(view/'tcp_misc.c')+'"\n#include <__fc_builtin.h>\n#include <stdlib.h>\n#if NET_MEM_POOL_SUPPORT != DISABLED\n#error This proof profile requires the heap backend\n#endif\nvoid proofEvaGeneratedEntry(void) {\n'+body+'\n}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index('core/net.c')]=str(view/'tcp_misc.c');a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c')]
for flag in ['-wp-fct','-rte-initialized']:a[a.index(flag)+1]=fn
a[a.index('-wp-prover')+1]='qed' if args.scope=='baseline' else 'alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session');a+=['-wp-print','-wp-alias-vars','systemTicks,NET_DEFAULT_TX_ANCILLARY']
eva_src=target/'eva/netSetMacAddr/command.txt';ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c') and x!='core/ethernet.c']
for flag in ['-rte-select','-rte-initialized']:ev[ev.index(flag)+1]=fn+',memPoolFree,osFreeMem'
ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns','-eva-domains','cvalue,equality','-eva-equality-through-calls','all']
a.insert(a.index('-then'),str(r/'core/net_mem.c'));ev.insert(ev.index('-main'),str(r/'core/net_mem.c'))
extra={wp_src,eva_src,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.glob('*.[ch]'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 jobs=[('eva',ev),('independent',a)]
 if args.scope!='baseline':
  c=['-no-eva','-lib-entry']+a[a.index('-wp'):];c.remove('-wp-rte');c.remove('-wp-print');c[c.index('-wp-fct')+1]=fn+',proofEvaGeneratedEntry';c[c.index('-wp-report-json')+1]=str(w/'combined/report.json');c[c.index('-wp-session')+1]=str(w/'combined/session');c+=['-then','-report','-report-csv',str(w/'combined/properties.csv')];jobs.append(('combined',ev+['-then']+c))
 for mode,cmd in jobs:
  try:v.command_run(cmd,w/mode)
  except (RuntimeError,subprocess.TimeoutExpired) as e:status[mode]=str(e)
  if mode=='eva' and (w/'eva/properties.csv').exists():
   rs=[x for x in csv.DictReader((w/'eva/properties.csv').open(),delimiter='\t') if x['function'] in [fn,'memPoolFree','osFreeMem','proofEvaGeneratedEntry']];v.write_json(w/'eva/result.json',{'checks':rs});print('Eva',collections.Counter(x['status'] for x in rs),flush=True)
 if (w/'independent/report.json').exists():
  g=json.load((w/'independent/report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/'independent/command.log').read_text())==[str(len(g))];assert any('_assert_rte' in x['goal'] for x in g);v.write_json(w/'independent/result.json',{'goals':g,'accepted_general':False});print(args.scope,sum(x['passed'] for x in g),len(g),flush=True)
  for x in g:
   if not x['passed']:print(x['goal'],flush=True)
 if (w/'combined/report.json').exists():
  g=json.load((w/'combined/report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/'combined/command.log').read_text())==[str(len(g))];rs=[x for x in csv.DictReader((w/'combined/properties.csv').open(),delimiter='\t') if x['function'] in [fn,'memPoolFree','osFreeMem','proofEvaGeneratedEntry']];v.write_json(w/'combined/result.json',{'goals':g,'checks':rs});print('Combined',sum(x['passed'] for x in g),len(g),collections.Counter(x['status'] for x in rs),flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(w/'status.json',status);assert before==after
