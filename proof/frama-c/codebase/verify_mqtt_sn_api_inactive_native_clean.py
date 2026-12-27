"""Original-body native fixtures for MQTT-SN inactive APIs, with the original bare-metal clock."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();src=run/'mqtt_sn__mqtt_sn_client.c/native-command.txt';jobs=[]
for f in ['Subscribe','Unsubscribe','Ping','Task']:
 for state in [None,0,1,2,6,7,8,9,10,2147483647,2147483648,4294967295]+(['null-topic'] if f in ['Subscribe','Unsubscribe'] else []):
  tag=f+'-'+str(state);d=w/tag;d.mkdir();c=d/'control.c';body='char topic;'
  if isinstance(state,int):body+='static const MqttSnClientContext c={.state=(MqttSnClientState)'+str(state)+'U};'
  elif state=='null-topic':body+='MqttSnClientContext c;'
  ctx='NULL' if state is None else '(MqttSnClientContext*)&c';tp='NULL' if state is None or state=='null-topic' else '&topic'
  call='mqttSnClient'+f+'('+ctx+(','+tp+(',(MqttSnQosLevel)0xffffffffu' if f=='Subscribe' else '') if f in ['Subscribe','Unsubscribe'] else ',0xffffffffu' if f=='Task' else '')+')'
  body+='for(unsigned k=0;k<4;k++){systemTicks=(uint32_t[]){0,1,0x80000000u,0xffffffffu}[k];assert('+call+'=='+('ERROR_NOT_CONNECTED' if isinstance(state,int) else 'ERROR_INVALID_PARAMETER')+');assert((systemTicks==(uint32_t[]){0,1,0x80000000u,0xffffffffu}[k]));'
  if isinstance(state,int):body+='assert(c.state==(MqttSnClientState)'+str(state)+'U&&c.msgType==0&&c.startTime==0&&c.message.length==0);'
  body+='}'
  c.write_text('#include "mqtt_sn/mqtt_sn_client.c"\n#include "'+str(r.parent/'Common/os_port_none.c')+'"\n#include <assert.h>\n_Static_assert(sizeof(MqttSnClientState)==4 && MQTT_SN_CLIENT_DTLS_SUPPORT==ENABLED,"profile");\nint main(void){'+body+'return 0;}\n');a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(c);a+=['-O3','-flto','-finline-limit=10000','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(d/'control')];jobs.append((f,state,d,a))
extra={src,pathlib.Path(__file__),run/'run-inputs.json',run/'mqtt_sn__mqtt_sn_client.c/config/net_config.h'}|set(w.rglob('*.c'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);results=[]
try:
 for f,state,d,a in jobs:
  row={'function':'mqttSnClient'+f,'state':state}
  try:
   v.command_run(a,d,'compile');v.command_run([str(d/'control')],d,'run');v.command_run(['nm','-u',str(d/'control')],d,'undefined');assert not re.search(r'\b(mqttSn|osGetSystemTime)',(d/'undefined.log').read_text());row['passed']=True
  except RuntimeError as e:row.update(passed=False,error=str(e))
  results.append(row);print(f,state,row['passed'],flush=True)
 v.write_json(w/'result.json',{'fixtures':results,'all_passed':all(x['passed'] for x in results),'source_fixture_count':len(results),'clock_values_per_fixture':4,'original_target_bodies':True,'helper_replacements':False,'scope':'O3/LTO, one static read-only state per binary, four volatile clock values. Source fixtures, not guaranteed target calls.'})
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
