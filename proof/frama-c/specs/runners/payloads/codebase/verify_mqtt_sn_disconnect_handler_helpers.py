"""Verify actual Common/cpu_endian.c swapInt16 in the DISCONNECT handler feature profile."""
import pathlib,shlex,sys,json,argparse,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();d=run/'mqtt_sn__mqtt_sn_client_message.c/mqttSnClientProcessDisconnect';src=d/'command.txt';a=shlex.split(src.read_text());extra={src,run/'why3.conf',d.parent/'config/net_config.h',pathlib.Path(__file__).resolve()}|set((d/'interfaces').glob('*.c'));before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
for flag in ['-wp-fct','-rte-initialized']:a[a.index(flag)+1]='swapInt16'
a[a.index('-wp-report-json')+1]=str(out/'report.json');a[a.index('-wp-session')+1]=str(out/'session')
try:v.command_run(a,out)
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;g=json.load((out/'report.json').open());assert g and all(x['passed'] for x in g);integrity=json.loads(subprocess.check_output(['python3','/home/moy/framac_by_llm_project/LEANin/scripts/check_wp.py',str(out/'report.json'),str(out/'command.log'),'--functions','swapInt16','--allow-no-rte','swapInt16']));v.write_json(out/'result.json',{'goals':g,'integrity':integrity,'no_rte_review':'Pure fixed 8-bit shifts and masks on uint16 input promoted to int; maximum left-shift operand 255 and result 65280; no pointers or variable shift counts. RTE-enabled run generates no safety obligations.','scope':'Actual Common/cpu_endian.c implementation and existing declaration; not an assumed replacement.'});print('swapInt16',len(g),'valid')
