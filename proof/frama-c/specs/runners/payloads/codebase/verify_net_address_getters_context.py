"""Replay zero-count getter callers with actual helper bodies and exact false-control auditing."""
import argparse,pathlib,json,shlex,sys,csv,collections,re,concurrent.futures,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--proof-run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();proof=args.proof_run.resolve();w=args.out.resolve();w.mkdir();target=run/'core__net.c/netSetMacAddr';profile=target.parent;view=proof/'view';src=target/'eva/netSetMacAddr/command.txt';jobs=[]
for fn in ['netGetMacAddr','netGetEui64']:
 field='macAddr' if 'Mac' in fn else 'eui64';typ='MacAddr' if 'Mac' in fn else 'Eui64';width=6 if 'Mac' in fn else 8;glob='MAC_UNSPECIFIED_ADDR' if 'Mac' in fn else 'EUI64_UNSPECIFIED_ADDR'
 for mode in ['invalid','ordinary','self','readonly','context_output']:
  d=w/fn/mode;d.mkdir(parents=True);entry=d/'entry.c';lines=[f'#include "{view/"net.c"}"','#include <__fc_builtin.h>','#include <stdint.h>','#include <stdlib.h>','void proofEvaGeneratedEntry(void) {',f' NetContext ctx;NetInterface iface,unused;{typ} source,output,unwritten;error_t e;']
  if mode=='invalid':lines += [f' e={fn}(NULL,&unwritten);',' /*@ assert unused_output: e==ERROR_INVALID_PARAMETER && !\\initialized(&unwritten.b[0]); */',f' e={fn}(&unused,NULL);',' /*@ assert unused_input: e==ERROR_INVALID_PARAMETER && !\\initialized(&unused.netContext); */',f' e={fn}(&unused+1,NULL);',' /*@ assert one_past: e==ERROR_INVALID_PARAMETER; */',f' e={fn}(NULL,({typ} *)&{glob});',' /*@ assert readonly_global: e==ERROR_INVALID_PARAMETER; */',' /*@ assert deliberately_false: e==NO_ERROR; */']
  else:
   lines += [' unsigned k;',f''' /*@ loop invariant 0<=k<={width};
       loop invariant \\initialized(source.b+(0..k-1));
       loop assigns k,source.b[0..{width-1}],Frama_C_entropy_source;
       loop variant {width}-k;
   */''',f' for(k=0;k<{width};k++)source.b[k]=(uint8_t)Frama_C_interval(0,255);',f' iface.{field}=source;iface.id=42;']
   if mode=='context_output':lines += [' NetContext *heap=malloc(sizeof(NetContext));if(heap==NULL)return;heap->numInterfaces=0;iface.netContext=heap;',f' {typ} *alias=({typ} *)&heap->numInterfaces;e={fn}(&iface,alias);',' /*@ assert status: e==NO_ERROR; */',f' /*@ assert output: \\forall integer k;0<=k<{width} ==> alias->b[k]==source.b[k]; */',' /*@ assert frame: iface.id==42 && iface.netContext==heap; */',' /*@ assert untouched: !\\initialized(&heap->mutex) && !\\initialized(&iface.parent); */',' free(heap);']
   else:
    if mode=='readonly':lines += [' static const NetContext readonly_context;iface.netContext=(NetContext *)&readonly_context;']
    else:lines += [' ctx.numInterfaces=0;iface.netContext=&ctx;']
    dest='&iface.'+field if mode=='self' else '&output';value='iface.'+field if mode=='self' else 'output';lines += [f' e={fn}(&iface,{dest});',' /*@ assert status: e==NO_ERROR; */',f' /*@ assert output: \\forall integer k;0<=k<{width} ==> {value}.b[k]==source.b[k]; */',' /*@ assert frame: iface.id==42; */',' /*@ assert untouched_parent: !\\initialized(&iface.parent); */']
    if mode=='readonly':lines += [' /*@ assert readonly_frame: iface.netContext==&readonly_context; */']
    else:lines += [' /*@ assert context_frame: iface.netContext==&ctx && ctx.numInterfaces==0 && !\\initialized(&ctx.mutex); */']
   lines += [' /*@ assert deliberately_false: e==ERROR_INVALID_PARAMETER; */']
  lines += ['}'];entry.write_text('\n'.join(lines)+'\n');a=shlex.split(src.read_text());a=[str(entry) if x.endswith('.c') and ('contexts/net_mac_' in x or x.endswith('/entry.c')) else str(view/'callee-contracts.c') if x.endswith('/interfaces/callee-contracts.c') else x for x in a];i=a.index('-main');a[i:i]=[str(view/'nic.c'),'-inline-calls','nicGetLogicalInterface','-ulevel',str(width)];selected=fn+',netLock,netUnlock,osAcquireMutex,osReleaseMutex'
  for flag in ['-rte-select','-rte-initialized']:a[a.index(flag)+1]=selected
  a[a.index('-report-csv')+1]=str(d/'eva-properties.csv');a[a.index('-save')+1]=str(d/'eva.sav');i=a.index('-eva');a[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns'];wp=proof/fn/'command.json';c=json.load(wp.open());c=['-no-eva']+c[c.index('-wp'):];c.remove('-wp-rte');c.remove('-wp-print');c[c.index('-wp-fct')+1]=selected+',proofEvaGeneratedEntry';c[c.index('-wp-report-json')+1]=str(d/'report.json');c[c.index('-wp-session')+1]=str(d/'session');c+=['-then','-report','-report-csv',str(d/'properties.csv')];a+=['-then']+c;jobs.append((fn,mode,d,entry,a,selected,wp))
def task(job):
 fn,mode,d,entry,a,selected,wp=job;extra={src,wp,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h'}|set(view.glob('*.[ch]'));before=v.inputs(extra);v.write_json(d/'inputs-before.json',before);status={}
 try:v.command_run(a,d)
 except (RuntimeError,subprocess.TimeoutExpired) as e:status['error']=str(e)
 finally:
  after=v.inputs(extra);v.write_json(d/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(d/'status.json',status);assert before==after
 if (d/'report.json').exists():
  g=json.load((d/'report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(d/'command.log').read_text())==[str(len(g))];rs=[x for x in csv.DictReader((d/'properties.csv').open(),delimiter='\t') if x['function'] in selected.split(',')+['proofEvaGeneratedEntry']];v.write_json(d/'result.json',{'goals':g,'checks':rs});print(fn,mode,sum(x['passed'] for x in g),len(g),collections.Counter(x['status'] for x in rs),flush=True)
  for x in g:
   if not x['passed']:print(x['goal'],flush=True)
  false_line=next(k for k,line in enumerate(entry.read_text().splitlines(),1) if 'deliberately_false:' in line);cs=[x for x in rs if x['function']=='proofEvaGeneratedEntry' and x['property kind']=='user assertion'];false_rows=[x for x in cs if int(x['line'])==false_line];assert len(false_rows)==1 and false_rows[0]['status']=='Invalid or unreachable'
  return all(x['passed'] for x in g) and bool(rs) and all(x['status'] in ['Valid','Dead'] or x in false_rows for x in rs)
 print(fn,mode,status,flush=True);return False
with concurrent.futures.ThreadPoolExecutor(2) as pool:passed=list(pool.map(task,jobs))
v.write_json(w/'summary.json',{'all_stated_context_checks_passed':all(passed),'accepted_general':False})
if not all(passed):raise SystemExit(1)
