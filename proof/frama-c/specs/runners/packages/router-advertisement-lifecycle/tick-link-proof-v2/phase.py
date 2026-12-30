"""Original-body imported assessment/final runs, one analyzer/prover at a time."""
import argparse,pathlib,json,shlex,subprocess,os,hashlib,time
p=argparse.ArgumentParser();p.add_argument('--baseline',type=pathlib.Path,required=True);p.add_argument('--prepared',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--phase',choices=['assess','final','controls','callers'],required=True);a=p.parse_args();out=a.out.resolve();out.mkdir();root=pathlib.Path.cwd();here=pathlib.Path(__file__).resolve().parent
raw=shlex.split((a.baseline/'ipv6__ndp_router_adv_misc.c/ndpRouterAdvTick/command.txt').read_text());front=['-no-variadic-translation',raw[raw.index('-machdep')],raw[raw.index('-machdep')+1],next(x for x in raw if x.startswith('-cpp-extra-args='))]
units=['CycloneTCP/core/net.c','CycloneTCP/proof/frama-c/codebase/contexts/router-adv-socket-original-globals.c','CycloneTCP/ipv6/ndp_router_adv_misc.c','CycloneTCP/ipv6/ipv6.c','Common/os_port_none.c','CycloneTCP/proof/frama-c/codebase/contexts/router-adv-tick-link-entry.c','CycloneTCP/proof/frama-c/strategies.c','CycloneTCP/proof/frama-c/core/strategies.c']
order={'osGetSystemTime':'proofClock','ipv6GetLinkLocalAddrState':'proofGetter','ndpRouterAdvTick':'proofTick','ndpRouterAdvLinkChangeEvent':'proofLink'}
def wp(function,prop=None):
 return ['-wp-why3-config',str(a.baseline.resolve()/'why3.conf'),'-wp','-wp-model','Typed','-wp-rte','-wp-fct',function,'-rte-initialized',function,'-warn-invalid-pointer','-wp-init-const','-wp-no-init-summarize-array','-wp-literals','-wp-split','-wp-no-pruning','-wp-cache','none','-wp-par','1','-wp-timeout','1','-wp-prover','qed,alt-ergo,z3,cvc5','-wp-report-json','report.json','-wp-session','session']+(['-wp-prop',prop] if prop else [])+['-then','-report','-report-csv','properties.csv']
def eva(entry,selected):
 return ['-main',entry,'-no-lib-entry','-warn-invalid-pointer','-rte','-rte-select',selected+','+entry,'-rte-initialized',selected+','+entry,'-then','-no-rte','-eva','-eva-precision','4','-eva-no-skip-stdlib-specs','-eva-no-remove-redundant-alarms','-deps','-show-indirect-deps','-from-verify-assigns','-then','-report','-report-csv','eva-properties.csv']
stages=[]
def run(name,analysis,extra='',extra_units=()):
 d=out/name;cmd=['python3',str(here.parent/'original-body-adapter-v3/lane_importer.py'),'run','--original-definition','osGetSystemTime:Common/os_port_none.c','--prepared',str(a.prepared.resolve()),'--out',str(d)]
 for x in front:cmd+=['--frontend-arg='+ (x+extra if x.startswith('-cpp-extra-args=') else x)]
 for x in units+list(extra_units):cmd+=['--source',x]
 cmd+=['--']+analysis
 (out/(name+'-wrapper-argv.json')).write_text(json.dumps(cmd,indent=2)+'\n')
 with (out/(name+'-wrapper.log')).open('w') as stream:rc=subprocess.run(cmd,cwd=root,stdout=stream,stderr=subprocess.STDOUT).returncode
 stages.append({'name':name,'exit':rc,'argv':cmd,'report_exists':(d/'report.json').exists(),'eva_csv_exists':(d/'eva-properties.csv').exists()})
 (out/'stages.json').write_text(json.dumps(stages,indent=2)+'\n');os.sync();print(name,rc,flush=True)
if a.phase in ['assess','final']:
 for function,entry in order.items():
  run('context-'+function,eva(entry,function)+['-then']+wp(function))
  run('independent-'+function,wp(function))
elif a.phase=='controls':
 for k in range(7):run('negative-'+str(k),eva('proofNegative',','.join(order)),extra=' -DNEG_CASE='+str(k))
 run('ordinary-tick-challenge',eva('proofOrdinaryTick',','.join(order)))
 for suffix in ['Clock','Getter','Tick','Link']:
  entry='proofFalse'+suffix
  run('false-eva-'+suffix,eva(entry,','.join(order)))
  run('false-wp-'+suffix,wp(entry,'false_control'))
 run('false-separation',eva('proofFalseSeparation',','.join(order)))
else:
 for entry in ['proofTick','proofLink','proofGetter']:
  run('modular-'+entry,wp(entry))
 # Real public callers retain their original contracts and callback/helper gaps.
 for function in ['ipv6LinkChangeEvent','netTick']:
  run('ordinary-'+function,wp(function),extra_units=['CycloneTCP/core/net_misc.c'] if function=='netTick' else [])
