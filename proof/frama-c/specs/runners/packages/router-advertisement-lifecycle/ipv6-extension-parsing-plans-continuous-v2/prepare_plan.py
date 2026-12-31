"""Write exact prospective schedules before their full capture begins."""
from pathlib import Path
import argparse,json,os
p=argparse.ArgumentParser();p.add_argument('--baseline',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();a.out.mkdir()
order={'netBufferAt':'helperAt','netBufferGetLength':'helperLength','swapInt16':'helperSwap','swapInt32':None,'ipv6SkipExtensionHeaders':'skipActive','ipv6ParseOptions':'optionsActive'}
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
for entry in ['negativeCountPointer','negativeCountInit','negativeSingle','negativePayload','negativeInitialized','negativeOutputs','negativeOutputSeparation','negativeAction','negativeAncillarySeparation','negativeWrap']:
 phases['controls'].append((entry,eva(entry,','.join(order))))
for entry in ['falseSkip','falseOptions','falseAt','falseLength']:
 phases['controls'].append(('false-eva-'+entry,eva(entry,','.join(order))))
 phases['controls'].append(('false-wp-'+entry,wp(entry,'false_control')))
phases['callers']=[('modular-'+entry,wp(entry)) for entry in ['skipEmpty','optionsEmpty','skipActive','optionsActive']]
phases['callers'] += [('eva-'+entry,eva(entry,','.join(order))) for entry in ['skipEmpty','optionsEmpty','laterChunkChallenge']]
phases['callers'] += [('ordinary-'+fn,wp(fn)) for fn in ['ipv6ParseHopByHopOptHeader','ipv6ParseDestOptHeader','icmpv6SendErrorMessage']]
phases['calibration']=[('parse',['-eva-msg-key','-initial-state','-print','-no-unicode','-ocode','effective.c'])]
index={}
for phase,stages in phases.items():
 index[phase]=[]
 for name,args in stages:
  file=phase+'-'+name+'.json';(a.out/file).write_text(json.dumps(args,indent=2)+'\n');index[phase].append({'name':name,'analysis':file})
(a.out/'schedule.json').write_text(json.dumps({'order':list(order),'phases':index,'limitations':['One empty/single-chunk primary domain; full initialized payload on active paths is a stronger byte domain and may not close Typed field checks.','Actual fresh At/GetLength bodies independently selected; original loops/range assertion unchanged. Result initialization, pointer/From and helper cuts remain obligations.','Skip permits all active single-chunk extension chains, with mutually separated outputs but packet/descriptor aliases allowed after reads.','Options whole option-byte values<128 excludes ICMP-producing actions; real unknown skip/discard second At remains. Missing guarded ancillary loop frame explicit.','Actual ordinary callers separately scheduled; no successful network/callback substitution.','No initial-state text only; full final states/alarms/CSV preserved. Empty or missing schedules never counted as closure.']},indent=2)+'\n');os.sync()
