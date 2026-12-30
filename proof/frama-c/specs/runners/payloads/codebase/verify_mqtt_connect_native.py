"""Original-source MQTT Connect scoped fixtures with independent full-frame oracles."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'mqtt__mqtt_client.c';src=profile/'native-command.txt';jobs=[];extra={pathlib.Path(__file__),run/'run-inputs.json',src,profile/'config/net_config.h'}
cases=[('errors',protocol,state,'normal') for protocol in [0,1,2,3,4294967295] for state in [0,1,3,5,7,10,2147483648,4294967295] if not(state in [0,1] and protocol in [1,2])]
cases+=[('errors',None,None,kind) for kind in ['null','null_context','null_address']]+[('errors',0,3,'readonly')]
cases+=[('saved',protocol,9,'normal') for protocol in [0,1,3,2147483647,2147483648,4294967295]]
for mode,protocol,state,kind in cases:
 tag=mode+'-'+str(protocol)+'-'+str(state)+'-'+kind;d=w/tag;d.mkdir();c=d/'control.c';body='IpAddr address;';setup=''
 if kind=='readonly':body+='static const MqttClientContext c={.state=3};'
 else:
  setup='MqttClientContext c;memset(&c,0xa5,sizeof(c));'
  if protocol is not None:setup+='c.settings.transportProtocol=(MqttTransportProtocol)'+str(protocol)+'U;c.state=(MqttClientState)'+str(state)+'U;'
  if mode=='errors' and protocol in [1,2]:setup+='c.socket=NULL;'
  if mode=='errors' and protocol==2:setup+='c.tlsContext=NULL;'
  body+=setup
 ctx='NULL' if kind in ['null','null_context'] else '(MqttClientContext*)&c';addr='NULL' if kind in ['null','null_address'] else '&address';expected='ERROR_INVALID_PARAMETER' if protocol is None else 'NO_ERROR' if mode=='saved' or state==3 else 'ERROR_INVALID_PROTOCOL' if state in [0,1] else 'ERROR_NOT_CONNECTED'
 body+='assert(mqttClientConnect('+ctx+','+addr+',65535,-1)=='+expected+');'
 if kind=='readonly':body+='assert(c.state==3&&c.settings.transportProtocol==0);'
 else:
  body+=re.sub(r'\bc\b','expected',setup)
  if protocol is not None:
   if mode=='saved':body+='expected.state=MQTT_CLIENT_STATE_IDLE;expected.packetType=MQTT_PACKET_TYPE_INVALID;'
   elif state!=3:body+='expected.state=MQTT_CLIENT_STATE_DISCONNECTED;'
  body+='assert(memcmp(&c,&expected,sizeof(c))==0);'
 c.write_text('#include "mqtt/mqtt_client.c"\n#include "mqtt/mqtt_client_transport.c"\n#include "mqtt/mqtt_client_misc.c"\n#include <assert.h>\nint main(void){'+body+'return 0;}\n');a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(c);a+=['-O3','-flto','-finline-limit=10000','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(d/'control')];jobs.append((mode,protocol,state,kind,d,a));extra.add(c)
before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);results=[]
try:
 for mode,protocol,state,kind,d,a in jobs:
  row={'mode':mode,'protocol':protocol,'state':state,'kind':kind}
  try:
   v.command_run(a,d,'compile');v.command_run([str(d/'control')],d,'run');v.command_run(['nm','-u',str(d/'control')],d,'undefined');assert not re.search(r'\b(mqtt|socket|tls|webSocket|osGetSystemTime)',(d/'undefined.log').read_text());row['passed']=True
  except RuntimeError as e:row.update(passed=False,error=str(e))
  results.append(row);print(mode,protocol,state,kind,row['passed'],flush=True)
 v.write_json(w/'result.json',{'fixtures':results,'all_passed':all(x['passed'] for x in results),'source_fixture_count':len(results),'original_target_bodies':True,'helper_replacements':False,'scope':'One fixed state/protocol per binary; independent full-byte-frame oracle, except static read-only connected case. O3/LTO can eliminate calls; counts source fixtures, not retained runtime calls.'})
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
