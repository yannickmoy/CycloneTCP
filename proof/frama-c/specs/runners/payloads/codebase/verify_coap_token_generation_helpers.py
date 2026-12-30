"""Recheck memory/termination helper contracts against their actual pinned bodies."""
import argparse,pathlib,json,sys,shlex,subprocess,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--batch',choices=['all','data','bit','locks'],default='all');args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'coap__coap_client_misc.c';src=profile/'coapClientGenerateToken/command.txt';results=[]
for name,functions,strategy in [('data',['netGetRandData','netGenerateRandData'],'Memory'),('bit',['netGenerateRandBit'],'RandShiftFallback'),('locks',['netLock','netUnlock','osAcquireMutex','osReleaseMutex'],'Memory')]:
 if args.batch not in ['all',name]:continue
 w=out/name;w.mkdir();a=shlex.split(src.read_text());strategy_file=w/'strategy.c';strategy_file.write_text('/*@ \\wp::strategy RandShiftFallback: SMT, \\tactic("Wp.split", \\incontext(p: ((x == 0) || (x == 1))), \\select(p), \\children(SMT)); */\n');a.insert(a.index('-then'),str(strategy_file));a[a.index('-wp-strategy')+1]=strategy;a[a.index('-wp-script')+1]='init'
 for flag in ['-wp-fct','-rte-initialized']:a[a.index(flag)+1]=','.join(functions)
 if name=='data':a[a.index('-wp-timeout')+1]='3' # Matches the prior unfiltered Z3 proof (2.67s), before Memory filtering.
 a[a.index('-wp-report-json')+1]=str(w/'report.json');a[a.index('-wp-session')+1]=str(w/'session');a+=['-then','-print','-ocode',str(w/'parsed.c')];extra={src,strategy_file,run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',pathlib.Path(__file__).resolve()}|set((profile/'coapClientGenerateToken/interfaces').glob('*.c'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
 try:v.command_run(a,w)
 except (RuntimeError,subprocess.TimeoutExpired) as e:status['error']=str(e)
 finally:
  after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after;status['inputs_unchanged']=True;v.write_json(w/'status.json',status)
 if (w/'report.json').exists():
  g=json.load((w/'report.json').open());assert g and len(g)==int(re.findall(r'\[wp\] (\d+) goals? scheduled',(w/'command.log').read_text())[0]);result={'batch':name,'functions':functions,'goals':g,'inputs_unchanged':True};v.write_json(w/'result.json',result);results.append(result);print(name,sum(x['passed'] for x in g),len(g),flush=True)
 if status.get('error'):print(name,status,flush=True)
v.write_json(out/'result.json',{'batches':results});assert len(results)==(3 if args.batch=='all' else 1)
if any(not x['passed'] for y in results for x in y['goals']):raise SystemExit(1)
