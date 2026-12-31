"""Write exact prospective schedules before their full capture begins."""
from pathlib import Path
import argparse,json,os
p=argparse.ArgumentParser();p.add_argument('--baseline',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();a.out.mkdir()
order={'osSuspendAllTasks':'helperSuspendResume','osResumeAllTasks':'helperSuspendResume','swapInt16':'helperSwap16','swapInt32':None,'ipv6AddrToString':'textExplicit','ipv6DumpHeader':'dumpIpv6Header'}
def wp(function,prop=None):
 return ['-wp-why3-config',str(a.baseline.resolve()/'why3.conf'),'-wp','-wp-model','Typed','-wp-rte','-wp-fct',function,'-rte-initialized',function,'-warn-invalid-pointer','-wp-init-const','-wp-no-init-summarize-array','-wp-literals','-wp-split','-wp-no-pruning','-wp-cache','none','-wp-par','1','-wp-timeout','1','-wp-prover','qed,alt-ergo,z3,cvc5','-wp-report-json','report.json','-wp-session','session']+(['-wp-prop',prop] if prop else [])+['-then','-report','-report-csv','properties.csv']
def eva(entry,selected):
 return ['-main',entry,'-no-lib-entry','-warn-invalid-pointer','-rte','-rte-select',selected+','+entry,'-rte-initialized',selected+','+entry,'-then','-no-rte','-eva','-eva-msg-key','-initial-state','-eva-precision','4','-eva-context-depth','1','-eva-context-width','1','-eva-no-skip-stdlib-specs','-eva-no-remove-redundant-alarms','-deps','-show-indirect-deps','-from-verify-assigns','-then','-report','-report-csv','eva-properties.csv']
phases={}
for phase in ['assessment','final']:
 phases[phase]=[]
 for function,entry in order.items():
  # Helpers independently selected; context pruning/empty reports stay separate.
  if entry is not None:phases[phase].append(('context-'+function,eva(entry,function)+['-then']+wp(function)))
  phases[phase].append(('independent-'+function,wp(function)))
phases['controls']=[]
for entry in ['negativeTextPointer','negativeTextWords','negativeTextOutput','negativeHeaderPointer','negativeHeaderInitialization']:
 phases['controls'].append((entry,eva(entry,','.join(order))))
for entry in ['falseText','falseHeader']:
 phases['controls'].append(('false-eva-'+entry,eva(entry,','.join(order))))
 phases['controls'].append(('false-wp-'+entry,wp(entry,'false_control')))
phases['callers']=[('modular-'+entry,wp(entry)) for entry in ['textExplicit','textStaticZero','dumpIpv6Header']]
phases['calibration']=[('parse',['-eva-msg-key','-initial-state','-print','-no-unicode','-ocode','effective.c'])]
index={}
for phase,stages in phases.items():
 index[phase]=[]
 for name,args in stages:
  file=phase+'-'+name+'.json';(a.out/file).write_text(json.dumps(args,indent=2)+'\n');index[phase].append({'name':name,'analysis':file})
(a.out/'schedule.json').write_text(json.dumps({'order':list(order),'phases':index,'limitations':['No Eva initial-state text only; final states, alarms, full CSV remain.','Actual swapInt16 is freshly checked. Extra swapInt32 is exposed because the whole endian unit triggers the importer guard; it receives independent support checks only, with no claimed target call/context. Formatter/Header stdio and static-buffer gaps remain. Header is an actual formatter caller; constructed wrappers do not establish packet processing.','Actual-body context and independent modular schedules distinct.','No transfer from historical trace-disabled bodies, libc initialization or assumed logger preservation.']},indent=2)+'\n');os.sync()
