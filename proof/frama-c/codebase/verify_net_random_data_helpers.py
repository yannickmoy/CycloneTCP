"""Check actual bit-generator and no-RTOS lock bodies in bounded proof schedules."""
import argparse,pathlib,json,sys,shlex,subprocess,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();results=[]
for item in json.load((b/'net-random-data-contexts.json').open()):
 fn=item['fn'];d=run/item['file'].replace('/','__')/fn;src=d/'command.txt';batches=[('bit',['netGenerateRandBit'],None,'RandShiftFallback')] if item['kind']=='helper' else [('locks',['netLock','netUnlock','osAcquireMutex','osReleaseMutex'],None,'Memory'),('data',['netGenerateRandData'],None,'Memory')]
 for name,callees,props,strategy in batches:
  work=out/fn/name;work.mkdir(parents=True);a=shlex.split(src.read_text());extra={src,run/'why3.conf',run/'run-inputs.json',d.parent/'config/net_config.h',pathlib.Path(__file__)}|set((d/'interfaces').glob('*.c'));before=v.inputs(extra);v.write_json(work/'inputs-before.json',before)
  strategy_file=work/'strategy.c';strategy_file.write_text('/*@ \\wp::strategy RandShiftFallback: SMT, \\tactic("Wp.split", \\incontext(p: ((x == 0) || (x == 1))), \\select(p), \\children(SMT)); */\n');extra.add(strategy_file);before=v.inputs(extra);v.write_json(work/'inputs-before.json',before)
  a.insert(a.index('-then'),str(strategy_file));a[a.index('-wp-strategy')+1]=strategy;a[a.index('-wp-script')+1]='init'
  for flag in ['-wp-fct','-rte-initialized']:a[a.index(flag)+1]=','.join(callees)
  for flag,filename in [('-wp-report-json','report.json'),('-wp-session','session')]:a[a.index(flag)+1]=str(work/filename)
  if props:a+=['-wp-prop='+props]
  a+=['-then','-print','-ocode',str(work/'parsed.c')];status={}
  try:v.command_run(a,work)
  except (RuntimeError,subprocess.TimeoutExpired) as exc:status['error']=str(exc)
  finally:
   after=v.inputs(extra);v.write_json(work/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(work/'status.json',status)
  assert before==after
  if (work/'report.json').exists():
   g=json.load((work/'report.json').open());result={'target':fn,'batch':name,'goals':g,'functions':callees};v.write_json(work/'result.json',result);results.append(result);print(fn,name,len(g),sum(x['passed'] for x in g),flush=True)
  if status.get('error'):print(fn,name,status,flush=True)
v.write_json(out/'result.json',{'batches':results})
if len(results)!=3 or not all(all(x['passed'] for x in y['goals']) for y in results):raise SystemExit(1)
