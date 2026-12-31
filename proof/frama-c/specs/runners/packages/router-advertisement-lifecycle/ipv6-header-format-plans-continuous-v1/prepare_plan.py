"""Write exact prospective schedules before their full capture begins."""
from pathlib import Path
import argparse,json,os
p=argparse.ArgumentParser();p.add_argument('--baseline',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();a.out.mkdir()
order={'netBufferAt':'helperFirst','swapInt16':'helperSwap','swapInt32':'helperSwap','ipv6FormatHopByHopOptHeader':'hopActive','ipv6FormatFragmentHeader':'fragmentActive'}
def wp(function,prop=None):
 return ['-wp-why3-config',str(a.baseline.resolve()/'why3.conf'),'-wp','-wp-model','Typed','-wp-rte','-wp-fct',function,'-rte-initialized',function,'-warn-invalid-pointer','-wp-init-const','-wp-no-init-summarize-array','-wp-literals','-wp-split','-wp-no-pruning','-wp-cache','none','-wp-par','1','-wp-timeout','1','-wp-prover','qed,alt-ergo,z3,cvc5','-wp-report-json','report.json','-wp-session','session']+(['-wp-prop',prop] if prop else [])+['-then','-report','-report-csv','properties.csv']
def eva(entry,selected):
 return ['-main',entry,'-no-lib-entry','-warn-invalid-pointer','-rte','-rte-select',selected+','+entry,'-rte-initialized',selected+','+entry,'-then','-no-rte','-eva','-eva-msg-key=-initial-state','-eva-precision','4','-eva-context-depth','1','-eva-context-width','1','-eva-no-skip-stdlib-specs','-eva-no-remove-redundant-alarms','-deps','-show-indirect-deps','-from-verify-assigns','-then','-report','-report-csv','eva-properties.csv']
phases={}
for phase in ['assessment','final']:
 phases[phase]=[]
 for function,entry in order.items():
  # Helpers independently selected; context pruning/empty reports stay separate.
  if entry is not None:phases[phase].append(('context-'+function,eva(entry,function)+['-then']+wp(function)))
  phases[phase].append(('independent-'+function,wp(function)))
phases['controls']=[]
for entry in ['negativeOffsetPointer','negativeOffsetInitialized','negativeNext','negativeExtent','negativePayload','negativeSeparation','negativeAtNonempty']:
 phases['controls'].append((entry,eva(entry,','.join(order))))
for entry in ['falseHop','falseFragment','falseAt']:
 phases['controls'].append(('false-eva-'+entry,eva(entry,','.join(order))))
 phases['controls'].append(('false-wp-'+entry,wp(entry,'false_control')))
phases['callers']=[('modular-'+entry,wp(entry)) for entry in ['hopEarly','fragmentEarly','hopActive','fragmentActive']]
phases['callers'] += [('eva-'+entry,eva(entry,','.join(order))) for entry in ['hopEarly','fragmentEarly','laterChunkChallenge']]
phases['callers'].append(('ordinary-ipv6SendDatagram',wp('ipv6SendDatagram')))
phases['calibration']=[('parse',['-eva-msg-key=-initial-state','-print','-no-unicode','-ocode','effective.c'])]
index={}
for phase,stages in phases.items():
 index[phase]=[]
 for name,args in stages:
  file=phase+'-'+name+'.json';(a.out/file).write_text(json.dumps(args,indent=2)+'\n');index[phase].append({'name':name,'analysis':file})
(a.out/'schedule.json').write_text(json.dumps({'order':list(order),'phases':index,'limitations':['No Eva initial-state text only; final states, alarms, full CSV remain.','Actual first-chunk netBufferAt and endian16/32 bodies are independently selected and get separate actual-body contexts. Restricted helper requirements are cuts until checked; no inherited closure or initialization bridge. Primary first-chunk scope and bounded active separation exclude legitimate later-chunk/alias calls; native broader paths and ordinary SendDatagram remain separate.','Actual-body context and independent modular schedules distinct.','No transfer from prior helpers, malloc/union/typed alias initialization assumptions or successful buffer provider. Entry malloc NULL branches remain actual branches.']},indent=2)+'\n');os.sync()
