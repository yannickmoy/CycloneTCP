"""Replay bounded parent traversals, caller requirements, From clauses and controls."""
import argparse,collections,csv,json,pathlib,shlex,sys,time
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--keep-going',action='store_true',help='Collect every target diagnostic before rejecting an incomplete batch.');args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();failures=[]
for item in json.load((b/'nic-identifiers-targets.json').open()):
 file,fn=item['file'],item['name'];out=w/fn;out.mkdir();names=[fn,'proofEvaGeneratedEntry'];profile=run/file.replace('/','__');d=profile/fn;src=d/'eva'/fn/'command.txt';wp=d/'command.txt';entry=d/'eva'/fn/'entry.c'
 for _ in range(120):
  if src.exists() and wp.exists():break
  time.sleep(1)
 fingerprint=json.load((run/'run-inputs.json').open())['fingerprint'];assert all(v.digest(r/x)==fingerprint['sha256'][x] for x in [file,file[:-2]+'.h']);extra={run/'run-inputs.json',src,wp,entry,profile/'config/net_config.h',run/'why3.conf'}|set((d/'interfaces').glob('*.c'));before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
 a=shlex.split(src.read_text());a[a.index('-report-csv')+1]=str(out/'eva-properties.csv');a[a.index('-save')+1]=str(out/'eva.sav');i=a.index('-eva');a[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns'];c=shlex.split(wp.read_text());c=['-no-eva']+c[c.index('-wp'):];c.remove('-wp-rte');c[c.index('-wp-fct')+1]=','.join(names);c[c.index('-wp-prover')+1]='tip,alt-ergo,z3,cvc5';c[c.index('-wp-script')+1]='init';c[c.index('-wp-strategy')+1]='Memory';c[c.index('-wp-report-json')+1]=str(out/'report.json');c[c.index('-wp-session')+1]=str(out/'session');c+=['-then','-report','-report-csv',str(out/'properties.csv')];v.command_run(a+['-then']+c,out)
 g=json.load((out/'report.json').open());checks=[x for x in csv.DictReader((out/'properties.csv').open(),delimiter='\t') if x['function'] in names];after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after});v.write_json(out/'result.json',{'goals':g,'checks':checks});print(fn,len(g),sum(x['passed'] for x in g),dict(collections.Counter(x['status'] for x in checks)),flush=True);assert before==after
 if not(g and all(x['passed'] for x in g) and checks and all(x['status']=='Valid' for x in checks)):
  failures.append(fn)
  if not args.keep_going:raise AssertionError(fn+' remains unresolved')
if failures:raise AssertionError('Unresolved caller replays: '+', '.join(failures))
