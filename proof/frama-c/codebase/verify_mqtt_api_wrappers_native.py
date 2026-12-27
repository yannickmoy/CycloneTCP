"""Original-source static state fixtures for inactive MQTT API wrappers, with sanitizers."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();jobs=[];extra={pathlib.Path(__file__),run/'run-inputs.json'}
for f in ['Publish','Task','ProcessEvents']:
 source='mqtt/mqtt_client_misc.c' if f=='ProcessEvents' else 'mqtt/mqtt_client.c';profile=run/source.replace('/','__');src=profile/'native-command.txt';extra|={src,profile/'config/net_config.h'}
 cases=[('state-'+str(state),state,'normal') for state in [0,1,2,5,7,9,10,2147483647,2147483648,4294967295] if not(f=='Publish' and state in [5,9])]
 if f!='ProcessEvents':cases+=[('null',None,'null')]
 if f=='Publish':cases+=[('null-topic',None,'null-topic'),('null-payload',None,'null-payload'),('empty',0,'empty')]
 for tag,state,kind in cases:
  d=w/(f+'-'+tag);d.mkdir();c=d/'control.c';body='char topic,fragment;static const uint16_t packetId=0x5aa5;'
  if state is not None:body+='static const MqttClientContext c={.state=(MqttClientState)'+str(state)+'U};'
  elif kind!='null':body+='MqttClientContext c;'
  ctx='NULL' if kind=='null' else '(MqttClientContext*)&c';call='mqttClient'+f+'('+ctx+(',NULL' if kind=='null-topic' else ',&topic')+(',NULL' if kind in ['null-payload','empty'] else ',&fragment')+(',0' if kind=='empty' else ',SIZE_MAX')+',(MqttQosLevel)0xffffffffU,-1,(uint16_t*)&packetId)' if f=='Publish' else 'mqttClient'+f+'('+ctx+',0xffffffffU)'
  body+='assert('+call+'=='+('ERROR_INVALID_PARAMETER' if state is None else 'ERROR_NOT_CONNECTED' if f=='Publish' else 'NO_ERROR')+');assert(packetId==0x5aa5);'
  if state is not None:body+='assert(c.state==(MqttClientState)'+str(state)+'U&&c.packet==NULL&&c.packetPos==0&&c.keepAliveTimestamp==0&&c.settings.keepAlive==0);'
  c.write_text('#include "'+source+'"\n'+('#include "mqtt/mqtt_client_misc.c"\n' if f=='Task' else '')+'#include <assert.h>\nint main(void){'+body+'return 0;}\n');a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(c);a+=['-O3','-flto','-finline-limit=10000','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(d/'control')];jobs.append((f,tag,d,a));extra.add(c)
before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);results=[]
try:
 for f,tag,d,a in jobs:
  row={'function':'mqttClient'+f,'case':tag}
  try:
   v.command_run(a,d,'compile');v.command_run([str(d/'control')],d,'run');v.command_run(['nm','-u',str(d/'control')],d,'undefined');assert not re.search(r'\b(mqtt|osGetSystemTime)',(d/'undefined.log').read_text());row['passed']=True
  except RuntimeError as e:row.update(passed=False,error=str(e))
  results.append(row);print(f,tag,row['passed'],flush=True)
 v.write_json(w/'result.json',{'fixtures':results,'all_passed':all(x['passed'] for x in results),'source_fixture_count':len(results),'original_target_bodies':True,'helper_replacements':False,'scope':'One static read-only state per binary, O3/LTO. Calls may be eliminated; counts source fixtures, not retained runtime calls.'})
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
