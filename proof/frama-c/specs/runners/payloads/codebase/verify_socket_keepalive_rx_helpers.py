"""Verify actual callees of standalone keep-alive and RX-buffer helpers."""
import argparse,pathlib,json,sys,shlex,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser();p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();records=[]
for item in json.load((b/'socket-keepalive-rx-contexts.json').open()):
 fn=item['fn'];d=run/'core__socket.c'/fn;work=out/fn;work.mkdir();src=d/'command.txt';a=shlex.split(src.read_text());callees=['netLock','netUnlock','osAcquireMutex','osReleaseMutex']+(['osGetSystemTime'] if item['kind']=='keepalive' else ['tcpGetState','tcpComputeWindowScaleFactor']);extra={src,run/'why3.conf',run/'run-inputs.json',run/'core__socket.c/config/net_config.h',pathlib.Path(__file__)}|set((d/'interfaces').glob('*.c'));before=v.inputs(extra);v.write_json(work/'inputs-before.json',before)
 for flag in ['-wp-fct','-rte-initialized']:a[a.index(flag)+1]=','.join(callees)
 for flag,name in [('-wp-report-json','report.json'),('-wp-session','session')]:a[a.index(flag)+1]=str(work/name)
 a+=['-then','-print','-ocode',str(work/'parsed.c')]
 try:v.command_run(a,work)
 finally:
  after=v.inputs(extra);v.write_json(work/'inputs-after.json',after);v.write_json(work/'status.json',{'inputs_unchanged':before==after})
 assert before==after;g=json.load((work/'report.json').open());assert g and all(x['passed'] for x in g);integrity=json.loads(subprocess.check_output(['python3','/home/moy/framac_by_llm_project/LEANin/scripts/check_wp.py',str(work/'report.json'),str(work/'command.log'),'--functions',*callees,'--allow-no-rte','osAcquireMutex','osReleaseMutex']));result={'target':fn,'goals':g,'integrity':integrity,'scope':'Actual callees only; target itself has its independent main proof. No added libc/clock implementation assumptions.'};v.write_json(work/'result.json',result);records.append(result);print(fn,'actual callees',len(g),'valid',flush=True)
v.write_json(out/'result.json',{'functions':records})
