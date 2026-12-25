"""Check the actual pinned no-RTOS clock declaration against its implementation."""
import pathlib,shlex,sys,json,argparse,subprocess,csv
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();items=json.load((b/'dhcp-elapsed-contexts.json').open());records=[]
for x in items:
 out=args.out.resolve()/x['fn'];out.mkdir();d=run/x['file'].replace('/','__')/x['fn'];src=d/'command.txt';a=shlex.split(src.read_text());extra={src,run/'why3.conf',d.parent/'config/net_config.h',pathlib.Path(__file__).resolve()};extra.update((d/'interfaces').glob('*.c'));before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
 for flag in ['-wp-fct','-rte-initialized']:a[a.index(flag)+1]='osGetSystemTime,swapInt16'
 a[a.index('-wp-report-json')+1]=str(out/'report.json');a[a.index('-wp-session')+1]=str(out/'session')
 try:v.command_run(a,out)
 finally:
  after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
 assert before==after;g=json.load((out/'report.json').open());assert g and all(x['passed'] for x in g);integrity=json.loads(subprocess.check_output(['python3','/home/moy/framac_by_llm_project/LEANin/scripts/check_wp.py',str(out/'report.json'),str(out/'command.log'),'--functions','osGetSystemTime','swapInt16','--allow-no-rte','swapInt16']));v.write_json(out/'result.json',{'goals':g,'integrity':integrity,'no_rte_review':{'swapInt16':'Pure fixed 8-bit shifts and masks on uint16 input promoted to int; maximum left-shift operand 255, result at most 65280; no pointers or variable shift counts. RTE-enabled run generates no safety obligations.'},'scope':'Actual Common/os_port_none.c osGetSystemTime and Common/cpu_endian.c swapInt16, host OS paths disabled and default identity tick conversion; existing declaration has initialization, termination, frame and From but no exact-return-time postcondition.'});print('osGetSystemTime,swapInt16',len(g),'valid')
 records.append({'profile_function':x['fn'],'goals':g,'integrity':integrity})
v.write_json(args.out.resolve()/'result.json',{'functions':records})
