"""Replay the original CRC source with the optional lookup-table branch enabled."""
import argparse,pathlib,json,csv,shlex,sys,subprocess,collections,concurrent.futures
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'core__ethernet_misc.c';d=profile/'ethCalcCrc';src=d/'command.txt';ev=d/'eva/ethCalcCrc/command.txt';native=profile/'native-command.txt';prior=b/'out-ethernet-crc-next/before/core/ethernet_misc.c'
def fast(a):
 i=next(i for i,x in enumerate(a) if x.startswith('-cpp-extra-args='));a[i]+=' -DETH_FAST_CRC_SUPPORT=ENABLED';return a
extra={src,ev,native,prior,d/'eva/ethCalcCrc/entry.c',profile/'config/net_config.h',run/'run-inputs.json',run/'why3.conf',pathlib.Path(__file__)}|set((d/'interfaces').glob('*.c'));before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split(native.read_text());a.insert(1,'-DETH_FAST_CRC_SUPPORT=ENABLED');v.command_run(a,out,'native');a.remove('-fsyntax-only');a[1:1]=['-E','-P'];one=subprocess.check_output(a);a[-1]=str(prior);two=subprocess.check_output(a);assert one==two;v.write_json(out/'native.json',{'preprocessing_identical':True,'fast_define':'ETH_FAST_CRC_SUPPORT=ENABLED','before_command':a})
def one(mode):
 work=out/mode;work.mkdir();status={}
 if mode=='independent':
  a=fast(shlex.split(src.read_text()));a[a.index('-wp-report-json')+1]=str(work/'report.json');a[a.index('-wp-session')+1]=str(work/'session');a+=['-then','-print','-ocode',str(work/'parsed.c')]
 else:
  a=fast(shlex.split(ev.read_text()));a[a.index('-report-csv')+1]=str(work/('eva-properties.csv' if mode=='context' else 'properties.csv'));a[a.index('-save')+1]=str(work/'eva.sav');i=a.index('-eva');a[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns']
  if mode=='context':
   c=shlex.split(src.read_text());c=['-no-eva']+c[c.index('-wp'):];c.remove('-wp-rte');c[c.index('-wp-fct')+1]='ethCalcCrc,proofEvaGeneratedEntry';c[c.index('-wp-prover')+1]='tip,alt-ergo,z3,cvc5';c[c.index('-wp-script')+1]='init';c[c.index('-wp-report-json')+1]=str(work/'report.json');c[c.index('-wp-session')+1]=str(work/'session');c+=['-then','-report','-report-csv',str(work/'properties.csv')];a+=['-then']+c
 try:v.command_run(a,work)
 except (RuntimeError,subprocess.TimeoutExpired) as exc:status['error']=str(exc)
 if (work/'report.json').exists():
  g=json.load((work/'report.json').open());status['goals']=g;print(mode,len(g),sum(x['passed'] for x in g),flush=True)
 if (work/'properties.csv').exists():
  rows=[x for x in csv.DictReader((work/'properties.csv').open(),delimiter='\t') if x['function'] in ['ethCalcCrc','proofEvaGeneratedEntry']];status['checks']=rows;print(mode,dict(collections.Counter(x['status'] for x in rows)),flush=True)
 v.write_json(work/'result.json',status);return {'mode':mode,**status}
try:
 with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:rs=list(pool.map(one,['independent','dependencies','context']))
 v.write_json(out/'result.json',{'profile':'ETH_FAST_CRC_SUPPORT=ENABLED','functions':rs})
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after
