"""Check actual generator and no-RTOS lock bodies for wrapper safety/initialization."""
import argparse,pathlib,json,sys,shlex,subprocess,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();results=[]
for item in json.load((b/'net-random-wrappers-contexts.json').open()):
 fn=item['fn'];d=run/'core__net.c'/fn;work=out/fn;work.mkdir();src=d/'command.txt';a=shlex.split(src.read_text());callees=['netLock','netUnlock','osAcquireMutex','osReleaseMutex','netGenerateRand','netGenerateRandBit']+(['netGenerateRandRange'] if item['kind']=='range' else []);extra={src,run/'why3.conf',run/'run-inputs.json',run/'core__net.c/config/net_config.h',pathlib.Path(__file__)}|set((d/'interfaces').glob('*.c'));before=v.inputs(extra);v.write_json(work/'inputs-before.json',before)
 a[a.index('-inline-calls')+1]='netGenerateRand'
 a.insert(a.index('-then'),str((b/'strategies/net_random_shift.c').resolve()))
 a[a.index('-wp-strategy')+1]='RandShiftCases';a[a.index('-wp-script')+1]='init'
 for flag in ['-wp-fct','-rte-initialized']:a[a.index(flag)+1]=','.join(callees)
 for flag,name in [('-wp-report-json','report.json'),('-wp-session','session')]:a[a.index(flag)+1]=str(work/name)
 a+=['-then','-print','-ocode',str(work/'parsed.c')];status={}
 try:v.command_run(a,work)
 except (RuntimeError,subprocess.TimeoutExpired) as exc:status['error']=str(exc)
 finally:
  after=v.inputs(extra);v.write_json(work/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(work/'status.json',status)
 assert before==after
 if (work/'report.json').exists():
  g=json.load((work/'report.json').open());result={'target':fn,'goals':g,'functions':callees,'scope':'Actual generator and no-RTOS lock/mutex bodies. Memory safety, termination, initialization and specified result bounds. Empty mutex no-RTE exception.'};v.write_json(work/'result.json',result);results.append(result);print(fn,'actual callees',len(g),'valid',sum(x['passed'] for x in g),dict(collections.Counter(x['function'] for x in g)),flush=True)
 if status.get('error'):print(fn,status,flush=True)
v.write_json(out/'result.json',{'functions':results})
if len(results)!=2 or not all(all(x['passed'] for x in y['goals']) for y in results):raise SystemExit(1)
