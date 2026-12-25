import pathlib,json,shlex,sys
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
import argparse
p=argparse.ArgumentParser(description='Recheck earlier initialization gaps without aggressive hypothesis filtering.');p.add_argument('family',choices=['mqtt','lldp']);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();family=args.family
if family=='mqtt':run=b/'out-mqtt-sn-will-process-second';file='mqtt_sn/mqtt_sn_client_message.c';names=['mqttSnClientProcessWillTopicResp','mqttSnClientProcessWillMsgResp']
else:run=b/'out-lldp-delay-wrappers-second';file='lldp/lldp.c';names=['lldpSetReinitDelay','lldpSetTxDelay']
work=args.out.resolve();work.mkdir();results=[]
for fn in names:
 d=run/file.replace('/','__')/fn;out=work/fn;out.mkdir();src=d/'command.txt';a=shlex.split(src.read_text())
 for flag in ['-wp-script','-wp-strategy']:
  i=a.index(flag);del a[i:i+2]
 a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';a[a.index('-wp-report-json')+1]=str(out/'report.json');a[a.index('-wp-session')+1]=str(out/'session');a+=['-wp-no-filter-init','-wp-print'];extra={src,run/'why3.conf',run/file.replace('/','__')/'config/net_config.h'}|set((d/'interfaces').glob('*.c'));before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
 try:v.command_run(a,out)
 finally:
  after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
 assert before==after;g=json.load((out/'report.json').open());result={'function':fn,'goals':len(g),'passed':sum(x['passed'] for x in g),'open':[x['goal'] for x in g if not x['passed']]};results.append(result);print(result,flush=True)
v.write_json(work/'summary.json',results)
