"""Write exact prospective schedules before their full capture begins."""
from pathlib import Path
import argparse,json,os
p=argparse.ArgumentParser();p.add_argument('--baseline',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();a.out.mkdir()
order={'netBufferAt':'atEmpty','osSuspendAllTasks':None,'osResumeAllTasks':None,'swapInt16':None,'swapInt32':None,'ipv6ParseHopByHopOptHeader':'secondFailure','ipv6ParseDestOptHeader':'secondFailure'}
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
for entry in ['negativeOffset','negativeOffsetInit','negativeCount','negativeCountInit','negativeSingle','negativeReachedLength']:
 phases['controls'].append((entry,eva(entry,','.join(order))))
for entry in ['falseHop','falseDest','falseAt']:
 phases['controls'].append(('false-eva-'+entry,eva(entry,','.join(order))))
 phases['controls'].append(('false-wp-'+entry,wp(entry,'false_control')))
phases['callers']=[('modular-'+entry,wp(entry)) for entry in ['hopEmpty','destEmpty','secondFailure','atEmpty']]
phases['callers'] += [('eva-'+entry,eva(entry,','.join(order))) for entry in ['hopEmpty','destEmpty','secondFailure','ordinaryActiveChallenge']]
phases['callers'] += [('ordinary-'+fn,wp(fn)) for fn in ['ipv6ProcessPacket']]
phases['calibration']=[('parse',['-eva-msg-key','-initial-state','-print','-no-unicode','-ocode','effective.c'])]
index={}
for phase,stages in phases.items():
 index[phase]=[]
 for name,args in stages:
  file=phase+'-'+name+'.json';(a.out/file).write_text(json.dumps(args,indent=2)+'\n');index[phase].append({'name':name,'analysis':file})
(a.out/'schedule.json').write_text(json.dumps({'order':list(order),'phases':index,'limitations':['Explicit first/second capacity-error primary domain; all successful second-At/logging/options/ICMP cases excluded.','Readable partial/readonly headerOffset and descriptor fields admitted; no blanket separation or initialized payload.','Actual fresh At body independently selected with unchanged loop/range assertion. Its returned-local initialization/pointer/model/From cuts remain obligations.','Actual noRTOS/endian bodies selected freshly; no successful logger or backend substitution.','Primary context uses constructed secondFailure with real mallocNULL branches and two actual target bodies; no general API or universal typed-domain claim.','Actual ordinary ProcessPacket separately scheduled; ordinaryActiveChallenge deliberately outside primary domain.','Only initial-state text disabled; all final states/alarms/CSV retained. Empty/missing exports are never proof.']},indent=2)+'\n');os.sync()
