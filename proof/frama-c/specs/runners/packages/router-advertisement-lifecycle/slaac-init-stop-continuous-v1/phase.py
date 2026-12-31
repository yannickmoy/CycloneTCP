"""Original-body SLAAC investigation: separate modes, no synthetic success."""
import argparse,pathlib,json,shlex,subprocess,os
p=argparse.ArgumentParser();p.add_argument('--baseline',type=pathlib.Path,required=True);p.add_argument('--prepared',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--phase',choices=['setup','assess','final','controls','callers'],required=True);a=p.parse_args();out=a.out.resolve();out.mkdir();root=pathlib.Path.cwd();here=pathlib.Path(__file__).resolve().parent
raw=shlex.split((a.baseline/'ipv6__slaac.c/slaacInit/command.txt').read_text());front=['-no-variadic-translation',raw[raw.index('-machdep')],raw[raw.index('-machdep')+1],next(x for x in raw if x.startswith('-cpp-extra-args='))]
units=['CycloneTCP/ipv6/slaac.c','CycloneTCP/core/net.c','Common/os_port_none.c','CycloneTCP/proof/frama-c/codebase/contexts/slaac-init-stop-entry.c','CycloneTCP/proof/frama-c/strategies.c','CycloneTCP/proof/frama-c/core/strategies.c']
order={'osAcquireMutex':'proofMutex','osReleaseMutex':'proofMutex','netLock':'proofLock','netUnlock':'proofLock','slaacGetDefaultSettings':'proofSettings','slaacInit':'proofInit','slaacStop':'proofStop'}
def wp(function,prop=None):
 return ['-wp-why3-config',str(a.baseline.resolve()/'why3.conf'),'-wp','-wp-model','Typed','-wp-rte','-wp-fct',function,'-rte-initialized',function,'-warn-invalid-pointer','-wp-init-const','-wp-no-init-summarize-array','-wp-literals','-wp-split','-wp-no-pruning','-wp-cache','none','-wp-par','1','-wp-timeout','1','-wp-prover','qed,alt-ergo,z3,cvc5','-wp-report-json','report.json','-wp-session','session']+(['-wp-prop',prop] if prop else [])+['-then','-report','-report-csv','properties.csv']
def eva(entry,selected):
 return ['-main',entry,'-no-lib-entry','-warn-invalid-pointer','-rte','-rte-select',selected+','+entry,'-rte-initialized',selected+','+entry,'-then','-no-rte','-eva','-eva-precision','4','-eva-context-depth','1','-eva-context-width','1','-eva-no-skip-stdlib-specs','-eva-no-remove-redundant-alarms','-deps','-show-indirect-deps','-from-verify-assigns','-then','-report','-report-csv','eva-properties.csv']
stages=[]
def run(name,analysis,extra=''):
 d=out/name;cmd=['python3',str(here.parent/'original-body-adapter-continuous-v1/lane_importer.py'),'run','--original-definition','osAcquireMutex:Common/os_port_none.c','--original-definition','osReleaseMutex:Common/os_port_none.c','--prepared',str(a.prepared.resolve()),'--out',str(d)]
 for x in front:cmd+=['--frontend-arg='+ (x+extra if x.startswith('-cpp-extra-args=') else x)]
 for x in units:cmd+=['--source',x]
 cmd+=['--']+analysis
 (out/(name+'-wrapper-argv.json')).write_text(json.dumps(cmd,indent=2)+'\n')
 with (out/(name+'-wrapper.log')).open('x') as stream:rc=subprocess.run(cmd,cwd=root,stdout=stream,stderr=subprocess.STDOUT).returncode
 stages.append({'name':name,'exit':rc,'argv':cmd,'report_exists':(d/'report.json').exists(),'eva_csv_exists':(d/'eva-properties.csv').exists()})
 (out/'stages.json').write_text(json.dumps(stages,indent=2)+'\n');os.sync();print(name,rc,flush=True)
 if a.phase=='setup' and rc:raise SystemExit(rc)
if a.phase=='setup':run('parse',['-print','-no-unicode','-ocode','effective.c'])
elif a.phase in ['assess','final']:
 for function,entry in order.items():
  run('context-'+function,eva(entry,function)+['-then']+wp(function))
  run('independent-'+function,wp(function))
elif a.phase=='controls':
 for k in range(6):run('negative-'+str(k),eva('proofNegative',','.join(order)),extra=' -DNEG_CASE='+str(k))
 run('readonly-early',eva('proofReadonlyEarly',','.join(order)))
 for suffix in ['Mutex','Settings','Init','Stop']:
  entry='proofFalse'+suffix;run('false-eva-'+suffix,eva(entry,','.join(order)));run('false-wp-'+suffix,wp(entry,'false_control'))
 run('false-separation',eva('proofFalseSeparation',','.join(order)))
else:
 for entry in ['proofInit','proofStop','proofReadonlyEarly','proofLifecycle','proofLock','proofMutex']:run('modular-'+entry,wp(entry))
