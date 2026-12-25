"""Verify actual generator bodies, separating proof schedules and each enabled profile."""
import argparse,pathlib,json,sys,shlex,subprocess,concurrent.futures,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir()
def replay(item):
 fn=item['fn'];d=run/item['file'].replace('/','__')/fn;src=d/'command.txt';results=[]
 for callee in ['netGenerateRandBit','netGenerateRand','netGenerateRandRange']:
  work=out/fn/callee;work.mkdir(parents=True);a=shlex.split(src.read_text());strategy=work/'strategy.c';strategy.write_text('/*@ \\wp::strategy RandShiftFallback: SMT, \\tactic("Wp.split", \\incontext(p: ((x == 0) || (x == 1))), \\select(p), \\children(SMT)); */\n');extra={src,strategy,run/'why3.conf',run/'run-inputs.json',d.parent/'config/net_config.h',pathlib.Path(__file__)}|set((d/'interfaces').glob('*.c'));before=v.inputs(extra);v.write_json(work/'inputs-before.json',before)
  if callee=='netGenerateRandRange':a[a.index('-inline-calls')+1]='netGenerateRand'
  else:
   i=a.index('-inline-calls');del a[i:i+2];a.remove('-inline-stmt-contracts')
  a.insert(a.index('-then'),str(strategy));a[a.index('-wp-strategy')+1]='RandShiftFallback' if callee=='netGenerateRandBit' else 'SMT';a[a.index('-wp-script')+1]='init'
  for flag in ['-wp-fct','-rte-initialized']:a[a.index(flag)+1]=callee
  for flag,filename in [('-wp-report-json','report.json'),('-wp-session','session')]:a[a.index(flag)+1]=str(work/filename)
  a+=['-then','-print','-ocode',str(work/'parsed.c')];status={}
  try:v.command_run(a,work)
  except (RuntimeError,subprocess.TimeoutExpired) as exc:status['error']=str(exc)
  finally:
   after=v.inputs(extra);v.write_json(work/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(work/'status.json',status)
  assert before==after
  if (work/'report.json').exists():
   g=json.load((work/'report.json').open());result={'target':fn,'functions':[callee],'goals':g};v.write_json(work/'result.json',result);results.append(result);print(fn,callee,len(g),sum(x['passed'] for x in g),flush=True)
  if status.get('error'):print(fn,callee,status,flush=True)
 return results
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:results=list(pool.map(replay,json.load((b/'multicast-random-delay-contexts.json').open())))
v.write_json(out/'result.json',{'profiles':results})
if any(len(x)!=3 or not all(all(g['passed'] for g in y['goals']) for y in x) for x in results):raise SystemExit(1)
