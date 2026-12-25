"""Verify both actual MQTT-SN response parser bodies under their registered contracts."""
import argparse,pathlib,json,sys,shlex,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();base=run/'mqtt_sn__mqtt_sn_client_message.c/mqttSnClientProcessWillTopicResp';src=base/'command.txt';a=shlex.split(src.read_text());names=['mqttSnParseWillTopicResp','mqttSnParseWillMsgResp'];extra={src,run/'why3.conf',base.parent/'config/net_config.h'}|set((base/'interfaces').glob('*.c'));before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
for flag in ['-wp-fct','-rte-initialized']:a[a.index(flag)+1]=','.join(names)
a[a.index('-wp-report-json')+1]=str(out/'report.json');a[a.index('-wp-session')+1]=str(out/'session');a+=['-then','-print','-ocode',str(out/'parsed.c')]
try:v.command_run(a,out)
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
g=json.load((out/'report.json').open());print(collections.Counter((x['function'],x['passed']) for x in g));assert before==after and g and all(x['passed'] for x in g)
