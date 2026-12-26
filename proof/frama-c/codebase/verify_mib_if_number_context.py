"""Validate interface-count callers and dependencies with actual private default-context state."""
import argparse,pathlib,json,shlex,sys,csv,collections,re,concurrent.futures,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--proof-run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--eva-only',action='store_true');args=p.parse_args();run=args.run.resolve();proof=args.proof_run.resolve();w=args.out.resolve();w.mkdir();target=run/'core__net.c/netSetMacAddr';profile=target.parent;src=target/'eva/netSetMacAddr/command.txt';jobs=[]
for fn in ['ifMibGetIfNumber','mib2GetIfNumber']:
 d=w/fn;d.mkdir();entry=d/'entry.c';unit=proof/fn/'unit.c';entry.write_text(f'''#include "{unit}"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {{
 NetContext ctx;MibVariant output;error_t e;
 ctx.numInterfaces=(uint_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);netDefaultContext=&ctx;
 e={fn}(NULL,NULL,SIZE_MAX,&output,NULL);
 /*@ assert full_width: e==NO_ERROR && output.integer==(int32_t)ctx.numInterfaces; */
 /*@ assert initialized_field: \\initialized(&output.integer); */
 /*@ assert partial_context: !\\initialized(&ctx.mutex); */
 ctx.numInterfaces=UINT32_MAX;
 e={fn}(NULL,NULL,0,(MibVariant *)&ctx.numInterfaces,(size_t *)&netDefaultContext);
 /*@ assert count_alias: e==NO_ERROR && ctx.numInterfaces==UINT32_MAX && netDefaultContext==&ctx; */
 static const NetContext readonly_context={{.numInterfaces=UINT32_MAX}};
 netDefaultContext=(NetContext *)&readonly_context;
 e={fn}(NULL,(const uint8_t *)&netDefaultContext,SIZE_MAX,&output,(size_t *)&netDefaultContext);
 /*@ assert readonly_context: e==NO_ERROR && output.integer==-1 && netDefaultContext==&readonly_context; */
 union {{MibVariant value;size_t length;}} alias;alias.length=SIZE_MAX;ctx.numInterfaces=0;netDefaultContext=&ctx;
 e={fn}(NULL,NULL,SIZE_MAX,&alias.value,&alias.length);
 /*@ assert ignored_length_alias: e==NO_ERROR && alias.value.integer==0 && alias.length==(SIZE_MAX ^ UINT32_MAX); */
 int32_t exact;const size_t readonly_length=SIZE_MAX;ctx.numInterfaces=2147483648u;
 e={fn}(NULL,NULL,0,(MibVariant *)&exact,(size_t *)&readonly_length);
 /*@ assert exact_member: e==NO_ERROR && exact==INT32_MIN && readonly_length==SIZE_MAX; */
 /*@ assert deliberately_false: e==17; */
}}
''');a=shlex.split(src.read_text());a=[str(entry) if x.endswith('.c') and ('contexts/net_mac_' in x or x.endswith('/entry.c')) else x.replace(str(profile/'config'),str(proof/'config')) if x.startswith('-cpp-extra-args=') else x for x in a];a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c') and x!='core/ethernet.c'];a[a.index('-main'):a.index('-main')]=['-inline-calls','netGetDefaultContext']
 for flag in ['-rte-select','-rte-initialized']:a[a.index(flag)+1]=fn
 a[a.index('-report-csv')+1]=str(d/('properties.csv' if args.eva_only else 'eva-properties.csv'));a[a.index('-save')+1]=str(d/'eva.sav');i=a.index('-eva');a[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns'];wp=proof/fn/'command.json'
 if not args.eva_only:
  c=json.load(wp.open());c=['-no-eva']+c[c.index('-wp'):];c.remove('-wp-rte');c.remove('-wp-print');c[c.index('-wp-fct')+1]=fn+',proofEvaGeneratedEntry';c[c.index('-wp-report-json')+1]=str(d/'report.json');c[c.index('-wp-session')+1]=str(d/'session');c+=['-then','-report','-report-csv',str(d/'properties.csv')];a+=['-then']+c
 jobs.append((fn,d,entry,a,wp,unit))
def task(job):
 fn,d,entry,a,wp,unit=job;extra={src,wp,unit,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',proof/'config/net_config.h'}|set((proof/fn/'view').glob('*.[ch]'));before=v.inputs(extra);v.write_json(d/'inputs-before.json',before);status={}
 try:v.command_run(a,d)
 except (RuntimeError,subprocess.TimeoutExpired) as e:status['error']=str(e)
 finally:
  after=v.inputs(extra);v.write_json(d/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(d/'status.json',status);assert before==after
 if (d/'properties.csv').exists():
  g=[]
  if not args.eva_only:
   g=json.load((d/'report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(d/'command.log').read_text())==[str(len(g))]
  rs=[x for x in csv.DictReader((d/'properties.csv').open(),delimiter='\t') if x['function'] in [fn,'proofEvaGeneratedEntry']];v.write_json(d/'result.json',{'goals':g,'checks':rs});print(fn,sum(x['passed'] for x in g),len(g),collections.Counter(x['status'] for x in rs),flush=True)
  for x in g:
   if not x['passed']:print(x['goal'],flush=True)
  false_line=next(k for k,line in enumerate(entry.read_text().splitlines(),1) if 'deliberately_false:' in line);cs=[x for x in rs if x['function']=='proofEvaGeneratedEntry' and x['property kind']=='user assertion'];false_rows=[x for x in cs if int(x['line'])==false_line];assert len(false_rows)==1 and false_rows[0]['status']=='Invalid or unreachable'
  return (args.eva_only or all(x['passed'] for x in g)) and bool(rs) and all(x['status'] in ['Valid','Dead'] or x in false_rows for x in rs)
 print(fn,status,flush=True);return False
with concurrent.futures.ThreadPoolExecutor(2) as pool:passed=list(pool.map(task,jobs))
v.write_json(w/'summary.json',{'all_stated_context_checks_passed':all(passed),'accepted_general':False})
if not all(passed):raise SystemExit(1)
