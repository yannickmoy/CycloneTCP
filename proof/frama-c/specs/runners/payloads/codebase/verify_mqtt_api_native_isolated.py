"""One original-body native fixture per binary, allowing static read-only state specialization without helper replacements."""
import argparse,pathlib,json,sys,shlex,re,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();src=run/'mqtt__mqtt_client.c/native-command.txt';jobs=[]
for f in ['Subscribe','Unsubscribe','Ping','PublishEx']:
 for state in [None,0,1,2,5,7,10,2147483647,2147483648,4294967295]:
  if f=='PublishEx' and state==5:continue
  tag=f+'-'+str(state);d=w/tag;d.mkdir();c=d/'control.c';body='char topic,fragment;uint16_t out16=0x5aa5;uint32_t out32=0xa55aa55a;MqttPublishInfo p;'
  if state is not None:body+='static const MqttClientContext c={.state=(MqttClientState)'+str(state)+'U};p.topicName=&topic;p.payload=&fragment;'
  ctx='NULL' if state is None else '(MqttClientContext*)&c';call='mqttClient'+f+'('+ctx+(',NULL,(MqttQosLevel)0xffffffffu,&out16' if state is None else ',&topic,(MqttQosLevel)0xffffffffu,&out16')+')' if f=='Subscribe' else 'mqttClientUnsubscribe('+ctx+',NULL,&out16)' if f=='Unsubscribe' and state is None else 'mqttClientUnsubscribe('+ctx+',&topic,&out16)' if f=='Unsubscribe' else 'mqttClientPing('+ctx+',&out32)' if f=='Ping' else 'mqttClientPublishEx('+ctx+(','+'NULL' if state is None else ',&p')+')'
  body+='assert('+call+'=='+('ERROR_INVALID_PARAMETER' if state is None else 'ERROR_NOT_CONNECTED')+');assert(out16==0x5aa5&&out32==0xa55aa55a);'
  if state is not None:body+='assert(c.state==(MqttClientState)'+str(state)+'U&&c.packetType==0&&c.packet==NULL&&c.packetLen==0);'
  c.write_text('#include "mqtt/mqtt_client.c"\n#include <assert.h>\nint main(void){'+body+'return 0;}\n');a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(c);a+=['-O3','-flto','-finline-limit=10000','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(d/'control')];jobs.append((f,state,d,a))
extra={src,pathlib.Path(__file__),run/'run-inputs.json',run/'mqtt__mqtt_client.c/config/net_config.h'}|set(w.rglob('*.c'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);results=[]
try:
 for f,state,d,a in jobs:
  row={'function':'mqttClient'+f,'state':state}
  try:
   v.command_run(a,d,'compile');v.command_run([str(d/'control')],d,'run');v.command_run(['nm','-u',str(d/'control')],d,'undefined');assert not re.search(r'\b(mqtt|osGetSystemTime)',(d/'undefined.log').read_text());row['passed']=True
  except RuntimeError as e:row.update(passed=False,error=str(e))
  results.append(row);print(f,state,row['passed'],flush=True)
 v.write_json(w/'result.json',{'fixtures':results,'all_passed':all(x['passed'] for x in results),'source_fixture_count':len(results),'original_target_bodies':True,'helper_replacements':False,'scope':'O3/LTO with one static read-only context per binary; compiler may eliminate target calls. Counts source fixtures, not retained runtime calls.'})
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
