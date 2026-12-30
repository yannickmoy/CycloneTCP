"""Validate MAC setter callers with actual conversion and no-RTOS bodies, retaining open properties."""
import argparse,pathlib,json,shlex,sys,csv,collections,re,concurrent.futures,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--proof-run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();proof=args.proof_run.resolve();w=args.out.resolve();w.mkdir();target=run/'core__net.c/netSetEui64';profile=target.parent;view=proof/'view';src=target/'eva/netSetEui64/command.txt';wp=proof/'command.json';jobs=[]
for mode in ['invalid','ordinary','self','readonly','overlap']:
 d=w/mode;d.mkdir();entry=d/'entry.c';lines=[f'#include "{view/"net.c"}"','#include <__fc_builtin.h>','#include <stdint.h>','#include <stdlib.h>','void proofEvaGeneratedEntry(void) {',' NetContext ctx;NetInterface iface,unused,other;MacAddr source,unwritten;error_t e;']
 if mode=='invalid':lines+=[' e=netSetMacAddr(NULL,&unwritten);',' /*@ assert unused_source: e==ERROR_INVALID_PARAMETER && !\\initialized(&unwritten.b[0]); */',' e=netSetMacAddr(&unused,NULL);',' /*@ assert unused_interface: e==ERROR_INVALID_PARAMETER && !\\initialized(&unused.netContext); */',' e=netSetMacAddr(&unused+1,NULL);',' /*@ assert one_past: e==ERROR_INVALID_PARAMETER; */',' /*@ assert deliberately_false: e==NO_ERROR; */']
 else:
  lines+=[' unsigned k;',r''' /*@ loop invariant 0<=k<=6;
     loop invariant \initialized(source.b+(0..k-1));
     loop assigns k,source.b[0..5],Frama_C_entropy_source;
     loop variant 6-k;
 */''',' for(k=0;k<6;k++)source.b[k]=(uint8_t)Frama_C_interval(0,255);']
  if mode=='overlap':lines+=[' NetInterface *heap=malloc(sizeof(NetInterface));if(heap==NULL)return;heap->netContext=&ctx;',' MacAddr *alias=(MacAddr *)&heap->eui64;*alias=source;',' e=netSetMacAddr(heap,alias);',' /*@ assert overlap_status: e==NO_ERROR; */',' /*@ assert copied_before_conversion: \\forall integer k;0<=k<6 ==> heap->macAddr.b[k]==source.b[k]; */',' /*@ assert overlap_values: heap->eui64.b[0]==(source.b[0]^2) && heap->eui64.b[3]==255 && heap->eui64.b[4]==254 && heap->eui64.b[5]==255 && heap->eui64.b[6]==254 && heap->eui64.b[7]==255; */',' /*@ assert context_frame: heap->netContext==&ctx && !\\initialized(&ctx.mutex); */',' free(heap);']
  else:
   lines+=[' iface.netContext=&ctx;iface.id=42;']
   if mode=='self':lines+=[' iface.macAddr=source;e=netSetMacAddr(&iface,&iface.macAddr);']
   elif mode=='readonly':lines+=[' static const NetContext readonly_context;iface.netContext=(NetContext *)&readonly_context;other.macAddr=source;e=netSetMacAddr(&iface,&other.macAddr);']
   else:lines+=[' e=netSetMacAddr(&iface,&source);']
   lines+=[' /*@ assert status: e==NO_ERROR; */',' /*@ assert copy: \\forall integer k;0<=k<6 ==> iface.macAddr.b[k]==source.b[k]; */',' /*@ assert conversion: iface.eui64.b[0]==(source.b[0]^2) && iface.eui64.b[1]==source.b[1] && iface.eui64.b[2]==source.b[2] && iface.eui64.b[3]==255 && iface.eui64.b[4]==254 && iface.eui64.b[5]==source.b[3] && iface.eui64.b[6]==source.b[4] && iface.eui64.b[7]==source.b[5]; */',' /*@ assert frame: iface.id==42; */']
   if mode=='readonly':lines+=[' /*@ assert readonly_frame: iface.netContext==&readonly_context && !\\initialized(&other.netContext); */']
   else:lines+=[' /*@ assert context_frame: iface.netContext==&ctx && !\\initialized(&ctx.mutex); */']
  lines+=[' /*@ assert deliberately_false: e==ERROR_INVALID_PARAMETER; */']
 lines+=['}'];entry.write_text('\n'.join(lines)+'\n');a=shlex.split(src.read_text());a=[str(entry) if x.endswith('/entry.c') else str(view/'callee-contracts.c') if x.endswith('/interfaces/callee-contracts.c') else x for x in a];i=a.index('-main');a[i:i]=[str(view/'ethernet.c'),'-inline-calls','macAddrToEui64','-ulevel','6'];selected='netSetMacAddr,netLock,netUnlock,osAcquireMutex,osReleaseMutex'
 for flag in ['-rte-select','-rte-initialized']:a[a.index(flag)+1]=selected
 a[a.index('-report-csv')+1]=str(d/'eva-properties.csv');a[a.index('-save')+1]=str(d/'eva.sav');i=a.index('-eva');a[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns'];c=json.load(wp.open());c=['-no-eva']+c[c.index('-wp'):];c.remove('-wp-rte');c.remove('-wp-print');c[c.index('-wp-fct')+1]=selected+',proofEvaGeneratedEntry';c[c.index('-wp-report-json')+1]=str(d/'report.json');c[c.index('-wp-session')+1]=str(d/'session');c+=['-then','-report','-report-csv',str(d/'properties.csv')];a+=['-then']+c;jobs.append((mode,d,entry,a,selected))
def task(job):
 mode,d,entry,a,selected=job;extra={src,wp,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h'}|set(view.glob('*.[ch]'));before=v.inputs(extra);v.write_json(d/'inputs-before.json',before);status={}
 try:v.command_run(a,d)
 except (RuntimeError,subprocess.TimeoutExpired) as e:status['error']=str(e)
 finally:
  after=v.inputs(extra);v.write_json(d/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(d/'status.json',status);assert before==after
 if (d/'report.json').exists():
  g=json.load((d/'report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(d/'command.log').read_text())==[str(len(g))];rs=[x for x in csv.DictReader((d/'properties.csv').open(),delimiter='\t') if x['function'] in selected.split(',')+['proofEvaGeneratedEntry']];v.write_json(d/'result.json',{'goals':g,'checks':rs});print(mode,sum(x['passed'] for x in g),len(g),collections.Counter(x['status'] for x in rs),flush=True)
  for x in g:
   if not x['passed']:print(x['goal'],flush=True)
  false_line=next(k for k,line in enumerate(entry.read_text().splitlines(),1) if 'deliberately_false:' in line)
  controls=[x for x in rs if x['function']=='proofEvaGeneratedEntry' and x['property kind']=='user assertion']
  false_rows=[x for x in controls if int(x['line'])==false_line]
  assert len(false_rows)==1 and false_rows[0]['status']=='Invalid or unreachable'
  return all(x['passed'] for x in g) and bool(rs) and all(x['status'] in ['Valid','Dead'] or x in false_rows for x in rs)
 else:print(mode,status,flush=True);return False
with concurrent.futures.ThreadPoolExecutor(2) as pool:passed=list(pool.map(task,jobs))
v.write_json(w/'summary.json',{'all_stated_context_checks_passed':all(passed),'accepted_general':False})
if not all(passed):raise SystemExit(1)
