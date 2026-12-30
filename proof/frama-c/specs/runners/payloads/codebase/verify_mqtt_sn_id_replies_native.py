"""Exercise each actual MQTT-SN reply identifier parser with a separately generated driver."""
import argparse,pathlib,json,sys,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();drivers=out/'drivers';drivers.mkdir();template=b/'verify_mqtt_sn_pubrec_native.py';items=json.load((b/'mqtt-sn-id-replies-contexts.json').open());extra={template,pathlib.Path(__file__).resolve(),run/'run-inputs.json'};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before);results=[]
try:
 for item in items:
  fn=item['fn'];source=globals().get('__runner_source_path__', lambda value: value)(template).read_text().replace('mqtt-sn-pubrec','mqtt-sn-id-replies').replace('mqtt_sn_pubrec','mqtt_sn_id_replies').replace('mqttSnParsePubRec',fn).replace('MqttSnPubRec',item['type']).replace('PUBREC',fn);driver=drivers/(fn+'.py');driver.write_text(source);subprocess.run(['python3',str(driver),'--run',str(run),'--out',str(out/fn)],cwd=r,check=True);result=json.load((out/fn/'result.json').open());assert result['actual_calls']==2949124;results.append({'function':fn,**result})
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;v.write_json(out/'result.json',{'actual_calls':sum(x['actual_calls'] for x in results),'functions':results});print(sum(x['actual_calls'] for x in results),'actual calls across three separately checked original parsers')
