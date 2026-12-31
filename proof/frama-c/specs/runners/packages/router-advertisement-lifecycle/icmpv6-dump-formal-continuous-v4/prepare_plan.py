"""Write exact prospective schedules before their full capture begins."""
from pathlib import Path
import argparse,json,os
p=argparse.ArgumentParser();p.add_argument('--baseline',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();a.out.mkdir()
order={'osSuspendAllTasks':'helperSuspendResume','osResumeAllTasks':'helperSuspendResume','swapInt16':'helperSwap16','swapInt32':'helperSwap16','icmpv6DumpMessage':'dumpMessageFields','icmpv6DumpEchoMessage':'dumpEchoFields'}
def wp(function,prop=None):
 return ['-wp-why3-config',str(a.baseline.resolve()/'why3.conf'),'-wp','-wp-model','Typed','-wp-rte','-wp-fct',function,'-rte-initialized',function,'-warn-invalid-pointer','-wp-init-const','-wp-no-init-summarize-array','-wp-literals','-wp-split','-wp-no-pruning','-wp-cache','none','-wp-par','1','-wp-timeout','1','-wp-prover','qed,alt-ergo,z3,cvc5','-wp-report-json','report.json','-wp-session','session']+(['-wp-prop',prop] if prop else [])+['-then','-report','-report-csv','properties.csv']
def eva(entry,selected):
 return ['-main',entry,'-no-lib-entry','-warn-invalid-pointer','-rte','-rte-select',selected+','+entry,'-rte-initialized',selected+','+entry,'-then','-no-rte','-eva','-eva-msg-key','-initial-state','-eva-precision','4','-eva-context-depth','1','-eva-context-width','1','-eva-no-skip-stdlib-specs','-eva-no-remove-redundant-alarms','-deps','-show-indirect-deps','-from-verify-assigns','-then','-report','-report-csv','eva-properties.csv']
phases={}
for phase in ['assessment','final']:
 phases[phase]=[]
 for function,entry in order.items():
  # Helpers independently selected; context pruning/empty reports stay separate.
  phases[phase].append(('context-'+function,eva(entry,function)+['-then']+wp(function)))
  phases[phase].append(('independent-'+function,wp(function)))
phases['controls']=[]
for entry in ['negativeDumpMessagePointer','negativeDumpMessageType','negativeDumpMessageCode','negativeDumpMessageChecksum','negativeDumpEchoPointer','negativeDumpEchoIdentifier','negativeDumpEchoSequence']:
 phases['controls'].append((entry,eva(entry,','.join(order))))
for entry in ['falseDumpMessage','falseDumpEcho']:
 phases['controls'].append(('false-eva-'+entry,eva(entry,','.join(order))))
 phases['controls'].append(('false-wp-'+entry,wp(entry,'false_control')))
phases['callers']=[('modular-'+entry,wp(entry)) for entry in ['dumpMessageFields','dumpEchoFields','dumpMessageReadonly','icmpv6ProcessMessage','icmpv6ProcessEchoRequest']]
phases['calibration']=[('parse',['-eva-msg-key','-initial-state','-print','-no-unicode','-ocode','effective.c'])]
index={}
for phase,stages in phases.items():
 index[phase]=[]
 for name,args in stages:
  file=phase+'-'+name+'.json';(a.out/file).write_text(json.dumps(args,indent=2)+'\n');index[phase].append({'name':name,'analysis':file})
(a.out/'schedule.json').write_text(json.dumps({'order':list(order),'phases':index,'limitations':['No Eva initial-state text only; final states, alarms, full CSV remain.','swapInt32 is independently selected because the actual endian C unit exposes it and ordinary caller bodies use it. Its helperSwap16 context does not reach it; empty schedules are not certificates.','Actual-body context and independent modular schedules distinct.','No transfer from historical trace-disabled bodies, libc initialization or assumed logger preservation.']},indent=2)+'\n');os.sync()
