"""Check both empty retransmission-queue operations with a field-level, actual timer-stop helper."""
import argparse,pathlib,json,sys,shlex,re,subprocess,hashlib,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--scope',choices=['baseline','empty'],required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';view.mkdir();target=run/'core__net.c/netSetMacAddr';profile=target.parent;functions=['tcpFlushRetransmitQueue','tcpUpdateRetransmitQueue'];checked=args.scope=='empty'
def replace_spec(s,fn,spec):
 i=s.index('void '+fn+'(');start=s.rfind('/*@',0,i);end=s.index('*/',start)+2;assert not s[end:i].strip();return s[:start]+spec+'\n'+s[i:]
specs={}
for fn in functions:
 flushing=fn=='tcpFlushRetransmitQueue';specs[fn]='/*@\n requires '+('\\valid' if flushing else '\\valid_read')+r'(&socket->retransmitQueue);'+r'''
 requires \initialized(&socket->retransmitQueue);
 requires socket->retransmitQueue==\null;
 requires \valid(&socket->retransmitTimer.running);
 terminates \true;
 exits \false;
 assigns '''+('socket->retransmitQueue,' if flushing else '')+r'''socket->retransmitTimer.running \from indirect:socket,indirect:socket->retransmitQueue;
 ensures socket->retransmitQueue==\null;
 ensures \initialized(&socket->retransmitQueue);
 ensures socket->retransmitTimer.running==FALSE;
 ensures \initialized(&socket->retransmitTimer.running);
*/'''
timer=r'''/*@
 requires \valid(&timer->running);
 terminates \true;
 exits \false;
 assigns timer->running \from indirect:timer;
 ensures timer->running==FALSE;
 ensures \initialized(&timer->running);
*/'''
for file in ['tcp_misc.c','tcp_misc.h','net_misc.c','net_misc.h','net.h','net_mem.c']:
 old=(r/'core'/file).read_text();s=old
 if checked and file in ['tcp_misc.c','tcp_misc.h']:
  for fn in functions:
   s=replace_spec(s,fn,specs[fn])
   if file.endswith('.c'):
    i=s.index('void '+fn+'(');k=s.index('   while(queueItem != NULL)',i);locals='queueItem' if fn=='tcpFlushRetransmitQueue' else 'queueItem,prevQueueItem,length,header';ann=r'   /*@ loop invariant queueItem==\null; loop assigns '+locals+r'; loop variant 0; */'+'\n';s=s[:k]+ann+s[k:];k=s.index('{',s.index('   while(queueItem != NULL)',i))+1;s=s[:k]+'\n'+r'      /*@ assert scope_empty_retransmit: \false; */'+s[k:]
 if checked and file in ['net_misc.c','net_misc.h']:s=replace_spec(s,'netStopTimer',timer)
 assert v.verify.tokens(old)==v.verify.tokens(s)
 for header in ['tcp_misc.h','net_misc.h','net.h']:s=s.replace('#include "core/'+header+'"','#include "'+str(view/header)+'"')
 (view/file).write_text(s)
for file in ['tcp_misc.c','net_misc.c','net_mem.c']:
 a=shlex.split((profile/'native-command.txt').read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P'];a[-1]='core/'+file;old=subprocess.check_output(a);a[-1]=str(view/file);new=subprocess.check_output(a);assert old==new;v.write_json(w/(file+'.native.json'),{'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()})
entry=w/'entry.c';body=''
for index,fn in enumerate(functions):
 name='s'+str(index);body+='Socket '+name+';'+name+'.retransmitQueue=NULL;'+fn+'(&'+name+');\n';body+=' /*@ assert head_'+name+': '+name+r'.retransmitQueue==\null; */'+'\n /*@ assert stopped_'+name+': '+name+'.retransmitTimer.running==FALSE; */\n'
 for field in ['retransmitTimer.startTime','retransmitTimer.interval','retransmitCount','sndUna','rto']:body+=' /*@ assert unused_'+name+'_'+field.replace('.','_')+r': !\initialized(&'+name+'.'+field+'); */\n'
body+=r'''Socket current;current.retransmitQueue=NULL;current.retransmitTimer.running=Frama_C_interval(INT32_MIN,INT32_MAX);current.retransmitTimer.startTime=(systime_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);current.retransmitTimer.interval=(systime_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);current.retransmitCount=(uint_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 systime_t oldStart=current.retransmitTimer.startTime,oldInterval=current.retransmitTimer.interval;uint_t oldCount=current.retransmitCount;
 if(Frama_C_interval(0,1))tcpFlushRetransmitQueue(&current);else tcpUpdateRetransmitQueue(&current);
 /*@ assert stopped_current: current.retransmitTimer.running==FALSE; */
 /*@ assert start_unchanged: current.retransmitTimer.startTime==oldStart; */
 /*@ assert interval_unchanged: current.retransmitTimer.interval==oldInterval; */
 /*@ assert count_unchanged: current.retransmitCount==oldCount; */
 /*@ assert deliberately_false: \false; */
''';entry.write_text('#include "'+str(view/'tcp_misc.c')+'"\n#include <__fc_builtin.h>\n#include <stdint.h>\nvoid proofEvaGeneratedEntry(void) {\n'+body+'\n}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index('core/net.c')]=str(view/'tcp_misc.c');a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c')];selected=','.join(functions+['netStopTimer'])
for flag in ['-wp-fct','-rte-initialized']:a[a.index(flag)+1]=selected
a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5' if checked else 'qed';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session');a+=['-wp-print','-wp-alias-vars','systemTicks,NET_DEFAULT_TX_ANCILLARY'];a[a.index('-then'):a.index('-then')]=[str(view/'net_misc.c'),str(view/'net_mem.c')]
eva_src=target/'eva/netSetMacAddr/command.txt';ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c') and x!='core/ethernet.c'];ev[ev.index('-main'):ev.index('-main')]=[str(view/'net_misc.c'),str(view/'net_mem.c')]
for flag in ['-rte-select','-rte-initialized']:ev[ev.index(flag)+1]=selected
ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns','-eva-domains','cvalue,equality','-eva-equality-through-calls','all'];extra={pathlib.Path(__file__),entry,wp_src,eva_src,run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.glob('*.[ch]'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 jobs=[('eva',ev),('independent',a)]
 if checked:
  c=['-no-eva','-lib-entry']+a[a.index('-wp'):];c.remove('-wp-rte');c.remove('-wp-print');c[c.index('-wp-fct')+1]=selected+',proofEvaGeneratedEntry';c[c.index('-wp-report-json')+1]=str(w/'combined/report.json');c[c.index('-wp-session')+1]=str(w/'combined/session');c+=['-then','-report','-report-csv',str(w/'combined/properties.csv')];jobs.append(('combined',ev+['-then']+c))
 for mode,cmd in jobs:
  try:v.command_run(cmd,w/mode)
  except (RuntimeError,subprocess.TimeoutExpired) as e:status[mode]=str(e)
  if (w/mode/'properties.csv').exists():
   rs=[x for x in csv.DictReader((w/mode/'properties.csv').open(),delimiter='\t') if x['function'] in functions+['netStopTimer','proofEvaGeneratedEntry']];v.write_json(w/mode/'properties.json',rs);print(mode,collections.Counter(x['status'] for x in rs),flush=True)
  if (w/mode/'report.json').exists():
   g=json.load((w/mode/'report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/mode/'command.log').read_text())==[str(len(g))];print(mode,sum(x['passed'] for x in g),len(g),collections.Counter(x['function'] for x in g),flush=True)
   for x in g:
    if not x['passed']:print(x['goal'],flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(w/'status.json',status);assert before==after
